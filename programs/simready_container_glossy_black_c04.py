# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_glossy_black_c04).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_glossy_black_c04" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_glossy_black_c04, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def crate():
    body = s3d.at(panel_body(), z=0)
    frame = s3d.at(perimeter_frame(), z=9)
    cover = s3d.at(lid(), z=418)
    return s3d.assembly("crate", body, frame, cover)


def panel_body(w=574, d=373, h=420, r=4):
    body = s3d.extrude("panels", s3d.rect(w=w, d=d, r=r), h=h)
    s3d.material(body, kind="plastic", color="#55595b")
    return s3d.group("panel_body", body)


def perimeter_frame(w=600, d=400, h=414, t=2, projection=14, corner=12, bay=92, outer_bay=254, end_bay=155, lower=33, upper=351, middle=385):
    bands = []
    for level in (0, lower, upper, middle, h-t):
        band = frame_band(w=w, d=d, t=t, projection=projection, corner=corner)
        bands.append(s3d.at(band, z=level))
    ribs = []
    for x in (-outer_bay, -bay, bay, outer_bay):
        for side in (-1, 1):
            rib = s3d.box("long_rib", w=t, d=projection, h=h)
            ribs.append(s3d.at(rib, x=x, y=side*(d-projection)/2))
    for side in (-1, 1):
        for y in (-end_bay, end_bay):
            rib = s3d.box("end_rib", w=projection, d=t, h=h)
            ribs.append(s3d.at(rib, x=side*(w-projection)/2, y=y))
        for end in (-1, 1):
            rib = s3d.box("corner_rib", w=projection, d=t, h=h)
            ribs.append(s3d.at(rib, x=side*(w/2-corner), y=end*(d/2-corner), rz=side*end*45))
    for ob in bands + ribs:
        s3d.material(ob, kind="plastic", color="#74797b")
    return s3d.group("perimeter_frame", bands, ribs)


def frame_band(w, d, t, projection, corner):
    band = s3d.extrude("band", s3d.rect(w=w, d=d, r=corner), h=t)
    tool = s3d.extrude("inside", s3d.rect(w=w-2*projection, d=d-2*projection, r=t), h=t*3)
    return s3d.cut(band, s3d.at(tool, z=-t))


def lid(w=600, d=400, h=10.9, plate=4, inset=12, lip=2, r=12):
    top = s3d.extrude("lid_plate", s3d.rect(w=w, d=d, r=r), h=plate)
    rim = frame_band(w=w-2*inset, d=d-2*inset, t=h-plate, projection=lip, corner=r/2)
    rim = s3d.at(rim, z=plate-lip/2)
    top = s3d.join(top, rim)
    s3d.material(top, kind="plastic", color="#74797b")
    return s3d.group("lid", top)
