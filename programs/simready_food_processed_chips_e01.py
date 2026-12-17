# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chips_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chips_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chips_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pillow():
    cushion_placed = s3d.at(cushion(), x=-5.3, y=-2, z=0.8)
    return s3d.assembly("pillow", cushion_placed)


def cushion(h=45.6, exponent=3, lean=2, drift=4, lift=0.6, sections=((-90.2,115.7,1.2),(-64,106,10),(-30,94,27),(4,87,43),(33,89,45),(57,97,34),(76,105,11),(90.2,110,1.2))):
    stations = [s3d.station(z=-y, w=w, d=t, x=drift*(y-sections[0][0])/(sections[-1][0]-sections[0][0]), n=exponent) for y,w,t in reversed(sections)]
    body = s3d.loft("padded_fabric", *stations)
    body = s3d.at(body, rx=90, ry=lean, z=h/2+lift)
    s3d.material(body, "fabric", color="#e7e1d5")
    return s3d.group("cushion", body)
