# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_donut_i01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_donut_i01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_donut_i01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def ring():
    part = s3d.at(rounded_ring(), z=0.2)
    return s3d.assembly("ring", part)


def rounded_ring(sole=(30, 0), heel=(38, 2), lower_shoulder=(44, 7), lower_round=(46.3, 12), lower_crest=(46.5, 16), waist=(45.3, 21), upper_crest=(46.4, 26), upper_shoulder=(45.2, 31), crown_outer=(41, 36.5), crown_roll=(35, 40), crown=(29, 41), crown_inner=(22, 38.8), funnel=(16, 34), bore_upper=(12, 27), bore=(10.8, 20), bore_lower=(12.5, 12), underside_inner=(19, 4), underside_roll=(25, 1)):
    profile = s3d.spline([sole, heel, lower_shoulder, lower_round, lower_crest, waist, upper_crest, upper_shoulder, crown_outer, crown_roll, crown, crown_inner, funnel, bore_upper, bore, bore_lower, underside_inner, underside_roll], closed=True)
    solid = s3d.revolve("rounded_ring", profile)
    s3d.material(solid, "rubber", color="#555555")
    return s3d.group("rounded_ring", solid)
