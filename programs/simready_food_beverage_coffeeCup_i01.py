# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_beverage_coffeeCup_i01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_beverage_coffeeCup_i01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_beverage_coffeeCup_i01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tumbler():
    body = s3d.at(tapered_body(), x=1.35, y=0.07, z=0)
    return s3d.assembly("tumbler", body)


def tapered_body(bottom_d=66, top_d=88, h=136, wall=1, base_h=2, band_h=6, band_step=0.3):
    r = bottom_d / 2
    rt = top_d / 2
    rb = r + (rt-r)*(band_h-base_h)/(h-base_h)
    body = s3d.revolve("body", s3d.poly(pts=[(r-base_h,0),(r-wall,wall/2),(r,base_h),(rb,band_h),(rb-band_step,band_h),(rt,h),(rt-wall,h),(r-wall,base_h),(0,base_h),(0,0)]))
    s3d.material(body, kind="plastic", color="#42484b")
    lid = s3d.at(inset_lid(), z=h-band_h)
    return s3d.group("tapered_body", body, lid)


def inset_lid(d=93.8, h=17.6, wall=1.2, ledge_h=4, inset=3.5, disk_h=8):
    r=d/2
    lid = s3d.revolve("lid", s3d.poly(pts=[(0,disk_h),(r-inset,disk_h),(r-inset,ledge_h),(r-wall,ledge_h),(r,0),(r,ledge_h),(r-wall,ledge_h+wall),(r-wall,h-wall),(r-2*wall,h),(r-inset,h),(r-inset,disk_h+ledge_h),(0,disk_h+ledge_h)]))
    s3d.material(lid, kind="plastic", color="#42484b")
    return s3d.group("inset_lid", lid)
