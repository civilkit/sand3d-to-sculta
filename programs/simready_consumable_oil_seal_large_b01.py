# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_oil_seal_large_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_oil_seal_large_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_oil_seal_large_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def seal_ring():
    body = s3d.at(annular_body(), x=0, y=0, z=0)
    return s3d.assembly("seal_ring", body)


def annular_body(radius=44.045, h=6.857):
    profile = s3d.poly([(32,h), (30,4), (31,2), (33,1), (33,0), (38,0), (38,4), (42,4), (41,1), (radius,1), (radius,5.8), (42,h), (38,h), (37,5), (36,5), (35,h)])
    body = s3d.revolve("seal", profile)
    s3d.material(body, kind="rubber", color="#393b3a")
    return s3d.group("annular_body", body)
