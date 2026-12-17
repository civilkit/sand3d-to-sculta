# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_fork_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_fork_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_fork_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def spork():
    handle = s3d.at(waist(), y=-24, z=0.5)
    bowl = s3d.at(spoon(), y=-90, z=1.4)
    fork = s3d.at(fork_base(), y=40, z=0.2)
    return s3d.assembly("spork", handle, bowl, fork)


def waist(t=1.6):
    solid = ribbon("waist", [(-55,9,2.2),(-45,11,1.3),(-28,9,1.4),(-7,5,2.5),(13,4.4,4.7),(24,5,5.5),(34,8,5),(44,10,4.1),(51,11,2.4)], t=t)
    s3d.material(solid, "steel", color="#b4b5b6")
    return s3d.group("waist", solid)


def ribbon(name, sections, t):
    solid = s3d.loft(name, *[s3d.station(z=p, w=w, d=t, y=-h, n=3) for p,w,h in sections])
    return s3d.at(solid, rx=-90)


def spoon(t=1.7):
    solid = ribbon("spoon", [(-15.5,0.3,10),(-14,10,9.6),(-8,21,6.5),(-3,23,4.7),(5,20,3.5),(12,13,2),(17,9,1.3)], t=t)
    s3d.material(solid, "steel", color="#b4b5b6")
    return s3d.group("spoon", solid)


def fork_base(t=1.6):
    solid = ribbon("fork_base", [(-15,10,3),(-10,17,2),(-3,25,1.1),(4,27.2,1.2),(11,27,1.9),(17,26,2.8)], t=t)
    s3d.material(solid, "steel", color="#b4b5b6")
    outer = s3d.at(outer_tine(), x=10.6, y=33.5, z=1.2)
    outer_image = s3d.transform(s3d.copy(outer), mirror="x")
    inner = s3d.at(inner_tine(), x=3.5, y=34, z=1.2)
    inner_image = s3d.transform(s3d.copy(inner), mirror="x")
    return s3d.group("fork_base", solid, outer, outer_image, inner, inner_image)


def outer_tine(t=1.1):
    solid = ribbon("outer_tine", [(-20,6,1),(-12,4.8,2.6),(-2,3.5,5.6),(9,2.7,9.8),(17,1.6,13),(21.1,0.15,15.4)], t=t)
    s3d.material(solid, "steel", color="#b4b5b6")
    return s3d.group("outer_tine", solid)


def inner_tine(t=1.1):
    solid = ribbon("inner_tine", [(-20,4.8,1),(-12,3.8,2.6),(-2,2.9,5.6),(9,2.3,9.8),(17,1.5,13),(20.6,0.15,15.4)], t=t)
    s3d.material(solid, "steel", color="#b4b5b6")
    return s3d.group("inner_tine", solid)
