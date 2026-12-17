# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_white_c04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_white_c04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_white_c04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def crate():
    body = s3d.at(crate_body(), z=0)
    rails = s3d.at(perimeter_rails(), z=10)
    posts = s3d.at(corner_posts(), x=283, z=9)
    posts_image = s3d.transform(s3d.copy(posts), mirror="x")
    ribs = s3d.at(bay_dividers(), x=92, z=17)
    ribs_image = s3d.transform(s3d.copy(ribs), mirror="x")
    return s3d.assembly("crate", body, rails, posts, posts_image, ribs, ribs_image)


def crate_body(w=574, d=372, h=422, rim_w=578, rim_d=378, rim_h=6.9, t=2):
    body = s3d.extrude("closed_body", s3d.rect(w=w, d=d, r=t), h=h)
    rim = s3d.extrude("lid_edge", s3d.rect(w=rim_w, d=rim_d, r=t), h=rim_h)
    rim = s3d.cut(rim, s3d.extrude("rim_inside", s3d.rect(w=rim_w-t*2, d=rim_d-t*2, r=t), h=rim_h*2))
    rim = s3d.at(rim, z=h-t)
    s3d.material(body, "plastic", color="#55585a")
    s3d.material(rim, "plastic", color="#55585a")
    return s3d.group("crate_body", body, rim)


def perimeter_rails(w=600, d=400, h=414, t=2, inset=16, bottom=33, upper=350, pitch=34, cap=410):
    rail = s3d.extrude("wrap_rail", s3d.rect(w=w, d=d, r=inset), h=t)
    tool = s3d.extrude("rail_inside", s3d.rect(w=w-inset*2, d=d-inset*2, r=t), h=t*2)
    rail = s3d.cut(rail, tool)
    s3d.material(rail, "plastic", color="#55585a")
    rails = [rail]
    for level in (bottom, upper, upper+pitch, cap):
        rails.append(s3d.at(s3d.copy(rail), z=level))
    return s3d.group("perimeter_rails", *rails)


def corner_posts(w=34, d=400, h=414, rib_x=-29, side_y=155, side_x=4, depth=14, root=8, tip=2, panel_y=186, block_h=16):
    rib = s3d.extrude("corner_face_rib", s3d.poly([(-root/2,0),(root/2,0),(tip/2,depth),(-tip/2,depth)]), h=h)
    a = s3d.at(rib, x=rib_x, y=panel_y)
    b = s3d.transform(s3d.copy(a), mirror="y")
    end = s3d.extrude("end_rib", s3d.poly([(0,-root/2),(depth,-tip/2),(depth,tip/2),(0,root/2)]), h=h)
    c = s3d.at(end, x=side_x, y=side_y)
    e = s3d.transform(s3d.copy(c), mirror="y")
    diagonal = s3d.at(s3d.box("corner_spine", w=tip, d=depth, h=h), x=3, y=189, rz=-45)
    image = s3d.transform(s3d.copy(diagonal), mirror="y")
    for ob in (a,b,c,e,diagonal,image):
        s3d.material(ob, "plastic", color="#55585a")
    return s3d.group("corner_posts", a,b,c,e,diagonal,image)


def bay_dividers(w=8, d=400, h=398, depth=14, tip=2, panel_y=186):
    rib = s3d.extrude("bay_rib", s3d.poly([(-w/2,0),(w/2,0),(tip/2,depth),(-tip/2,depth)]), h=h)
    rib = s3d.at(rib, y=panel_y)
    other = s3d.transform(s3d.copy(rib), mirror="y")
    s3d.material(rib, "plastic", color="#55585a")
    s3d.material(other, "plastic", color="#55585a")
    return s3d.group("bay_dividers", rib, other)
