# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-blood_glucosemeter_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "blood_glucosemeter_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/blood_glucosemeter_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pocket_device():
    main = s3d.at(body(), x=-2, y=5, z=0.7)
    return s3d.assembly("pocket_device", main)


def body(w=117, d=191, h=24.5, r=17, lower_r=7):
    base = s3d.extrude("housing", s3d.rect(w=w, d=d, r=r), h=h)
    base = s3d.fillet(base, r=lower_r, edges="bottom")
    base = s3d.fillet(base, r=2.5, edges="top")
    s3d.material(base, kind="plastic", color="#303338")
    rim = s3d.at(face_rim(), z=22)
    strip = s3d.at(projecting_strip(), x=-2, y=-109, z=18.6)
    controls = s3d.at(control_bank(), x=-58, y=-48, z=10.3)
    keys = s3d.at(side_keys(), x=57.5, y=-48.5, z=10.8)
    return s3d.group("body_group", base, rim, strip, controls, keys)


def face_rim(w=114, d=188, h=3.3, r=16, t=1.5, notch=24):
    rim = s3d.extrude("raised_rim", s3d.rect(w=w, d=d, r=r), h=h)
    tool = s3d.extrude("rim_inset", s3d.rect(w=w-2*t, d=d-2*t, r=r-t), h=h)
    tool = s3d.at(tool, z=t)
    rim = s3d.cut(rim, tool)
    opening = s3d.at(s3d.box("exit_notch", w=notch, d=4*t, h=h), y=-d/2, z=t)
    rim = s3d.cut(rim, opening)
    s3d.material(rim, kind="rubber", color="#24272a")
    return s3d.group("face_rim_group", rim)


def projecting_strip(w=9, d=38, h=1.4):
    strip = s3d.extrude("strip", s3d.rect(w=w, d=d, r=h), h=h)
    s3d.material(strip, kind="rubber", color="#373a3d")
    return s3d.group("projecting_strip_group", strip)


def control_bank(w=5, d=51, h=8):
    pad = s3d.extrude("control_pad", s3d.rect(w=w, d=d/2.5, r=w/2), h=h)
    pad = s3d.at(pad, y=-d/4)
    second = s3d.at(s3d.copy(pad), y=d/4)
    s3d.material(pad, kind="plastic", color="#42454a")
    s3d.material(second, kind="plastic", color="#42454a")
    return s3d.group("control_bank_group", pad, second)


def side_keys(w=2, d=35, h=7, count=6):
    key = s3d.box("key", w=w, d=d/(count*2), h=h)
    keys = s3d.at(key, on=s3d.grid(nx=1, ny=count, py=d/count))
    s3d.material(keys, kind="plastic", color="#42454a")
    return s3d.group("side_keys_group", keys)
