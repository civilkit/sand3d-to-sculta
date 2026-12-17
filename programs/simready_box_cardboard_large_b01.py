# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_cardboard_large_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_cardboard_large_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_cardboard_large_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def box():
    body = s3d.at(middle_body(), x=5, y=-2, z=94.5)
    top = s3d.at(top_slab(), x=7, y=-1, z=435)
    base = s3d.at(bottom_band(), x=5, y=-2, z=0)
    return s3d.assembly("box", body, top, base)


def middle_body(w=969, d=1067, h=345):
    body = s3d.box("middle_body", w=w, d=d, h=h)
    s3d.material(body, "painted_metal", color="#777976", roughness=0.65)
    return s3d.group("middle_body", body)


def top_slab(w=986, d=1080, h=100):
    slab = s3d.box("top_slab", w=w, d=d, h=h)
    s3d.material(slab, "painted_metal", color="#777976", roughness=0.65)
    return s3d.group("top_slab", slab)


def bottom_band(w=989, d=1086, h=102):
    band = s3d.box("bottom_band", w=w, d=d, h=h)
    s3d.material(band, "painted_metal", color="#777976", roughness=0.65)
    return s3d.group("bottom_band", band)