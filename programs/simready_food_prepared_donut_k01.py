# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_donut_k01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_donut_k01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_donut_k01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d
import math


def doughnut():
    dough = s3d.at(dough_ring(), z=0.25)
    return s3d.assembly("doughnut", dough)


def dough_ring(radius=35.5, half_width=16.7, half_height=16.8):
    r = radius
    a = half_width
    b = half_height
    diagonal = 0.71
    # Eight cardinal and diagonal samples of the elliptical radial section.
    radial_section = [(r+a,b),(r+a*diagonal,b+b*diagonal),(r,2*b),(r-a*diagonal,b+b*diagonal),(r-a,b),(r-a*diagonal,b-b*diagonal),(r,0),(r+a*diagonal,b-b*diagonal)]
    dough = s3d.revolve("baked_dough", s3d.spline(radial_section, closed=True))
    s3d.material(dough, "plastic", color="#bd793c", roughness=0.8)
    glaze = s3d.at(icing(), z=0)
    return s3d.group("dough_ring", dough, glaze)


def icing(radius=35.5, half_width=17, top=34.5, edge=23, scallop_d=64, scallop_z=-39):
    r = radius
    a = half_width
    # Radial outline of a close-fitting glaze, returning through the buried underside.
    cap_section = [(r+a,edge),(r+a*0.88,edge+(top-edge)*0.52),(r+a*0.5,top-1),(r,top),(r-a*0.5,top-1),(r-a*0.88,edge+(top-edge)*0.52),(r-a,edge),(r-a*0.8,edge-2),(r,top-3),(r+a*0.8,edge-2)]
    glaze = s3d.revolve("icing_cap", s3d.spline(cap_section, closed=True))
    scallops = s3d.at(s3d.sphere("broad_shallow_hem_scallop", d=scallop_d), on=s3d.ring(n=7, r=r+a, start=12), z=scallop_z)
    glaze = s3d.cut(glaze, scallops)
    s3d.material(glaze, "glossy_plastic", color="#eea1bc", roughness=0.38)
    return s3d.group("icing", glaze)
