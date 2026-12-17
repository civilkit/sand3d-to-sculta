# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_system_sterilising_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_system_sterilising_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_system_sterilising_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tray():
    shell = s3d.at(tray_shell(), x=0, y=0, z=0)
    return s3d.assembly("tray", shell)


def tray_shell(w=425, d=280, h=49.78, r=40, t=3, floor=11):
    outer_levels = [(0,38), (3,27.5), (10,21), (19,17), (32,15.5), (43,14.5), (46,10), (47,0), (h,0)]
    outer = s3d.loft("outer", *[s3d.at(s3d.rect(w=w-2*a, d=d-2*a, r=max(t,r-a)), z=z) for z,a in outer_levels])
    inner_levels = [(t,38), (10,24), (19,20), (32,18.5), (43,17.5), (h,12), (h+t,12)]
    cavity = s3d.loft("cavity", *[s3d.at(s3d.rect(w=w-2*a, d=d-2*a, r=max(t,r-a)), z=z) for z,a in inner_levels])
    s3d.cut(outer, cavity)
    rise = s3d.loft("floor", *[s3d.at(s3d.rect(w=w-2*a, d=d-2*a, r=18), z=z) for z,a in [(0,38),(t,38),(floor-t,48),(floor,56)]])
    s3d.join(outer, rise)
    recess = s3d.extrude("underside", s3d.rect(w=w-112, d=d-112, r=18), h=floor-t)
    s3d.cut(outer, recess)
    s3d.material(outer, "aluminium", color="#e6e6e6", roughness=0.48)
    return s3d.group("tray_shell", outer)
