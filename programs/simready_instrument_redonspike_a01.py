# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-instrument_redonspike_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "instrument_redonspike_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/instrument_redonspike_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bent_rod():
    rod = s3d.at(tapered_rod(), x=0, y=0, z=0.0095)
    return s3d.assembly("bent_rod", rod)


def tapered_rod(diameter=2.943, tip=0.06, height=1.4715):
    sections = []
    for x, y, size in [(-101.6, 4.6, tip), (-94, 2.6, 1.5), (-85, -0.4, diameter), (-65, -7.2, diameter), (-48, -13, diameter), (-44, -14.1, diameter), (-40, -14.3, diameter), (-36, -14, diameter), (-16, -12.25, diameter), (20, -9.11, diameter), (58, -5.8, diameter), (89, -3.1, diameter), (100.28, -2.1, tip)]:
        sections.append(s3d.station(z=x, y=y, w=size, d=size))
    rod = s3d.loft("rod", *sections)
    rod = s3d.at(rod, ry=90, z=height)
    s3d.material(rod, "steel", color="#e6e6e6")
    return s3d.group("tapered_rod", rod)
