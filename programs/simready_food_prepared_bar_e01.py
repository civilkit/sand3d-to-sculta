# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bar_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bar_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bar_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def packet():
    body = s3d.at(pillow_packet(), x=-2.2, y=-0.4)
    return s3d.assembly("packet", body)


def pillow_packet(w=59.4, d=199.3, h=34.9, n=1.8, seal=1.2):
    sections = []
    for y, width, thick, center in [(-d/2,w,seal,16.5),(-86,58,seal,17.5),(-78,54,14,17),(-60,47,27,16),(-44,46,31,16),(9,46,34,17),(57,48,29,17),(74,53,19,18),(87,w,seal,19),(d/2,w,seal,19)]:
        sections.append(s3d.station(z=y, w=width, d=thick, y=h/2-center, n=n))
    skin = s3d.loft("packet_skin", *sections)
    skin = s3d.at(skin, rx=-90, z=h/2)
    s3d.material(skin, "plastic", color="#c8bfa7", roughness=0.48)
    return s3d.group("pillow_packet", skin)