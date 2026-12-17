# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_cucumber_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_cucumber_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_cucumber_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_body():
    body = s3d.at(oval_body(), z=0.3)
    return s3d.assembly("rounded_body", body)


def oval_body(w=38.33, d=200, h=39.62, tip=0.5):
    sections = [(-d/2, tip), (-98, 16), (-92, 28), (-84, 33), (-71, 35), (-24, 37), (24, 38), (63, 35), (81, 28), (89, 23), (96, 16), (d/2, tip)]
    skin = s3d.loft("smooth_body", *[s3d.station(z=a, w=b, d=b*h/w, x=1+3*(a/(d/2))**3, y=20-7*(max(a,0)/(d/2))**4) for a,b in sections])
    skin = s3d.at(skin, rx=90)
    s3d.material(skin, "plastic", color="#e6e6e6")
    return s3d.group("oval_body", skin)
