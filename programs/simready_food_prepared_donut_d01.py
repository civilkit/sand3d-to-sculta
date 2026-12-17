# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_donut_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_donut_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_donut_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d

def doughnut():
    base = s3d.at(dough_ring(), z=0)
    return s3d.assembly("doughnut", base)

def dough_ring(radius=34.5, minor=17.5, height=35):
    profile = s3d.spline([(radius,0),(radius+minor*0.72,height*0.12),(radius+minor,height*0.5),(radius+minor*0.8,height*0.83),(radius,height),(radius-minor*0.7,height*0.85),(radius-minor,height*0.5),(radius-minor*0.7,height*0.2)], closed=True)
    dough = s3d.revolve("dough", profile)
    s3d.material(dough, "ceramic", color="#b77835")
    icing = s3d.at(icing_cap(), z=0)
    return s3d.group("dough_ring", dough, icing)

def icing_cap(radius=34.5, minor=17.8, height=35.5, edge=20, thickness=1):
    profile = s3d.spline([(radius+minor,edge),(radius+minor*0.8,height*0.83),(radius,height),(radius-minor*0.7,height*0.85),(radius-minor,edge),(radius-minor+thickness,edge),(radius-minor*0.7,height*0.85-thickness),(radius,height-thickness),(radius+minor*0.8,height*0.83-thickness),(radius+minor-thickness,edge)], closed=True)
    cap = s3d.revolve("icing", profile)
    s3d.material(cap, "glossy_plastic", color="#613321", roughness=0.3)
    return s3d.group("icing_cap", cap)
