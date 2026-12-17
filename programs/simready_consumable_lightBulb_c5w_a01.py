# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_lightBulb_c5w_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_lightBulb_c5w_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_lightBulb_c5w_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def roller():
    body = s3d.at(turned_body(), y=-0.2544, z=0.0045)
    return s3d.assembly("roller", body)


def turned_body(radius=4.255, half_body=9.5, shoulder=10.4, neck=10.65, cone_start=14.2, tip_start=16.7, half_length=17.185, end_radius=3.38, collar_radius=4.05, groove_radius=3.15, tip_radius=0.46):
    outline = [(0, -half_length), (tip_radius, -half_length), (tip_radius, -tip_start), (end_radius, -cone_start), (end_radius, -neck), (groove_radius, -neck), (groove_radius, -shoulder), (collar_radius, -shoulder), (collar_radius, -half_body), (radius, -half_body), (radius, half_body), (collar_radius, half_body), (collar_radius, shoulder), (groove_radius, shoulder), (groove_radius, neck), (end_radius, neck), (end_radius, cone_start), (tip_radius, tip_start), (tip_radius, half_length), (0, half_length)]
    turned = s3d.revolve("turned_shell", s3d.poly(outline))
    turned = s3d.at(turned, ry=90, z=radius)
    s3d.material(turned, "steel", color="#858585", roughness=0.45)
    return s3d.group("turned_body", turned)
