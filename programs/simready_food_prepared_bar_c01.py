# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bar_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bar_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bar_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def packet():
    part = s3d.at(pillow_packet(), x=-0.8942, y=0.796, z=0.22)
    return s3d.assembly("packet", part)


def pillow_packet(w=77.48, d=26.64, h=189.2, seal=1, band=9, shoulder=35, body_w=68):
    sections = [
        s3d.station(z=0, w=w, d=seal, y=-seal, n=2),
        s3d.station(z=band, w=w, d=seal, y=-seal, n=2),
        s3d.station(z=20, w=75, d=12, y=-seal, n=2.3),
        s3d.station(z=shoulder, w=70, d=23, n=2.6),
        s3d.station(z=65, w=body_w, d=d, n=3.3),
        s3d.station(z=140, w=body_w, d=d, n=3.3),
        s3d.station(z=h-shoulder, w=73, d=23, y=-seal, n=2.6),
        s3d.station(z=h-20, w=w, d=12, y=-seal, n=2.3),
        s3d.station(z=h-band, w=w, d=seal, y=-seal, n=2),
        s3d.station(z=h, w=w, d=seal, y=-seal, n=2)]
    body = s3d.loft("sealed_packet", *sections)
    s3d.material(body, "plastic", color="#d8bd35", roughness=0.45)
    return s3d.group("pillow_packet", body)
