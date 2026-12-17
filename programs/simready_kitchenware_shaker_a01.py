# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_shaker_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_shaker_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_shaker_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    base = s3d.at(tapered_body(), x=0.35, y=-0.65)
    top = s3d.at(neck(), x=0.35, y=-0.65, z=85.5)
    return s3d.assembly("bottle", base, top)


def tapered_body(r=30.9, shoulder_r=23.6, neck_r=18.9, shoulder_z=80, h=86, t=1):
    profile = s3d.poly([(0,0),(r-t,0),(r, t),(shoulder_r,shoulder_z),(neck_r,h),(neck_r-t,h),(shoulder_r-t,shoulder_z),(r-t,t),(0,t)])
    solid = s3d.revolve("body", profile)
    s3d.material(solid, "plastic", color="#e5e1d8")
    return s3d.group("tapered_body", solid)


def neck(r=19.1, h=15, t=1, groove=0.35, band_z=4, band_h=0.6, second_z=7):
    p = s3d.poly([(r,0),(r,band_z),(r-groove,band_z),(r-groove,band_z+band_h),(r,band_z+band_h),(r,second_z),(r-groove,second_z),(r-groove,second_z+band_h),(r,second_z+band_h),(r,h),(r-t,h),(r-t,0)])
    solid = s3d.revolve("neck", p)
    s3d.material(solid,"plastic",color="#e5e1d8")
    cap_placed = s3d.at(cap(), z=12.5)
    return s3d.group("neck",solid,cap_placed)


def cap(r=19.25, h=11.7, dome_h=4, t=1):
    p = s3d.poly([(r,0),(r,h-dome_h),s3d.spline([(r,h-dome_h),(r-1,h-2),(r-4,h-0.5),(0,h)]),(0,h-t),s3d.spline([(0,h-t),(r-4,h-t-0.5),(r-t,h-dome_h)]),(r-t,0)])
    solid = s3d.revolve("cap",p)
    s3d.material(solid,"plastic",color="#e5e1d8")
    return s3d.group("cap",solid)
