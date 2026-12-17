# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_bearing_ball_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_bearing_ball_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_bearing_ball_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bearing():
    outer = s3d.at(outer_race(), z=0)
    inner = s3d.at(inner_race(), z=0)
    balls = s3d.at(rolling_elements(), z=2)
    return s3d.assembly("bearing", outer, inner, balls)


def outer_race(d=30.87, h=7.3, bore=28.3, shoulder=6.1, bevel=0.15):
    r = d / 2
    ri = bore / 2
    race = s3d.revolve("outer_race", s3d.poly([(ri,0),(r-bevel,0),(r,bevel),(r,h-bevel),(r-bevel,h),(ri+bevel,h),(ri,h-bevel),(ri,shoulder),(ri-bevel,shoulder),(ri-bevel,h-shoulder),(ri,h-shoulder)]))
    s3d.material(race, "steel", color="#929598")
    return s3d.group("outer_race", race)


def inner_race(d=23.4, bore=14.9, h=7.59, bevel=0.3, groove=0.7, lip=0.45, shoulder=7.0, channel=0.7, waist_bottom=1.7, waist_top=5.5):
    r=d/2
    ri=bore/2
    race=s3d.revolve("inner_race", s3d.poly([(ri+bevel,0),(r-bevel,0),(r,bevel),(r,waist_bottom-bevel),(r-groove,waist_bottom),(r-groove,waist_top),(r,waist_top+bevel),(r,h-bevel),(r-bevel,h),(r-lip,h),(r-lip-channel,shoulder-bevel),(r-lip-channel-bevel,shoulder),(ri+bevel,shoulder),(ri,shoulder-bevel),(ri,bevel)]))
    s3d.material(race,"steel",color="#929598")
    return s3d.group("inner_race",race)


def rolling_elements(pitch=25.4, ball_d=3.6, count=18, shield_d=27.4, shield_bore=23.8, shield_t=1, upper=5.2, lower=0.85, base=2):
    ball=s3d.sphere("ball",d=ball_d)
    balls=s3d.at(ball,on=s3d.ring(n=count,r=pitch/2,start=10))
    upper_shield=s3d.at(s3d.tube("upper_retainer",d=shield_d,d_in=shield_bore,h=shield_t),z=upper-base)
    lower_shield=s3d.at(s3d.tube("lower_retainer",d=shield_d,d_in=shield_bore,h=shield_t),z=lower-base)
    s3d.material(balls,"chrome",color="#a4a6a8")
    s3d.material(upper_shield,"steel",color="#929598")
    s3d.material(lower_shield,"steel",color="#929598")
    return s3d.group("rolling_elements",balls,upper_shield,lower_shield)
