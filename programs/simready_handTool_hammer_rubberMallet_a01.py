# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_hammer_rubberMallet_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_hammer_rubberMallet_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_hammer_rubberMallet_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def mallet():
    head_placed = s3d.at(head(), x=-68.55, y=100.6)
    handle_placed = s3d.at(handle(), x=-68.55, y=-97.5, z=18)
    return s3d.assembly("mallet", head_placed, handle_placed)


def head(w=131.1, d=71, h=71, end_d=63):
    solid = s3d.loft("head", s3d.station(z=0, w=end_d, d=end_d), s3d.station(z=w/4, w=68, d=68), s3d.station(z=w/2, w=d, d=h), s3d.station(z=w*3/4, w=68, d=68), s3d.station(z=w, w=end_d, d=end_d))
    solid = s3d.at(solid, x=-w/2, z=h/2, ry=90)
    s3d.material(solid, "rubber", color="#303033")
    return s3d.group("head_group", solid)


def handle(w=45, d=321.1, h=35, root_w=31, root_d=21):
    solid = s3d.loft("handle", s3d.station(z=-h/5, w=root_w, d=root_d), s3d.station(z=0, w=root_w, d=root_d), s3d.station(z=40, w=27, d=19), s3d.station(z=100, w=27, d=20), s3d.station(z=145, w=29, d=22), s3d.station(z=185, w=31, d=26), s3d.station(z=230, w=34, d=26), s3d.station(z=270, w=37, d=28), s3d.station(z=295, w=41, d=31), s3d.station(z=d, w=w, d=h))
    solid = s3d.at(solid, y=d/2, z=h/2, rx=90)
    s3d.material(solid, "rubber", color="#353538")
    return s3d.group("handle_group", solid)
