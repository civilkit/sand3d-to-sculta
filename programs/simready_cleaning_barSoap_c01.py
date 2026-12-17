# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_barSoap_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_barSoap_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_barSoap_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def soap():
    part = s3d.at(soap_body(), y=0.332, z=0.1)
    return s3d.assembly("soap", part)


def soap_body(w=53.68, d=93.96, thickness=25, rise=10, exponent=8):
    sections = []
    for u in [-0.999, -0.98, -0.94, -0.85, -0.7, -0.5, 0, 0.5, 0.7, 0.85, 0.94, 0.98, 0.999]:
        width = w * math.sqrt(1-u*u)
        height = thickness - 5 * abs(u)**12
        center = thickness/2 + rise*u*u
        sections.append(s3d.station(z=u*d/2, w=width, d=height, y=center, n=exponent))
    solid = s3d.loft("soap_body", *sections)
    solid = s3d.at(solid, rx=90)
    s3d.material(solid, "plastic", color="#e9d8ad", roughness=0.6)
    return s3d.group("soap_body_group", solid)