# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_long_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_long_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_long_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    case = s3d.at(housing(), y=0.45)
    return s3d.assembly("enclosure", case)


def housing(w=207, d=513, h=108, bevel=2, wall=3, groove_pitch=30, groove_w=1.2, groove_depth=1.2):
    profile = s3d.poly([(-w/2, bevel), (-w/2+bevel, 0), (w/2-bevel, 0), (w/2, bevel), (w/2, h-2*bevel), (w/2-bevel, h-bevel), (groove_pitch/2+bevel, h-bevel), (groove_pitch/2, h), (-groove_pitch/2, h), (-w/2+bevel, h-bevel), (-w/2, h-bevel)])
    case = s3d.at(s3d.extrude("housing", profile, h=d), y=d/2, rx=90)
    cavity = s3d.at(s3d.box("interior", w=w-2*wall, d=d+2*wall, h=h-2*wall), z=wall)
    case = s3d.cut(case, cavity)
    channels = s3d.at(s3d.box("top_channel", w=groove_w, d=d-4*wall, h=groove_depth+bevel), on=s3d.grid(nx=2, px=groove_pitch), z=h-groove_depth)
    case = s3d.cut(case, channels)
    s3d.material(case, "aluminium", color="#969895", roughness=0.65)
    panels = s3d.at(end_panels(), z=wall-wall/2)
    return s3d.group("housing_group", case, panels)


def end_panels(w=203, d=511, h=103, t=3):
    panel = s3d.box("end_panel", w=w, d=t, h=h)
    panel = s3d.at(panel, y=(d-t)/2)
    other = s3d.transform(s3d.copy(panel), mirror="y")
    s3d.material(panel, "aluminium", color="#969895", roughness=0.65)
    s3d.material(other, "aluminium", color="#969895", roughness=0.65)
    return s3d.group("end_panels_group", panel, other)
