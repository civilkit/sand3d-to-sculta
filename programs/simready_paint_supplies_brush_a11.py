# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_supplies_brush_a11).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_supplies_brush_a11" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_supplies_brush_a11, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def shaft():
    main = s3d.at(tapered_shaft(), x=7.755, y=29.308, z=0.117)
    return s3d.assembly("shaft", main)


def tapered_shaft(w=6.4, d=196, h=7, tip=4, mid=5.5):
    body = s3d.loft("shaft_body",
        s3d.station(z=-d/2, w=w, d=w, y=-h/2),
        s3d.station(z=-76, w=6, d=6, y=-h/2, n=3),
        s3d.station(z=-61, w=6, d=6, y=-h/2, n=3),
        s3d.station(z=-45, w=7, d=6.5, y=-3.2),
        s3d.station(z=-14, w=6, d=6, y=-3.1),
        s3d.station(z=18, w=mid, d=mid, y=-3),
        s3d.station(z=65, w=4.7, d=4.7, y=-2.8),
        s3d.station(z=d/2, w=tip, d=tip, y=-2.7))
    body = s3d.at(body, rx=-90)
    s3d.material(body, "steel", color="#888888")
    end = s3d.at(shaped_end(), y=-120.3, z=0.4)
    return s3d.group("tapered_shaft", body, end)


def shaped_end(w=7.928, d=44, h=6.6, flat=2.2):
    end = s3d.loft("formed_end",
        s3d.station(z=-d/2, w=w-2, d=flat, y=-h/2),
        s3d.station(z=-d/2+3, w=w, d=flat, y=-h/2, n=3),
        s3d.station(z=-8, w=w, d=flat, y=-h/2, n=4),
        s3d.station(z=-2, w=7, d=4, y=-h/2),
        s3d.station(z=5, w=7, d=6, y=-h/2),
        s3d.station(z=12, w=7, d=h, y=-h/2),
        s3d.station(z=d/2+1, w=6.4, d=6.4, y=-h/2))
    end = s3d.at(end, rx=-90)
    s3d.material(end, "steel", color="#888888")
    return s3d.group("shaped_end", end)
