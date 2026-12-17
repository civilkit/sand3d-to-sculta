# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bar_h01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bar_h01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bar_h01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowed_panel():
    placed = s3d.at(panel(), x=0.7, y=6.6, z=0.2)
    return s3d.assembly("bowed_panel", placed)


def panel(w=16.5, d=161.3, h=62.2, n=3.8):
    sections = []
    for y, width, height in [(-0.5*d, 0.5, h*0.94), (-75, 1.2, h), (-66, 6, 51), (-57, 13, 44), (-45, w, 45), (0, w, 46), (40, w, 46), (57, 15, 43), (66, 6, 50), (75, 1, h), (0.5*d, 0.5, h*0.94)]:
        sections.append(s3d.station(z=-y, w=width, d=height, n=n))
    solid = s3d.loft("panel", *reversed(sections))
    solid = s3d.at(solid, rx=90, z=h/2)
    s3d.material(solid, "plastic", color="#888888")
    return s3d.group("panel_group", solid)
