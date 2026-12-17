# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_barSoap_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_barSoap_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_barSoap_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def soap():
    body = s3d.at(soap_body(), x=0.2, y=-0.5, z=0.1)
    return s3d.assembly("soap", body)


def soap_body(w=44.9, d=94.8, h=23, n=2.1):
    sections = []
    for pos, width, thick, drift, height in [(-47.4, 1, 1, 0, 13), (-45, 26, 11, 0, 12), (-40, 40, 19, 0.5, 11), (-30, 44, 22, 0, 11.5), (0, 44, 21, 0, 12), (30, 44, 21, 0, 11), (40, 39, 18, -2.5, 11), (45, 24, 10, -6, 13), (47.4, 1, 1, -7, 14)]:
        sections.append(s3d.station(z=-pos, w=width, d=thick, x=drift, y=height, n=n))
    solid = s3d.loft("smooth_soap", *reversed(sections))
    solid = s3d.at(solid, rx=90)
    s3d.material(solid, "plastic", color="#e6e6df", roughness=0.6)
    return s3d.group("soap_body", solid)
