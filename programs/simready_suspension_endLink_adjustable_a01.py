# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-suspension_endLink_adjustable_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "suspension_endLink_adjustable_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/suspension_endLink_adjustable_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def linkage():
    bar = s3d.at(connecting_bar(), x=5.728, y=16.3, z=13.52)
    housing = s3d.at(end_housing(), x=226.328, y=30, z=0.52)
    twin = s3d.transform(s3d.copy(housing), mirror="x", x=11.456)
    return s3d.assembly("linkage", bar, housing, twin)


def connecting_bar(length=407, shoulder_d=23, middle_d=15, end_d=16, shoulder_start=30, shoulder_end=90, transition_end=115):
    half = length / 2
    profile = [(0, -half), (end_d / 2, -half), (shoulder_d / 2, -half + shoulder_start), (shoulder_d / 2, -half + shoulder_end), (middle_d / 2, -half + transition_end), (middle_d / 2, half - transition_end), (shoulder_d / 2, half - shoulder_end), (shoulder_d / 2, half - shoulder_start), (end_d / 2, half), (0, half)]
    shaft = s3d.revolve("shaft", profile)
    shaft = s3d.at(shaft, ry=90, z=shoulder_d / 2)
    s3d.material(shaft, "steel", color="#777a7c", roughness=0.6)
    return s3d.group("connecting_bar", shaft)


def end_housing(diameter=49, length=88, body_length=35, rim_d=42, rim_end=42, boss_d=26, boss_end=49, pin_d=11, pin_start=54, tip_d=19, tip_length=7):
    radius = diameter / 2
    profile = [(0, 0), (radius - 1, 0), (radius, 2), (radius, body_length), (rim_d / 2, body_length), (rim_d / 2, body_length + 2), (rim_d / 2 - 3, rim_end), (boss_d / 2, rim_end), (boss_d / 2, boss_end), (pin_d / 2, pin_start), (pin_d / 2, length - tip_length), (tip_d / 2, length - tip_length + 1), (tip_d / 2, length - 1), (tip_d / 2 - 1, length), (0, length)]
    housing = s3d.revolve("housing", profile)
    housing = s3d.at(housing, rx=90, z=diameter / 2)
    s3d.material(housing, "steel", color="#777a7c", roughness=0.6)
    return s3d.group("end_housing", housing)
