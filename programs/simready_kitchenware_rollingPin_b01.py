# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_rollingPin_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_rollingPin_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_rollingPin_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rolling_pin():
    body = s3d.at(roller(), z=0.03)
    return s3d.assembly("rolling_pin", body)


def roller(w=49.97, d=260, h=52.96, handle_z=14):
    body = s3d.extrude("roller", s3d.ellipse(w=w, d=h), h=d)
    body = s3d.at(body, rx=90, y=d/2, z=h/2)
    s3d.material(body, "birch", color="#c49a65")
    grip = s3d.at(handle(), y=d/2-1, z=handle_z)
    twin = s3d.at(matching_handle(), y=-d/2+1, z=handle_z)
    return s3d.group("roller_group", body, grip, twin)


def handle(w=23, d=94.5, h=24):
    grip = grip_shape(w=w, d=d, h=h)
    grip = s3d.at(grip, rx=-90, z=h/2)
    s3d.material(grip, "birch", color="#c49a65")
    return s3d.group("handle_group", grip)


def grip_shape(w, d, h):
    return s3d.loft("grip",
        s3d.station(z=0, w=w, d=h),
        s3d.station(z=9, w=18, d=19),
        s3d.station(z=23, w=11, d=12),
        s3d.station(z=37, w=11, d=12),
        s3d.station(z=51, w=15, d=16),
        s3d.station(z=65, w=19, d=20),
        s3d.station(z=72, w=19, d=21),
        s3d.station(z=79, w=18, d=19),
        s3d.station(z=86, w=15, d=16),
        s3d.station(z=93, w=6, d=7),
        s3d.station(z=d, w=0.1, d=0.1))


def matching_handle(w=23, d=94.5, h=24):
    grip = grip_shape(w=w, d=d, h=h)
    grip = s3d.at(grip, rx=90, z=h/2)
    s3d.material(grip, "birch", color="#c49a65")
    return s3d.group("matching_handle_group", grip)
