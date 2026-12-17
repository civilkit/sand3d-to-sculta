# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chips_n01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chips_n01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chips_n01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pillow():
    placed=s3d.at(cushion(),x=1.3,y=-0.2,z=0.1)
    return s3d.assembly("pillow",placed)


def cushion(w=137.2,d=167.1,h=60.2,seam=32):
    lower=[]
    upper=[]
    for z,sw,sd in [(0,31,73),(6,63,104),(10,83,115),(16,104,130),(22,120,142),(28,132,151),(seam,w,d)]:
        s=1-z/128-0.12*z*(seam-z)/seam**2
        e=min(1,1.04-z/160)
        blend=min(1,z/12)
        p=pillow_outline(w=sw,d=sd,s=s,e=e,blend=blend)
        lower.append(s3d.at(p,z=z))
        if z<seam:
            upper.append(s3d.at(pillow_outline(w=sw,d=sd-13*(1-z/seam)**6,s=s,e=e-0.025,blend=blend),z=h-z*(h-seam)/seam))
    body=s3d.loft("stuffed_fabric",*lower,*reversed(upper))
    s3d.material(body,"fabric",color="#d2c9b9")
    return s3d.group("cushion",body)

def pillow_outline(w,d,s,e,blend,r=0.38,k=0.707,u=0.924):
    a=w/2
    b=d/2
    r=r+(0.95-r)*blend
    k=k+(0.98-k)*blend
    u=u+(1-u)*blend
    return s3d.spline([(a*s,0),(a*u,b*r),(a*k,b*k),(a*r,b*u),(0,b*e),(-a*r,b*u),(-a*k,b*k),(-a*u,b*r),(-a*s,0),(-a*u,-b*r),(-a*k,-b*k),(-a*r,-b*u),(0,-b*e),(a*r,-b*u),(a*k,-b*k),(a*u,-b*r)],closed=True)
