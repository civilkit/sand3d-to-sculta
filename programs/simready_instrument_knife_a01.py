# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-instrument_knife_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "instrument_knife_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/instrument_knife_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def letter_opener():
    blade_placed = s3d.at(blade(), x=-13.1, y=-78, z=0.1)
    waist_placed = s3d.at(waist(), x=-13.1, y=24.5, z=-0.3)
    return s3d.assembly("letter_opener", blade_placed, waist_placed)


def blade(w=17, d=186.2, h=5.8, tip_x=3, tip_w=0.15):
    solid = s3d.loft("blade",
        s3d.station(z=-d/2, w=tip_w, d=tip_w, x=tip_x, n=2),
        s3d.station(z=-82, w=10, d=1, n=1.3),
        s3d.station(z=-69, w=15, d=1.4, x=-1, n=1.3),
        s3d.station(z=-28, w=16, d=3, x=-0.5, n=1.5),
        s3d.station(z=13, w=w, d=4, n=1.6),
        s3d.station(z=d/2, w=w, d=4.2, n=1.7))
    solid = s3d.at(solid, rx=-90, z=h/2)
    s3d.material(solid, "steel", color="#a6a8aa")
    return s3d.group("blade_group", solid)


def waist(w=16.5, d=25, h=6.4):
    solid = s3d.loft("waist",
        s3d.station(z=-d/2-4, w=w, d=4.2, n=1.7),
        s3d.station(z=-d/2, w=15, d=h, n=2.2),
        s3d.station(z=-8.5, w=12, d=5.7, n=2.5),
        s3d.station(z=-1.5, w=9, d=4, n=2.7),
        s3d.station(z=3, w=8, d=4.2, n=2.5),
        s3d.station(z=8.5, w=10, d=h, n=3),
        s3d.station(z=d/2, w=12, d=h, n=6),
        s3d.station(z=d/2+5, w=13.5, d=4.8, n=6))
    solid = s3d.at(solid, rx=-90, z=h/2)
    s3d.material(solid, "steel", color="#a6a8aa")
    handle_placed = s3d.at(handle(), y=64.5, z=-0.7)
    return s3d.group("waist_group", solid, handle_placed)


def handle(w=18.3, d=110, h=7.7):
    solid = s3d.loft("handle",
        s3d.station(z=-d/2, w=11, d=6.4, n=5),
        s3d.station(z=-45, w=14, d=4.6, n=6),
        s3d.station(z=-30, w=16, d=h, n=6),
        s3d.station(z=10, w=w, d=h, n=5.5),
        s3d.station(z=38, w=17.5, d=h, n=5.5),
        s3d.station(z=49, w=12, d=h, n=4),
        s3d.station(z=d/2, w=0.3, d=5.5, n=2))
    solid = s3d.at(solid, rx=-90, z=h/2)
    s3d.material(solid, "steel", color="#a6a8aa")
    return s3d.group("handle_group", solid)
