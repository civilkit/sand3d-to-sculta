# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-structure_beam_center_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "structure_beam_center_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/structure_beam_center_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pedestal():
    post = s3d.at(upright(), z=250)
    foot = s3d.at(radial_foot(), x=599.5)
    twin = s3d.transform(s3d.copy(foot), mirror="x")
    front = s3d.at(forward_foot(), y=-599.5)
    rear = s3d.at(rearward_foot(), y=599.5)
    return s3d.assembly("pedestal", post, foot, twin, front, rear)


def upright(w=600, d=270, h=1900, web=70, flange=50, radius=30, rib=50, low=542, high=1243, cap=50, block_h=400, top_h=466):
    post = s3d.box("upright", w=w, d=d, h=h)
    for bottom, top in [(cap, block_h-cap), (block_h, low), (low+rib, high), (high+rib, h-top_h), (h-cap-300, h-cap)]:
        tool = s3d.extrude("recess", s3d.rect(w=w-2*flange, d=top-bottom, r=radius), h=(d-web)/2+1)
        tool = s3d.at(tool, y=-web/2, z=(bottom+top)/2, rx=90)
        other = s3d.transform(s3d.copy(tool), mirror="y")
        post = s3d.cut(post, tool, other)
    s3d.material(post, "painted_metal", color="#777b7d")
    lower = s3d.at(bottom_block(), z=0)
    upper = s3d.at(top_block(), z=h-top_h)
    return s3d.group("upright", post, lower, upper)


def bottom_block(w=270, d=600, h=400, web=100, cap=50, rim=63, inner=35, r=16, lip=17):
    block = s3d.box("bottom_block", w=w, d=d, h=h)
    for side in [-1, 1]:
        for end in [-1, 1]:
            tool = s3d.extrude("block_recess", s3d.rect(w=d/2-rim-inner, d=h-2*cap, r=r), h=(w-web)/2+1)
            tool = s3d.at(tool, x=side*web/2, y=end*(inner+(d/2-rim))/2, z=h/2, rx=90, rz=side*90)
            block = s3d.cut(block, tool)
    s3d.material(block, "painted_metal", color="#777b7d")
    return s3d.group("bottom_block", block)


def top_block(w=270, d=600, h=466, cap=50, pocket_h=300, web=100, rim=63, inner=35, r=16):
    block = s3d.box("top_block", w=w, d=d, h=h)
    for side in [-1, 1]:
        for end in [-1, 1]:
            tool = s3d.extrude("block_recess", s3d.rect(w=d/2-rim-inner, d=pocket_h, r=r), h=(w-web)/2+1)
            tool = s3d.at(tool, x=side*web/2, y=end*(inner+(d/2-rim))/2, z=h-cap-pocket_h/2, rx=90, rz=side*90)
            block = s3d.cut(block, tool)
    s3d.material(block, "painted_metal", color="#777b7d")
    return s3d.group("top_block", block)


def radial_foot(w=550, d=247, h=250, t=26, plate=12, web=14):
    foot = foot_shape(w=w, d=d, h=h, t=t, plate=plate, web=web)
    return s3d.group("radial_foot", foot)


def foot_shape(w, d, h, t, plate, web):
    outline = s3d.poly([(-w/2,0), (w/2,h-plate), (w/2,h), (-w/2,h)])
    foot = s3d.extrude("foot", outline, h=d)
    foot = s3d.at(foot, y=d/2, rx=90)
    opening = s3d.poly([(-w/2+t,t*1.5), (w/2-t*4,h-plate-t), (-w/2+t,h-plate-t)])
    tool = s3d.extrude("triangular_opening", opening, h=d+2)
    tool = s3d.at(tool, y=d/2+1, rx=90)
    foot = s3d.cut(foot, tool)
    s3d.material(foot, "painted_metal", color="#777b7d")
    return foot


def forward_foot(w=247, d=550, h=250, t=26, plate=12, web=14):
    foot = foot_shape(w=d, d=w, h=h, t=t, plate=plate, web=web)
    foot = s3d.at(foot, x=w/2, y=0, rx=90, rz=-90)
    return s3d.group("forward_foot", foot)


def rearward_foot(w=247, d=550, h=250, t=26, plate=12, web=14):
    foot = foot_shape(w=d, d=w, h=h, t=t, plate=plate, web=web)
    foot = s3d.at(foot, x=-w/2, y=0, rx=90, rz=90)
    return s3d.group("rearward_foot", foot)
