# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_gray_c04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_gray_c04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_gray_c04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def crate():
    body = s3d.at(crate_body(), z=0)
    rails = s3d.at(perimeter_rails(), z=9)
    posts = s3d.at(corner_posts(), x=282, z=9)
    twin = s3d.transform(s3d.copy(posts), mirror="x")
    top = s3d.at(lid(), z=418)
    return s3d.assembly("crate", body, rails, posts, twin, top)


def crate_body(w=574, d=374, h=418, strip=3, pitch=184, projection=13):
    body = s3d.extrude("panels", s3d.rect(w=w, d=d, r=3), h=h)
    ribs = s3d.at(s3d.box("bay_dividers", w=strip, d=d+projection*2, h=h), on=s3d.grid(nx=2, px=pitch))
    body = s3d.join(body, ribs)
    s3d.material(body, kind="plastic", color="#50545a")
    return s3d.group("crate_body", body)


def perimeter_rails(w=600, d=400.8, h=414, thickness=3, reach=14, radius=16, lower_pitch=33, upper_pitch=34):
    rail = rail_ring(w=w, d=d, thickness=thickness, reach=reach, radius=radius)
    low = s3d.at(rail, z=0)
    low_next = s3d.at(s3d.copy(low), z=lower_pitch)
    upper = s3d.at(s3d.copy(low), z=h-64)
    upper_next = s3d.at(s3d.copy(low), z=h-64+upper_pitch)
    return s3d.group("perimeter_rails", low, low_next, upper, upper_next)


def rail_ring(w, d, thickness, reach, radius):
    rail = s3d.extrude("rail", s3d.rect(w=w, d=d, r=radius), h=thickness)
    rail = s3d.cut(rail, s3d.extrude("inside", s3d.rect(w=w-reach*2, d=d-reach*2, r=radius/2), h=thickness*3, both=True))
    s3d.material(rail, kind="plastic", color="#747980")
    return rail


def corner_posts(w=36, d=400, h=414, strip=3, inset=27, short_pitch=310, reach=14):
    long_rib = s3d.at(s3d.box("corner_upright", w=strip, d=d, h=h), x=-inset)
    short_ribs = s3d.at(s3d.box("end_uprights", w=w, d=strip, h=h), on=s3d.grid(nx=1, ny=2, py=short_pitch))
    diagonal = s3d.at(s3d.box("corner_fold", w=strip, d=reach, h=h), x=w/3, y=d/2-reach/2, rz=-45)
    diagonal_back = s3d.transform(s3d.copy(diagonal), mirror="y")
    for ob in [long_rib, short_ribs, diagonal, diagonal_back]:
        s3d.material(ob, kind="plastic", color="#747980")
    return s3d.group("corner_posts", long_rib, short_ribs, diagonal, diagonal_back)


def lid(w=600, d=400.8, h=10.9, plate=4, rim_w=576, rim_d=376, rim_t=3):
    top = s3d.extrude("lid_plate", s3d.rect(w=w, d=d, r=16), h=plate)
    rim = s3d.at(rail_ring(w=rim_w, d=rim_d, thickness=h-plate, reach=rim_t, radius=5), z=plate-0.2)
    top = s3d.join(top, rim)
    s3d.material(top, kind="plastic", color="#747980")
    return s3d.group("lid", top)
