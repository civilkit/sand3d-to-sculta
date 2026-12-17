# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_cup_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_cup_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_cup_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tumbler():
    placed = s3d.at(vessel(), x=0, y=0, z=0)
    return s3d.assembly("tumbler", placed)


def vessel(top_d=80.67, base_d=64, h=125.6, wall=2, bottom=2):
    cup = s3d.revolve("cup", s3d.poly([(0, 0), (base_d / 2, 0), (top_d / 2, h), (top_d / 2 - wall, h), (base_d / 2 - wall, bottom), (0, bottom)]))
    s3d.material(cup, kind="plastic", color="#888888", roughness=0.45)
    return s3d.group("vessel", cup)
