# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_condiment_ketchup_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_condiment_ketchup_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_condiment_ketchup_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def grip():
    body = s3d.at(grip_body(), z=24)
    return s3d.assembly("grip", body)


def grip_body(w=52.76, d=85.75, h=141.3, base=24, n=3):
    body = s3d.loft("grip_body",
        s3d.station(z=0, w=36, d=40, n=2),
        s3d.station(z=34-base, w=50, d=68, n=n),
        s3d.station(z=45-base, w=w, d=82, n=2.5),
        s3d.station(z=62-base, w=47, d=80, n=n),
        s3d.station(z=93-base, w=46, d=72, n=3.8),
        s3d.station(z=124-base, w=46, d=81, n=n),
        s3d.station(z=145-base, w=52, d=d, n=n),
        s3d.station(z=160-base, w=48, d=79, n=n),
        s3d.station(z=h, w=42, d=72, n=n))
    s3d.material(body, "rubber", color="#45474a")
    stem = s3d.at(neck(), z=-base)
    return s3d.group("grip_body", body, stem)


def neck(d=48, h=26, r=1):
    stem = s3d.cylinder("neck", d=d, h=h)
    s3d.fillet(stem, r=r, edges="bottom")
    s3d.material(stem, "plastic", color="#333538")
    return s3d.group("neck", stem)
