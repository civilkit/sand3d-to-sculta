# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_microfiber_towel_folded_large_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_microfiber_towel_folded_large_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_microfiber_towel_folded_large_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sheet():
    panel = s3d.at(bowed_sheet(), x=0.4, y=-0.2, z=0.5)
    return s3d.assembly("sheet", panel)


def bowed_sheet(w=406, d=207, h=16, t=8):
    profile = s3d.poly([(-d/2, h/2), (-d/2+5, h-3), (-d/2+12, h), (-d/2+28, h-5), (0, h-5), (d/2-12, h-6), (d/2-9, h/3), (d/2, h/3), (d/2, 2), (0, 3), (-d/2+12, 1), (-d/2+3, 3)])
    panel = s3d.extrude("sheet_face", profile, h=w)
    panel = s3d.at(panel, x=-w/2, rx=90, rz=90)
    s3d.material(panel, kind="fabric", color="#aa9878")
    return s3d.group("bowed_sheet", panel)
