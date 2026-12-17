// Runs the Sand3D shim in Pyodide off the page's main thread, so a big program never freezes the page.
importScripts('https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js');
let build = null;
(async () => {
  const py = await loadPyodide({ indexURL: 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/' });
  py.FS.mkdirTree('/shim');
  for (const f of ['sand3d', 'polish']) py.FS.writeFile(`/shim/${f}.py`, await (await fetch(`shim/${f}.py`)).text());
  py.runPython(`
import sys,ast
sys.path.insert(0,'/shim')
def build(src):
    sys.modules.pop('sand3d',None)
    import sand3d
    ns={'__name__':'prog'}
    exec(compile(src,'program.py','exec'),ns)
    tree=ast.parse(src)
    entry=next((n.name for n in tree.body if isinstance(n,ast.FunctionDef) and not n.args.args),None)
    if not entry: raise RuntimeError('no function without arguments to build')
    return sand3d.export_script(ns[entry]())
`);
  build = py.globals.get('build');
  postMessage({ ready: true });
})();
onmessage = (e) => {
  const { id, src } = e.data;
  try { postMessage({ id, script: build(src) }); }
  catch (x) { postMessage({ id, error: String(x && x.message || x) }); }
};
