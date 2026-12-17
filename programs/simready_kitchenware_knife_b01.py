# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cleaver():
    blade_placed = s3d.at(blade(), x=-6.8, y=45.4, z=15.3)
    handle_placed = s3d.at(handle(), x=8.6, y=-101.1, z=0.6)
    return s3d.assembly("cleaver", blade_placed, handle_placed)


def blade(h=5, bevel=32, cx=-6.8, cy=45.4):
    profiles = []
    for z, inset in [(0, bevel), (h/2, 0), (h, bevel)]:
        profile = blade_outline(inset=inset, cx=cx, cy=cy)
        profiles.append(s3d.at(profile, z=z))
    solid = s3d.loft("blade", *profiles)
    s3d.material(solid, "steel", color="#a5a8ac")
    return s3d.group("blade_group", solid)


def blade_outline(inset=0, cx=-6.8, cy=45.4):
    return s3d.poly([(-77+inset-cx,-16-cy), (28-cx,-38-cy), (64-cx,124-cy), s3d.spline([(35-cx,128-cy),(-13-cx,127-cy),(-47+inset-cx,121+inset/5-cy)]), (-77+inset-cx,-16-cy)])


def handle(diameter=34.1, length=130, rounding=3, tilt=-12):
    solid = s3d.cylinder("grip", d=diameter, h=length)
    solid = s3d.fillet(solid, r=rounding, edges="top bottom")
    solid = s3d.at(solid, x=13.6, y=63.6, z=diameter/2, rx=90, rz=tilt)
    s3d.material(solid, "rubber", color="#303034")
    hanging_loop_placed = s3d.at(hanging_loop(), x=-15.6, y=-71.7, z=13.8)
    return s3d.group("handle_group", solid, hanging_loop_placed)


def hanging_loop(w=13, d=16, h=7, wire_d=3):
    path = s3d.spline([(-w/2,d/2,h/2),(-w/2,-d/4,h/2),(-w/4,-d/2,h/2),(w/4,-d/2,h/2),(w/2,d/2,h/2)])
    solid = s3d.wire("loop", path=path, d=wire_d)
    s3d.material(solid, "steel", color="#8b8e92")
    return s3d.group("hanging_loop_group", solid)