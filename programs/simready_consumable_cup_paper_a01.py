# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_cup_paper_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_cup_paper_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_cup_paper_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tumbler():
    vessel = s3d.at(ribbed_vessel(), x=0, y=0, z=0)
    return s3d.assembly("tumbler", vessel)


def ribbed_vessel(h=110.7, base_r=36, rim_r=50.7, wall=3.2, floor=3.5, recess=1.8):
    body = s3d.revolve("vessel", s3d.poly([(0, recess), (base_r-wall, recess), (base_r-wall, 0), (base_r, 0), (rim_r, h), (rim_r-wall, h), (base_r-wall, floor), (0, floor)]))
    s3d.material(body, kind="plastic", color="#858585")
    return s3d.group("ribbed_vessel", body)
