# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chocolate_i01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chocolate_i01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chocolate_i01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pad_slab():
    placed = s3d.at(slab(), x=0, y=0, z=0.08)
    return s3d.assembly("pad_slab", placed)


def slab(w=274.5, d=171.6, h=36.6, base_h=27.2, pad_w=57.2, pad_d=45.8, pitch_x=68.6, pitch_y=57.2):
    base = s3d.box("base", w=w, d=d, h=base_h)
    pad = s3d.box("pad", w=pad_w, d=pad_d, h=h-base_h+1)
    pads = s3d.at(pad, on=s3d.grid(nx=4, ny=3, px=pitch_x, py=pitch_y), z=base_h-1)
    base = s3d.join(base, pads)
    s3d.material(base, kind="plastic", color="#808080", roughness=0.65)
    return s3d.group("slab", base)
