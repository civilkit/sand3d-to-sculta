# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-digitalSystem_displayPanel_wall_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "digitalSystem_displayPanel_wall_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/digitalSystem_displayPanel_wall_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def display():
    """The whole display: its base and the parts on it, in the world, in millimetres."""
    panel_placed = s3d.at(panel(), x=250.3, y=-34, z=56.4)
    rear_border_placed = s3d.at(rear_border(), x=250.3, y=-6.5, z=134)
    lower_housing_placed = s3d.at(lower_housing(), x=250.3, y=20, z=269)
    side_handle_placed = s3d.at(side_handle(), x=-1057, y=24, z=1046)
    side_handle_image = s3d.transform(s3d.copy(side_handle_placed), mirror="x", x=500.6)
    return s3d.assembly("display", panel_placed, rear_border_placed, lower_housing_placed, side_handle_placed, side_handle_image)


def panel(w=2838, d=31, h=1633):
    """A wide rectangular display panel in the XZ plane with square corners and a thin depth along Y. Its uninterrupted viewing face faces negative Y."""
    return s3d.group("panel_group", s3d.box("panel", w, d, h))


def rear_border(w=2691, d=25, h=1478):
    """A slim rectangular perimeter rim surrounding a broad, nearly flat rear surface, projecting toward positive Y."""
    return s3d.group("rear_border_group", s3d.box("rear_border", w, d, h))


def lower_housing(w=2300, d=78, h=654):
    """A broad shallow enclosure across the lower rear, with sloped shoulders transitioning from its wide base to its raised rear face."""
    solid = s3d.box("lower_housing", w, d, h)
    electronics_cover_placed = s3d.at(electronics_cover(), x=0.7, y=60, z=53.5)
    mounting_tab_placed = s3d.at(mounting_tab(), x=-24.3, y=45, z=450.5)
    mounting_tab_image = s3d.transform(s3d.copy(mounting_tab_placed), mirror="x")
    return s3d.group("lower_housing_group", solid, electronics_cover_placed, mounting_tab_placed, mounting_tab_image)


def electronics_cover(w=1374, d=59.7, h=405):
    """A smaller rectangular raised cover on the enclosure, with shallow bevelled shoulders and a flat rear face."""
    return s3d.group("electronics_cover_group", s3d.box("electronics_cover", w, d, h))


def mounting_tab(w=16, d=30, h=205):
    """A narrow vertical projecting tab above the smaller cover, with a stepped attachment foot."""
    return s3d.group("mounting_tab_group", s3d.box("mounting_tab", w, d, h))


def side_handle(w=30, d=51, h=200):
    """A slender vertical rear handle near the side edge, with two short projecting feet and a raised connecting grip."""
    return s3d.group("side_handle_group", s3d.box("side_handle", w, d, h))
