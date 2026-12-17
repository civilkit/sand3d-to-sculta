# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_long_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_long_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_long_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    body = s3d.at(housing(), z=0)
    panel = s3d.at(end_panel(), y=-75.8, z=2.1)
    cap = s3d.at(end_cap(), y=75.8, z=2.1)
    return s3d.assembly("enclosure", body, panel, cap)


def housing(w=79.6, d=155.4, h=78.7, r=1.8, inner_w=73.8, floor=2.7, ceiling=76, channel_w=1, channel_depth=0.6, channel_pitch=26):
    body = s3d.box("housing", w=w, d=d, h=h)
    body = s3d.fillet(body, r=r)
    cavity = s3d.box("cavity", w=inner_w, d=d+r, h=ceiling-floor)
    cavity = s3d.at(cavity, z=floor)
    body = s3d.cut(body, cavity)
    channel = s3d.box("channel", w=channel_w, d=d-r*2, h=channel_depth*2)
    channels = s3d.at(channel, on=s3d.grid(nx=2, px=channel_pitch), z=h-channel_depth)
    body = s3d.cut(body, channels)
    s3d.material(body, kind="plastic", color="#b5b5b2")
    return s3d.group("housing", body)


def end_panel(w=76, d=2.6, h=75.5, r=1):
    panel = s3d.box("end_panel", w=w, d=d, h=h)
    panel = s3d.fillet(panel, r=r)
    s3d.material(panel, kind="plastic", color="#666868")
    return s3d.group("end_panel", panel)


def end_cap(w=76, d=2.6, h=75.5, r=1):
    panel = s3d.box("end_cap", w=w, d=d, h=h)
    panel = s3d.fillet(panel, r=r)
    s3d.material(panel, kind="plastic", color="#666868")
    return s3d.group("end_cap", panel)
