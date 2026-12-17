"""Run a Sand3D program through the shim and return its Sculta script.

Which part of the program is the model, in order:
  1. a program with an `if __name__ == "__main__":` block that calls `export(...)`: the block runs, and
     the object handed to `export` is the model (`empty_scene` does nothing; `sys.argv` holds an output
     name and no parameters, so the program builds with its defaults);
  2. a program whose last statement assigns a part or a group: that value;
  3. the first top-level function without arguments that returns a part or a group (the convention
     most programs follow);
  4. else the first top-level function whose arguments all have defaults and that returns one.
"""
import ast
import sys


def _main_exports(tree):
    for n in tree.body:
        if isinstance(n, ast.If) and isinstance(n.test, ast.Compare) and any(
                isinstance(c, ast.Constant) and c.value == '__main__' for c in [n.test.left, *n.test.comparators]):
            if any(isinstance(c, ast.Call) and getattr(c.func, 'attr', getattr(c.func, 'id', None)) == 'export' for c in ast.walk(n)):
                return True
    return False


def _all_default(fn):
    a = fn.args
    return len(a.defaults) == len(a.args) and all(d is not None for d in a.kw_defaults)


def build(src):
    sys.modules.pop('sand3d', None)
    import sand3d
    model = (sand3d.Solid, sand3d.Group, sand3d.Handle)
    def is_model(v):
        return isinstance(v, model) or isinstance(v, (list, tuple)) and bool(v) and all(isinstance(k, model) for k in v)
    tree = ast.parse(src)
    main = _main_exports(tree)
    ns = {'__name__': '__main__' if main else 'prog'}
    argv = sys.argv
    sys.argv = ['program.py', 'model.glb']
    try:
        exec(compile(src, 'program.py', 'exec'), ns)
    finally:
        sys.argv = argv
    if main:
        if sand3d._exported is None: raise RuntimeError('the program did not export anything')
        return sand3d.export_script(sand3d._exported)
    last = tree.body[-1] if tree.body else None
    if isinstance(last, ast.Assign) and isinstance(last.targets[0], ast.Name) and is_model(ns.get(last.targets[0].id)):
        return sand3d.export_script(ns[last.targets[0].id])
    fns = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    for fn in [n for n in fns if not n.args.args] + [n for n in fns if n.args.args and _all_default(n)]:
        mark = len(sand3d._stmts)
        v = ns[fn.name]()
        if is_model(v): return sand3d.export_script(v)
        del sand3d._stmts[mark:]          # not the model: forget what it built
    raise RuntimeError('no function without arguments to build')
