# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_r01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_r01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_r01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    steel = s3d.at(blade(), x=-5.5, y=86, z=8.72)
    handle = s3d.at(grip(), x=-2, y=-80.66, z=3.72)
    return s3d.assembly("knife", steel, handle)


def blade(w=47, d=238, h=3, bevel=7):
    p = blade_profile(w=w, d=d, inset=0)
    q = blade_profile(w=w, d=d, inset=bevel)
    ob = s3d.loft("blade", s3d.at(q, z=0), s3d.at(p, z=h/2), s3d.at(blade_profile(w=w, d=d, inset=bevel), z=h))
    s3d.material(ob, "steel", color="#a8adb0")
    return s3d.group("blade_group", ob)


def blade_profile(w, d, inset):
    return s3d.poly([(w/2-4,-d/2), (w/2,30), s3d.spline([(w/2-1,59),(13.5,d/2)]), s3d.spline([(-12.5+inset,47),(-w/2+inset,-95)]), s3d.spline([(-5.5,-105),(1.5,-d/2)] )])


def grip(w=32, d=104, h=13, rounding=1.2):
    p = grip_profile(w=w, d=d)
    core = s3d.at(s3d.extrude("tang", p, h=3), z=(h-3)/2)
    low = s3d.extrude("scale", grip_profile(w=w, d=d), h=(h-2)/2)
    s3d.fillet(low, r=rounding, edges="top bottom")
    high = s3d.at(s3d.copy(low), z=(h+2)/2)
    s3d.material(core, "steel", color="#a8adb0")
    s3d.material(low, "walnut", color="#39271e")
    s3d.material(high, "walnut", color="#39271e")
    return s3d.group("grip_group", core, low, high)


def grip_profile(w, d):
    return s3d.poly([(-2,d/2),(w/2,d/2-2),(w/2-2,-40),s3d.spline([(9,-48),(1,-d/2),(-8,-48),(-w/2,-35),(-10,-20),(-9,7),(-2,d/2)])])