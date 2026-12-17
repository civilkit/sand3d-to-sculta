# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_hammer_deadBlow_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_hammer_deadBlow_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_hammer_deadBlow_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def mallet():
    head_placed = s3d.at(head(), x=-25.02, y=92.9)
    handle_placed = s3d.at(handle(), x=-25.02, y=-55.2, z=7.66)
    return s3d.assembly("mallet", head_placed, handle_placed)


def head(w=111.8, d=51.32, rim=3, rounding=1.5):
    core = s3d.cylinder("head_core", d=d-rounding, h=w)
    s3d.fillet(core, r=rounding, edges="top bottom")
    cap = s3d.cylinder("striking_rim", d=d, h=rim)
    s3d.fillet(cap, r=rounding/2, edges="top bottom")
    end = s3d.at(s3d.copy(cap), z=w-rim)
    core = s3d.join(core, cap, end)
    core = s3d.at(core, ry=90, x=-w/2, z=d/2)
    s3d.material(core, kind="rubber", color="#36393b")
    return s3d.group("head_group", core)


def handle(h=36):
    shaft = s3d.loft("shaft", s3d.station(z=-137.4, w=30, d=32, n=3), s3d.station(z=-132, w=47, d=35), s3d.station(z=-115, w=42, d=30), s3d.station(z=-76, w=37, d=26), s3d.station(z=-19, w=30, d=26), s3d.station(z=39, w=28, d=21), s3d.station(z=97, w=25, d=17), s3d.station(z=116, w=34, d=22), s3d.station(z=132, w=56, d=32))
    shaft = s3d.at(shaft, rx=-90, z=h/2)
    s3d.material(shaft, kind="rubber", color="#414447")
    return s3d.group("handle_group", shaft)
