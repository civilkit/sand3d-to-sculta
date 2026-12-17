# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-lighting_main_mount_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "lighting_main_mount_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/lighting_main_mount_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def platform_frames():
    a = s3d.at(platform(), y=-2995)
    b = s3d.at(matching_platform(), y=2995)
    return s3d.assembly("platform_frames", a, b)


def platform(w=434.3, d=1286, h=260, slab_d=505, slab_h=120, foot_w=134, foot_d=165, foot_h=124, pitch=280, rail_w=234, rail_h=35, x_offset=-50, support_y=699, support_z=130):
    solid = platform_solid(w=w, d=d, h=h, slab_d=slab_d, slab_h=slab_h, foot_w=foot_w, foot_d=foot_d, foot_h=foot_h, pitch=pitch, rail_w=rail_w, rail_h=rail_h, x_offset=x_offset)
    a = s3d.at(cap_support(), x=x_offset, y=-support_y, z=support_z)
    b = s3d.at(end_support(), x=x_offset, y=support_y, z=support_z)
    return s3d.group("platform", solid, a, b)


def platform_solid(w, d, h, slab_d, slab_h, foot_w, foot_d, foot_h, pitch, rail_w, rail_h, x_offset):
    slab = s3d.box("slab", w=w, d=slab_d, h=slab_h)
    s3d.chamfer(slab, d=slab_h/5)
    slab = s3d.at(slab, z=h-slab_h)
    rail = s3d.at(s3d.box("lower_frame", w=rail_w, d=d, h=rail_h), z=foot_h)
    feet = s3d.at(s3d.box("foot", w=foot_w, d=foot_d, h=foot_h+rail_h/10), on=s3d.grid(nx=1, ny=5, py=pitch), x=x_offset)
    solid = s3d.join(slab, rail, feet)
    s3d.material(solid, kind="painted_metal", color="#777b7c")
    return solid


def cap_support(w=177, d=637, h=505.2, cap_h=70, upright_d=126, web=36, start=106, brace=40):
    solid = support_solid(w=w, d=d, h=h, cap_h=cap_h, upright_d=upright_d, web=web, start=start, brace=brace)
    return s3d.group("cap_support", solid)


def support_solid(w, d, h, cap_h, upright_d, web, start, brace):
    cap = s3d.at(s3d.box("cap", w=w, d=d, h=cap_h), z=h-cap_h)
    upright = s3d.at(s3d.box("upright", w=w, d=web, h=h-cap_h-start+web), z=start)
    rib = s3d.at(s3d.box("upright_rib", w=web, d=upright_d, h=h-cap_h-start+web), z=start)
    base = s3d.box("socket", w=w/2, d=upright_d, h=start+web)
    brace_a = s3d.wire("diagonal", path=[(0, -d/2+brace/2, h-cap_h), (0, 0, start)], d=brace)
    brace_b = s3d.wire("diagonal", path=[(0, d/2-brace/2, h-cap_h), (0, 0, start)], d=brace)
    solid = s3d.join(cap, upright, rib, base, brace_a, brace_b)
    s3d.material(solid, kind="painted_metal", color="#777b7c")
    return solid


def end_support(w=177, d=637, h=505.2, cap_h=70, upright_d=126, web=36, start=106, brace=40):
    solid = support_solid(w=w, d=d, h=h, cap_h=cap_h, upright_d=upright_d, web=web, start=start, brace=brace)
    return s3d.group("end_support", solid)


def matching_platform(w=434.3, d=1286, h=260, slab_d=505, slab_h=120, foot_w=134, foot_d=165, foot_h=124, pitch=280, rail_w=234, rail_h=35, x_offset=-50, support_y=699, support_z=130):
    solid = platform_solid(w=w, d=d, h=h, slab_d=slab_d, slab_h=slab_h, foot_w=foot_w, foot_d=foot_d, foot_h=foot_h, pitch=pitch, rail_w=rail_w, rail_h=rail_h, x_offset=x_offset)
    a = s3d.at(matching_cap_support(), x=x_offset, y=-support_y, z=support_z)
    b = s3d.at(matching_end_support(), x=x_offset, y=support_y, z=support_z)
    return s3d.group("matching_platform", solid, a, b)


def matching_cap_support(w=177, d=637, h=505.2, cap_h=70, upright_d=126, web=36, start=106, brace=40):
    solid = support_solid(w=w, d=d, h=h, cap_h=cap_h, upright_d=upright_d, web=web, start=start, brace=brace)
    return s3d.group("matching_cap_support", solid)


def matching_end_support(w=177, d=637, h=505.2, cap_h=70, upright_d=126, web=36, start=106, brace=40):
    solid = support_solid(w=w, d=d, h=h, cap_h=cap_h, upright_d=upright_d, web=web, start=start, brace=brace)
    return s3d.group("matching_end_support", solid)
