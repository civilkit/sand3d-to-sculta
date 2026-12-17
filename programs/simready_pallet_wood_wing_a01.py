# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_wood_wing_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_wood_wing_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_wood_wing_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet():
    core = s3d.at(center_stringer(), z=19)
    side = s3d.at(outer_stringer(), x=447, z=19)
    twin = s3d.transform(s3d.copy(side), mirror="x")
    deck = s3d.at(top_deck(), z=99)
    bottom = s3d.at(bottom_boards(), z=0)
    return s3d.assembly("pallet", core, side, twin, deck, bottom)


def center_stringer(w=35, d=1188, h=82):
    beam = s3d.box("center_stringer", w=w, d=d, h=h)
    s3d.material(beam, "pine", color="#a38b68")
    return s3d.group("center_stringer", beam)


def outer_stringer(w=35, d=1188, h=82):
    beam = s3d.box("outer_stringer", w=w, d=d, h=h)
    s3d.material(beam, "pine", color="#a38b68")
    return s3d.group("outer_stringer", beam)


def top_deck(w=992, h=21, narrow=76, pitch=163.5, middle=-2.5, end_front=-535, front_width=120, end_back=540, back_width=108):
    strips = s3d.at(s3d.box("deck_strip", w=w, d=narrow, h=h), on=s3d.grid(nx=1, ny=5, py=pitch), y=middle)
    front = s3d.at(s3d.box("front_deck", w=w, d=front_width, h=h), y=end_front)
    back = s3d.at(s3d.box("back_deck", w=w, d=back_width, h=h), y=end_back)
    s3d.material(strips, "pine", color="#b69c76")
    s3d.material(front, "pine", color="#b69c76")
    s3d.material(back, "pine", color="#b69c76")
    return s3d.group("top_deck", strips, front, back)


def bottom_boards(w=994, h=21, narrow=76, pitch=163.5, middle=-2.5, end_front=-543, end_back=543, end_width=108):
    strips = s3d.at(s3d.box("bottom_strip", w=w, d=narrow, h=h), on=s3d.grid(nx=1, ny=3, py=pitch), y=middle)
    front = s3d.at(s3d.box("front_bottom", w=w, d=end_width, h=h), y=end_front)
    back = s3d.at(s3d.box("back_bottom", w=w, d=end_width, h=h), y=end_back)
    s3d.material(strips, "pine", color="#a38b68")
    s3d.material(front, "pine", color="#a38b68")
    s3d.material(back, "pine", color="#a38b68")
    return s3d.group("bottom_boards", strips, front, back)
