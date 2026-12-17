# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_canned_beans_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_canned_beans_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_canned_beans_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def can():
    body = s3d.at(can_body(), x=0.82, y=0.45, z=3.1)
    return s3d.assembly("can", body)


def can_body(d=75, h=95):
    body = s3d.cylinder("wall", d=d, h=h)
    s3d.material(body, "steel", color="#999b9c", roughness=0.42)
    top = s3d.at(top_lid(), z=h-0.9)
    bottom = s3d.at(bottom_lid(), z=-3)
    return s3d.group("can_body", body, top, bottom)


def top_lid(d=76.1, h=5, disk_r=20, ridge=0.65, pitch=5.5, t=1.2):
    r = d/2
    profile = [(0,0), (r-t,0), (r, h-t/2), (r-t/2,h), (r-t,h-t/2), (r-t,h*0.36)]
    for i in range(3):
        radius = disk_r + (2-i)*pitch
        profile.extend([(radius+pitch/2,h*0.36),(radius,h*0.36+ridge),(radius-pitch/2,h*0.36)])
    profile.extend([(disk_r-pitch/2,h*0.36),(0,h*0.36)])
    lid = s3d.revolve("stamped_top", s3d.poly(profile))
    s3d.material(lid, "steel", color="#999b9c", roughness=0.42)
    return s3d.group("top_lid", lid)


def bottom_lid(d=76.1, h=5, disk_r=20, ridge=0.65, pitch=5.5, t=1.2):
    r=d/2
    profile=[(0,h),(r-t,h),(r,t/2),(r-t/2,0),(r-t,t/2),(r-t,h*0.58)]
    for i in range(3):
        radius=disk_r+(2-i)*pitch
        profile.extend([(radius+pitch/2,h*0.58),(radius,h*0.58-ridge),(radius-pitch/2,h*0.58)])
    profile.extend([(disk_r-pitch/2,h*0.58),(0,h*0.58)])
    lid=s3d.revolve("stamped_bottom", s3d.poly(profile))
    s3d.material(lid,"steel",color="#999b9c",roughness=0.42)
    return s3d.group("bottom_lid",lid)