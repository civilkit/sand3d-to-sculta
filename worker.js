// Runs the Sand3D shim (Pyodide) and Sculta (WASM) off the page's main thread, so a big program never freezes the page.
import { loadPyodide } from 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.mjs';
import { exportMesh } from 'https://unpkg.com/sculta-3d@0.4.7/lib/edge.mjs';

let build = null, wasm = null;
(async () => {
  const [py, w] = await Promise.all([
    loadPyodide({ indexURL: 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/' }),
    fetch('https://unpkg.com/sculta-3d@0.4.7/wasm/sculta.wasm').then((r) => r.arrayBuffer()).then((b) => WebAssembly.compile(b)),
  ]);
  wasm = w;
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

const mesh = async (script) => {
  const o = { wasm, scene: true, unit: 'mm' };
  try { return { glb: await exportMesh(script, 'glb', { ...o, strict: true }), approx: '' }; }
  catch (x) { return { glb: await exportMesh(script, 'glb', { ...o, strict: false }), approx: ' (approximate booleans)' }; }
};

onmessage = async (e) => {
  const { id, src, script: given } = e.data;
  try {
    let a = performance.now(), script = given;
    if (script === undefined) script = build(src);
    const t1 = performance.now() - a; a = performance.now();
    const m = await mesh(script);
    postMessage({ id, script, glb: m.glb, approx: m.approx, t1, t2: performance.now() - a });
  } catch (x) { postMessage({ id, error: String(x && x.message || x) }); }
};
