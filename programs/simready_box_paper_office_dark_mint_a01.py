# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_paper_office_dark_mint_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_paper_office_dark_mint_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_paper_office_dark_mint_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def storage_box():
    """The whole storage_box: its base and the parts on it, in the world, in millimetres."""
    box_body_placed = box_body()
    lid_placed = s3d.at(lid(), z=193.3)
    return s3d.assembly("storage_box", box_body_placed, lid_placed)


def box_body(w=210, d=303, h=234):
    """Plain upright rectangular container with flat walls, a closed bottom, and an open top beneath the lid. Shallow horizontal rounded-end grip recesses sit high and centered on the narrow end faces."""
    return s3d.group("box_body_group", s3d.box("box_body", w, d, h))


def lid(w=212.6, d=306.6, h=48):
    """Broad flat rectangular lid with a thin top and a short downward perimeter lip, projecting slightly beyond all four body walls."""
    return s3d.group("lid_group", s3d.box("lid", w, d, h))
