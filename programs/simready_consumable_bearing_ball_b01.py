# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_bearing_ball_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_bearing_ball_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_bearing_ball_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bearing():
    outer = s3d.at(outer_race(), x=0, y=0, z=0)
    return s3d.assembly("bearing", outer)


def outer_race(r=15.5, flange=17.22, channel=14, h=7, shoulder=3.2, flange_z=5.6, floor=1, floor_z=0.7, ball_d=3, pitch=12.75, ball_z=2.3, ledge_z=5.5, ledge_r=13.5, ledge_in=12):
    profile = s3d.poly([(channel,0),(r,0),(r,shoulder),(flange,flange_z),(flange,h),(channel,h),(channel,floor_z+floor),(channel-ball_d,floor_z+floor),(channel-ball_d,floor_z),(channel,floor_z)])
    body = s3d.revolve("outer_housing", profile)
    balls = s3d.at(s3d.sphere("rolling_element", d=ball_d), on=s3d.ring(n=18, r=pitch, start=10), z=ball_z)
    ledge = s3d.at(s3d.tube("channel_ledge", d=ledge_r*2, d_in=ledge_in*2, h=floor), z=ledge_z)
    s3d.material(body, "steel", color="#e6e6e6")
    s3d.material(balls, "chrome", color="#e6e6e6")
    s3d.material(ledge, "steel", color="#e6e6e6")
    inner = s3d.at(inner_race(), x=0, y=0, z=0)
    return s3d.group("outer_race", body, balls, ledge, inner)


def inner_race(bore=8.5, r=11.5, waist=10.8, h=7.589, lip=0.35, foot=1, ledge=2, groove_r=9.6, groove_depth=0.65):
    profile = s3d.poly([(bore,0),(r,0),(r,foot),(waist,ledge),(waist,h-foot),(r,h-foot),(r,h-lip),(r-lip,h),(groove_r+lip,h),(groove_r+lip,h-groove_depth),(groove_r-lip,h-groove_depth),(groove_r-lip,h-lip),(bore+lip,h-lip),(bore,h-groove_depth)])
    body = s3d.revolve("inner_collar", profile)
    s3d.material(body, "steel", color="#e6e6e6")
    return s3d.group("inner_race", body)
