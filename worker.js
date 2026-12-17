// Runs the Sand3D shim (Pyodide) and Sculta (WASM) off the page's main thread, so a big program never freezes the page.
import { loadPyodide } from 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.mjs';
import { exportMesh } from 'https://unpkg.com/sculta-3d@0.4.7/lib/edge.mjs';

let build = null, wasm = null, pyodide = null;
(async () => {
  const [py, w] = await Promise.all([
    loadPyodide({ indexURL: 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/' }),
    fetch('https://unpkg.com/sculta-3d@0.4.7/wasm/sculta.wasm').then((r) => r.arrayBuffer()).then((b) => WebAssembly.compile(b)),
  ]);
  wasm = w;
  py.FS.mkdirTree('/shim');
  for (const f of ['sand3d', 'polish', 'runner']) py.FS.writeFile(`/shim/${f}.py`, await (await fetch(`shim/${f}.py`)).text());
  py.runPython(`
import sys
sys.path.insert(0,'/shim')
from runner import build
`);
  pyodide = py;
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
    if (script === undefined) {
      await pyodide.loadPackagesFromImports(src);   // numpy and the like, when a program imports them
      script = build(src);
    }
    const t1 = performance.now() - a; a = performance.now();
    const m = await mesh(script);
    postMessage({ id, script, glb: m.glb, approx: m.approx, t1, t2: performance.now() - a });
  } catch (x) { postMessage({ id, error: String(x && x.message || x) }); }
};
