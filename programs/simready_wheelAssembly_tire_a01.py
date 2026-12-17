# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-wheelAssembly_tire_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "wheelAssembly_tire_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/wheelAssembly_tire_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tyre():
    body = s3d.at(tyre_body(), x=0, y=0, z=347)
    return s3d.assembly("tyre", body)


def tyre_body(radius=347, half_width=127, inner_crown=321, groove_w=8, groove_depth=9):
    half = [(radius, 0), (radius, 70), (343, 89), (333, 106), (315, 121), (284, half_width), (254, 121), (237, 94), (245, 104), (270, 116), (292, 109), (313, 89), (inner_crown, 69), (inner_crown, 0)]
    outline = half + [(r, -y) for r, y in reversed(half[1:-1])]
    body = s3d.revolve("rubber", s3d.poly(outline))
    s3d.material(body, "rubber", color="#242424")
    body = s3d.at(body, rx=90)
    return s3d.group("tyre_body", body)
