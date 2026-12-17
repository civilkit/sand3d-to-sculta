# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-crate_orange_a19).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "crate_orange_a19" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/crate_orange_a19, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tray():
    frame = s3d.at(perimeter_frame(), z=0)
    floor = s3d.at(barred_floor(), z=0)
    panels = s3d.at(long_side_panels(), z=12)
    end = s3d.at(end_panels(), x=289.5, z=12)
    image = s3d.transform(s3d.copy(end), mirror="x")
    return s3d.assembly("tray", frame, floor, panels, end, image)


def perimeter_frame(w=601.4, d=401.8, h=101, wall=3.1, flange=13, lip=4, band=36, corner_x=73, corner_y=78, post=12, post_x=89, end_y=81):
    bottom = frame_ring("bottom_edge", w=w, d=d, t=flange, h=lip)
    top = s3d.at(frame_ring("top_edge", w=w, d=d, t=flange, h=lip), z=h-lip)
    band_ob = s3d.at(frame_ring("upper_band", w=w-2*(flange-wall), d=d-2*(flange-wall), t=wall, h=band), z=h-band)
    rails = s3d.at(frame_ring("band_edge", w=w, d=d, t=flange, h=wall), z=h-band+lip)
    corners_long = s3d.at(s3d.box("corner_long", w=corner_x, d=wall, h=h), on=s3d.grid(nx=2, ny=2, px=w-corner_x, py=d-wall))
    corners_end = s3d.at(s3d.box("corner_end", w=wall, d=corner_y, h=h), on=s3d.grid(nx=2, ny=2, px=w-wall, py=d-corner_y))
    posts = s3d.at(s3d.box("side_divider", w=post, d=flange, h=h), on=s3d.grid(nx=2, ny=2, px=2*post_x, py=d-flange))
    ends = s3d.at(s3d.box("end_divider", w=flange, d=post, h=h), on=s3d.grid(nx=2, ny=2, px=w-flange, py=2*end_y))
    ob = s3d.join(bottom, top, band_ob, rails, corners_long, corners_end, posts, ends)
    s3d.material(ob, kind="steel", color="#888d90")
    return s3d.group("perimeter_frame", ob)


def frame_ring(name, w, d, t, h):
    ob = s3d.box(name, w=w, d=d, h=h)
    tool = s3d.at(s3d.box("opening", w=w-2*t, d=d-2*t, h=h*3), z=-h)
    return s3d.cut(ob, tool)


def barred_floor(w=579, d=380, bar=7, thick=2.2, pitch=14.5, count=39, level=5, support=20, support_pitch=120, support_h=5.5):
    bars = s3d.at(s3d.box("floor_bar", w=bar, d=d, h=thick), on=s3d.grid(nx=count, px=pitch), z=level)
    supports = s3d.at(s3d.box("floor_support", w=w, d=support, h=support_h), on=s3d.grid(nx=1, ny=3, py=support_pitch))
    ob = s3d.join(supports[0], supports[1:], bars)
    s3d.material(ob, kind="steel", color="#92979a")
    return s3d.group("barred_floor", ob)


def long_side_panels(w=454, d=382, h=54, t=2.4):
    panels = s3d.at(s3d.box("inset_side", w=w, d=t, h=h), on=s3d.grid(nx=1, ny=2, py=d-t))
    s3d.material(panels, kind="steel", color="#777d80")
    return s3d.group("long_side_panels", panels)


def end_panels(w=2.4, d=246, h=54):
    panel = s3d.box("inset_end", w=w, d=d, h=h)
    s3d.material(panel, kind="steel", color="#777d80")
    return s3d.group("end_panels", panel)
