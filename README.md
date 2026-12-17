# Sand3D to Sculta

Live page: https://civilkit.github.io/sand3d-to-sculta/

A static web page that runs a [Sand3D](https://github.com/Sandflow-ai/sand3d) Python program in your browser, turns it into [Sculta](https://github.com/wrong-nebula/sculta) modelling text, and shows the mesh. You scroll through the programs, edit the Python (or the Sculta text) and press Run. When you want an exact, editable solid with feature history, one button opens the same program in [CivilKit CAD](https://civilkit.io/cad/).

```
Sand3D Python  ->  shim (Pyodide)  ->  Sculta text  ->  Sculta WASM  ->  mesh in the page
                                                                 \->  "Edit in CAD with CivilKit CAD": B-rep with history
```

Nothing is pre-rendered and nothing runs on a server. The first visit downloads about 10 MB (Python in WebAssembly, the editor and Sculta); after that it is cached and each program builds in roughly 20 to 300 ms.

## What is here

- `index.html`: the whole page (file list, editors with Python and Sculta tabs, 3D view, Download GLB, hand-off button).
- `shim/sand3d.py`: a small pure-Python module that implements the part of the Sand3D API Sculta can express and writes Sculta text.
- `shim/polish.py`: tidies that text so it reads like hand-written Sculta (no `_v1`..`_v63` temporaries, no do-nothing moves, copies on a circle become `radial(n)`, copies on a line become `array(n, step)`).
- `programs/`: about 790 Sand3D programs that the shim translates, with their original attribution headers.

## Limits, said plainly

The preview is a fast mesh, not a solid. The shim covers about half of the Sand3D language (no joints, no face-based features such as pockets and holes on faces, no organic operations). A program it cannot translate is not listed here. Open it in CivilKit CAD, whose importer covers more and builds exact solids.

## Programs the shim cannot translate yet

These are listed on the page, but the shim does not yet support what they use. Opening one shows the Python error and the page keeps working (the same programs build in CivilKit CAD):

- `organic_amathyst.py`, `organic_bridge.py`, `organic_treehouse.py`, `organic_treehouse_real.py`, `organic_waterfountain.py`: need `s3d.facets`.
- `organic_mouse.py`: needs `s3d.split`.
- `organic_plantstand.py`: needs `s3d.displace`.
- `organic_windmill.py`: needs `Frame.turn`.
- `tufted_chair.py`: needs the profile `.loops` property (from `s3d.superellipse`).
- `mountain_bike_29er_hardtail.py`: needs extrude on a frame that is not axis-aligned.

## Run it locally

Any static file server works (the page needs `http://`, not `file://`):

```
python3 -m http.server 8000
```

Sculta and Pyodide are loaded from public CDNs, pinned to a version. This repository does not contain Sculta's code.

## Licence

Our code (`index.html`, `worker.js`, `shim/`) is dual-licensed under MIT or Apache-2.0, at your option (`LICENSE-MIT`, `LICENSE-APACHE`). The programs in `programs/` keep their own terms, see below.

## Credits and licences

See [NOTICE.md](NOTICE.md). Sculta is GPL-3.0 and is loaded at run time from its published npm package; it is not part of this repository.
