"""Spike: a Sand3D-compatible module that emits Sculta-Pipe instead of building geometry."""
import re
_stmts = []
_n = [0]
def _new(expr):
    _n[0] += 1; v = f"_v{_n[0]}"; _stmts.append(f"{v} = {expr}"); return v
def _f(x): return repr(round(float(x), 6))
def _hex(c):
    if isinstance(c, (tuple, list)):
        big = any(v > 1 for v in c); return tuple(round(v / 255 if big else v, 4) for v in c[:3])
    c = c.lstrip('#'); return tuple(round(int(c[i:i+2], 16) / 255, 4) for i in (0, 2, 4))
class _Dummy:
    """a frame, anchor or pose: only motion reads it, and motion is dropped"""
    def __init__(self, *a, **k): pass
    def __getattr__(self, k): return lambda *a, **kw: _Dummy()
    def __iter__(self): return iter(())
import math
import random as _random


# ---- vectors and 3 x 3 matrices -------------------------------------------------------------------
class V(tuple):
    """a point or a direction: a tuple with .x .y .z and the arithmetic frames need"""
    def __new__(cls, p=(0.0, 0.0, 0.0)): return tuple.__new__(cls, (float(p[0]), float(p[1]), float(p[2])))
    x = property(lambda s: s[0]); y = property(lambda s: s[1]); z = property(lambda s: s[2])
    def __add__(s, o): return V((s[0] + o[0], s[1] + o[1], s[2] + o[2]))
    __radd__ = __add__
    def __sub__(s, o): return V((s[0] - o[0], s[1] - o[1], s[2] - o[2]))
    def __rsub__(s, o): return V((o[0] - s[0], o[1] - s[1], o[2] - s[2]))
    def __mul__(s, k): return V((s[0] * k, s[1] * k, s[2] * k))
    __rmul__ = __mul__
    def __truediv__(s, k): return V((s[0] / k, s[1] / k, s[2] / k))
    def __neg__(s): return V((-s[0], -s[1], -s[2]))
    def dot(s, o): return s[0] * o[0] + s[1] * o[1] + s[2] * o[2]
    def cross(s, o): return V((s[1] * o[2] - s[2] * o[1], s[2] * o[0] - s[0] * o[2], s[0] * o[1] - s[1] * o[0]))
    @property
    def length(s): return math.sqrt(s.dot(s))
    def normalized(s):
        l = s.length; return V((s[0] / l, s[1] / l, s[2] / l)) if l > 1e-15 else V(s)
    def lerp(s, o, u): return s + (V(o) - s) * u
    def angle(s, o): return math.acos(max(-1.0, min(1.0, s.normalized().dot(V(o).normalized()))))
_I3 = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
def _mm(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def _mv(A, v): return V((A[0][0] * v[0] + A[0][1] * v[1] + A[0][2] * v[2], A[1][0] * v[0] + A[1][1] * v[1] + A[1][2] * v[2], A[2][0] * v[0] + A[2][1] * v[1] + A[2][2] * v[2]))
def _tr(A): return tuple(tuple(A[j][i] for j in range(3)) for i in range(3))
def _det(A): return A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0]) + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
def _inv(A):
    d = _det(A) or 1e-30
    c = [[(A[(j + 1) % 3][(i + 1) % 3] * A[(j + 2) % 3][(i + 2) % 3] - A[(j + 1) % 3][(i + 2) % 3] * A[(j + 2) % 3][(i + 1) % 3]) / d for j in range(3)] for i in range(3)]
    return tuple(tuple(r) for r in c)
def _cols(x, y, z): return tuple((x[i], y[i], z[i]) for i in range(3))
def _euler_m(rx, ry, rz):
    """Rz Ry Rx: turned about X, then Y, then Z, as Sculta's rot(rx, ry, rz) and Sand3D's at() turn"""
    a, b, c = math.radians(rx), math.radians(ry), math.radians(rz)
    Rx = ((1, 0, 0), (0, math.cos(a), -math.sin(a)), (0, math.sin(a), math.cos(a)))
    Ry = ((math.cos(b), 0, math.sin(b)), (0, 1, 0), (-math.sin(b), 0, math.cos(b)))
    Rz = ((math.cos(c), -math.sin(c), 0), (math.sin(c), math.cos(c), 0), (0, 0, 1))
    return _mm(Rz, _mm(Ry, Rx))
def _m_euler(R):
    s = max(-1.0, min(1.0, -R[2][0]))
    if abs(s) < 1 - 1e-9:
        b = math.asin(s); a = math.atan2(R[2][1], R[2][2]); c = math.atan2(R[1][0], R[0][0])
    else:
        b = math.copysign(math.pi / 2, s); a = 0.0; c = math.atan2(-R[0][1], R[1][1])
    return tuple(0.0 if abs(v) < 1e-9 else v for v in (math.degrees(a), math.degrees(b), math.degrees(c)))
def _rot_between(a, b):
    """the smallest turn that takes direction a onto b"""
    a, b = V(a).normalized(), V(b).normalized(); v = a.cross(b); c = a.dot(b)
    if c < -1 + 1e-9:
        p = V((1, 0, 0)) if abs(a.x) < 0.9 else V((0, 1, 0)); k = a.cross(p).normalized()
        return tuple(tuple(2 * k[i] * k[j] - (1 if i == j else 0) for j in range(3)) for i in range(3))
    K = ((0, -v[2], v[1]), (v[2], 0, -v[0]), (-v[1], v[0], 0)); K2 = _mm(K, K); f = 1 / (1 + c)
    return tuple(tuple((1 if i == j else 0) + K[i][j] + K2[i][j] * f for j in range(3)) for i in range(3))


# ---- what the shim knows of a part's shape: a coarse triangle mesh, enough to read a box, a face,
# ---- a surface to scatter on or snap to, and the mean of a colour function ------------------------
def _ring_mesh(rings, closed=True, caps=True):
    """triangles (a, b, c, normal) between rings of equal size; normals away from each ring's centre"""
    tris = []; cs = [V(tuple(sum(p[k] for p in r) / len(r) for k in range(3))) for r in rings]
    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]; m = len(r0); c = (cs[i] + cs[i + 1]) * 0.5
        for j in range(m if closed else m - 1):
            a, b, d, e = V(r0[j]), V(r0[(j + 1) % m]), V(r1[(j + 1) % m]), V(r1[j])
            for t in ((a, b, d), (a, d, e)):
                n = (t[1] - t[0]).cross(t[2] - t[0])
                if n.length < 1e-12: continue
                n = n.normalized(); g = (t[0] + t[1] + t[2]) / 3
                if n.dot(g - c) < 0: n = -n
                tris.append((t[0], t[1], t[2], n))
    if caps and len(rings) > 1 and closed:
        for r, c, o in ((rings[0], cs[0], cs[1]), (rings[-1], cs[-1], cs[-2])):
            ax = (c - o).normalized()
            if (c - o).length < 1e-12: continue
            for j in range(len(r)):
                a, b = V(r[j]), V(r[(j + 1) % len(r)])
                if (a - c).cross(b - c).length > 1e-12: tris.append((c, a, b, ax))
    return tris
def _circle3(c, d, r, m=16, u=None):
    """m points on a circle of radius r round c, in the plane normal to d"""
    d = V(d).normalized(); u = V(u) if u is not None else (V((0, 0, 1)).cross(d) if abs(d.z) < 0.9 else V((1, 0, 0)).cross(d)).normalized()
    w = d.cross(u)
    return [V(c) + u * (r * math.cos(2 * math.pi * k / m)) + w * (r * math.sin(2 * math.pi * k / m)) for k in range(m)]
def _prism(pts2, z0, z1):
    return _ring_mesh([[(x, y, z0) for x, y in pts2], [(x, y, z1) for x, y in pts2]])
def _tube_mesh(path, r, m=10):
    P = [V(p) for p in path]; P = [p for i, p in enumerate(P) if i == 0 or (p - P[i - 1]).length > 1e-9]
    if len(P) < 2: return []
    rr = r if isinstance(r, (list, tuple)) else [r] * len(P)
    rings = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); rings.append(_circle3(p, t, max(rr[i], 1e-6), m))
    return _ring_mesh(rings)
def _hull_rings(pts, n=24):
    """the convex hull of points, as rings sliced along its longest extent: (axis, [(level, [(u, v)])])"""
    P = [V(p) for p in pts]
    ext = [max(p[k] for p in P) - min(p[k] for p in P) for k in range(3)]
    ax = 2 if ext[2] >= 0.2 * max(ext) else ext.index(max(ext))
    u_, v_ = {2: (0, 1), 0: (1, 2), 1: (2, 0)}[ax]    # right-handed with the level as Z
    lo, hi = min(p[ax] for p in P), max(p[ax] for p in P)
    levels = sorted(set([lo + (hi - lo) * (0.004 + 0.992 * k / n) for k in range(n + 1)]))
    out = []
    for h in levels:
        q = []
        for i in range(len(P)):
            for j in range(i + 1, len(P)):
                a, b = P[i], P[j]
                if (a[ax] - h) * (b[ax] - h) <= 0 and abs(b[ax] - a[ax]) > 1e-12:
                    u = (h - a[ax]) / (b[ax] - a[ax]); q.append((a[u_] + (b[u_] - a[u_]) * u, a[v_] + (b[v_] - a[v_]) * u))
            if abs(P[i][ax] - h) < 1e-12: q.append((P[i][u_], P[i][v_]))
        h2 = _hull2(q)
        if len(h2) >= 3: out.append((h, h2))
    return ax, out
def _hull2(q):
    q = sorted(set((round(a, 9), round(b, 9)) for a, b in q))
    if len(q) < 3: return q
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in q:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(q):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


class Solid:
    def __init__(self, name, var, mesh=None):
        self.name, self.var, self.mat, self.pos = name, var, None, (0.0, 0.0, 0.0)
        self.L, self.t, self._mesh, self.parent, self._w = _I3, V(), mesh, None, None
        _placed(self)
    def face(self, which='+Z', *a, **k): return _face(self, which)
    def edge(self, which='top', *a, **k): return _edge(self, which)
    def tris(self):
        """the part's triangles where it is now"""
        if self._w is None:
            m = self._mesh() if callable(self._mesh) else (self._mesh or [])
            self._mesh = m; N = _tr(_inv(self.L))
            self._w = [(_mv(self.L, a) + self.t, _mv(self.L, b) + self.t, _mv(self.L, c) + self.t, _mv(N, n).normalized()) for a, b, c, n in m]
        return self._w
    def _bake(self, tris): self._mesh, self.L, self.t, self._w = tris, _I3, V(), None
class Group:
    def face(self, which='+Z', *a, **k): return _face(self, which)
    @property
    def children(self): return self.kids
    def __init__(self, name, kids):
        self.name, self.kids, self.pos = name, kids, (0.0, 0.0, 0.0)
        self.L, self.t, self.parent = _I3, V(), None
        _placed(self)
def _placed(o):
    """where Sand3D's `at` left o: the values and frame it was given, the anchor point in its own space,
    what `transform` did on top, and the placement baked into its Sculta text so far (own -> world)"""
    o._vals, o._F, o._a, o._out, o.B = dict.fromkeys(KEYS, 0.0), None, V(), (_I3, V()), (_I3, V())
KEYS = ("x", "y", "z", "rx", "ry", "rz")
def _xf(o, L=_I3, t=(0, 0, 0), op=None, place=True):
    """o's parts moved by p -> L p + t, `op` being the Sculta operation that does it; `place`: a change
    of placement (not of the shape in its own space)"""
    t = V(t)
    for s in _walk(o):
        if op: s.var = _new(f"{s.var} | {op}")
        s.L, s.t, s._w = _mm(L, s.L), _mv(L, s.t) + t, None; s.pos = tuple(_mv(L, s.pos) + t)
        if place: s.B = (_mm(L, s.B[0]), _mv(L, s.B[1]) + t)
    for g in _groups(o):
        g.L, g.t = _mm(L, g.L), _mv(L, g.t) + t; g.pos = tuple(_mv(L, g.pos) + t)
        if place: g.B = (_mm(L, g.B[0]), _mv(L, g.B[1]) + t)
def _groups(o):
    if isinstance(o, (list, tuple)): return [g for k in o for g in _groups(k)]
    return [o] + [g for k in o.kids for g in _groups(k)] if isinstance(o, Group) else []
def _space(o):
    """the frame of the space o sits in: its parent's, the world's for a part not yet in a group"""
    p = getattr(o[0] if isinstance(o, (list, tuple)) and o else o, 'parent', None)
    return (p.L, p.t) if p is not None else (_I3, V())
def _all_tris(o):
    if isinstance(o, Handle): o = getattr(o, 'parts', None) or o.root
    return [t for s in _walk(o) if not getattr(s, 'deleted', False) for t in s.tris()]
def _bounds(o):
    T = _all_tris(o)
    if not T: p = V(getattr(o, 'pos', (0, 0, 0))); return p, p
    return (V(tuple(min(t[i][k] for t in T for i in range(3)) for k in range(3))),
            V(tuple(max(t[i][k] for t in T for i in range(3)) for k in range(3))))


class Prof:
    def __init__(self, pts, place=(0.0, 0.0, 0.0)): self.pts, self.place, self.frame, self.rot = pts, place, None, None
    @property
    def loops(self): return [self]
def rect(w, d, r=0, **kw):
    hw, hd = w / 2, d / 2; r = min(r, hw, hd)
    if r <= 1e-9: return Prof([(-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)])
    pts = []
    for cx, cy, a0 in ((hw - r, -hd + r, -90), (hw - r, hd - r, 0), (-hw + r, hd - r, 90), (-hw + r, -hd + r, 180)):
        for k in range(9): a = math.radians(a0 + 90 * k / 8); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return Prof(pts)


# ---- frames, as Sand3D has them: an origin and three axes; normal is Z, up is Y -------------------
def _clean(v):
    v = V(v).normalized(); return V(tuple(0.0 if abs(c) < 1e-6 else c for c in v)).normalized()
class Frame:
    def __init__(self, origin=(0, 0, 0), normal=(0, 0, 1), up=None, **kw):
        z = _clean(normal)
        if up is None:
            x = V((0, 0, 1)).cross(z); x = x.normalized() if x.length > 1e-6 else V((1, 0, 0)); y = z.cross(x)
        else:
            y = _clean(up); y = (y - z * y.dot(z)).normalized()
        self.origin, self.x, self.y, self.z = V(origin), y.cross(z), y, z
    normal = property(lambda s: s.z)
    up = property(lambda s: s.y)
    @property
    def R(self): return _cols(self.x, self.y, self.z)
    def offset(self, d): return Frame(self.origin + self.z * d, self.z, self.y)
    def turn(self, rx=0, ry=0, rz=0):
        A = _mm(self.R, _euler_m(rx, ry, rz)); return Frame(self.origin, [A[i][2] for i in range(3)], [A[i][1] for i in range(3)])
    def move(self, x=0, y=0, z=0): return Frame(self.point(x, y, z), self.z, self.y)
    def point(self, x=0, y=0, z=0): return self.origin + self.x * x + self.y * y + self.z * z
    def __repr__(self): return f"Frame(origin={tuple(round(c, 4) for c in self.origin)}, normal={tuple(round(c, 4) for c in self.z)})"
def _frame_of(R, o): return Frame(o, [R[i][2] for i in range(3)], [R[i][1] for i in range(3)])
class Frames(list):
    def offset(self, d): return Frames(f.offset(d) for f in self)
    def turn(self, rx=0, ry=0, rz=0): return Frames(f.turn(rx, ry, rz) for f in self)
    def move(self, x=0, y=0, z=0): return Frames(f.move(x, y, z) for f in self)
    def jitter(self, rx=0, ry=0, rz=0, x=0, y=0, z=0, seed=0):
        rng = _random.Random(seed); out = Frames()
        for f in self:
            a, b, c, dx, dy, dz = [rng.triangular(-v, v, 0) for v in (rx, ry, rz, x, y, z)]
            out.append(f.move(dx, dy, dz).turn(a, b, c))
        return out
    def __getitem__(self, i):
        got = list.__getitem__(self, i); return Frames(got) if isinstance(i, slice) else got
    def __add__(self, o): return Frames(list(self) + list(o))
    def __radd__(self, o): return Frames(list(o) + list(self))
    def __mul__(self, n): return Frames(list(self) * n)
    __rmul__ = __mul__
    @property
    def frames(self): return [(f.origin.x, f.origin.y, math.degrees(math.atan2(f.x.y, f.x.x))) for f in self]
    @property
    def tips(self): return self
def _axis_rot(fr):
    """rot(rx, ry, rz) that turns world axes onto the frame's: whole quarter turns when it can"""
    import itertools
    want = [tuple(fr.x), tuple(fr.y), tuple(fr.z)]
    for rx, ry, rz in itertools.product((0, 90, 180, 270), repeat=3):
        if all(max(abs(a - b) for a, b in zip(_rotpos(e, rx, ry, rz), w)) < 1e-6 for e, w in zip(((1, 0, 0), (0, 1, 0), (0, 0, 1)), want)): return rx, ry, rz
    return tuple(float(_f(v)) for v in _m_euler(fr.R))
def _face(o, which):
    """the frame of a face, by direction ("+Z") or name ("top"): on the side of the bounding box"""
    names = {'top': '+Z', 'bottom': '-Z', 'front': '-Y', 'back': '+Y', 'left': '-X', 'right': '+X'}
    w = names.get(str(which).split('.')[-1].lower(), which)
    if not re.fullmatch(r'[+\-]?[xyzXYZ]', str(w)): w = '+Z'
    lo, hi = _bounds(o); k = 'xyz'.index(w[-1].lower()); sgn = -1 if w.startswith('-') else 1
    org = [0.0, 0.0, 0.0]; org[k] = hi[k] if sgn > 0 else lo[k]
    n = [0.0, 0.0, 0.0]; n[k] = float(sgn)
    return Frame(org, n)
def _edge(o, which):
    """a named edge, as a path round the part's box at that side (top: its rim at the top)"""
    lo, hi = _bounds(o); z = hi.z if str(which).lower() in ('top', '+z') else lo.z
    T = [t for t in _all_tris(o) if t[3].z < 0.5 and max(p.z for p in t[:3]) > z - 0.02 * (hi.z - lo.z + 1e-9)] if z == hi.z else []
    pts = [p for t in T for p in t[:3] if abs(p.z - z) < 0.02 * (hi.z - lo.z + 1e-9)]
    if len(pts) >= 3:
        c = V(tuple(sum(p[k] for p in pts) / len(pts) for k in range(3)))
        pts = sorted(set(pts), key=lambda p: math.atan2(p.y - c.y, p.x - c.x))
        return Path([tuple(p) for p in pts] + [tuple(pts[0])])
    return Path([(lo.x, lo.y, z), (hi.x, lo.y, z), (hi.x, hi.y, z), (lo.x, hi.y, z), (lo.x, lo.y, z)])


def extrude(name, prof, h, both=False, on=None, taper=0, **kw):
    if kw: raise NotImplementedError("extrude(" + ",".join(kw) + ")")
    if taper:
        # sides leaning in by `taper` degrees (out if negative): a loft from the profile to its offset
        if on is not None: raise NotImplementedError("extrude(taper, on=)")
        z0, z1 = (-h / 2, h / 2) if both else (0, h); top = offset(prof, -h * math.tan(math.radians(taper))).pts
        secs = [(z0, list(prof.pts)), (z1, list(top))]
        return Solid(name, _new(_loft_text(secs)), lambda: _ring_mesh([[(x, y, z) for x, y in p] for z, p in secs]))
    if on is not None:
        if not isinstance(on, Frame): raise NotImplementedError("extrude(on=face)")
        s = extrude(name, prof, h, both)
        rx, ry, rz = _axis_rot(on)
        _xf(s, _euler_m(rx, ry, rz), op=f"rot({rx},{ry},{rz})", place=False)
        return _shift(s, on.origin, place=False) or s
    pts = ",".join(f"({_f(x)},{_f(y)})" for x, y in prof.pts)
    z0, z1 = (-h / 2, h / 2) if both else (0, h)
    return Solid(name, _new(f"extrude2d([{pts}], {_f(-h/2) if both else 0}, {_f(h/2) if both else _f(h)})"), lambda: _prism(prof.pts, z0, z1))
def torus(name, d, d_wire, **kw):
    R, r = d / 2, d_wire / 2
    return Solid(name, _new(f"torus({_f(d/2)},{_f(d_wire/2)}, segs=48)"),
                 lambda: _ring_mesh([[((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b)) for b in [2 * math.pi * j / 8 for j in range(8)]] for a in [2 * math.pi * i / 24 for i in range(25)]], caps=False))
def _rotpos(p, rx, ry, rz):
    x, y, z = p
    a = math.radians(rx); y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)
    a = math.radians(ry); x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    a = math.radians(rz); x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    return (x, y, z)
def transform(o, mirror=None, x=0, y=0, z=0, rx=0, ry=0, rz=0, **kw):
    if kw: raise NotImplementedError("transform(" + ",".join(kw) + ")")
    if isinstance(o, Handle): transform(o.root, mirror, x, y, z, rx, ry, rz); return o
    if isinstance(o, (list, tuple)):
        for k in o: transform(k, mirror, x, y, z, rx, ry, rz)
        return o
    M = _euler_m(rx, ry, rz)
    if mirror: M = _mm(M, tuple(tuple((-1.0 if (i == j and 'xyz'[i] in mirror) else float(i == j)) for j in range(3)) for i in range(3)))
    o._out = (_mm(M, o._out[0]), _mv(M, o._out[1]) + V((x, y, z)))
    if rx or ry or rz: _xf(o, _euler_m(rx, ry, rz), op=f"rot({_f(rx)},{_f(ry)},{_f(rz)})")
    if mirror:
        for c in mirror: _xf(o, tuple(tuple((-1.0 if (i == j and 'xyz'[i] == c) else float(i == j)) for j in range(3)) for i in range(3)), op=f"scale({','.join('-1' if k == c else '1' for k in 'xyz')})")
    if x or y or z: _shift(o, (x, y, z))
    return o
def _box_mesh(w, d, h): return _prism([(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], 0, h)
def box(name, w, d, h): return Solid(name, _new(f"box({_f(w)},{_f(d)},{_f(h)}, z0=0)"), lambda: _box_mesh(w, d, h))
def _circ(r, m=24): return [(r * math.cos(2 * math.pi * k / m), r * math.sin(2 * math.pi * k / m)) for k in range(m)]
def cylinder(name, d, h): return Solid(name, _new(f"cyl({_f(d/2)},{_f(h)}, z0=0{_segs()})"), lambda: _prism(_circ(d / 2), 0, h))
def _sphere_mesh(r, c=(0, 0, 0)):
    c = V(c); return _ring_mesh([[c + V((r * math.sin(b) * math.cos(a), r * math.sin(b) * math.sin(a), -r * math.cos(b))) for a in [2 * math.pi * k / 16 for k in range(16)]] for b in [math.pi * (0.02 + 0.96 * j / 10) for j in range(11)]])
def sphere(name, d): return Solid(name, _new(f"sphere({_f(d/2)}{_segs()}{f', rings={max(3, min(48, _FACETS[0] // 2))}' if _FACETS[0] else ''})"), lambda: _sphere_mesh(d / 2))
def cone(name, d, h, d2=0):
    return Solid(name, _new(f"cone({_f(d/2)},{_f(d2/2)},{_f(h)}, z0=0)"), lambda: _ring_mesh([[(x, y, 0) for x, y in _circ(d / 2)], [(x, y, h) for x, y in _circ(max(d2 / 2, 1e-3))]]))
def _walk(o):
    if isinstance(o, Handle): o = o.root
    if isinstance(o, (list, tuple)): return [s for k in o for s in _walk(k)]
    return [o] if isinstance(o, Solid) else [s for k in o.kids for s in _walk(k)]
def _shift(o, d, place=True):
    _xf(o, _I3, d, op=f"move({_f(d[0])},{_f(d[1])},{_f(d[2])})", place=place)
def _scale_about(o, k, c):
    """o's parts scaled by k = (sx, sy, sz) about the point c"""
    c = V(c)
    if any(abs(v) > 1e-12 for v in c): _xf(o, _I3, -c, op=f"move({_f(-c[0])},{_f(-c[1])},{_f(-c[2])})", place=False)
    _xf(o, ((k[0], 0, 0), (0, k[1], 0), (0, 0, k[2])), op=f"scale({_f(k[0])},{_f(k[1])},{_f(k[2])})", place=False)
    if any(abs(v) > 1e-12 for v in c): _xf(o, _I3, c, op=f"move({_f(c[0])},{_f(c[1])},{_f(c[2])})", place=False)
def _anchor_point(lo, hi, anchor):
    words = {"left": (0, -1), "right": (0, 1), "front": (1, -1), "back": (1, 1), "bottom": (2, -1), "top": (2, 1), "center": None, "centre": None}
    p = [(a + b) / 2 for a, b in zip(lo, hi)]
    if re.fullmatch(r"([+\-][xyzXYZ])+", anchor.strip()):
        for sg, ax in re.findall(r"([+\-])([xyzXYZ])", anchor):
            k = 'xyz'.index(ax.lower()); p[k] = hi[k] if sg == '+' else lo[k]
        return V(p)
    for w in re.split(r"[-_ ]+", anchor.strip().lower()):
        if words.get(w): k, sg = words[w]; p[k] = hi[k] if sg > 0 else lo[k]
    return V(p)
def at(o, x=None, y=None, z=None, rx=None, ry=None, rz=None, on=None, anchor=None, scale=None, **kw):
    if kw: raise NotImplementedError("at(" + ",".join(kw) + ")")
    if isinstance(o, Handle): at(o.root, x, y, z, rx, ry, rz, on, anchor, scale); return o
    if isinstance(o, (list, tuple)) and not (isinstance(on, (list, tuple))):
        if o and all(isinstance(q, (int, float)) for p in o for q in (p if isinstance(p, (list, tuple)) else [None])):
            return _at_points(o, x, y, z, rx, ry, rz, on)
        return [at(k, x, y, z, rx, ry, rz, on, anchor, scale) for k in o]
    if isinstance(o, Path): return Path([tuple(p) for p in _at_points(o.pts, x, y, z, rx, ry, rz, on)])
    x0, y0, z0, rx0, ry0, rz0 = (v or 0 for v in (x, y, z, rx, ry, rz))
    if isinstance(o, Prof):
        if isinstance(on, Frame): q = Prof(o.pts, (x0, y0, z0)); q.frame = on; q.rot = _euler_m(rx0, ry0, rz0) if (rx0 or ry0 or rz0) else None; return q
        q = Prof(o.pts, (x0, y0, z0))
        if rx0 or ry0 or rz0: q.rot = _euler_m(rx0, ry0, rz0)
        return q
    if isinstance(on, (list, tuple)):
        fs = list(on); out = []
        ks = scale if isinstance(scale, (list,)) or (isinstance(scale, tuple) and len(scale) != 3) else [scale] * len(fs)
        if isinstance(scale, tuple) and len(scale) == 3 and len(fs) == 3 and not all(isinstance(v, (int, float)) for v in scale): ks = list(scale)
        for f, k in zip(fs, ks):
            c = copy(o); at(c, x, y, z, rx, ry, rz, on=f, anchor=anchor, scale=k); out.append(c)
        _consume(o)
        return out
    if scale is not None:
        k = (scale,) * 3 if isinstance(scale, (int, float)) else tuple(scale)
        if any(abs(v - 1) > 1e-12 for v in k): _scale_about(o, k, o.pos)
    if on is not None and not isinstance(on, Frame): raise NotImplementedError("at(on=%s)" % type(on).__name__)
    # Sand3D's placement: parent . transforms . frame . move(x, y, z) . turn(rx, ry, rz) . -anchor, the
    # values not given kept from before; the shim moves the baked part by the difference
    o._vals.update({k: float(v) for k, v in zip(KEYS, (x, y, z, rx, ry, rz)) if v is not None})
    if isinstance(on, Frame): o._F = on
    BL, Bt = o.B; BLi = _inv(BL)
    if anchor is not None:
        if anchor in ("origin",): o._a = V()
        else:
            lo, hi = _bounds(o); C = [V((a, b, c)) for a in (lo.x, hi.x) for b in (lo.y, hi.y) for c in (lo.z, hi.z)]
            C = [_mv(BLi, q - Bt) for q in C]
            o._a = _anchor_point(V(tuple(min(q[k] for q in C) for k in range(3))), V(tuple(max(q[k] for q in C) for k in range(3))), anchor)
    v = o._vals; R = _euler_m(v["rx"], v["ry"], v["rz"]); T = V((v["x"], v["y"], v["z"]))
    PL, Pt = R, T - _mv(R, o._a)
    F = o._F
    if F is not None: PL, Pt = _mm(F.R, PL), _mv(F.R, Pt) + F.origin
    OL, Ot = o._out; PL, Pt = _mm(OL, PL), _mv(OL, Pt) + Ot
    par = o.parent
    if par is not None: PL, Pt = _mm(par.B[0], PL), _mv(par.B[0], Pt) + par.B[1]
    DL = _mm(PL, BLi); Dt = Pt - _mv(DL, Bt)
    ident = lambda M: all(abs(M[i][j] - (i == j)) < 1e-12 for i in range(3) for j in range(3))
    plain = ident(BL) and ident(OL) and (par is None or ident(par.B[0]))
    if plain and (F is None or abs(F.z.z - 1) < 1e-9):
        ang = 0.0 if F is None else getattr(F, '_rz', None)
        if ang is None: ang = math.degrees(math.atan2(F.x.y, F.x.x))
        e = (v["rx"], v["ry"], v["rz"] + ang)         # the turn as given (as the shim always wrote it)
        if any(e): _xf(o, _euler_m(*e), op=f"rot({_f(e[0])},{_f(e[1])},{_f(e[2])})")
    elif any(abs(DL[i][j] - (i == j)) > 1e-9 for i in range(3) for j in range(3)):
        if _det(DL) < 0:
            _xf(o, ((-1.0, 0, 0), (0, 1.0, 0), (0, 0, 1.0)), op="scale(-1,1,1)"); DL = _mm(DL, ((-1.0, 0, 0), (0, 1.0, 0), (0, 0, 1.0)))
        e = _quarter(DL) or _m_euler(DL)
        _xf(o, _euler_m(*e), op=f"rot({_f(e[0])},{_f(e[1])},{_f(e[2])})")
    BL2, Bt2 = o.B
    d = Pt - Bt2
    if any(abs(c) > 1e-12 for c in d): _shift(o, d)
    o.B = (PL, Pt)
    return o
def _quarter(M):
    """rot(rx, ry, rz) in whole quarter turns for a matrix of them, as the shim always wrote it"""
    import itertools
    if any(min(abs(c), abs(abs(c) - 1)) > 1e-9 for r in M for c in r): return None
    for e in itertools.product((0, 90, 180, 270), repeat=3):
        if all(abs(a - b) < 1e-9 for r1, r2 in zip(_euler_m(*e), M) for a, b in zip(r1, r2)): return e
    return None
def _at_points(pts, x, y, z, rx, ry, rz, on):
    R = _euler_m(rx or 0, ry or 0, rz or 0); t = V((x or 0, y or 0, z or 0))
    out = [_mv(R, p) + t for p in pts]
    if isinstance(on, Frame): out = [_mv(on.R, p) + on.origin for p in out]
    return [tuple(p) for p in out]
def _consume(o):
    """a prototype placed on frames is used up: only its copies are built"""
    for s in _walk(o): s.deleted = True
def _op(op, a, others):
    for b in others:
        a.var = _new(f"{a.var} | {op}({b.var})")
        _mesh_op(op, a, b)
    return a
def _snapshot(s):
    """the part's triangles as they are now, computed only if something reads them"""
    mesh, L, t, memo = s._mesh, s.L, s.t, []
    def get():
        if not memo:
            m = mesh() if callable(mesh) else (mesh or []); N = _tr(_inv(L))
            memo.append([(_mv(L, a) + t, _mv(L, b) + t, _mv(L, c) + t, _mv(N, n).normalized()) for a, b, c, n in m] if (L != _I3 or any(t)) else list(m))
        return memo[0]
    return get
def _mesh_op(op, a, b):
    """what the shim keeps of the shape after a boolean: the union's skins; a cut drops the skin inside
    the tool's box, an intersection keeps what lies inside the other's box (worked out when read)"""
    if a._mesh is None and b._mesh is None: return
    A, B = _snapshot(a), _snapshot(b)
    def inside(t, lo, hi):
        g = (t[0] + t[1] + t[2]) / 3; return all(lo[k] - 1e-9 <= g[k] <= hi[k] + 1e-9 for k in range(3))
    def box(T):
        if not T: return V(), V()
        return (V(tuple(min(t[i][k] for t in T for i in range(3)) for k in range(3))), V(tuple(max(t[i][k] for t in T for i in range(3)) for k in range(3))))
    def result():
        TA, TB = A(), B()
        if op == "add": return TA + TB
        if op == "cut":
            lo, hi = box(TB); kept = [t for t in TA if not inside(t, lo, hi)]
            return kept if len(kept) > 0.1 * len(TA) else TA
        alo, ahi = box(TA); blo, bhi = box(TB)
        return [t for t in TA if inside(t, blo, bhi)] + [t for t in TB if inside(t, alo, ahi)] or TA
    a._mesh, a.L, a.t, a._w = result, _I3, V(), None
def cut(a, *b): return _op("cut", a, [s for x in b for s in (_walk(x) if not isinstance(x, (list, tuple)) else [t for y in x for t in _walk(y)])])
def join(a, *b): return _op("add", a, [s for x in b for s in (_walk(x) if not isinstance(x, (list, tuple)) else [t for y in x for t in _walk(y)])])
def intersect(a, *b): return _op("intersect", a, list(b))
def copy(o):
    if isinstance(o, Handle): h = Handle(copy(o.root)); h.__dict__.update({k: v for k, v in o.__dict__.items() if k != 'root'}); return h
    if isinstance(o, (list, tuple)): return [copy(k) for k in o]
    if isinstance(o, Group):
        g = Group(o.name, [copy(k) for k in o.kids]); g.pos, g.L, g.t = o.pos, o.L, o.t
        g._vals, g._F, g._a, g._out, g.B = dict(o._vals), o._F, o._a, o._out, o.B
        for k in g.kids:
            if isinstance(k, (Solid, Group)): k.parent = g
        return g
    c = Solid(o.name, o.var, o._mesh); c.pos, c.L, c.t, c._w, c.mat = o.pos, o.L, o.t, o._w, o.mat
    c._vals, c._F, c._a, c._out, c.B, c.parent = dict(o._vals), o._F, o._a, o._out, o.B, o.parent
    for k in ('_shade',):
        if hasattr(o, k): setattr(c, k, getattr(o, k))
    return c
def _colour_of(color, parts):
    """a plain colour for a colour function: its mean over the part's surface"""
    if not callable(color): return color
    T = [t for s in parts for t in s.tris()] or [(V(), V(), V(), V((0, 0, 1)))]
    T = T[:: max(1, len(T) // 48)]
    P = [(t[0] + t[1] + t[2]) / 3 for t in T]; N = [t[3] for t in T]
    zs = [p.z for p in P]; z0, z1 = min(zs), max(zs)
    U = [(z - z0) / (z1 - z0) if z1 > z0 else 0.5 for z in zs]
    import inspect
    try: nargs = len([p for p in inspect.signature(color).parameters.values() if p.default is p.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)])
    except (TypeError, ValueError): nargs = 3
    try:
        import numpy as np
        args = [np.array([p.x for p in P]), np.array([p.y for p in P]), np.array([p.z for p in P]), np.array([[n[k] for n in N] for k in range(3)]), np.array(U)][:max(3, nargs)]
        c = np.asarray(color(*args), dtype=float)
        c = c.reshape(-1, c.shape[-1]).mean(axis=0) if c.ndim > 1 else c
        return tuple(float(v) for v in c[:3])
    except ImportError:
        acc = [0.0, 0.0, 0.0]
        for p, n, u in zip(P, N, U):
            c = color(*[p.x, p.y, p.z, tuple(n), u][:max(3, nargs)]); acc = [a + float(v) for a, v in zip(acc, c)]
        return tuple(a / len(P) for a in acc)
def material(o, kind=None, color="#888888", roughness=0.5, **kw):
    kind = kind or kw.get('kind') or 'm'
    color = _colour_of(color, _walk(o))
    if not isinstance(color, str): color = tuple(float(v) for v in color)
    for s in _walk(o): s.mat = (kind or "m", _hex(color), roughness)
    return o
def group(name, *kids):
    g = Group(name, [k.root if isinstance(k, Handle) else k for x in kids for k in (x if isinstance(x, (list, tuple)) else [x])])
    for k in g.kids:
        if isinstance(k, (Solid, Group)): k.parent = g
    return g
class Handle:
    """what an assembly publishes: its root group and named anchors"""
    def __init__(self, root, **anchors): self.root = root; self.__dict__.update(anchors)
    @property
    def name(self): return self.root.name
    @property
    def kids(self): return self.root.kids
    @property
    def pos(self): return self.root.pos
def assembly(name, *kids, **anchors):
    g = group(name, *kids)
    return Handle(g, **anchors) if anchors else g
def attach(handle, name, *children):
    """a detail under a handle: its children are placed in the handle's frame"""
    root = handle.root if isinstance(handle, Handle) else handle
    d = group(name, *children)
    if root.L != _I3 or any(abs(v) > 1e-12 for v in root.t):
        L, t = root.L, root.t
        e = _m_euler(L)
        if any(abs(v) > 1e-12 for v in e): _xf(d, _euler_m(*e), op=f"rot({_f(e[0])},{_f(e[1])},{_f(e[2])})")
        if any(abs(v) > 1e-12 for v in t): _shift(d, t)
    d.parent = root; root.kids.append(d)
    return d
def export_script(root, tidy=True):
    out = ['units("mm")'] + _stmts; seen = {}
    for s in [s for s in _walk(root) if not getattr(s, 'deleted', False)]:
        nm = re.sub(r'\W', '_', s.name) or 'part'; seen[nm] = seen.get(nm, 0) + 1
        if seen[nm] > 1: nm += f"_{seen[nm]}"
        metal = 1.0 if re.search(r'steel|chrome|alumin|brass|copper|metal', s.mat[0] if s.mat else '') and 'painted' not in (s.mat[0] if s.mat else '') else 0.0
        m = f' | mat("{s.mat[0]}", color={s.mat[1]}, metallic={metal}, roughness={s.mat[2]})' if s.mat else ''
        out.append(f"{nm} = {s.var}{m}")
    s = "\n".join(out) + "\n"
    if tidy:
        import polish
        try: s = polish.polish(s)
        except Exception: pass
    return s


# ---- profiles, lofts, revolves, wires -------------------------------------------------------------
def circle(d): return superellipse(d, d, 2)
def ellipse(w, d): return superellipse(w, d, 2)
def polygon(n, d, **kw): return Prof([(d / 2 * math.cos(2 * math.pi * k / n), d / 2 * math.sin(2 * math.pi * k / n)) for k in range(n)])
def superellipse(w, d, n=2, taper=0):
    if w == 0 and d == 0: return Prof([(0.0, 0.0)])
    pts = []
    for k in range(64):
        a = 2 * math.pi * k / 64; c, s = math.cos(a), math.sin(a)
        x = w / 2 * math.copysign(abs(c) ** (2 / n), c); y = d / 2 * math.copysign(abs(s) ** (2 / n), s)
        if taper and y > 0: x *= 1 - taper * y / (d / 2)
        pts.append((x, y))
    return Prof(pts)
def station(z, w, d, x=0, y=0, n=2, taper=0): return at(superellipse(w, d, n, taper), x=x, y=y, z=z)
def poly(pts, fillet=0, chamfer=0):
    if any(not isinstance(q, (tuple, list)) for q in pts) or any(not all(isinstance(v, (int, float)) for v in q) for q in pts if isinstance(q, (tuple, list))):
        if fillet or chamfer: raise NotImplementedError("poly(fillet) with arcs")
        pts = _runs(pts)
    pts = [tuple(q) for q in pts]
    if chamfer: raise NotImplementedError("poly(chamfer)")
    rs = fillet if isinstance(fillet, (list, tuple)) else [fillet] * len(pts)
    if not any(rs): return Prof(pts)
    out = []; m = len(pts)
    for i, q in enumerate(pts):
        r = rs[i]; a, b = pts[i - 1], pts[(i + 1) % m]
        if not r: out.append(q); continue
        v1 = (a[0] - q[0], a[1] - q[1]); v2 = (b[0] - q[0], b[1] - q[1]); l1 = math.hypot(*v1); l2 = math.hypot(*v2)
        u1 = (v1[0] / l1, v1[1] / l1); u2 = (v2[0] / l2, v2[1] / l2)
        cosang = max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1])); ang = math.acos(cosang)
        if ang < 1e-6 or abs(ang - math.pi) < 1e-6: out.append(q); continue
        tl = min(r / math.tan(ang / 2), l1 / 2, l2 / 2); rr = tl * math.tan(ang / 2)
        p1 = (q[0] + u1[0] * tl, q[1] + u1[1] * tl); p2 = (q[0] + u2[0] * tl, q[1] + u2[1] * tl)
        bis = (u1[0] + u2[0], u1[1] + u2[1]); bl = math.hypot(*bis); bis = (bis[0] / bl, bis[1] / bl)
        c = (q[0] + bis[0] * rr / math.sin(ang / 2), q[1] + bis[1] * rr / math.sin(ang / 2))
        a0 = math.atan2(p1[1] - c[1], p1[0] - c[0]); a1 = math.atan2(p2[1] - c[1], p2[0] - c[0])
        da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        for k in range(7): aa = a0 + da * k / 6; out.append((c[0] + rr * math.cos(aa), c[1] + rr * math.sin(aa)))
    return Prof(out)
def _star(pts, n):
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts); out = []
    m = len(pts)
    fast = _star_fast(pts, n, cx, cy)
    if fast is not None: return fast
    for k in range(n):
        a = 2 * math.pi * k / n; dx, dy = math.cos(a), math.sin(a); best = None
        for i in range(m):
            (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % m]; ex, ey = x2 - x1, y2 - y1
            den = dx * ey - dy * ex
            if abs(den) < 1e-12: continue
            tt = ((x1 - cx) * ey - (y1 - cy) * ex) / den; uu = ((x1 - cx) * dy - (y1 - cy) * dx) / den
            if tt > 0 and -1e-9 <= uu <= 1 + 1e-9 and (best is None or tt > best): best = tt
        if best is None: raise NotImplementedError("loft: a section that is not star-shaped")
        out.append((cx + dx * best, cy + dy * best))
    return out
_FACETS = [None]
def _segs(default=None):
    """`, segs=n` when facets set a count"""
    return f", segs={_FACETS[0]}" if _FACETS[0] else (f", segs={default}" if default else "")
def _secs2(sections, N=None):
    N = N or _FACETS[0] or 48
    out = []
    for s in sections:
        if not isinstance(s, Prof): raise NotImplementedError("loft: a section that is not a profile")
        ox, oy, z = s.place
        if len(s.pts) == 1: pts = [(ox + 0.01 * math.cos(2 * math.pi * k / N), oy + 0.01 * math.sin(2 * math.pi * k / N)) for k in range(N)]
        else: pts = [(ox + x, oy + y) for x, y in _star(s.pts, N)]
        out.append((z, pts))
    return out
def _loft_text(secs): return "loft([" + ",".join(f"({_f(z)},[" + ",".join(f"({_f(x)},{_f(y)})" for x, y in pts) + "])" for z, pts in secs) + "])"
def _star_fast(pts, n, cx, cy):
    """_star for a polygon whose corners turn steadily round the centre: the edge each ray meets is
    found by its angle instead of by trying them all (same edge, same formula, same result)"""
    m = len(pts)
    if m < 3: return None
    ang = [math.atan2(y - cy, x - cx) for x, y in pts]
    d = [(ang[(i + 1) % m] - ang[i]) % (2 * math.pi) for i in range(m)]
    if all(math.pi < v < 2 * math.pi for v in d):          # clockwise: the same edges, walked the other way
        pts = pts[::-1]; ang = ang[::-1]; d = [(ang[(i + 1) % m] - ang[i]) % (2 * math.pi) for i in range(m)]
    if not all(0 < v < math.pi for v in d) or abs(sum(d) - 2 * math.pi) > 1e-6: return None   # not counter-clockwise round it
    i0 = min(range(m), key=lambda i: ang[i] % (2 * math.pi)); out = []; i = i0; base = ang[i0] % (2 * math.pi)
    order = [(i0 + k) % m for k in range(m)]; starts = []; acc = base
    for k in order: starts.append(acc); acc += d[k]
    import bisect as _bs
    for k in range(n):
        a = 2 * math.pi * k / n
        if a < base: a += 2 * math.pi
        j = max(0, _bs.bisect_right(starts, a) - 1)
        best = None
        for q in (order[j - 1], order[j], order[(j + 1) % m]):
            (x1, y1), (x2, y2) = pts[q], pts[(q + 1) % m]; ex, ey = x2 - x1, y2 - y1
            dx, dy = math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n); den = dx * ey - dy * ex
            if abs(den) < 1e-12: continue
            tt = ((x1 - cx) * ey - (y1 - cy) * ex) / den; uu = ((x1 - cx) * dy - (y1 - cy) * dx) / den
            if tt > 0 and -1e-9 <= uu <= 1 + 1e-9 and (best is None or tt > best): best = tt
        if best is None: return None
        out.append((cx + dx * best, cy + dy * best))
    return out
def loft(name, *sections, follow=False, loop=False, tip="round", rings=0):
    if rings: raise NotImplementedError("loft(rings)")
    if len(sections) == 1 and isinstance(sections[0], (list, tuple)): sections = tuple(sections[0])
    if follow or loop or any(getattr(s, 'rot', None) is not None for s in sections): return _loft_follow(name, sections, loop)
    if sections and all(getattr(s, 'frame', None) is not None for s in sections):
        f0 = sections[0].frame; loc = []
        for s in sections:
            q = Prof(s.pts, (s.place[0], s.place[1], sum((a - b) * n for a, b, n in zip(s.frame.origin, f0.origin, f0.normal)))); loc.append(q)
        body = loft(name, *loc)
        r3 = _axis_rot(f0)
        if any(r3): _xf(body, _euler_m(*r3), op=f"rot({r3[0]},{r3[1]},{r3[2]})", place=False)
        _shift(body, f0.origin, place=False); return body
    secs = _secs2(sections)
    return Solid(name, _new(_loft_text(secs)), lambda: _ring_mesh([[(x, y, z) for x, y in pts[::4]] for z, pts in secs]))
def _catmull(P, closed, k=8):
    """a smooth path through the points P (Catmull-Rom), k pieces a span"""
    n = len(P)
    if n < 3: return [V(p) for p in P] + ([V(P[0])] if closed else [])
    out = []
    for i in range(n if closed else n - 1):
        a, b, c, d = [V(P[(j % n) if closed else max(0, min(n - 1, j))]) for j in (i - 1, i, i + 1, i + 2)]
        for s in range(k):
            u = s / k; out.append(V(tuple(0.5 * ((2 * b[j]) + (-a[j] + c[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (-a[j] + 3 * b[j] - 3 * c[j] + d[j]) * u ** 3) for j in range(3))))
    out.append(V(P[0]) if closed else V(P[-1]))
    return out
def _loft_follow(name, sections, loop):
    """a loft whose sections stand across a path: lofted straight along Z at their distances along the
    path, then bent onto the path by Sculta's deform("curve")"""
    secs = []
    for s in sections:
        R = s.rot or _I3; c = V(s.place)
        if s.frame is not None: R = _mm(s.frame.R, R); c = _mv(s.frame.R, c) + s.frame.origin
        secs.append((c, R, s.pts))
    C = [c for c, _, _ in secs]; n = len(C); k = max(1, min(8, 250 // max(1, n if loop else n - 1)))   # deform takes 256 points at most
    path = _catmull(C, loop, k)
    seg = [(path[i + 1] - path[i]).length for i in range(len(path) - 1)]
    cum = [0.0]
    for l in seg: cum.append(cum[-1] + l)
    T = []
    for i in range(len(path)):
        a, b = path[max(i - 1, 0)], path[min(i + 1, len(path) - 1)]
        if loop and (i == 0 or i == len(path) - 1): a, b = path[-2], path[1]
        T.append((b - a).normalized())
    # the frame Sculta carries along the path: X and Y of the straight loft, parallel-transported
    t0 = (path[1] - path[0]).normalized()
    if abs(t0.z) > 0.999: S, U = V((1, 0, 0)), V((0, 1, 0))
    else: U = (V((0, 0, 1)) - t0 * t0.z).normalized(); S = U.cross(t0)
    SU = [(S, U)]; prev = t0
    for i in range(1, len(path)):
        Q = _rot_between(prev, T[i]); S, U = _mv(Q, S), _mv(Q, U); SU.append((S, U)); prev = T[i]
    flat, rings = [], []
    idx = [i * k for i in range(n)] + ([n * k] if loop else [])
    for j, (c, R, pts) in enumerate(secs + ([secs[0]] if loop else [])):
        i = idx[j]; t = T[i]; nrm = _mv(R, (0, 0, 1))
        Q = _rot_between(nrm if nrm.dot(t) >= 0 else -nrm, t)
        ex, ey = _mv(Q, _mv(R, (1, 0, 0))), _mv(Q, _mv(R, (0, 1, 0)))
        S, U = SU[i]
        p2 = [((ex * x + ey * y).dot(S), (ex * x + ey * y).dot(U)) for x, y in (pts if len(pts) > 1 else [(0.01 * math.cos(a), 0.01 * math.sin(a)) for a in [2 * math.pi * q / 12 for q in range(12)]])]
        if j > 0 and cum[i] <= flat[-1][0] + 1e-6: continue
        flat.append((cum[i], p2))
        rings.append([path[i] + S * x + U * y for x, y in _star(p2, 24)])
    secs2 = _secs2([Prof(p, (0.0, 0.0, z)) for z, p in flat])
    pa = ",".join(f"({_f(p.x)},{_f(p.y)},{_f(p.z)})" for p in path)
    return Solid(name, _new(f'{_loft_text(secs2)} | deform("curve", path=[{pa}], axis=z)'), _ring_mesh(rings, caps=not loop))
def _revolve_mesh(pts):
    return _ring_mesh([[(r * math.cos(a), r * math.sin(a), z) for a in [2 * math.pi * k / 16 for k in range(16)]] for r, z in list(pts) + [pts[0]]], caps=False)
def revolve(name, profile, angle=360):
    if abs(angle - 360) > 1e-9: raise NotImplementedError("revolve(angle)")
    pts = profile.pts if isinstance(profile, Prof) else [tuple(q) for q in profile]
    if not any(abs(r) < 1e-9 for r, _ in pts): pts = pts + [pts[0]]
    return Solid(name, _new("revolve([" + ",".join(f"({_f(r)},{_f(z)})" for r, z in pts) + f"]{_segs(64)})"), lambda: _revolve_mesh(pts))
class Path:
    def __init__(self, pts, closed=False): self.pts, self.closed = pts, closed
    def __iter__(self): return iter(self.pts)
    def __len__(self): return len(self.pts)
    def __getitem__(self, i): return self.pts[i]
    @property
    def points(self): return self.pts
def spline(pts, closed=False, tangents=None, loop=False):
    P = [tuple(float(v) for v in q) for q in pts]
    if loop: P = [q if len(q) == 3 else (q[0], q[1], 0.0) for q in P]
    if closed or loop:
        m = len(P); out = []
        for i in range(m):
            a, b, c, d = P[i - 1], P[i], P[(i + 1) % m], P[(i + 2) % m]
            for k in range(12):
                u = k / 12; out.append(tuple(0.5 * ((2 * b[j]) + (-a[j] + c[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (-a[j] + 3 * b[j] - 3 * c[j] + d[j]) * u ** 3) for j in range(len(b))))
        return Prof(out) if not loop else Path(out + [out[0]], closed=True)
    if len(P) < 3: return Path(P)
    if tangents:
        def nz(v): l = math.sqrt(sum(c * c for c in v)) or 1; return tuple(c / l for c in v)
        d0 = math.dist(P[0], P[1]); d1 = math.dist(P[-1], P[-2]); t0, t1 = nz(tangents[0]), nz(tangents[1])
        Q = [tuple(a - b * d0 for a, b in zip(P[0], t0))] + P + [tuple(a + b * d1 for a, b in zip(P[-1], t1))]
    else: Q = [P[0]] + P + [P[-1]]
    out = []
    for i in range(1, len(Q) - 2):
        for k in range(12):
            u = k / 12; a, b, c, d = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
            out.append(tuple(0.5 * ((2 * b[j]) + (-a[j] + c[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (-a[j] + 3 * b[j] - 3 * c[j] + d[j]) * u ** 3) for j in range(len(b))))
    out.append(P[-1]); return Path(out)
def _pts3(path):
    if isinstance(path, Arc): return [(x, y, 0.0) for x, y in _runs([path])]
    pts = path.pts if isinstance(path, (Path, Prof)) else path
    return [tuple(float(v) for v in (q if len(q) == 3 else (q[0], q[1], 0.0))) for q in pts]
def _fillet3(pts, r):
    """a polyline with its inner corners rounded to radius r (a list: one radius a corner)"""
    P = [V(q) for q in pts]; rs = r if isinstance(r, (list, tuple)) else [r] * len(P); out = [P[0]]
    for i in range(1, len(P) - 1):
        a, b, c = P[i - 1], P[i], P[i + 1]; u, w = (a - b).normalized(), (c - b).normalized(); ang = u.angle(w)
        if not rs[i] or ang < 1e-6 or abs(ang - math.pi) < 1e-6: out.append(b); continue
        tl = min(rs[i] / math.tan(ang / 2), (a - b).length / 2, (c - b).length / 2); p1, p2 = b + u * tl, b + w * tl
        bis = (u + w).normalized(); rr = tl * math.tan(ang / 2); ctr = b + bis * (rr / math.sin(ang / 2))
        e0, e1 = (p1 - ctr), (p2 - ctr); sweep = e0.angle(e1); nrm = e0.cross(e1).normalized(); e0n = e0.normalized(); e0p = nrm.cross(e0n)
        for k in range(7): t = sweep * k / 6; out.append(ctr + (e0n * math.cos(t) + e0p * math.sin(t)) * rr)
    out.append(P[-1]); return [tuple(q) for q in out]
def wire(name, path, d=1, closed=None, fillet=0, **kw):
    kw.pop('tip', None); kw.pop('rings', None)
    if kw: raise NotImplementedError("wire(" + ",".join(kw) + ")")
    if isinstance(path, Arc): path = Path([(x, y, 0.0) for x, y in _runs([path])])
    pts = path.pts if isinstance(path, Path) else path
    if any(len(q) != 3 for q in pts): raise NotImplementedError("wire: a flat path")
    if closed and tuple(pts[0]) != tuple(pts[-1]): pts = list(pts) + [pts[0]]
    if fillet: pts = _fillet3(pts, fillet)
    if isinstance(d, (list, tuple)):
        # a diameter law [(u, d), ...] along the path: circles lofted straight along Z at their distances,
        # then bent onto the path by Sculta's deform("curve")
        law = sorted((float(u), max(float(v), 0.02)) for u, v in d)
        P = [V(q) for q in pts]; L = [0.0]
        for a, b in zip(P, P[1:]): L.append(L[-1] + (b - a).length)
        def dia(u):
            for (u0, d0), (u1, d1) in zip(law, law[1:]):
                if u <= u1: return d0 + (d1 - d0) * ((u - u0) / ((u1 - u0) or 1))
            return law[-1][1] if u > law[0][0] else law[0][1]
        us = sorted(set([max(0.0, min(1.0, u)) for u, _ in law] + [l / (L[-1] or 1) for l in L]))
        secs = [(u * L[-1], _circ(dia(u) / 2, 16)) for u in us]
        rr = [dia(l / (L[-1] or 1)) / 2 for l in L]
        few = [pts[round(i * (len(pts) - 1) / 249)] for i in range(250)] if len(pts) > 250 else pts   # deform takes 256 points at most
        pa = ",".join(f"({_f(x)},{_f(y)},{_f(z)})" for x, y, z in few)
        return Solid(name, _new(f'{_loft_text(secs)} | deform("curve", path=[{pa}], axis=z)'), lambda: _tube_mesh(pts, rr))
    return Solid(name, _new("tube([" + ",".join(f"({_f(x)},{_f(y)},{_f(z)})" for x, y, z in pts) + f"], r={_f(d/2)})"), lambda: _tube_mesh(pts, d / 2))
def tube(name, d, d_in, h, **kw): return Solid(name, _new(f"pipe({_f(d/2)},{_f(d_in/2)},{_f(h)}, z0=0)"), lambda: _prism(_circ(d / 2), 0, h))
_EDGES = {"top": "top_rim", "bottom": "bottom_rim", "side": "vertical", "sides": "vertical", "all": "all"}
def _bev(ob, w, edges, segs):
    toks = edges.split() if isinstance(edges, str) else None
    if not toks or any(k not in _EDGES for k in toks): raise NotImplementedError("fillet/chamfer(edges=%r)" % (edges,))
    sel = ["all"] if "all" in toks else [_EDGES[k] for k in toks]
    for s in _walk(ob):
        for k in sel: s.var = _new(f"{s.var} | bevel({k}, {_f(w)}, segs={segs})")
    return ob
def fillet(ob, r, edges="all"): return _bev(ob, r, edges, 3)
def chamfer(ob, d, edges="all", **kw):
    if kw: raise NotImplementedError("chamfer(" + ",".join(kw) + ")")
    return _bev(ob, d, edges, 1)
def grid(nx, ny=1, px=0, py=0, stagger=False, on=None):
    base = on if on is not None else Frame(); out = Frames()
    for j in range(ny):
        shift = px / 2 if stagger and j % 2 else 0
        for i in range(nx):
            centre = px / 4 if stagger and ny > 1 else 0
            out.append(base.move((i - (nx - 1) / 2) * px + shift - centre, (j - (ny - 1) / 2) * py))
    return out
def ring(n, r, start=0, angle=360, on=None):
    base = on if on is not None else Frame(); out = Frames()
    step = angle / n if abs(angle - 360) < 1e-9 else (angle / (n - 1) if n > 1 else 0)
    for k in range(n):
        a = math.radians(start + step * k); radial = base.x * math.cos(a) + base.y * math.sin(a)
        f = Frame(base.origin + radial * r, base.z, base.z.cross(radial))
        if on is None: f._rz = start + step * k
        out.append(f)
    return out

class Arc:
    def __init__(self, center, r, start, end): self.center, self.r, self.start, self.end = center, r, start, end
class _Through:
    def __init__(self, through, to): self.through, self.to = through, to
class _Tangent:
    def __init__(self, to): self.to = to
def arc(center=(0, 0), r=1, start=0, end=360, *, through=None, to=None):
    if through is not None or to is not None: return _Through(through, to)
    return Arc(center, r, start, end)
def tangent_arc(to): return _Tangent(to)
def _sample(c, rx, ry, a0, a1):
    n = max(6, int(abs(a1 - a0) / 6)); return [(c[0] + rx * math.cos(a0 + (a1 - a0) * k / n), c[1] + ry * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
def _runs(items):
    out = []
    for it in items:
        if isinstance(it, Arc):
            rx, ry = (it.r, it.r) if not isinstance(it.r, (tuple, list)) else it.r
            out += _sample(it.center, rx, ry, math.radians(it.start), math.radians(it.end))
        elif isinstance(it, _Through):
            p0, p1, p2 = out[-1], it.through, it.to
            d = 2 * (p0[0] * (p1[1] - p2[1]) + p1[0] * (p2[1] - p0[1]) + p2[0] * (p0[1] - p1[1]))
            if abs(d) < 1e-12: out.append(tuple(p2)); continue
            ux = ((p0[0]**2 + p0[1]**2) * (p1[1] - p2[1]) + (p1[0]**2 + p1[1]**2) * (p2[1] - p0[1]) + (p2[0]**2 + p2[1]**2) * (p0[1] - p1[1])) / d
            uy = ((p0[0]**2 + p0[1]**2) * (p2[0] - p1[0]) + (p1[0]**2 + p1[1]**2) * (p0[0] - p2[0]) + (p2[0]**2 + p2[1]**2) * (p1[0] - p0[0])) / d
            r = math.hypot(p0[0] - ux, p0[1] - uy); a0 = math.atan2(p0[1] - uy, p0[0] - ux); a1 = math.atan2(p1[1] - uy, p1[0] - ux); a2 = math.atan2(p2[1] - uy, p2[0] - ux)
            ccw = ((a1 - a0) % (2 * math.pi)) < ((a2 - a0) % (2 * math.pi))
            sweep = ((a2 - a0) % (2 * math.pi)) if ccw else -((a0 - a2) % (2 * math.pi))
            out += _sample((ux, uy), r, r, a0, a0 + sweep)[1:]
        elif isinstance(it, _Tangent):
            if len(out) < 2: raise NotImplementedError("tangent_arc at the start")
            P, Q = out[-1], it.to; h = (P[0] - out[-2][0], P[1] - out[-2][1]); hl = math.hypot(*h); h = (h[0] / hl, h[1] / hl)
            n = (-h[1], h[0]); qn = (Q[0] - P[0]) * n[0] + (Q[1] - P[1]) * n[1]; left = qn >= 0
            if not left: n = (-n[0], -n[1]); qn = -qn
            if abs(qn) < 1e-9: out.append(tuple(Q)); continue
            R = ((Q[0] - P[0])**2 + (Q[1] - P[1])**2) / (2 * qn); c = (P[0] + n[0] * R, P[1] + n[1] * R)
            a0 = math.atan2(P[1] - c[1], P[0] - c[0]); a1 = math.atan2(Q[1] - c[1], Q[0] - c[0])
            sweep = ((a1 - a0) % (2 * math.pi)) if left else -((a0 - a1) % (2 * math.pi))
            out += _sample(c, R, R, a0, a0 + sweep)[1:]
        elif isinstance(it, Path): out += [tuple(q) for q in it.pts]
        else: out.append(tuple(it))
    return out

def hole(ob, d, on=None, depth=None, **kw):
    if kw or depth is not None or on is None: raise NotImplementedError("hole(depth/face)")
    for s in _walk(ob):
        for fx, fy, _ in on.frames:
            tool = _new(f"cyl({_f(d/2)}, 10000, z0=-5000) | move({_f(fx)},{_f(fy)},0)")
            s.var = _new(f"{s.var} | cut({tool})")
    return ob
def delete(ob):
    for s in _walk(ob): s.deleted = True
def stroke(path, t=1, **kw):
    P = path.pts if isinstance(path, Path) else [tuple(q) for q in path]
    if any(len(q) != 2 for q in P): raise NotImplementedError("stroke of a 3D path")
    L, R = [], []
    for i, q in enumerate(P):
        a = P[max(i - 1, 0)]; b = P[min(i + 1, len(P) - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1
        nx, ny = -dy / l * t / 2, dx / l * t / 2; L.append((q[0] + nx, q[1] + ny)); R.append((q[0] - nx, q[1] - ny))
    return Prof(L + R[::-1])
def sweep(name, profile, path, scale=1.0, twist=0.0, **kw):
    if kw: raise NotImplementedError("sweep(" + ",".join(kw) + ")")
    pts = path.pts if isinstance(path, Path) else [tuple(q) for q in path]
    pr = ",".join(f"({_f(x)},{_f(y)})" for x, y in profile.pts); pa = ",".join(f"({_f(x)},{_f(y)},{_f(z)})" for x, y, z in pts)
    r = max(max(math.hypot(x, y) for x, y in profile.pts), 1e-3)
    return Solid(name, _new(f"sweep([{pr}], [{pa}], scale_end={_f(scale)}, twist={_f(twist)})"), lambda: _tube_mesh(pts, r))

def joint(name, child, on=None, **kw): return child
def pose(*a, **k): return _Dummy()
def local(ob, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    o = ob.root if isinstance(ob, Handle) else ob
    L = getattr(o, 'L', _I3); R = _mm(L, _euler_m(rx, ry, rz))
    return _frame_of(R, _mv(L, (x, y, z)) + V(getattr(o, 'pos', (0, 0, 0))))
def bbox(ob, which='+Z', *a, **k):
    """a frame on the box round ob: a side "+X", an edge "+X-Y", a corner "+X-Y+Z", in the space ob is in"""
    lo, hi = _bounds(ob); sides = re.findall(r"([+\-<>]?)([xyzXYZ])", which)
    org = [(a + b) / 2 for a, b in zip(lo, hi)]
    for sg, ax in sides:
        k = 'xyz'.index(ax.lower()); org[k] = lo[k] if sg in ('-', '<') else hi[k]
    nrm = [0.0, 0.0, 0.0]; k = 'xyz'.index(sides[0][1].lower()); nrm[k] = -1.0 if sides[0][0] in ('-', '<') else 1.0
    L, t = _space(ob.root if isinstance(ob, Handle) else ob); Li = _inv(L)
    return Frame(_mv(Li, V(org) - t), _mv(Li, nrm))
def seat(*a, **k): return _Dummy()

def helix(d=10, pitch=5, h=20, **kw):
    if kw: raise NotImplementedError("helix(" + ",".join(kw) + ")")
    n = max(2, int(h / pitch * 24))
    return Path([(d / 2 * math.cos(2 * math.pi * h / pitch * k / n), d / 2 * math.sin(2 * math.pi * h / pitch * k / n), h * k / n) for k in range(n + 1)])
def shell(ob, t=1, open=None, **kw):
    if kw or open not in (None, "top", "bottom"): raise NotImplementedError("shell(open=%r)" % (open,))
    for s in _walk(ob):
        if open == "bottom": s.var = _new(f"{s.var} | rot(180,0,0) | shell({_f(t)}) | rot(180,0,0)")
        elif open == "top": s.var = _new(f"{s.var} | shell({_f(t)})")
        else: s.var = _new(f"{s.var} | shell({_f(t)}, open_top=false)")
    return ob

def gear(name, teeth, module, width, bore=0, angle=20): return Solid(name, _new(f"gear({teeth}, module={_f(module)}, h={_f(width)}, pressure_angle={_f(angle)}, bore={_f(bore/module if False else bore)})"), lambda: _prism(_circ(module * (teeth + 2) / 2), 0, width))

# ---- the `if __name__ == "__main__":` convention: the runner reads what was exported --------------
_exported = None
def empty_scene(): pass
def export(root, *a, **k):
    global _exported
    _exported = root


# ---- organic modelling: distributors, surfaces, hulls -----------------------------------------------
# Sculta has no displacement, denting or per-face colour, so `displace`, `dent` and `bend` leave the
# shape as it is, and a colour function becomes its mean colour. `facets` and `smooth` set shading only.
class facets:
    """segments per turn, for the rest of the program or, as `with facets(n):`, for one block: lofts,
    spheres, cylinders and revolves get that many sides (without it, the counts the shim always used)"""
    def __init__(self, n=None, smooth=None):
        self.before = _FACETS[0]
        _FACETS[0] = None if n in (None, "auto") else max(3, int(n))
    def __enter__(self): return self
    def __exit__(self, *a): _FACETS[0] = self.before; return False
def smooth(ob, angle=55): return ob
def displace(ob, *a, **k): return ob
def bend(ob, *a, **k): return ob
def dent(ob, *a, **k): return ob
def lay(ob, over=None, reach=None, *, step=None): return ob
def split(ob, frame, keep="above"):
    """by a frame's plane: Sculta's bisect keeps the side its normal points away from"""
    if keep == "both":
        other = copy(ob); return split(ob, frame, "above"), split(other, frame, "below")
    n = V(frame.normal) * (-1 if keep == "above" else 1); off = n.dot(frame.origin)
    for s in _walk(ob):
        s.var = _new(f"{s.var} | bisect(normal=({_f(n.x)},{_f(n.y)},{_f(n.z)}), offset={_f(off)})")
        S = _snapshot(s)
        def kept(S=S, n=n, off=off):
            T = S(); k = [t for t in T if n.dot((t[0] + t[1] + t[2]) / 3) <= off + 1e-9]
            return k or T
        s._mesh, s.L, s.t, s._w = kept, _I3, V(), None
    return ob
def scale(ob, s):
    k = (s, s, s) if isinstance(s, (int, float)) else tuple(s)
    o = ob.root if isinstance(ob, Handle) else ob
    if any(abs(v - 1) > 1e-12 for v in k): _scale_about(o, k, getattr(o, 'pos', (0, 0, 0)))
    return ob
def offset(p, t):
    """grown by t all round (shrunk if t < 0): each corner moved along its mitre"""
    if not isinstance(p, Prof): raise NotImplementedError("offset of a %s" % type(p).__name__)
    P = [tuple(q) for q in p.pts]; n = len(P)
    area = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)) / 2
    sg = 1 if area > 0 else -1; out = []
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]
        d0 = (b[0] - a[0], b[1] - a[1]); d1 = (c[0] - b[0], c[1] - b[1]); l0 = math.hypot(*d0) or 1; l1 = math.hypot(*d1) or 1
        n0 = (sg * d0[1] / l0, -sg * d0[0] / l0); n1 = (sg * d1[1] / l1, -sg * d1[0] / l1)
        m = (n0[0] + n1[0], n0[1] + n1[1]); ml = math.hypot(*m)
        if ml < 1e-9: m, k = n0, t
        else: m = (m[0] / ml, m[1] / ml); k = t / max(0.35, m[0] * n0[0] + m[1] * n0[1])
        out.append((b[0] + m[0] * k, b[1] + m[1] * k))
    q = Prof(out, p.place); q.frame, q.rot = p.frame, p.rot
    return q
def slot(l, d):
    if l <= d: return circle(d)
    c = (l - d) / 2
    return poly([arc((c, 0), d / 2, -90, 90), arc((-c, 0), d / 2, 90, 270)])
def dome(name, d, h):
    r = (d * d / 4 + h * h) / (2 * h); base = math.degrees(math.atan2(r - h, d / 2))
    return revolve(name, poly([(0, 0), (d / 2, 0), arc((0, h - r), r, base, 90)]))
def _hull_planes(P):
    """the face planes of the convex hull of points P: [(outward normal, offset, points on it)]"""
    ext = max(max(p[k] for p in P) - min(p[k] for p in P) for k in range(3)) or 1.0; eps = 1e-7 * ext + 1e-9
    out = []
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            for k in range(j + 1, len(P)):
                n = (P[j] - P[i]).cross(P[k] - P[i])
                if n.length < 1e-9 * ext * ext: continue
                n = n.normalized(); d = n.dot(P[i]); side = [n.dot(p) - d for p in P]
                if all(v <= eps for v in side): pass
                elif all(v >= -eps for v in side): n, d = -n, -d
                else: continue
                if any(abs(n.dot(m) - 1) < 1e-9 and abs(d - e) < eps * 10 for m, e, _ in out): continue
                out.append((n, d, [p for p in P if abs(n.dot(p) - d) <= eps * 10]))
    return out
def hull(name, points):
    """the convex hull of points: a box cut by the plane of each face (Sculta's bisect)"""
    P = [V(tuple(p.origin) if isinstance(p, Frame) else tuple(float(v) for v in p)) for p in points]
    P = [p for i, p in enumerate(P) if all((p - q).length > 1e-9 for q in P[:i])]
    planes = _hull_planes(P) if len(P) >= 4 else []
    if len(planes) < 4:   # flat or too few points: slices
        ax, rings = _hull_rings(P)
        secs = [(h, [(u, v) for u, v in _star(r, 48)]) for h, r in rings]
        perm = {2: ((1, 0, 0), (0, 1, 0), (0, 0, 1)), 0: ((0, 1, 0), (0, 0, 1), (1, 0, 0)), 1: ((0, 0, 1), (1, 0, 0), (0, 1, 0))}[ax]
        s = Solid(name, _new(_loft_text(secs)), lambda: _ring_mesh([[(u, v, h) for u, v in r] for h, r in secs]))
        if ax != 2:
            e = _m_euler(_cols(*perm)); _xf(s, _euler_m(*e), op=f"rot({_f(e[0])},{_f(e[1])},{_f(e[2])})", place=False)
        return s
    lo = V(tuple(min(p[k] for p in P) for k in range(3))); hi = V(tuple(max(p[k] for p in P) for k in range(3)))
    m = (hi - lo) * 0.02 + V((1e-3, 1e-3, 1e-3)); c = (lo + hi) * 0.5; sz = hi - lo + m * 2
    cuts = "".join(f" | bisect(normal=({_f(n.x)},{_f(n.y)},{_f(n.z)}), offset={_f(d)})" for n, d, _ in planes)
    def mesh():
        T = []
        for n, d, F in planes:
            if len(F) < 3: continue
            g = V(tuple(sum(p[k] for p in F) / len(F) for k in range(3))); u = (F[0] - g).normalized(); w = n.cross(u)
            F = sorted(F, key=lambda p: math.atan2((p - g).dot(w), (p - g).dot(u)))
            T += [(g, F[q], F[(q + 1) % len(F)], n) for q in range(len(F))]
        return T
    return Solid(name, _new(f"box({_f(sz.x)},{_f(sz.y)},{_f(sz.z)}) | move({_f(c.x)},{_f(c.y)},{_f(c.z)}){cuts}"), mesh)
def _hull_axes(ax): return {2: (0, 1), 0: (1, 2), 1: (2, 0)}[ax]


# ---- noise and randomness -------------------------------------------------------------------------
def _hash3(i, j, k, seed):
    h = (i * 1597334677 + j * 3812015801 + k * 2798796415 + seed * 2654435761) & 0xFFFFFFFF
    h = ((h ^ (h >> 15)) * 2246822519) & 0xFFFFFFFF; h = ((h ^ (h >> 13)) * 3266489917) & 0xFFFFFFFF
    return (h ^ (h >> 16)) & 0xFFFFFFFF
def _noise1(x, y, z, seed):
    xi, yi, zi = math.floor(x), math.floor(y), math.floor(z); fx, fy, fz = x - xi, y - yi, z - zi
    def g(i, j, k):
        h = _hash3(xi + i, yi + j, zi + k, seed); a = (h & 0xFFFF) / 65536 * 2 * math.pi; b = ((h >> 16) / 65536) * 2 - 1
        r = math.sqrt(max(0, 1 - b * b)); return (r * math.cos(a)) * (fx - i) + (r * math.sin(a)) * (fy - j) + b * (fz - k)
    def s(t): return t * t * t * (t * (t * 6 - 15) + 10)
    u, v, w = s(fx), s(fy), s(fz)
    def l(a, b, t): return a + (b - a) * t
    return max(-1.0, min(1.0, 1.6 * l(l(l(g(0, 0, 0), g(1, 0, 0), u), l(g(0, 1, 0), g(1, 1, 0), u), v), l(l(g(0, 0, 1), g(1, 0, 1), u), l(g(0, 1, 1), g(1, 1, 1), u), v), w)))
def noise(x, y, z, seed=0, kind="perlin"):
    """gradient noise in [-1, 1], of numbers or of arrays (not the same values as Sand3D's)"""
    if all(isinstance(v, (int, float)) for v in (x, y, z)): return _noise1(float(x), float(y), float(z), seed)
    import numpy as np
    X, Y, Z = np.broadcast_arrays(*[np.asarray(a, dtype=float) for a in (x, y, z)])
    xi, yi, zi = np.floor(X), np.floor(Y), np.floor(Z); fx, fy, fz = X - xi, Y - yi, Z - zi
    xi, yi, zi = xi.astype(np.int64), yi.astype(np.int64), zi.astype(np.int64)
    M = np.uint64(0xFFFFFFFF)
    def h3(i, j, k):
        h = ((i.astype(np.uint64) * np.uint64(1597334677) + j.astype(np.uint64) * np.uint64(3812015801) + k.astype(np.uint64) * np.uint64(2798796415) + np.uint64((seed * 2654435761) & 0xFFFFFFFF)) & M)
        h = ((h ^ (h >> np.uint64(15))) * np.uint64(2246822519)) & M; h = ((h ^ (h >> np.uint64(13))) * np.uint64(3266489917)) & M
        return (h ^ (h >> np.uint64(16))) & M
    def g(i, j, k):
        h = h3(xi + i, yi + j, zi + k); a = (h & np.uint64(0xFFFF)).astype(float) / 65536 * 2 * np.pi; b = (h >> np.uint64(16)).astype(float) / 65536 * 2 - 1
        r = np.sqrt(np.maximum(0, 1 - b * b)); return r * np.cos(a) * (fx - i) + r * np.sin(a) * (fy - j) + b * (fz - k)
    def sm(t): return t * t * t * (t * (t * 6 - 15) + 10)
    u, v, w = sm(fx), sm(fy), sm(fz)
    def l(a, b, t): return a + (b - a) * t
    with np.errstate(over="ignore"):
        r = l(l(l(g(0, 0, 0), g(1, 0, 0), u), l(g(0, 1, 0), g(1, 1, 0), u), v), l(l(g(0, 0, 1), g(1, 0, 1), u), l(g(0, 1, 1), g(1, 1, 1), u), v), w)
    return np.clip(1.6 * r, -1.0, 1.0)
def vary(value, spread, n, seed=0):
    rng = _random.Random(seed); return [float(value + rng.triangular(-spread, spread, 0)) for _ in range(n)]


# ---- frames on surfaces and along paths -----------------------------------------------------------
def _surface_tris(targets):
    """the triangles of the parts given, in the space they are in, and that space"""
    if isinstance(targets, Handle): targets = getattr(targets, 'parts', None) or targets.root
    roots = targets if isinstance(targets, (list, tuple)) else [targets]
    L, t = _space(roots[0]); Li = _inv(L); N = _tr(L)
    T = [(_mv(Li, a - t), _mv(Li, b - t), _mv(Li, c - t), _mv(N, n).normalized()) for r in roots for a, b, c, n in _all_tris(r)]
    return T, L, t
def scatter(n, size, seed=0, surface=False, on=None):
    """frames spread inside an ellipsoid, on its surface, or on the surface of parts"""
    rng = _random.Random(seed)
    if isinstance(size, (Solid, Group, Handle)) or (isinstance(size, (list, tuple)) and size and isinstance(size[0], (Solid, Group, Handle))):
        T, _, _ = _surface_tris(size)
        if not T: return Frames()
        cum, area = [], 0.0
        for a, b, c, _ in T: area += (b - a).cross(c - a).length / 2; cum.append(area)
        import bisect as _bs
        def cand():
            a, b, c, nm = T[min(len(T) - 1, _bs.bisect_right(cum, rng.random() * area))]
            u, v = math.sqrt(rng.random()), rng.random()
            return Frame(a * (1 - u) + b * (u * (1 - v)) + c * (u * v), nm)
        return Frames(_best(n, cand, lambda f: f.origin))
    radii = [v / 2 for v in size]; base = on if on is not None else Frame()
    def cand():
        while True:
            z, a = rng.uniform(-1, 1), rng.uniform(0, 2 * math.pi); r = math.sqrt(max(0, 1 - z * z)); u = (r * math.cos(a), r * math.sin(a), z)
            if not surface or rng.random() <= min(radii) * math.sqrt(sum((q / rr) ** 2 for q, rr in zip(u, radii))): break
        k = 1 if surface else rng.random() ** (1 / 3)
        return V(tuple(q * rr * k for q, rr in zip(u, radii)))
    out = Frames()
    for p in _best(n, cand, lambda p: p):
        nrm = base.x * p.x + base.y * p.y + base.z * p.z
        out.append(Frame(base.origin + nrm, nrm if nrm.length > 1e-12 else base.z))
    return out
def _best(n, cand, pos):
    """Mitchell's best candidate for a few points, plain draws for many (it is slow in a browser)"""
    pts, out = [], []
    for i in range(n):
        if n <= 300:
            c = max((cand() for _ in range(16 if n <= 64 else 4)), key=lambda f: min([(pos(f) - q).dot(pos(f) - q) for q in pts] or [math.inf]))
        else: c = cand()
        out.append(c); pts.append(pos(c))
    return out
def _ray_hit(o, d, T):
    best = None
    for a, b, c, n in T:
        e1, e2 = b - a, c - a; p = d.cross(e2); det = e1.dot(p)
        if abs(det) < 1e-12: continue
        inv = 1 / det; s = o - a; u = s.dot(p) * inv
        if u < -1e-9 or u > 1 + 1e-9: continue
        q = s.cross(e1); v = d.dot(q) * inv
        if v < -1e-9 or u + v > 1 + 1e-9: continue
        t = e2.dot(q) * inv
        if t > 1e-9 and (best is None or t < best[0]): best = (t, n)
    return best
def _nearest(p, T):
    best = None
    for a, b, c, n in T:
        q = _closest_on_tri(p, a, b, c); d = (q - p).dot(q - p)
        if best is None or d < best[0]: best = (d, q, n)
    return best
def _closest_on_tri(p, a, b, c):
    ab, ac, ap = b - a, c - a, p - a; d1, d2 = ab.dot(ap), ac.dot(ap)
    if d1 <= 0 and d2 <= 0: return a
    bp = p - b; d3, d4 = ab.dot(bp), ac.dot(bp)
    if d3 >= 0 and d4 <= d3: return b
    vc = d1 * d4 - d3 * d2
    if vc <= 0 and d1 >= 0 and d3 <= 0: return a + ab * (d1 / (d1 - d3))
    cp = p - c; d5, d6 = ab.dot(cp), ac.dot(cp)
    if d6 >= 0 and d5 <= d6: return c
    vb = d5 * d2 - d1 * d6
    if vb <= 0 and d2 >= 0 and d6 <= 0: return a + ac * (d2 / (d2 - d6))
    va = d3 * d6 - d5 * d4
    if va <= 0 and (d4 - d3) >= 0 and (d5 - d6) >= 0: return b + (c - b) * ((d4 - d3) / ((d4 - d3) + (d5 - d6)))
    den = 1 / (va + vb + vc); return a + ab * (vb * den) + ac * (vc * den)
def snap(targets, points, direction=None):
    """frames on the surface of targets: where a line from each point along direction meets it, or the
    nearest spot; in the space the targets are in"""
    T, _, _ = _surface_tris(targets); out = Frames()
    if not T: return out
    ray = None
    if direction is not None:
        if isinstance(direction, str):
            m = re.match(r"^([+\-<>]?)([xyzXYZ])$", direction); ray = V({"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}[m.group(2).lower()]) * (-1 if m.group(1) in ("-", "<") else 1)
        else: ray = V(direction).normalized()
    for p in points:
        p = V(p.origin if isinstance(p, Frame) else p)
        if ray is None:
            h = _nearest(p, T); out.append(Frame(h[1], h[2]))
        else:
            h = _ray_hit(p, ray, T)
            if h: out.append(Frame(p + ray * h[0], h[1]))
    return out
def _path_pts(path):
    if isinstance(path, Path): pts, closed = [V(q) for q in path.pts], path.closed
    elif isinstance(path, Prof): pts, closed = [V((q[0], q[1], 0)) for q in path.pts], True
    else: pts, closed = [V(q if len(q) == 3 else (q[0], q[1], 0)) for q in path], False
    if closed and (pts[-1] - pts[0]).length > 1e-9: pts = pts + [pts[0]]
    pts = [p for i, p in enumerate(pts) if i == 0 or (p - pts[i - 1]).length > 1e-12]
    L = [0.0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + (b - a).length)
    return pts, L, closed
def _transport(frame, origin, tangent):
    if frame.z.dot(tangent) < -1 + 1e-7: up = -frame.y
    else: up = _mv(_rot_between(frame.z, tangent), frame.y)
    return Frame(origin, tangent, up)
def _path_frames(pts, L, spots, initial=None):
    T = [(b - a).normalized() for a, b in zip(pts, pts[1:])]
    fr = [Frame(pts[0], T[0]) if initial is None else _transport(initial, pts[0], T[0])]
    for i in range(1, len(T)): fr.append(_transport(fr[-1], pts[i], T[i]))
    out, j = Frames(), 0
    for dist in spots:
        while j < len(T) - 1 and L[j + 1] < dist: j += 1
        u = (dist - L[j]) / ((L[j + 1] - L[j]) or 1)
        out.append(Frame(pts[j].lerp(pts[j + 1], u), T[j], fr[j].y))
    return out
def along(path, pitch=None, count=None, spin=0, span=(0, 1)):
    pts, L, closed = _path_pts(path); total = L[-1]; start, end = span[0] * total, span[1] * total; ext = end - start
    if count is not None:
        div = count if closed and tuple(span) == (0, 1) else max(count - 1, 1); spots = [start + ext * k / div for k in range(count)]
    else: spots = [start + pitch * k for k in range(int(ext / pitch + 1e-6) + 1)]
    if spin: return Frames(f.turn(rz=k * spin) for k, f in enumerate(_path_frames(pts, L, spots)))
    out, j = Frames(), 0
    for dist in spots:
        while j < len(pts) - 2 and L[j + 1] < dist: j += 1
        u = (dist - L[j]) / ((L[j + 1] - L[j]) or 1)
        out.append(Frame(pts[j].lerp(pts[j + 1], u), (pts[j + 1] - pts[j]).normalized()))
    return out
class _Axis:
    def __init__(self, path, d, level, name, parent): self.path, self.d, self.level, self.name, self.parent = path, d, level, name, parent
class _Branches(list):
    def __init__(self): super().__init__(); self.tips = Frames()
def branches(length, d, levels=3, children=3, attach=(0.45, 0.9), angle=45, azimuth=137.508, length_ratio=0.55,
             diameter_ratio=0.55, tip_ratio=0.15, jitter=0, seed=0, on=None, wander=0, droop=0, *, step=None):
    """depth-first axes and leaf-tip frames (straight axes: wander and droop are left out)"""
    base = on if on is not None else Frame(); rng, out = _random.Random(seed), _Branches()
    def grow(frame, size, diameter, level, name, parent):
        path = Path([tuple(frame.origin), tuple(frame.point(z=size))])
        ax = _Axis(path, [(0, diameter), (1, diameter * tip_ratio)], level, name, parent); out.append(ax)
        if level == levels or children == 0: out.tips.append(frame.offset(size)); return
        for j in range(children):
            u = attach[0] + (attach[1] - attach[0]) * (j / (children - 1) if children > 1 else 0.5)
            lean = angle * (1 + rng.uniform(-jitter, jitter)); cl = size * length_ratio * (1 + rng.uniform(-jitter, jitter))
            bearing = j * azimuth
            if jitter: bearing += rng.uniform(-jitter, jitter) * azimuth
            grow(frame.move(z=size * u).turn(rz=bearing).turn(ry=lean), max(cl, 1e-6), diameter * diameter_ratio, level + 1, f"{name}/{j}", ax)
    grow(base, length, d, 0, "root", None)
    return out
def tufts(name, sites, height, width, blades=5, lean=20, direction=None, shape="blade", seed=0):
    """grass at frames: one part a site, a spiky crown lofted from a small star at the root to the blade
    tips (a few shapes, turned and sized per site); Sculta is far too slow to union thousands of blades"""
    sites = [sites] if isinstance(sites, Frame) else list(sites); rng = _random.Random(seed)
    def val(v, f): return float(v(*f.origin, f.z)) if callable(v) else float(v)
    protos = []
    for k in range(4):
        h0 = val(height, sites[0]) if sites else 1.0; wr = max(val(width, sites[0]) if sites else 0.1, 1e-3) / max(h0, 1e-3)
        top, base = [], []
        for b in range(blades):
            a = 2 * math.pi * (b + rng.uniform(-0.2, 0.2)) / blades; ro = max(math.tan(math.radians(min(lean, 80) * rng.uniform(0.4, 1))), wr)
            a2 = a + math.pi / blades
            top += [(ro * math.cos(a), ro * math.sin(a)), (wr * 0.15 * math.cos(a2), wr * 0.15 * math.sin(a2))]
            base += [(wr * 0.5 * math.cos(a), wr * 0.5 * math.sin(a)), (wr * 0.3 * math.cos(a2), wr * 0.3 * math.sin(a2))]
        protos.append(_new(_loft_text([(0.0, base), (1.0, top)])))
    parts = []
    for f in sites:
        h = val(height, f) * rng.uniform(0.8, 1.0); e = _m_euler(f.turn(rz=rng.uniform(0, 360)).R)
        P = Solid(name, _new(f"{protos[rng.randrange(4)]} | scale({_f(h)},{_f(h)},{_f(h)}) | rot({_f(e[0])},{_f(e[1])},{_f(e[2])}) | move({_f(f.origin.x)},{_f(f.origin.y)},{_f(f.origin.z)})"),
                  _tube_mesh([f.origin, f.point(z=h)], max(val(width, f) / 2, 1e-3), 4))
        parts.append(P)
    if not parts: return Solid(name, _new("box(0.001,0.001,0.001)"), [])
    return parts[0] if len(parts) == 1 else group(name, *parts)
