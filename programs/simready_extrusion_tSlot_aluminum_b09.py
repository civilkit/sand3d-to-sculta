# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-extrusion_tSlot_aluminum_b09).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "extrusion_tSlot_aluminum_b09" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/extrusion_tSlot_aluminum_b09, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def extrusion():
    bar = s3d.at(cellular_bar(), x=0, y=7, z=3)
    return s3d.assembly("extrusion", bar)


def cellular_bar(w=798, d=6753, h=640, pitch=160, main_w=98, main_h=122, side_w=100, side_h=82, cross_w=72, cross_h=100):
    stock = s3d.box("aluminium", w=w, d=h, h=d)
    main = s3d.extrude("tall_cells", s3d.superellipse(w=main_w, d=main_h, n=3), h=d)
    tall = s3d.at(main, on=s3d.grid(nx=2, ny=4, px=2*pitch, py=pitch), x=-pitch/2)
    stock = s3d.cut(stock, tall)
    side = s3d.extrude("wide_cells", s3d.superellipse(w=side_w, d=side_h, n=3), h=d)
    wide = s3d.at(side, on=s3d.grid(nx=2, ny=4, px=2*pitch, py=pitch), x=pitch/2)
    stock = s3d.cut(stock, wide)
    cross = s3d.extrude("cross_cells", s3d.poly([(-cross_w/2,-cross_h/2),(cross_w/2,-cross_h/2),(cross_w/3,0),(cross_w/8,cross_h/2),(-cross_w/8,cross_h/2),(-cross_w/3,0)]), h=d)
    cells = s3d.at(cross, on=s3d.grid(nx=5, ny=5, px=pitch, py=pitch))
    stock = s3d.cut(stock, cells)
    groove = s3d.extrude("edge_channels", s3d.superellipse(w=side_h, d=side_w, n=3), h=d)
    grooves = s3d.at(groove, on=s3d.grid(nx=2, ny=4, px=w, py=pitch))
    stock = s3d.cut(stock, grooves)
    stock = s3d.at(stock, rx=90, y=d/2, z=h/2)
    s3d.material(stock, "aluminium", color="#999999")
    return s3d.group("cellular_bar", stock)
