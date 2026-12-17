# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-lighting_main_light_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "lighting_main_light_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/lighting_main_light_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bar_racks():
    first = s3d.at(rack(), y=-2995, z=0)
    second = s3d.at(matching_rack(), y=3005, z=0)
    return s3d.assembly("bar_racks", first, second)


def rack(w=5866, bar_w=116, pitch=280, top=106, bottom=37, main=5510, end_t=10, shoulder=87, bend=20, strap_w=125, strap_h=10):
    solid = rack_shape(w=w, bar_w=bar_w, pitch=pitch, top=top, bottom=bottom, main=main, end_t=end_t, shoulder=shoulder, bend=bend, strap_w=strap_w, strap_h=strap_h)
    return s3d.group("rack", solid)


def rack_shape(w, bar_w, pitch, top, bottom, main, end_t, shoulder, bend, strap_w, strap_h):
    profile = s3d.poly([(-w/2, 0), (-w/2, top), (w/2, top), (w/2, 0), (w/2-end_t, 0), (w/2-end_t, shoulder-bend), (w/2-end_t-bend, shoulder), (main/2+bend, shoulder), (main/2, shoulder-bend), (main/2, bottom), (-main/2, bottom), (-main/2, shoulder-bend), (-main/2-bend, shoulder), (-w/2+end_t+bend, shoulder), (-w/2+end_t, shoulder-bend), (-w/2+end_t, 0)])
    bar = s3d.at(s3d.extrude("bent_bar", profile, h=bar_w), y=bar_w/2, rx=90)
    bars = s3d.at(bar, on=s3d.grid(nx=1, ny=5, py=pitch))
    strap = s3d.at(s3d.box("middle_strap", w=strap_w, d=4*pitch+bar_w, h=strap_h), z=top-strap_h/2)
    solid = s3d.join(strap, bars)
    s3d.material(solid, kind="steel", color="#929597")
    return solid


def matching_rack(w=5866, bar_w=116, pitch=280, top=106, bottom=37, main=5510, end_t=10, shoulder=87, bend=20, strap_w=125, strap_h=10):
    solid = rack_shape(w=w, bar_w=bar_w, pitch=pitch, top=top, bottom=bottom, main=main, end_t=end_t, shoulder=shoulder, bend=bend, strap_w=strap_w, strap_h=strap_h)
    return s3d.group("matching_rack", solid)
