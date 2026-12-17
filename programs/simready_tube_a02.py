# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-tube_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "tube_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/tube_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sample_tube():
    body = s3d.at(tube_body(), z=0)
    return s3d.assembly("sample_tube", body)


def tube_body(d=13, h=63, bottom_r=6):
    body = s3d.cylinder("body", d=d, h=h)
    body = s3d.fillet(body, r=bottom_r, edges="bottom")
    s3d.material(body, kind="plastic", color="#d0d4d5")
    cap = s3d.at(ribbed_cap(), z=61.5)
    return s3d.group("tube_body", body, cap)


def ribbed_cap(d=17.1, h=15.4, top_d=15.9, top_h=3, edge_r=0.65):
    cap = s3d.cylinder("cap", d=d, h=h)
    cap = s3d.fillet(cap, r=edge_r, edges="top bottom")
    top = s3d.at(s3d.cylinder("top", d=top_d, h=top_h), z=h-edge_r)
    top = s3d.fillet(top, r=edge_r/2, edges="top")
    cap = s3d.join(cap, top)
    s3d.material(cap, kind="plastic", color="#303438")
    return s3d.group("ribbed_cap", cap)
