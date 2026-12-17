# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_microfiber_towel_folded_large_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_microfiber_towel_folded_large_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_microfiber_towel_folded_large_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sheet():
    placed = s3d.at(bowed_sheet(), z=0.5)
    return s3d.assembly("sheet", placed)


def bowed_sheet(w=409.8, d=210, h=17.6, thickness=8, lip_y=93, lip_z=9, opening_w=12, opening_h=5):
    outline = s3d.spline([(-d/2, 3), (-d/2+5, 1), (0, 2.5), (d/2-17, 1.5), (d/2-5, 5), (d/2-5, 12), (lip_y, h-2), (d/2-27, 12), (0, thickness+2.5), (-d/2+15, thickness+1), (-d/2+20, 6), (-d/2+3, 6)], closed=True)
    skin = s3d.extrude("curled_sheet", outline, h=w, both=True)
    void = s3d.at(s3d.extrude("lip_opening", s3d.ellipse(w=opening_w, d=opening_h), h=w+2, both=True), x=lip_y, y=lip_z)
    skin = s3d.cut(skin, void)
    skin = s3d.at(skin, rx=90, rz=90)
    s3d.material(skin, "fabric", color="#b7a58b")
    return s3d.group("bowed_sheet", skin)
