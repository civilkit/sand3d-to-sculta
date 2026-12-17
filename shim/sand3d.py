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
class Solid:
    def face(self, *a, **k): return _Dummy()
    def edge(self, *a, **k): return _Dummy()
    def __init__(self, name, var): self.name, self.var, self.mat, self.pos = name, var, None, (0.0, 0.0, 0.0)
class Group:
    def face(self, *a, **k): return _Dummy()
    @property
    def children(self): return self.kids
    def __init__(self, name, kids): self.name, self.kids, self.pos = name, kids, (0.0, 0.0, 0.0)
import math
class Prof:
    def __init__(self, pts, place=(0.0, 0.0, 0.0)): self.pts, self.place, self.frame = pts, place, None
def rect(w, d, r=0, **kw):
    hw, hd = w / 2, d / 2; r = min(r, hw, hd)
    if r <= 1e-9: return Prof([(-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)])
    pts = []
    for cx, cy, a0 in ((hw - r, -hd + r, -90), (hw - r, hd - r, 0), (-hw + r, hd - r, 90), (-hw + r, -hd + r, 180)):
        for k in range(9): a = math.radians(a0 + 90 * k / 8); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return Prof(pts)
class Frame:
    def __init__(self, origin=(0, 0, 0), normal=(0, 0, 1), up=None, **kw): self.origin, self.normal, self.up = tuple(origin), tuple(normal), up
    def offset(self, d): return Frame(tuple(o + n * d for o, n in zip(self.origin, self.normal)), self.normal, self.up)
    def move(self, x=0, y=0, z=0): return Frame((self.origin[0] + x, self.origin[1] + y, self.origin[2] + z), self.normal, self.up)
def _axis_rot(fr):
    n = fr.normal; u = fr.up if fr.up else ((0, 0, 1) if abs(n[2]) < 0.9 else (0, 1, 0))
    x = (u[1] * n[2] - u[2] * n[1], u[2] * n[0] - u[0] * n[2], u[0] * n[1] - u[1] * n[0])
    import itertools
    want = [x, tuple(u), tuple(n)]
    for rx, ry, rz in itertools.product((0, 90, 180, 270), repeat=3):
        if all(max(abs(a - b) for a, b in zip(_rotpos(e, rx, ry, rz), w)) < 1e-6 for e, w in zip(((1, 0, 0), (0, 1, 0), (0, 0, 1)), want)): return rx, ry, rz
    raise NotImplementedError("extrude on a frame that is not axis-aligned")
def extrude(name, prof, h, both=False, on=None, **kw):
    if kw: raise NotImplementedError("extrude(" + ",".join(kw) + ")")
    if on is not None:
        if not isinstance(on, Frame): raise NotImplementedError("extrude(on=face)")
        s = extrude(name, prof, h, both)
        rx, ry, rz = _axis_rot(on)
        s.var = _new(f"{s.var} | rot({rx},{ry},{rz})")
        return at(s, x=on.origin[0], y=on.origin[1], z=on.origin[2]) if False else _shift(s, on.origin) or s
    pts = ",".join(f"({_f(x)},{_f(y)})" for x, y in prof.pts)
    return Solid(name, _new(f"extrude2d([{pts}], {_f(-h/2) if both else 0}, {_f(h/2) if both else _f(h)})"))
def torus(name, d, d_wire, **kw): return Solid(name, _new(f"torus({_f(d/2)},{_f(d_wire/2)}, segs=48)"))
def _rotpos(p, rx, ry, rz):
    x, y, z = p
    a = math.radians(rx); y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)
    a = math.radians(ry); x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    a = math.radians(rz); x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    return (x, y, z)
def transform(o, mirror=None, x=0, y=0, z=0, rx=0, ry=0, rz=0, **kw):
    if kw: raise NotImplementedError("transform(" + ",".join(kw) + ")")
    if rx or ry or rz:
        for s in _walk(o): s.var = _new(f"{s.var} | rot({_f(rx)},{_f(ry)},{_f(rz)})"); s.pos = _rotpos(s.pos, rx, ry, rz)
        if isinstance(o, Group): o.pos = _rotpos(o.pos, rx, ry, rz)
    for s in _walk(o):
        if mirror: s.var = _new(f"{s.var} | scale({','.join('-1' if c == mirror else '1' for c in 'xyz')})"); s.pos = tuple(-v if "xyz"[i] == mirror else v for i, v in enumerate(s.pos))
    if x or y or z: _shift(o, (x, y, z))
    return o
def box(name, w, d, h): return Solid(name, _new(f"box({_f(w)},{_f(d)},{_f(h)}, z0=0)"))
def cylinder(name, d, h): return Solid(name, _new(f"cyl({_f(d/2)},{_f(h)}, z0=0)"))
def sphere(name, d): return Solid(name, _new(f"sphere({_f(d/2)})"))
def cone(name, d, h, d2=0): return Solid(name, _new(f"cone({_f(d/2)},{_f(d2/2)},{_f(h)})"))
def _walk(o):
    if isinstance(o, (list, tuple)): return [s for k in o for s in _walk(k)]
    return [o] if isinstance(o, Solid) else [s for k in o.kids for s in _walk(k)]
def _shift(o, d):
    for s in _walk(o):
        s.var = _new(f"{s.var} | move({_f(d[0])},{_f(d[1])},{_f(d[2])})")
        s.pos = tuple(a + b for a, b in zip(s.pos, d))
    if isinstance(o, Group):
        o.pos = tuple(a + b for a, b in zip(o.pos, d))
def at(o, x=0, y=0, z=0, rx=0, ry=0, rz=0, on=None, **kw):
    if kw: raise NotImplementedError("at(" + ",".join(kw) + ")")
    if isinstance(o, Prof):
        if isinstance(on, Frame): q = Prof(o.pts, (x, y, z)); q.frame = on; return q
        if rx or ry or rz: raise NotImplementedError("at(profile, rotation)")
        return Prof(o.pts, (x, y, z))
    if isinstance(on, Frame):
        r3 = _axis_rot(on); sx = _walk(o)
        for s in sx: s.var = _new(f"{s.var} | rot({r3[0]},{r3[1]},{r3[2]})") if any(r3) else s.var
        return _shift(o, tuple(a + b for a, b in zip(on.origin, (x, y, z)))) or o
    if on is not None:
        out = []
        for fx, fy, frz in on.frames:
            c = copy(o); at(c, x=fx + x, y=fy + y, z=z, rx=rx, ry=ry, rz=rz + frz); out.append(c)
        return out
    if rx or ry or rz:
        for s in _walk(o): s.var = _new(f"{s.var} | rot({_f(rx)},{_f(ry)},{_f(rz)})")
    _shift(o, (x - o.pos[0], y - o.pos[1], z - o.pos[2]))
    return o
def _op(op, a, others):
    for b in others:
        a.var = _new(f"{a.var} | {op}({b.var})")
    return a
def cut(a, *b): return _op("cut", a, [s for x in b for s in (_walk(x) if not isinstance(x, (list, tuple)) else [t for y in x for t in _walk(y)])])
def join(a, *b): return _op("add", a, [s for x in b for s in (_walk(x) if not isinstance(x, (list, tuple)) else [t for y in x for t in _walk(y)])])
def intersect(a, *b): return _op("intersect", a, list(b))
def copy(o):
    if isinstance(o, Group):
        g = Group(o.name, [copy(k) for k in o.kids]); g.pos = o.pos; return g
    c = Solid(o.name, o.var); c.pos = o.pos; return c
def material(o, kind=None, color="#888888", roughness=0.5, **kw):
    kind = kind or kw.get('kind') or 'm'
    for s in _walk(o): s.mat = (kind or "m", _hex(color), roughness)
    return o
def group(name, *kids): return Group(name, [k for x in kids for k in (x if isinstance(x, (list, tuple)) else [x])])
assembly = group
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
def loft(name, *sections, follow=False, loop=False, tip="round", rings=0):
    if follow or loop or rings: raise NotImplementedError("loft(follow/loop/rings)")
    if sections and all(getattr(s, 'frame', None) is not None for s in sections):
        f0 = sections[0].frame; loc = []
        for s in sections:
            q = Prof(s.pts, (s.place[0], s.place[1], sum((a - b) * n for a, b, n in zip(s.frame.origin, f0.origin, f0.normal)))); loc.append(q)
        body = loft(name, *loc)
        r3 = _axis_rot(f0)
        if any(r3): body.var = _new(f"{body.var} | rot({r3[0]},{r3[1]},{r3[2]})")
        _shift(body, f0.origin); return body
    N = 48; secs = []
    for s in sections:
        if not isinstance(s, Prof): raise NotImplementedError("loft: a section that is not a profile")
        ox, oy, z = s.place
        if len(s.pts) == 1: pts = [(ox + 0.01 * math.cos(2 * math.pi * k / N), oy + 0.01 * math.sin(2 * math.pi * k / N)) for k in range(N)]
        else: pts = [(ox + x, oy + y) for x, y in _star(s.pts, N)]
        secs.append((z, pts))
    body = ",".join(f"({_f(z)},[" + ",".join(f"({_f(x)},{_f(y)})" for x, y in pts) + "])" for z, pts in secs)
    return Solid(name, _new(f"loft([{body}])"))
def revolve(name, profile, angle=360):
    if abs(angle - 360) > 1e-9: raise NotImplementedError("revolve(angle)")
    pts = profile.pts if isinstance(profile, Prof) else [tuple(q) for q in profile]
    if not any(abs(r) < 1e-9 for r, _ in pts): pts = pts + [pts[0]]
    return Solid(name, _new("revolve([" + ",".join(f"({_f(r)},{_f(z)})" for r, z in pts) + "], segs=64)"))
class Path:
    def __init__(self, pts): self.pts = pts
def spline(pts, closed=False, tangents=None, loop=False):
    if loop: raise NotImplementedError("spline(loop)")
    P = [tuple(float(v) for v in q) for q in pts]
    if closed:
        m = len(P); out = []
        for i in range(m):
            a, b, c, d = P[i - 1], P[i], P[(i + 1) % m], P[(i + 2) % m]
            for k in range(12):
                u = k / 12; out.append(tuple(0.5 * ((2 * b[j]) + (-a[j] + c[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (-a[j] + 3 * b[j] - 3 * c[j] + d[j]) * u ** 3) for j in range(2)))
        return Prof(out)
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
def wire(name, path, d=1, **kw):
    if kw: raise NotImplementedError("wire(" + ",".join(kw) + ")")
    if isinstance(path, Arc): path = Path([(x, y, 0.0) for x, y in _runs([path])])
    pts = path.pts if isinstance(path, Path) else path
    if any(len(q) != 3 for q in pts): raise NotImplementedError("wire: a flat path")
    return Solid(name, _new("tube([" + ",".join(f"({_f(x)},{_f(y)},{_f(z)})" for x, y, z in pts) + f"], r={_f(d/2)})"))
def tube(name, d, d_in, h, **kw): return Solid(name, _new(f"pipe({_f(d/2)},{_f(d_in/2)},{_f(h)})"))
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
class Frames:
    def __init__(self, frames): self.frames = frames
    def move(self, x=0, y=0, z=0): return Frames([(a + x, b + y, c) for a, b, c in self.frames])
def grid(nx, ny=1, px=0, py=0, stagger=False, on=None):
    if on is not None: raise NotImplementedError("grid(on=frame)")
    out = []
    for j in range(ny):
        shift = px / 2 if stagger and j % 2 else 0
        for i in range(nx):
            centre = px / 4 if stagger and ny > 1 else 0
            out.append(((i - (nx - 1) / 2) * px + shift - centre, (j - (ny - 1) / 2) * py, 0.0))
    return Frames(out)
def ring(n, r, start=0, angle=360, on=None):
    if on is not None: raise NotImplementedError("ring(on=frame)")
    step = angle / n if abs(angle - 360) < 1e-9 else (angle / (n - 1) if n > 1 else 0)
    return Frames([(r * math.cos(math.radians(start + step * k)), r * math.sin(math.radians(start + step * k)), start + step * k) for k in range(n)])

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
    return Solid(name, _new(f"sweep([{pr}], [{pa}], scale_end={_f(scale)}, twist={_f(twist)})"))

def joint(name, child, on=None, **kw): return child
def pose(*a, **k): return _Dummy()
def local(ob, x=0, y=0, z=0, rx=0, ry=0, rz=0): return _Dummy()
def bbox(ob, *a, **k): return _Dummy()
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

def gear(name, teeth, module, width, bore=0, angle=20): return Solid(name, _new(f"gear({teeth}, module={_f(module)}, h={_f(width)}, pressure_angle={_f(angle)}, bore={_f(bore/module if False else bore)})"))
