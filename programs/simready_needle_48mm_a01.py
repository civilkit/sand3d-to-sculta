# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-needle_48mm_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "needle_48mm_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/needle_48mm_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tapered_hook():
    blade = s3d.at(sweeping_blade(), x=-3.053, y=2.027, z=0.017)
    return s3d.assembly("tapered_hook", blade)


def sweeping_blade(w=47.76, d=14.91, h=1.397):
    sections = [(-23.88, 7.455, 0.02, 0.02), (-20, 1.8, 1.5, 0.28), (-14, -2.8, 1.4, 0.7), (-8, -5.6, 1, 1.05), (0, -6.96, 0.85, 1.0), (8, -5.9, 0.85, 0.95), (16, -2.0, 0.85, 0.95), (22, 2.8, 1, 1.1), (23.65, 5.4, 0.45, 0.8)]
    blade = s3d.loft("blade", *[s3d.station(z=x, x=-h/2, y=y, w=t, d=b, n=2) for x,y,b,t in sections])
    blade = s3d.at(blade, ry=90)
    s3d.material(blade, kind="steel", color="#e6e6e6")
    return s3d.group("sweeping_blade", blade)
