# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_rackable_solid_top_blue_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_rackable_solid_top_blue_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_rackable_solid_top_blue_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    deck = s3d.at(top_deck(), z=136.2)
    centre = s3d.at(central_runner(), z=1)
    edge = s3d.at(edge_supports(), x=424.5, z=1)
    twin = s3d.transform(s3d.copy(edge), mirror="x")
    end = s3d.at(bottom_end_strip(), y=-490, z=1)
    opposite = s3d.at(bottom_opposite_strip(), y=490, z=1)
    middle = s3d.at(bottom_middle_strip(), z=1)
    return s3d.assembly("pallet", deck, centre, edge, twin, end, opposite, middle)


def top_deck(w=1010, d=1208, h=19, r=20):
    deck = s3d.extrude("deck", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.material(deck, "plastic", color="#777b78")
    return s3d.group("top_deck", deck)


def central_runner(w=137, d=1190, h=136, web=82, block_d=209, mid_d=147, pitch=490, r=28, foot_h=22, cap_z=108, cap_w=167, cap_d=228):
    spine = s3d.extrude("web", s3d.rect(w=web, d=d, r=r/2), h=h)
    blocks = []
    for y, depth in [(-pitch, block_d), (0, mid_d), (pitch, block_d)]:
        block = s3d.at(s3d.extrude("block", s3d.rect(w=w, d=depth, r=r), h=cap_z-foot_h/2), z=foot_h/2)
        cap = s3d.at(s3d.extrude("cap", s3d.rect(w=cap_w, d=depth+cap_d-block_d, r=r), h=h-cap_z+1), z=cap_z-1)
        block = s3d.join(block, cap)
        blocks.append(s3d.at(block, y=y))
    spine = s3d.join(spine, blocks)
    s3d.material(spine, "plastic", color="#777b78")
    return s3d.group("central_runner", spine)


def edge_supports(w=141, d=1190, h=136, block_d=209, mid_d=147, pitch=490, r=28, foot_w=123, foot_h=22, cap_z=108, cap_w=165, cap_d=233, foot_offset=9.5):
    foot = s3d.at(s3d.extrude("foot", s3d.rect(w=foot_w, d=d, r=r/2), h=foot_h), x=foot_offset)
    blocks = []
    for y, depth in [(-pitch, block_d), (0, mid_d), (pitch, block_d)]:
        block = s3d.extrude("block", s3d.rect(w=w, d=depth, r=r), h=cap_z)
        cap = s3d.at(s3d.extrude("cap", s3d.rect(w=cap_w, d=depth+cap_d-block_d, r=r), h=h-cap_z+1), x=-3, z=cap_z-1)
        block = s3d.join(block, cap)
        blocks.append(s3d.at(block, y=y))
    foot = s3d.join(foot, blocks)
    s3d.material(foot, "plastic", color="#777b78")
    return s3d.group("edge_supports", foot)


def bottom_end_strip(w=990, d=209, h=22, r=25):
    strip = s3d.extrude("strip", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.material(strip, "plastic", color="#777b78")
    return s3d.group("bottom_end_strip", strip)


def bottom_opposite_strip(w=990, d=209, h=22, r=25):
    strip = s3d.extrude("strip", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.material(strip, "plastic", color="#777b78")
    return s3d.group("bottom_opposite_strip", strip)


def bottom_middle_strip(w=990, d=147, h=22, r=25):
    strip = s3d.extrude("strip", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.material(strip, "plastic", color="#777b78")
    return s3d.group("bottom_middle_strip", strip)
