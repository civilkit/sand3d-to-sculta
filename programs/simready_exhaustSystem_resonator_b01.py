# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-exhaustSystem_resonator_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "exhaustSystem_resonator_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/exhaustSystem_resonator_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def muffler():
    body = s3d.at(barrel(), z=0.095)
    end = s3d.at(shoulder(), x=118, z=0.86)
    twin = s3d.transform(s3d.copy(end), mirror="x")
    return s3d.assembly("muffler", body, end, twin)


def barrel(w=218, d=97.53, t=1.6, straight=200):
    r = d / 2
    a = straight / 2
    b = w / 2
    profile = s3d.poly([(r-t, -b), (r-3, -b), (r-0.8, -a-4), (r, -a), (r, a), (r-0.8, a+4), (r-3, b), (r-t, b), (r-t, a), (r-t, -a)])
    solid = s3d.revolve("barrel", profile)
    solid = s3d.at(solid, ry=90, z=r)
    s3d.material(solid, "steel", color="#888888", roughness=0.55)
    return s3d.group("barrel", solid)


def shoulder(w=30, d=96, tube_d=64, t=1.6):
    r = d / 2
    neck = tube_d / 2
    profile = s3d.poly([(r, -w/2), (r-2, -10), (neck+4, 1), (neck, 11), (neck, w/2), (neck-t, w/2), (neck-t, 11), (neck+2, 1), (r-4, -10), (r-t, -w/2)])
    solid = s3d.revolve("shoulder", profile)
    solid = s3d.at(solid, ry=90, z=r)
    s3d.material(solid, "steel", color="#888888", roughness=0.55)
    tube = s3d.at(outlet_tube(), x=38.9, z=16)
    return s3d.group("shoulder", solid, tube)


def outlet_tube(w=55.8, d=64, t=1.6, funnel=17, throat=44):
    r = d / 2
    a = w / 2
    profile = s3d.poly([(r, -a), (r, a), (r-t, a), (r-t, -a+funnel), (throat/2, -a+4), (r-t, -a)])
    solid = s3d.revolve("tube", profile)
    solid = s3d.at(solid, ry=90, z=r)
    s3d.material(solid, "steel", color="#888888", roughness=0.55)
    return s3d.group("outlet_tube", solid)
