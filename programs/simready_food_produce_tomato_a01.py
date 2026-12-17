# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_tomato_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_tomato_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_tomato_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def apple():
    body = s3d.at(apple_body(), x=1.38, z=0.11)
    return s3d.assembly("apple", body)


def apple_body(w=61.14, d=65.21, h=56.8, fullness=2.2, base_shift=-2, turn=-8):
    body = s3d.loft("fruit", apple_section(z=0, w=1, d=1, n=fullness, shift=base_shift, h=h), apple_section(z=2, w=17, d=20, n=fullness, shift=base_shift, h=h), apple_section(z=10, w=44, d=46, n=fullness, shift=base_shift, h=h), apple_section(z=18, w=55, d=57, n=fullness, shift=base_shift, h=h), apple_section(z=23, w=59, d=62, n=fullness, shift=base_shift, h=h), apple_section(z=33, w=w, d=d, n=fullness, shift=base_shift, h=h), apple_section(z=42, w=56, d=62, n=fullness, shift=base_shift, h=h), apple_section(z=47, w=51, d=58, n=fullness, shift=base_shift, h=h), apple_section(z=51, w=44, d=52, n=fullness, shift=base_shift, h=h), apple_section(z=55.5, w=21, d=29, n=fullness, shift=base_shift, h=h), apple_section(z=54, w=12, d=15, n=fullness, shift=base_shift, h=h), apple_section(z=50.5, w=1, d=1, n=fullness, shift=base_shift, h=h))
    body = s3d.at(body, rz=turn)
    s3d.material(body, "plastic", color="#a82d22", roughness=0.4)
    return s3d.group("apple_body", body)


def apple_section(z, w, d, n, shift, h):
    return s3d.station(z=z, w=w, d=d, n=n - max(0, z - 47) / (h - 47) * 0.7, x=shift * max(0, 1 - w / 15), y=shift * abs((h / 2 - z) / (h / 2)))
