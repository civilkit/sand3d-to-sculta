# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_cuttingBoard_l01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_cuttingBoard_l01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_cuttingBoard_l01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def recessed_panel():
    placed = s3d.at(panel(), x=3.575, y=-0.8533, z=0, rz=-0.3)
    return s3d.assembly("recessed_panel", placed)


def panel(w=240, d=20, h=340, groove_w=32, groove_h=302, pitch=53.33, depth=10, slope=2, bevel=1):
    slab = s3d.box("slab", w=w, d=d, h=h)
    s3d.chamfer(slab, d=bevel)
    tool = s3d.loft("recess", s3d.station(z=-bevel, w=groove_w, d=groove_h, n=4), s3d.station(z=0, w=groove_w, d=groove_h, n=4), s3d.station(z=slope, w=groove_w-slope*2, d=groove_h-slope*2, n=4), s3d.station(z=depth-slope, w=groove_w-slope*3, d=groove_h-slope*2, n=4), s3d.station(z=depth, w=groove_w-slope*5, d=groove_h-slope*4, n=4))
    tools = s3d.at(tool, on=s3d.grid(nx=4, px=pitch), y=-d/2, z=h/2, rx=-90)
    s3d.cut(slab, tools)
    s3d.material(slab, kind="painted_metal", color="#656563")
    return s3d.group("panel", slab)
