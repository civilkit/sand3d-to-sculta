# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_container_tube_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_container_tube_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_container_tube_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def squeeze_tube():
    body = s3d.at(tube_body(), x=0.6, y=-3.9, z=0.2)
    nozzle = s3d.at(neck(), x=0.6, y=49.6, z=6.5)
    return s3d.assembly("squeeze_tube", body, nozzle)


def tube_body(n=2.2, tail_z=2.3, shoulder_lift=0.8, seal=1):
    sections = [(-52.5,34,1.2), (-46,33,2), (-33,31,7), (-16,27,11), (0,26,15), (22,24,19), (38,22,22), (47,22,22), (50,22,22), (51,20,20), (52.5,12,12)]
    solid = s3d.loft("soft_body", *[s3d.station(z=y, w=w, d=h, y=-max(h/2,tail_z)-(shoulder_lift if y>=38 else 0), n=n) for y,w,h in sections])
    solid = s3d.at(solid, rx=-90)
    tail_y, tail_w, tail_h = sections[0]
    lip = s3d.at(s3d.box("sealed_tail", w=tail_w-seal*2, d=seal, h=seal), y=tail_y+seal/2, z=tail_z-seal/2)
    s3d.join(solid, lip)
    s3d.material(solid, "plastic", color="#ddddda", roughness=0.45)
    return s3d.group("tube_body_group", solid)


def neck(w=12, d=9.5, h=12):
    solid = s3d.at(s3d.cylinder("neck", d=w, h=d), rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, "plastic", color="#deded9")
    cap_placed = s3d.at(cap(), y=5.5, z=-2)
    return s3d.group("neck_group", solid, cap_placed)


def cap(w=16, d=4, h=16, sides=10, rim=1, advance=1, lift=0.5):
    solid = s3d.extrude("cap", s3d.polygon(n=sides, d=w), h=d)
    solid = s3d.at(solid, rx=-90, y=-d/2+advance, z=h/2+lift)
    lip = s3d.at(s3d.tube("raised_rim", d=w-rim, d_in=w-rim*3, h=rim), rx=-90, y=d/2-rim/2+advance, z=h/2+lift)
    s3d.join(solid, lip)
    s3d.material(solid, "plastic", color="#e5e5df", roughness=0.3)
    return s3d.group("cap_group", solid)
