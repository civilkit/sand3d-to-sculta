# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-lighting_overheadLed_lightPanel_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "lighting_overheadLed_lightPanel_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/lighting_overheadLed_lightPanel_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sheet():
    panel = s3d.at(sheet_panel(), z=-1455)
    rods = s3d.at(corner_rods(), x=2942, z=-1378)
    image = s3d.transform(s3d.copy(rods), mirror="x")
    return s3d.assembly("sheet", panel, rods, image)


def sheet_panel(w=6000, d=3600, h=78):
    panel = s3d.box("panel", w=w, d=d, h=h)
    s3d.material(panel, kind="steel", color="#999999")
    return s3d.group("sheet_panel", panel)


def corner_rods(diameter=4, pitch=3502, h=1378, overlap=2):
    rod = s3d.cylinder("rod", d=diameter, h=h + overlap)
    s3d.material(rod, kind="steel", color="#999999")
    rods = s3d.at(rod, on=s3d.grid(nx=1, ny=2, py=pitch), z=-overlap)
    return s3d.group("corner_rods", rods)
