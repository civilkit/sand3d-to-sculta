# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_bearing_ball_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_bearing_ball_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_bearing_ball_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def flanged_bearing():
    housing = s3d.at(outer_race(), z=0.022)
    core = s3d.at(inner_race(), z=0.022)
    balls = s3d.at(rolling_elements(), z=2)
    return s3d.assembly("flanged_bearing", housing, core, balls)


def outer_race(radius=18.94, base_r=15.5, inside_r=14.05, h=7.2, shoulder=2.3, flare=5.9, lip=0.25):
    profile = [(inside_r,0),(base_r,0),(base_r,shoulder),(radius,flare),(radius,h),(inside_r,h),(inside_r,h-lip),(inside_r-lip,h-lip),(inside_r-lip,lip),(inside_r,lip)]
    body = s3d.revolve("flanged_outer_race", profile)
    s3d.material(body, "steel", color="#929496", roughness=0.34)
    return s3d.group("outer_race", body)


def inner_race(bore=8.5, radius=11.5, h=7.616, groove_r=9.6, groove_w=0.7, groove_depth=0.6, relief=0.5, edge=0.18, bore_top=7, upper_step=5.3):
    profile = [(bore,0),(radius,0),(radius,edge),(radius-relief,edge),(radius-relief,upper_step),(radius,upper_step),(radius,h-edge),(radius-edge,h),(groove_r+groove_w/2,h),(groove_r+groove_w/2,h-groove_depth),(groove_r-groove_w/2,h-groove_depth),(groove_r-groove_w/2,bore_top),(bore+edge,bore_top),(bore,bore_top-edge)]
    body = s3d.revolve("inner_race", profile)
    s3d.material(body, "steel", color="#929496", roughness=0.3)
    return s3d.group("inner_race", body)


def rolling_elements(ball_d=3.5, pitch_r=12.6, count=13, shield_outer=13.4, shield_inner=11.9, shield_z=3.2, shield_t=1, lower_outer=14, lower_inner=11.2, lower_z=-1.5):
    ball = s3d.sphere("ball", d=ball_d)
    s3d.material(ball, "chrome", color="#a0a2a4", roughness=0.2)
    balls = s3d.at(ball, on=s3d.ring(n=count, r=pitch_r))
    shield = s3d.at(s3d.tube("shield", d=shield_outer*2, d_in=shield_inner*2, h=shield_t), z=shield_z)
    lower = s3d.at(s3d.tube("lower_shield", d=lower_outer*2, d_in=lower_inner*2, h=shield_t), z=lower_z)
    s3d.material(shield, "steel", color="#929496", roughness=0.38)
    s3d.material(lower, "steel", color="#929496", roughness=0.38)
    return s3d.group("rolling_elements", balls, shield, lower)
