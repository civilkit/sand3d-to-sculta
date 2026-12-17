# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pipe_plastic_black_b06).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pipe_plastic_black_b06" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pipe_plastic_black_b06, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tube_bundle():
    bundle = s3d.at(tubes(), z=28.5)
    hoops = s3d.at(retaining_hoops(), z=0)
    return s3d.assembly("tube_bundle", bundle, hoops)


def tubes(diameter=153, bore=81, length=6810, pitch=154, rise=141, base_z=77, middle_z=215, top_z=356):
    solids = []
    for count, z, shift in [(6, base_z, -3), (5, middle_z, 7), (4, top_z, -5)]:
        tube = s3d.tube("steel_tube", d=diameter, d_in=bore, h=length)
        row = s3d.at(tube, on=s3d.grid(nx=count, px=pitch), rx=90, y=length/2, z=z)
        row = s3d.transform(row, x=shift)
        solids.extend(row)
    s3d.material(solids, kind="steel", color="#777b7d")
    hoops = s3d.at(retaining_hoops(), z=-base_z+base_z-28.5)
    return s3d.group("tubes", *solids)


def retaining_hoops(w=986, h=508.2, bar=22, depth=45, foot=80, foot_h=12, positions=(-2749,-1641,-494,566,1674,2823)):
    upright = s3d.at(s3d.box("upright", w=bar, d=depth, h=h), x=(w-bar)/2)
    opposite = s3d.transform(s3d.copy(upright), mirror="x")
    top = s3d.at(s3d.box("top_bar", w=w, d=depth, h=bar), z=h-bar)
    bottom = s3d.box("bottom_bar", w=w, d=depth, h=bar)
    feet = s3d.at(s3d.box("foot", w=bar, d=foot, h=foot_h), x=(w-bar)/2)
    twin = s3d.transform(s3d.copy(feet), mirror="x")
    frame = s3d.join(bottom, upright, opposite, top, feet, twin)
    frames = [s3d.at(s3d.copy(frame), y=y) for y in positions]
    s3d.material(frames, kind="steel", color="#666a6c")
    return s3d.group("retaining_hoops", *frames)