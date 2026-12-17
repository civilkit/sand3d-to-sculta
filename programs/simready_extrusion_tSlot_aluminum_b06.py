# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-extrusion_tSlot_aluminum_b06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "extrusion_tSlot_aluminum_b06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/extrusion_tSlot_aluminum_b06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ribbed_extrusion():
    profile = s3d.at(channel_profile(), y=6)
    return s3d.assembly("ribbed_extrusion", profile)


def channel_profile(w=796, d=6754, h=353, shoulder=202, upper_w=600, cell_pitch=199, cell_w=124, cell_h=180, cell_z=103, crown_pitch=150, crown_w=90, crown_h=76, crown_z=278, small_w=55, small_h=65, small_z=172, groove_w=60, groove_h=48, groove_z=102, lip=10):
    base = s3d.box("lower_profile", w=w, d=d, h=shoulder)
    crown = s3d.at(s3d.box("upper_profile", w=upper_w, d=d, h=h-shoulder+lip), z=shoulder-lip)
    s3d.join(base, crown)
    cell = profile_tool("bottom_cell", w=cell_w, h=cell_h, length=d+lip)
    cells = s3d.at(cell, on=s3d.grid(nx=2, px=cell_pitch*2), z=cell_z)
    s3d.cut(base, cells)
    crown_cell = profile_tool("crown_cell", w=crown_w, h=crown_h, length=d+lip)
    crowns = s3d.at(crown_cell, on=s3d.grid(nx=3, px=crown_pitch), z=crown_z)
    s3d.cut(base, crowns)
    web_cell = profile_tool("web_cell", w=small_w, h=small_h, length=d+lip)
    webs = s3d.at(web_cell, on=s3d.grid(nx=4, px=cell_pitch), z=small_z)
    s3d.cut(base, webs)
    middle = profile_tool("middle_cell", w=cell_w, h=groove_h, length=d+lip)
    s3d.cut(base, s3d.at(middle, z=groove_z))
    notch = profile_tool("bottom_channel", w=groove_w, h=cell_h-groove_z, length=d+lip)
    notches = s3d.at(notch, on=s3d.grid(nx=4, px=cell_pitch), z=0)
    s3d.cut(base, notches)
    edge = profile_tool("edge_channel", w=groove_w+lip, h=groove_h, length=d+lip)
    edges = s3d.at(edge, on=s3d.grid(nx=2, px=w), z=groove_z)
    s3d.cut(base, edges)
    upper_edge = profile_tool("upper_edge_channel", w=groove_w+lip, h=crown_h, length=d+lip)
    upper_edges = s3d.at(upper_edge, on=s3d.grid(nx=2, px=upper_w), z=crown_z)
    s3d.cut(base, upper_edges)
    s3d.material(base, kind="aluminium", color="#999999")
    return s3d.group("channel_profile", base)


def profile_tool(name, w, h, length):
    tool = s3d.extrude(name, s3d.ellipse(w=w, d=h), h=length, both=True)
    return s3d.at(tool, rx=90)
