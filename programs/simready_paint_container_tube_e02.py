# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_container_tube_e02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_container_tube_e02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_container_tube_e02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def squeeze_tube():
    body = s3d.at(tube_body(), x=0.8, y=0, z=0)
    nozzle = s3d.at(neck(), x=0.5, y=47.5, z=7)
    return s3d.assembly("squeeze_tube", body, nozzle)


def tube_body(w=34.2, tail=-56.2, end=48.5, lip_t=1):
    solid = s3d.loft("soft_tube",
        s3d.station(z=tail, w=w, d=1.2, y=-2.5),
        s3d.station(z=-48, w=33, d=2.4, y=-3),
        s3d.station(z=-32, w=31, d=8, y=-4.8, n=2.5),
        s3d.station(z=-17, w=27, d=11, y=-6.1, n=2.4),
        s3d.station(z=5, w=26, d=16, y=-8.3),
        s3d.station(z=28, w=23, d=20, y=-10.3),
        s3d.station(z=43, w=22, d=22, y=-12),
        s3d.station(z=end, w=16, d=16, y=-12.5))
    solid = s3d.at(solid, rx=-90)
    lip = s3d.at(s3d.box("closing_lip", w=w, d=lip_t, h=lip_t), y=tail+lip_t/2, z=2)
    solid = s3d.join(solid, lip)
    s3d.material(solid, "plastic", color="#ddd9cf")
    return s3d.group("tube_body_group", solid)


def neck(diameter=11, length=7, axis_h=6):
    solid = s3d.at(s3d.cylinder("neck", d=diameter, h=length), rx=-90, z=axis_h)
    s3d.material(solid, "plastic", color="#eeeadd")
    lid = s3d.at(cap(), y=6, z=axis_h-7.75)
    return s3d.group("neck_group", solid, lid)


def cap(diameter=15.5, length=4.7, rim=1):
    solid = s3d.extrude("faceted_cap", s3d.polygon(n=12, d=diameter), h=length)
    raised = s3d.at(s3d.tube("rim", d=diameter, d_in=diameter-2*rim, h=rim), z=length-rim/2)
    solid = s3d.join(solid, raised)
    solid = s3d.at(solid, rx=-90, z=diameter/2)
    s3d.material(solid, "plastic", color="#e7e3db")
    return s3d.group("cap_group", solid)
