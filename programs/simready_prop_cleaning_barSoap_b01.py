# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-prop_cleaning_barSoap_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "prop_cleaning_barSoap_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/prop_cleaning_barSoap_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def soap():
    body = s3d.at(soap_body(), x=0.13, y=1.465)
    return s3d.assembly("soap", body)


def soap_body(w=63.49, d=93.31, h=27.3):
    body = s3d.loft("soap_body",
        s3d.station(z=1.5, w=34, d=68, n=3),
        s3d.station(z=2, w=49, d=80, n=3.5),
        s3d.station(z=3, w=53, d=83, n=5.3),
        s3d.station(z=6, w=59, d=88, n=5.6),
        s3d.station(z=13, w=w, d=d, n=6.3),
        s3d.station(z=21, w=61, d=90, n=5.9),
        s3d.station(z=25, w=53, d=82, n=4.4),
        s3d.station(z=26, w=50, d=78, n=3.5),
        s3d.station(z=h, w=24, d=54, n=2))
    s3d.material(body, kind="plastic", color="#eee9d9", roughness=0.4)
    return s3d.group("soap_body", body)
