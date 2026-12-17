# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_bucket_iron_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_bucket_iron_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_bucket_iron_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def vessel():
    placed = s3d.at(ribbed_vessel(), x=0.54, y=-0.71)
    return s3d.assembly("vessel", placed)


def ribbed_vessel(h=131.5, base_r=56.5, mouth_r=78.7, wall=1, floor=3, rib_start=39, pitch=26.5, rib_h=16, bulge=0.8, bead=0.55, bead_h=1.2):
    slope = (mouth_r-base_r)/h
    outer = [(base_r, 0), (base_r+bead, floor/2), (base_r+bead, floor), (base_r+slope*(floor+bead_h), floor+bead_h), (base_r+slope*rib_start/2, rib_start/2)]
    for i in range(3):
        z = rib_start+i*pitch
        outer.extend([(base_r+slope*(z-bead_h),z-bead_h), (base_r+slope*z+bead,z), (base_r+slope*(z+bead_h),z+bead_h), (base_r+slope*(z+rib_h/4)+bulge,z+rib_h/4), (base_r+slope*(z+rib_h/2)+bulge,z+rib_h/2), (base_r+slope*(z+rib_h-bead_h),z+rib_h-bead_h), (base_r+slope*(z+rib_h)+bead,z+rib_h), (base_r+slope*(z+rib_h+bead_h),z+rib_h+bead_h)])
    outer.extend([(base_r+slope*(h+z+rib_h)/2,(h+z+rib_h)/2),(mouth_r,h)])
    inner = [(r-wall, z) for r,z in reversed(outer) if z > floor+bead_h]
    inner.append((base_r+slope*(floor+wall)-wall, floor+wall))
    profile = s3d.poly([(0, floor), outer[0], s3d.spline(outer), (mouth_r-wall, h), s3d.spline(inner), (0, floor+wall)])
    body = s3d.revolve("formed_metal", profile)
    s3d.material(body, "aluminium", color="#e6e6e6", roughness=0.48)
    return s3d.group("ribbed_vessel", body)
