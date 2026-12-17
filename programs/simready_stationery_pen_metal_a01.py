# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-stationery_pen_metal_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "stationery_pen_metal_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/stationery_pen_metal_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pen():
    main = s3d.at(barrel(), x=-11.79, y=-11.77, z=0.11)
    return s3d.assembly("pen", main)


def barrel(w=13.38, d=160.1, h=13.38, sections=((0,0.2),(1.5,1.6),(12,6.1),(22,9.2),(36,11.6),(85,13.38),(120,13.2),(145,12.8),(153,10),(158,5.5),(160.1,0.2))):
    body = s3d.loft("barrel", *[s3d.station(z=z, w=diameter, d=diameter) for z, diameter in sections])
    body = s3d.at(body, rx=-90, y=-d/2, z=h/2)
    s3d.material(body, "plastic", color="#202531", roughness=0.3)
    clip = s3d.at(pocket_clip(), y=40+11.77, z=10.1-0.11)
    return s3d.group("barrel_group", body, clip)


def pocket_clip(w=6, d=49, h=8, sections=((0,4,7),(2,6,6.5),(13,5.4,5.9),(30,4.8,6.1),(40,4.5,6.6),(49,5.5,1.6)), t=1.4):
    clip = s3d.loft("clip", *[s3d.station(z=length, w=width, d=t, y=-height, n=4) for length,width,height in sections])
    clip = s3d.at(clip, rx=-90, y=-d/2)
    s3d.material(clip, "brushed_steel", color="#737983", roughness=0.25)
    return s3d.group("pocket_clip_group", clip)
