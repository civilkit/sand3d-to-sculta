# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-prop_cleaning_barSoap_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "prop_cleaning_barSoap_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/prop_cleaning_barSoap_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def soap():
    bar = s3d.at(soap_bar(), y=0.332, z=0.105)
    return s3d.assembly("soap", bar)


def soap_bar(w=53.68, d=93.96, h=33.55, thickness=25, exponent=8):
    sections = []
    samples = [(0, w, 0, thickness), (19, 49, 1.5, 25), (32, 39, 4.5, 26), (39, 29, 7, 26), (43, 21, 9, 24), (46, 14, 11, 21), (d / 2, 1, 15, 13)]
    for direction in [-1, 1]:
        rows = list(reversed(samples[1:])) if direction < 0 else samples
        for along, width, bottom, height in rows:
            sections.append(s3d.station(z=direction * along, w=width, d=height, y=bottom + height / 2, n=exponent))
    solid = s3d.loft("soap_bar", *sections)
    solid = s3d.at(solid, rx=90)
    s3d.material(solid, "plastic", color="#e6d9b2", roughness=0.65)
    return s3d.group("soap_bar_group", solid)