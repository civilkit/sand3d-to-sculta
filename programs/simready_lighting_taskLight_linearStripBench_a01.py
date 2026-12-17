# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-lighting_taskLight_linearStripBench_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "lighting_taskLight_linearStripBench_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/lighting_taskLight_linearStripBench_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def flat_bar():
    """The whole flat_bar: its base and the parts on it, in the world, in millimetres."""
    extruded_bar_placed = extruded_bar()
    return s3d.assembly("flat_bar", extruded_bar_placed)


def extruded_bar(w=56, d=750, h=14):
    """A long, narrow bar running along Y, with a flat broad top, softly rounded longitudinal edges, and square-cut ends. Small round openings form a row across the short end faces."""
    return s3d.group("extruded_bar_group", s3d.box("extruded_bar", w, d, h))
