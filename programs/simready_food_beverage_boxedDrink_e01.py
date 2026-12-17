# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_boxedDrink_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_boxedDrink_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_boxedDrink_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_block():
    placed = s3d.at(body(), z=0.07)
    return s3d.assembly("rounded_block", placed)


def body(w=41.9, d=47.13, h=105.4, bottom_w=30, bottom_d=35, end_n=8, mid_n=3.5):
    solid = s3d.loft("body", s3d.station(z=0,w=bottom_w,d=bottom_d,n=end_n), s3d.station(z=4,w=36,d=40,n=end_n), s3d.station(z=14,w=40,d=45,n=4.1), s3d.station(z=30,w=w,d=d,n=mid_n), s3d.station(z=75,w=w,d=d,n=mid_n), s3d.station(z=93,w=40,d=46,n=3.7), s3d.station(z=101,w=36,d=42,n=4.9), s3d.station(z=h,w=33,d=39,n=end_n))
    s3d.material(solid, "plastic", color="#e6e6e6")
    return s3d.group("body_group", solid)
