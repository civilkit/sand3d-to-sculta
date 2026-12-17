# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-structure_beam_wallMount_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "structure_beam_wallMount_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/structure_beam_wallMount_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def support_frame():
    frame = s3d.at(open_frame(), x=-172, y=-221, z=20)
    return s3d.assembly("support_frame", frame)


def open_frame(w=177, d=1576, h=570, web=83, cap=63, opening_l=1063, opening_h=360, opening_y=-119.5, corner=25, end_w=123, end_d=20):
    body = s3d.box("web", w=web, d=d, h=h)
    tool = s3d.extrude("opening", s3d.rect(w=opening_l, d=opening_h, r=corner), h=w)
    tool = s3d.at(tool, x=-w/2, y=opening_y, z=h/2, rx=90, rz=90)
    body = s3d.cut(body, tool)
    low = s3d.box("bottom_cap", w=w, d=d, h=cap)
    high = s3d.at(s3d.box("top_cap", w=w, d=d, h=cap), z=h-cap)
    end = s3d.at(s3d.box("end_lip", w=end_w, d=end_d, h=h), y=-(d-end_d)/2)
    body = s3d.join(body, low, high, end)
    s3d.material(body, kind="painted_metal", color="#858987")
    bars = s3d.at(reinforcing_bars(), y=599, z=cap-1)
    plate = s3d.at(end_plate(), y=823.5, z=-20)
    return s3d.group("open_frame", body, bars, plate)


def reinforcing_bars(w=163, d=50, h=446, pitch=130):
    bars = s3d.at(s3d.box("flange", w=w, d=d, h=h), on=s3d.grid(nx=1, ny=2, py=pitch))
    s3d.material(bars, kind="painted_metal", color="#858987")
    return s3d.group("reinforcing_bars", bars)


def end_plate(w=436.6, d=120, h=610.2, back_t=40, inner_w=397, inner_h=590, inner_t=56, corner=12):
    back = s3d.extrude("backing", s3d.rect(w=w, d=h, r=corner), h=back_t)
    back = s3d.at(back, y=d/2, z=h/2, rx=90)
    inner = s3d.at(s3d.box("inner_plate", w=inner_w, d=inner_t, h=inner_h), y=d/2-back_t-inner_t/2)
    body = s3d.join(back, inner)
    s3d.material(body, kind="painted_metal", color="#777c7c")
    return s3d.group("end_plate", body)
