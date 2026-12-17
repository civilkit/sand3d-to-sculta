# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bar_j01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bar_j01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bar_j01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def packet():
    placed = s3d.at(pillow_packet(), x=-0.715, y=0.5921, z=0.24)
    return s3d.assembly("packet", placed)


def pillow_packet(w=77.47, d=26.67, h=198.4, seal=1.2):
    sections = [
        s3d.station(z=0, w=w, d=seal, y=-seal, n=2),
        s3d.station(z=7, w=76, d=2, y=-seal, n=2),
        s3d.station(z=19, w=76, d=10, y=-seal, n=2),
        s3d.station(z=30, w=72, d=20, n=2.4),
        s3d.station(z=53, w=68, d=25, n=3.2),
        s3d.station(z=h/2, w=68, d=d, n=3.2),
        s3d.station(z=147, w=69, d=26, n=3.2),
        s3d.station(z=167, w=72, d=22, y=-seal, n=3.2),
        s3d.station(z=175, w=76, d=16, y=-seal, n=2.4),
        s3d.station(z=182, w=w, d=8, y=-seal, n=2),
        s3d.station(z=191, w=w, d=seal, y=-seal, n=2),
        s3d.station(z=h, w=w, d=seal, y=-seal, n=2)]
    skin = s3d.loft("wrapper", *sections)
    s3d.material(skin, "plastic", color="#c9b679", roughness=0.45)
    return s3d.group("pillow_packet", skin)
