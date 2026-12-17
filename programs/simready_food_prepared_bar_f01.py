# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bar_f01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bar_f01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bar_f01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def panel():
    part = s3d.at(bowed_panel(), x=0.6204, y=1.919, z=0.09)
    return s3d.assembly("panel", part)


def bowed_panel(w=15.1, d=150, h=44, middle_h=41):
    sections = []
    for pos, width, height, square in [(-0.5, 0.6, h, 1.4), (-0.44, 5, 43, 2.2), (-0.37, 12, middle_h, 3.3), (-0.2, 14, middle_h, 2.6), (0, w, middle_h, 2.6), (0.2, 14, middle_h, 2.6), (0.37, 12, middle_h, 3.3), (0.44, 5, 43, 2.2), (0.5, 0.6, h, 1.4)]:
        sections.append(s3d.station(z=pos*d, w=width, d=height, n=square))
    skin = s3d.loft("continuous_panel", *sections)
    skin = s3d.at(skin, rx=90, z=h/2)
    s3d.material(skin, "plastic", color="#e6e6e6")
    return s3d.group("bowed_panel", skin)
