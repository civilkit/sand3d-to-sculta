# Notices

## Programs in `programs/`

The `simready_*.py` programs are Sand3D rewrites of NVIDIA SimReady assets (dataset `Sandflow/sand3d-simready`), licensed CC-BY-4.0. Each file keeps its attribution header, which names the original asset and says it was rewritten as a Sand3D program. Please keep those headers if you copy a file. Source: https://huggingface.co/datasets/nvidia/simready-assets

The programs without a header block at the top (`xyz_stage.py` and the other named mechanisms) were written for this project; where one credits a source in its docstring (for example Articraft-10K, CC-BY-4.0), that credit stays with it.

## Third-party software loaded at run time

- Sculta (GPL-3.0-or-later), https://github.com/wrong-nebula/sculta, npm `sculta-3d` 0.4.7, loaded from unpkg. Not copied into this repository.
- Pyodide (MPL-2.0), https://pyodide.org, loaded from jsDelivr.
- CodeMirror 6 (MIT), loaded from esm.sh.
- three.js (MIT), loaded from unpkg.

Sand3D is by Sandflow. This project is not affiliated with or endorsed by Sandflow, NVIDIA or the Sculta authors.
