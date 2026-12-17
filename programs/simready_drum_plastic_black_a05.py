# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-drum_plastic_black_a05).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "drum_plastic_black_a05" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/drum_plastic_black_a05, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def drum():
    drum_body_placed = s3d.at(drum_body(), x=3.586, y=2.151)
    top_lid_placed = s3d.at(top_lid(), x=3.586, y=2.151, z=712)
    return s3d.assembly("drum", drum_body_placed, top_lid_placed)


def drum_body(r=238.5, h=718, bottom_r=200, hoop_z=258, hoop_pitch=203, wire=8):
    profile = s3d.poly([(0, 1), (bottom_r, 1), s3d.spline([(bottom_r, 1), (219, 12), (234, 31), (r, 51)]), (r, 480), s3d.spline([(r, 480), (234, 600), (218, 709), (221, h)]), (0, h)])
    solid = s3d.revolve("body", profile)
    hoop = s3d.at(s3d.torus("lower_hoop", d=r*2, d_wire=wire), z=hoop_z-wire/2)
    upper = s3d.at(s3d.copy(hoop), z=hoop_z+hoop_pitch-wire/2)
    solid = s3d.join(solid, hoop, upper)
    s3d.material(solid, kind="painted_metal", color="#314d69", roughness=0.45)
    return s3d.group("drum_body_group", solid)


def top_lid(d=474, h=20, lip=10, plate_d=438, plate_z=15, plate_t=4):
    solid = s3d.at(s3d.cylinder("lid_plate", d=plate_d+lip, h=plate_t), z=plate_z)
    rim = s3d.at(s3d.torus("rolled_rim", d=d-lip, d_wire=lip), z=h-lip)
    slope = s3d.revolve("rim_seat", s3d.poly([(plate_d/2, plate_z), (d/2-lip/2, h-lip), (d/2-lip/2, h-lip/2), (plate_d/2, plate_z+plate_t)]))
    solid = s3d.join(solid, rim, slope)
    s3d.material(solid, kind="painted_metal", color="#314d69", roughness=0.45)
    large_bung_placed = s3d.at(large_bung(), x=-93.6, y=-104.2, z=8.6)
    small_bung_placed = s3d.at(small_bung(), x=105.4, y=117.8, z=8)
    return s3d.group("top_lid_group", solid, large_bung_placed, small_bung_placed)


def large_bung(d=86, h=15.4, collar_d=76, plug_d=62):
    solid = s3d.cylinder("bung_base", d=d, h=h/2)
    collar = s3d.at(s3d.tube("bung_collar", d=collar_d, d_in=plug_d, h=h/2), z=h/2)
    plug = s3d.at(s3d.cylinder("bung_plug", d=plug_d, h=h/3), z=h/2)
    solid = s3d.join(solid, collar, plug)
    s3d.material(solid, kind="steel", color="#777b7d", roughness=0.5)
    return s3d.group("large_bung_group", solid)


def small_bung(d=48, h=12, collar_d=38, plug_d=28):
    solid = s3d.cylinder("bung_base", d=d, h=h/2)
    collar = s3d.at(s3d.tube("bung_collar", d=collar_d, d_in=plug_d, h=h/2), z=h/2)
    plug = s3d.at(s3d.cylinder("bung_plug", d=plug_d, h=h/3), z=h/2)
    solid = s3d.join(solid, collar, plug)
    s3d.material(solid, kind="steel", color="#777b7d", roughness=0.5)
    return s3d.group("small_bung_group", solid)
