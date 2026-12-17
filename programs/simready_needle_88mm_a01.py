# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-needle_88mm_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "needle_88mm_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/needle_88mm_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def crescent():
    strip = s3d.at(crescent_strip(), x=-5.65, y=3.59)
    return s3d.assembly("crescent", strip)


def crescent_strip(cx=-5.65, cy=3.59, h=2.56):
    # Measured transverse sections: world X, centre Y, Y width, Z thickness, in mm.
    measured_sections = [(-49.43,17.16,0.05,0.05),(-42,7.5,3,0.7),(-32,-1.5,2.6,1.3),(-20,-6.8,2.2,1.8),(-5,-8.9,2.1,2),(16,-4.8,2.4,2),(31,4.6,2.7,2),(38.13,13.4,0.5,1.5)]
    sections = [s3d.station(z=x-cx, w=t, d=d, y=y-cy) for x,y,d,t in measured_sections]
    strip = s3d.loft("strip", *sections)
    strip = s3d.at(strip, ry=90, z=h/2)
    s3d.material(strip, "steel", color="#b8b8b8")
    return s3d.group("crescent_strip", strip)
