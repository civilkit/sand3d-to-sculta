# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-lighting_taskLight_suspendedLinearBench_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "lighting_taskLight_suspendedLinearBench_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/lighting_taskLight_suspendedLinearBench_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pendant():
    base = s3d.at(lower_bar(), z=0)
    wires = s3d.at(suspension_wires(), z=98)
    return s3d.assembly("pendant", base, wires)


def lower_bar(w=60, d=1200, h=100):
    solid = s3d.box("lower_bar", w=w, d=d, h=h)
    s3d.material(solid, "painted_metal", color="#808080")
    return s3d.group("lower_bar_group", solid)


def suspension_wires(diameter=6, pitch=524, h=889, upper_z=887):
    wires = s3d.at(s3d.cylinder("wire", d=diameter, h=h), on=s3d.grid(nx=1, ny=2, py=pitch))
    s3d.material(wires, "steel", color="#666666")
    upper_bar_placed = s3d.at(upper_bar(), z=upper_z)
    return s3d.group("suspension_wires_group", wires, upper_bar_placed)


def upper_bar(w=60, d=600, h=30):
    solid = s3d.box("upper_bar", w=w, d=d, h=h)
    s3d.material(solid, "painted_metal", color="#808080")
    return s3d.group("upper_bar_group", solid)
