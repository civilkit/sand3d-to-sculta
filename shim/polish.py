"""Tidy the Sculta-Pipe text the shim writes, so it reads like code a person would write.

  1. no-ops go (move(0,0,0), rot(0,0,0), scale(1,1,1)); numbers lose their trailing .0
  2. a temporary used once is folded into the line that uses it (chains instead of _v1 .. _v63)
  3. neighbouring moves are added together
  4. copies spread on a circle become one part with radial(n); copies on a line or grid become array(n, step)
  5. a temporary used several times gets a name from what it is for (<part>_base, <part>_tool)
"""
import math
import re

_NUM = re.compile(r'-?\d+\.\d+(?:e-?\d+)?|-?\d+')


def _fmt(v):
    if abs(v) < 1e-9: return '0'
    s = f'{v:.6f}'.rstrip('0').rstrip('.')
    return s


def _split(expr):
    """top-level split on ' | '"""
    out, depth, cur = [], 0, ''
    i = 0
    while i < len(expr):
        c = expr[i]
        if c in '([': depth += 1
        if c in ')]': depth -= 1
        if depth == 0 and expr.startswith(' | ', i):
            out.append(cur); cur = ''; i += 3; continue
        cur += c; i += 1
    out.append(cur)
    return out


def _args(op, name):
    m = re.fullmatch(name + r'\(([^()]*)\)', op)
    if not m: return None
    try: return [float(x) for x in m.group(1).split(',')]
    except ValueError: return None


def _nums(text):
    return re.sub(r'-?\d+\.\d+(?:e-?\d+)?', lambda m: _fmt(float(m.group(0))), text)


def polish(script):
    lines = [l for l in script.splitlines() if l.strip()]
    head = [l for l in lines if l.startswith('units(')]
    defs = []   # [name, [ops]]
    for l in lines:
        if l.startswith('units('): continue
        n, e = l.split(' = ', 1)
        defs.append([n, _split(e)])
    # 1 + 3: drop no-ops, add neighbouring moves
    for d in defs:
        ops = []
        for op in d[1]:
            mv, rt, sc = _args(op, 'move'), _args(op, 'rot'), _args(op, 'scale')
            if mv and len(mv) == 3 and all(abs(v) < 1e-9 for v in mv): continue
            if rt and len(rt) == 3 and all(abs(v) < 1e-9 for v in rt): continue
            if sc and len(sc) == 3 and all(abs(v - 1) < 1e-9 for v in sc): continue
            if mv and len(mv) == 3 and ops and (pm := _args(ops[-1], 'move')) and len(pm) == 3:
                ops[-1] = 'move(' + ','.join(_fmt(a + b) for a, b in zip(pm, mv)) + ')'
                continue
            ops.append(op)
        d[1] = ops
    # 2: fold temporaries that are used once (into the line that starts with them); the use counts do
    # not change as lines fold, so one pass over the lines does it
    count = {}
    for _, e in defs:
        for tok in re.findall(r'(?<![\w])_v\d+(?![\w])', ' | '.join(e)): count[tok] = count.get(tok, 0) + 1
    index = {n: i for i, (n, _) in enumerate(defs)}
    dead = set()
    for j in range(len(defs)):
        if j in dead: continue
        while defs[j][1] and defs[j][1][0] in index and defs[j][1][0].startswith('_v') and count.get(defs[j][1][0]) == 1 \
                and index[defs[j][1][0]] not in dead and index[defs[j][1][0]] != j:
            i = index[defs[j][1][0]]
            defs[j][1] = defs[i][1] + defs[j][1][1:]; dead.add(i)
    defs = [d for k, d in enumerate(defs) if k not in dead]
    # 3 again: moves that became neighbours after folding
    for d in defs:
        ops = []
        for op in d[1]:
            mv = _args(op, 'move')
            if mv and len(mv) == 3 and ops and (pm := _args(ops[-1], 'move')) and len(pm) == 3:
                s = [a + b for a, b in zip(pm, mv)]
                if all(abs(v) < 1e-9 for v in s): ops.pop()
                else: ops[-1] = 'move(' + ','.join(_fmt(v) for v in s) + ')'
                continue
            ops.append(op)
        d[1] = ops
    # 4: patterns among parts that share a base, a tail and a stem
    def stem(n): return re.sub(r'_\d+$', '', n)
    groups = {}
    for idx, (n, ops) in enumerate(defs):
        if n.startswith('_v') or not ops: continue
        key = None
        rt = _args(ops[1], 'rot') if len(ops) > 1 else None
        mv_i = 2 if rt else 1
        mv = _args(ops[mv_i], 'move') if len(ops) > mv_i else None
        if mv and len(mv) == 3: key = (stem(n), ops[0], tuple(ops[mv_i + 1:]), bool(rt), round(mv[2], 6), round(rt[2], 4) if rt and False else 0)
        if key: groups.setdefault(key, []).append(idx)
    drop = set(); pat_names = set()
    for key, idxs in groups.items():
        if len(idxs) < 3: continue
        items = []
        for i in idxs:
            ops = defs[i][1]; rt = _args(ops[1], 'rot') if key[3] else None
            mv = _args(ops[2 if key[3] else 1], 'move'); items.append((rt[2] if rt else 0.0, mv))
        n = len(items)
        base, tail = key[1], list(key[2])
        pat = None
        if key[3]:   # copies each turned about z and put on a circle: radial
            r = math.hypot(items[0][1][0], items[0][1][1])
            ang = [it[0] for it in items]; d = ang[1] - ang[0]
            if (r > 1e-9 and abs(d * n - 360) < 1e-6 and all(abs(ang[k] - ang[0] - d * k) < 1e-6 for k in range(n))
                    and all(abs(math.hypot(it[1][0], it[1][1]) - r) < 1e-4 and abs((math.degrees(math.atan2(it[1][1], it[1][0])) - it[0] + 180) % 360 - 180) < 1e-3 for it in items)):
                a0 = round(math.degrees(math.atan2(items[0][1][1], items[0][1][0])), 4)
                pat = [base, f'move({_fmt(r)},0,{_fmt(items[0][1][2])})', f'rot(0,0,{_fmt(a0)})' if abs(a0) > 1e-9 else None, f'radial({n}, r=0)']
                pat = [p for p in pat if p] + tail
        else:        # copies moved along a line or over a grid: array
            pts = [it[1] for it in items]
            p0 = pts[0]
            steps = [tuple(pts[k + 1][a] - pts[k][a] for a in range(3)) for k in range(n - 1)]
            if all(max(abs(steps[k][a] - steps[0][a]) for a in range(3)) < 1e-6 for k in range(n - 1)) and max(abs(v) for v in steps[0]) > 1e-9:
                pat = [base, f'move({",".join(_fmt(v) for v in p0)})', f'array({n}, ({",".join(_fmt(v) for v in steps[0])}), union=false)'] + tail
        if pat:
            first = idxs[0]; drop.update(idxs[1:])
            taken = {d[0] for k, d in enumerate(defs) if k not in drop and k != first} | pat_names
            nm, k2 = key[0], 2
            while nm in taken: nm = f'{key[0]}_{k2}'; k2 += 1
            pat_names.add(nm); defs[first] = [nm, pat]
    defs = [d for k, d in enumerate(defs) if k not in drop]
    # 5: names for temporaries used several times
    names = {}
    for n, ops in defs:
        for tok in set(re.findall(r'(?<![\w])_v\d+(?![\w])', ' | '.join(ops))):
            names.setdefault(tok, f'_{n.lstrip("_")}_{"tool" if ops and ops[0] != tok else "base"}')
    used = {n for n, _ in defs}
    ren = {}
    for tok, nm in names.items():
        c, k = nm, 2
        while c in used or c in ren.values(): c = f'{nm}{k}'; k += 1
        ren[tok] = c
    def sub(s): return re.sub(r'(?<![\w])_v\d+(?![\w])', lambda m: ren.get(m.group(0), m.group(0)), s)
    out = list(head)
    # temporaries come first, in order of their first use
    temps = [d for d in defs if d[0].startswith('_v')]
    for n, ops in defs:
        if n.startswith('_v'): continue
    ordered, done = [], set()
    tmap = {t[0]: t for t in temps}
    def emit(d):
        stack = [(d, iter(re.findall(r'(?<![\w])_v\d+(?![\w])', ' | '.join(d[1]))))]
        while stack:
            cur, it = stack[-1]
            for tok in it:
                t = tmap.get(tok)
                if t is not None and id(t) not in done and all(t is not c for c, _ in stack):
                    stack.append((t, iter(re.findall(r'(?<![\w])_v\d+(?![\w])', ' | '.join(t[1])))))
                    break
            else:
                stack.pop()
                if id(cur) not in done: done.add(id(cur)); ordered.append(cur)
    for d in defs: emit(d)
    for n, ops in ordered:
        out.append(_nums(sub(f'{ren.get(n, n)} = ' + ' | '.join(ops))))
    return '\n'.join(out) + '\n'
