# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_canned_soup_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_canned_soup_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_canned_soup_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def canister():
    body = s3d.at(cylindrical_body(), z=0)
    lid = s3d.at(inset_top(), z=108.6)
    return s3d.assembly("canister", body, lid)


def cylindrical_body(d=87.2, h=113.1, t=1, floor=2.8, lip=1.5):
    body = s3d.revolve("can_wall", s3d.poly([(0,0),(d/2-lip,0),(d/2,lip),(d/2,h),(d/2-t,h),(d/2-t,floor),(0,floor)]))
    s3d.material(body, kind="aluminium", color="#dedede")
    return s3d.group("cylindrical_body_group", body)


def inset_top(d=85.6, h=1.2):
    plate = s3d.cylinder("lid", d=d, h=h)
    s3d.material(plate, kind="aluminium", color="#dedede")
    tab = s3d.at(folded_tab(), x=-10, z=h-0.3)
    return s3d.group("inset_top_group", plate, tab)


def folded_tab(w=38, d=24, h=1.2):
    tab = s3d.extrude("folded_metal", s3d.poly([(-w/2,-d/4),(-w/2,d/4),(w/6,d/2),(w/2,0),(w/6,-d/2)]), h=h)
    s3d.material(tab, kind="aluminium", color="#dedede")
    return s3d.group("folded_tab_group", tab)
