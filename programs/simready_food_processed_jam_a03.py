# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_jam_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_jam_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_jam_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tub():
    base = s3d.at(body(), z=0)
    return s3d.assembly("tub", base)


def body(d=108, bottom_d=93, h=94, recess_d=88, recess_h=5):
    wall = s3d.revolve("tub_body", s3d.poly([(0, recess_h), (recess_d / 2, recess_h), (recess_d / 2, 0), (bottom_d / 2, 0), (d / 2, h), (0, h)]))
    s3d.material(wall, "plastic", color="#eeeae0")
    cover = s3d.at(lid(), z=h-2)
    return s3d.group("body", wall, cover)


def lid(d=115.3, h=22.4, band_d=112, neck_d=108, rim_d=105, centre_d=96):
    cover = s3d.revolve("lid", s3d.poly([(0, 0), (neck_d/2, 0), (neck_d/2, 2), (band_d/2, 2), (band_d/2, 8), (d/2, 8), (d/2-2, 14), (neck_d/2, 15), (rim_d/2, h-1), (rim_d/2-1, h), (rim_d/2-3, h), (centre_d/2, h-3), (0, h-3)]))
    s3d.material(cover, "plastic", color="#eeeae0")
    return s3d.group("lid", cover)
