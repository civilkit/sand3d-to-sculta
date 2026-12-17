# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_donut_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_donut_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_donut_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def doughnut():
    base = s3d.at(dough_ring(), x=0.1, y=-0.5, z=0)
    return s3d.assembly('doughnut', base)


def dough_ring(outer=47, inner=16.5, h=35, seam=20, offset=0.8):
    profile = s3d.spline([(32,0),(40,2),(45,7),(outer,14),(outer,20),(44,28),(34,h),(24,33),(18,27),(inner,19),(17,10),(23,3)], closed=True)
    dough = s3d.at(s3d.revolve('dough', profile), x=offset)
    s3d.material(dough, 'plastic', color='#bd783b', roughness=0.85)
    top = s3d.at(icing(), x=0, y=0, z=seam)
    return s3d.group('dough_ring', dough, top)


def icing(outer=49, inner=15.5, h=16.5, edge=-1, wave_d=18, wave_r=48, drip_h=10):
    profile = s3d.spline([(outer-2,edge),(outer,4),(44.5,12),(36,h),(29,h),(21,14),(17,10),(inner,6),(19,4),(18,0),(40,0),(45,edge)], closed=True)
    coat = s3d.revolve('chocolate', profile)
    scoop = s3d.at(s3d.sphere('edge_wave', d=wave_d), on=s3d.ring(n=7, r=wave_r), z=edge-wave_d*0.8)
    coat = s3d.cut(coat, scoop)
    drip = s3d.loft('drip', s3d.station(z=-drip_h, w=1.2, d=1.5, x=46), s3d.station(z=-drip_h/2, w=3, d=4, x=47), s3d.station(z=edge+2, w=4, d=7, x=47))
    drips = s3d.at(drip, on=s3d.ring(n=3, r=0, start=45))
    coat = s3d.join(coat, drips)
    s3d.material(coat, 'plastic', color='#51291b', roughness=0.4)
    return s3d.group('icing', coat)
