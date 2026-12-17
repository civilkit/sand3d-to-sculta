# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_condiment_ketchup_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_condiment_ketchup_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_condiment_ketchup_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d

def bottle():
    main = s3d.at(body(), z=24)
    return s3d.assembly('bottle', main)

def body(base=24, h=121.2, sections=((0,34,38,2.3),(9,43,59,3.1),(17,45,71,2.5),(26,41,72,2.7),(52,39,62,3.8),(69,39,62,3.8),(86,40,70,2.9),(103,45,73.6,2.8),(111,43,72,2.8),(120,38,64,3.1))):
    skin = s3d.loft('body', *[s3d.station(z=z,w=w,d=d,n=n) for z,w,d,n in sections])
    s3d.material(skin, 'plastic', color='#d6a32d')
    closure = s3d.at(cap(), z=-base)
    return s3d.group('body', skin, closure)

def cap(d=41,h=25,r=1):
    solid = s3d.cylinder('cap',d=d,h=h)
    solid = s3d.fillet(solid,r=r)
    s3d.material(solid,'plastic',color='#333333')
    return s3d.group('cap',solid)