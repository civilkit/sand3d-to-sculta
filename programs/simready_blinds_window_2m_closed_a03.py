# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blinds_window_2m_closed_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blinds_window_2m_closed_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blinds_window_2m_closed_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def blind():
    """The whole blind: its base and the parts on it, in the world, in millimetres."""
    top_rail_placed = s3d.at(top_rail(), x=1.6, y=-0.8, z=2508)
    slat_field_placed = s3d.at(slat_field(), y=-1, z=82)
    return s3d.assembly("blind", top_rail_placed, slat_field_placed)


def top_rail(w=59.5, d=1889, h=60):
    """A full-width horizontal head rail along Y, with a softly rounded rectangular section. It projects beyond the thin slatted field in X and slightly at both ends."""
    return s3d.group("top_rail_group", s3d.box("top_rail", w, d, h))


def slat_field(w=28, d=1883, h=2428):
    """A dense stack of separate horizontal blades spanning Y, repeated evenly up Z with narrow gaps. Each blade has a shallow curved or inclined section through X and Z."""
    solid = s3d.box("slat_field", w, d, h)
    bottom_rail_placed = s3d.at(bottom_rail(), x=1, z=-82)
    ladder_strips_placed = ladder_strips()
    return s3d.group("slat_field_group", solid, bottom_rail_placed, ladder_strips_placed)


def bottom_rail(w=55, d=1884, h=94):
    """A thicker full-width bottom rail along Y, with rounded edges and a deeper vertical section than the head rail."""
    return s3d.group("bottom_rail_group", s3d.box("bottom_rail", w, d, h))


def ladder_strips(w=29, d=1098, h=2428):
    """Two narrow vertical ladder strips at Y approximately -537 and 535, running between the rails. Thin bands follow the front and back of the blades and connect across their depth."""
    return s3d.group("ladder_strips_group", s3d.box("ladder_strips", w, d, h))
