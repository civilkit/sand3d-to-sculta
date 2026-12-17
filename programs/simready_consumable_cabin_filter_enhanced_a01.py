# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_cabin_filter_enhanced_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_cabin_filter_enhanced_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_cabin_filter_enhanced_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ribbed_panel():
    base = s3d.at(panel(), x=-1.226, y=0.7114, z=0)
    return s3d.assembly("ribbed_panel", base)


def panel(w=355.8, d=201.4, h=28, pitch=9.46, count=37, t=2):
    rib = corrugation(pitch=pitch, depth=d, height=h, wall=t)
    ribs = s3d.at(rib, on=s3d.grid(nx=count, px=pitch))
    rims = s3d.at(long_rims(), x=0, y=0, z=-0.365)
    ends = s3d.at(end_edges(), x=0, y=0, z=0)
    return s3d.group("panel", ribs, rims, ends)


def corrugation(pitch, depth, height, wall):
    p = s3d.poly([(-pitch/2,1),(-pitch/2,wall*2),(-pitch/3,wall*2),(-wall/2,height),(wall/2,height),(pitch/3,wall*2),(pitch/2,wall*2),(pitch/2,1),(pitch/3-wall/2,1),(wall/2,height-wall*5),(-wall/2,height-wall*5),(-pitch/3+wall/2,1)])
    ob = s3d.extrude("corrugation", p, h=depth)
    ob = s3d.at(ob, rx=90, y=depth/2)
    s3d.material(ob, "aluminium", color="#999b9c")
    return ob


def long_rims(w=355.8, d=207.4, h=31.23, t=2):
    rail = s3d.at(s3d.box("rim", w=w, d=t, h=h), y=(d-t)/2)
    twin = s3d.at(s3d.copy(rail), y=-(d-t)/2)
    s3d.material(rail, "aluminium", color="#999b9c")
    s3d.material(twin, "aluminium", color="#999b9c")
    return s3d.group("long_rims", rail, twin)


def end_edges(w=355.8, d=205.4, h=12, t=2):
    edge = s3d.at(s3d.box("end", w=t, d=d, h=h), x=(w-t)/2)
    twin = s3d.transform(s3d.copy(edge), mirror="x")
    s3d.material(edge, "aluminium", color="#999b9c")
    s3d.material(twin, "aluminium", color="#999b9c")
    return s3d.group("end_edges", edge, twin)
