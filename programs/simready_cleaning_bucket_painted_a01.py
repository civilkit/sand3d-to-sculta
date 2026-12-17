# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-cleaning_bucket_painted_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "cleaning_bucket_painted_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/cleaning_bucket_painted_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def vessel():
    body = s3d.at(ribbed_vessel(), x=0.54, y=-0.71)
    return s3d.assembly("vessel", body)


def ribbed_vessel(h=131.5, bottom_r=56.5, top_r=78.5, wall=1, floor=3.5, rib_start=39, pitch=26, bead=1.2):
    slope = (top_r-bottom_r)/h
    outer = [(bottom_r, floor+bead)]
    for base in (rib_start, rib_start+pitch, rib_start+2*pitch):
        for dz, bulge in [(0, 0), (9, 1), (14, 0), (16, 1), (18, 0), (24, 0)]:
            z = base+dz
            outer.append((bottom_r+slope*z+bulge, z))
    outer.append((top_r-wall, h-wall))
    inner = [(r-wall, z) for r,z in reversed(outer)]
    profile = s3d.poly([(0, 0), (bottom_r, 0), (bottom_r+bead, floor), s3d.spline(outer), (top_r, h), (top_r-wall, h), s3d.spline(inner), (bottom_r-wall, floor), (0, floor)])
    skin = s3d.revolve("formed_metal", profile)
    s3d.material(skin, "aluminium", color="#e6e6e6", roughness=0.6)
    return s3d.group("ribbed_vessel", skin)
