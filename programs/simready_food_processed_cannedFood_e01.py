# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_cannedFood_e01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_cannedFood_e01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_cannedFood_e01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def can():
    # Measured common axis and the bottom elevations of the body and end pressings.
    body = s3d.at(can_body(), x=-0.71, y=-0.24, z=4)
    top = s3d.at(top_end(), x=-0.71, y=-0.24, z=114)
    bottom = s3d.at(bottom_end(), x=-0.71, y=-0.24, z=0)
    return s3d.assembly("can", body, top, bottom)


def can_body(d=83, h=110.8):
    wall = s3d.cylinder("wall", d=d, h=h)
    s3d.material(wall, "steel", color="#929493")
    return s3d.group("can_body", wall)


def top_end(d=85.47, h=5.3, centre_r=16.5, pitch=6.1, rise=1.1, skin=1):
    end = pressed_end(d=d, h=h, centre_r=centre_r, pitch=pitch, rise=rise, skin=skin)
    return s3d.group("top_end", end)


def pressed_end(d, h, centre_r, pitch, rise, skin):
    pts = [(0, 0), (d/2-skin, 0), (d/2-skin, h/2), (d/2, h-skin/2), (d/2-skin/2, h), (d/2-2*skin, h), (d/2-3*skin, skin)]
    for i in reversed(range(4)):
        r = centre_r+i*pitch
        pts.extend([(r+rise*2, skin), (r+rise, skin+rise), (r, skin)])
    pts.append((0, skin))
    end = s3d.revolve("pressed_metal", s3d.poly(pts))
    s3d.material(end, "steel", color="#929493")
    return end


def bottom_end(d=85.47, h=5.3, centre_r=16.5, pitch=6.1, rise=1.1, skin=1):
    end = pressed_end(d=d, h=h, centre_r=centre_r, pitch=pitch, rise=rise, skin=skin)
    end = s3d.at(end, rx=180, z=h)
    return s3d.group("bottom_end", end)
