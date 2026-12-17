# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_apple_redDelicous_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_apple_redDelicous_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_apple_redDelicous_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d

def apple():
    body = s3d.at(fruit_body(), x=-1.6, y=1.1)
    return s3d.assembly("apple", body)

def fruit_body(w=74.2, d=78.2, h=90, n=2.15, taper=0.13, foot_d=24, foot_r=14):
    sections = [s3d.station(z=z,w=width,d=width*d/w,n=n,taper=taper) for z,width in [(8,48),(15,54),(24,59),(32,64),(41,69),(56,w),(71,70),(83,57),(87,42),(h,8)]]
    body = s3d.loft("fruit",*sections)
    feet = s3d.at(s3d.sphere("base_lobe",d=foot_d),on=s3d.ring(n=5,r=foot_r,start=18))
    body = s3d.join(body,feet)
    bowl = s3d.revolve("hollow",s3d.poly([(0,0),s3d.spline([(0,0),(3,5),(10,14),(22,18)]),(w,h),(0,h)]))
    bowl = s3d.at(bowl,z=70,ry=12)
    body = s3d.cut(body,bowl)
    s3d.material(body,"glossy_plastic",color="#a92218",roughness=0.3)
    stalk = s3d.at(stem(), x=3.1, y=0.9, z=68)
    return s3d.group("fruit_body",body,stalk)

def stem(h=27, d=3.2, angle=-10):
    stalk = s3d.cone("stalk",d=d*0.7,h=h-d/2,d2=d)
    tip = s3d.at(s3d.sphere("tip",d=d),z=h-d)
    stalk = s3d.join(stalk,tip)
    s3d.material(stalk,"walnut",color="#604025",roughness=0.8)
    return s3d.at(s3d.group("stem",stalk),ry=angle)