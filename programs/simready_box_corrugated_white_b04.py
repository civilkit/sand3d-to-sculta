# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_corrugated_white_b04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_corrugated_white_b04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_corrugated_white_b04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carton():
    """The whole carton: its base and the parts on it, in the world, in millimetres."""
    carton_body_placed = carton_body()
    top_flap_placed = s3d.at(top_flap(), x=45.6, z=178.4)
    top_flap_image = s3d.transform(s3d.copy(top_flap_placed), mirror="x")
    return s3d.assembly("carton", carton_body_placed, top_flap_placed, top_flap_image)


def carton_body(w=182, d=182, h=178.6):
    """Nearly cubic cardboard carton with straight upright walls, crisp corners, and a flat bottom. Shallow horizontal creases run around the walls just beneath the top edges."""
    return s3d.group("carton_body_group", s3d.box("carton_body", w, d, h))


def top_flap(w=90.7, d=182, h=2.2):
    """Flat rectangular cardboard flap covering half the square top, flush with the outer walls. Its long inner edge runs along Y, leaving a narrow straight central join between the paired flaps."""
    return s3d.group("top_flap_group", s3d.box("top_flap", w, d, h))
