# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_barSoap_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_barSoap_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_barSoap_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def soap():
    bar = s3d.at(soap_bar(), x=0.1327, y=1.465)
    return s3d.assembly("soap", bar)


def soap_bar(w=63.49, d=93.31, h=28.45):
    sections = [s3d.station(z=z, w=sw, d=sd, n=n) for z, sw, sd, n in [(1.4, 42, 75, 3.5), (2, 49, 80, 3.5), (3, 53, 83, 5.3), (6, 59, 88, 5.6), (13, w, d, 6.3), (21, 61, 90, 5.9), (25, 53, 82, 4.4), (27.5, 35, 62, 3.5)]]
    body = s3d.loft("soap_body", *sections)
    s3d.material(body, kind="plastic", color="#eee5c7", roughness=0.42)
    return s3d.group("soap_bar", body)
