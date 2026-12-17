# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_container_bottle_red_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_container_bottle_red_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_container_bottle_red_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def dropper_bottle():
    bottle_placed = s3d.at(bottle(), x=1)
    cap_placed = s3d.at(cap(), x=1, z=43)
    return s3d.assembly("dropper_bottle", bottle_placed, cap_placed)


def bottle(d=50.4, h=44, base_r=23.5):
    outline = s3d.poly([(0, 0), (base_r, 0), s3d.spline([(base_r, 0), (24.7, 0.7), (d / 2, 2), (d / 2, 30), (25, 33), (24, 36), (22, 38.5), (19, 40.5), (17, 42), (16.6, h)]), (0, h)])
    solid = s3d.revolve("glass_bottle", outline)
    s3d.material(solid, "glass", color="#58301b", roughness=0.24)
    return s3d.group("bottle_group", solid)


def cap(d=36, h=20):
    outline = s3d.poly([(0, 0), (16.6, 0), (16.6, 1), (18, 1.5), (18.4, 2.4), (18, 3.3), (16.2, 3.7), (16.2, 4.3), (18.3, 4.8), (d / 2, 6), (d / 2, 17.8), s3d.spline([(d / 2, 17.8), (17.8, 19), (17, h)]), (0, h)])
    solid = s3d.revolve("screw_cap", outline)
    s3d.material(solid, "plastic", color="#181818", roughness=0.35)
    rubber_bulb_placed = s3d.at(rubber_bulb(), z=19)
    return s3d.group("cap_group", solid, rubber_bulb_placed)


def rubber_bulb(d=17, foot_d=18, h=24.7):
    outline = s3d.poly([(0, 0), (foot_d / 2, 0), s3d.spline([(foot_d / 2, 0), (foot_d / 2, 1.8), (d / 2, 4), (d / 2, 16), (8.1, 19), (6.5, 22), (3.8, 24), (0, h)]), (0, 0)])
    solid = s3d.revolve("rubber_bulb", outline)
    s3d.material(solid, "rubber", color="#222222", roughness=0.65)
    return s3d.group("rubber_bulb_group", solid)
