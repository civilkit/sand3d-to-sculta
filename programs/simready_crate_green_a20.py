# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-crate_green_a20).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "crate_green_a20" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/crate_green_a20, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def lattice_tray():
    floor_placed = s3d.at(floor(), x=-4.3, y=6.4, z=0.5)
    rim_placed = s3d.at(rim(), x=-4.3, y=6.4, z=82.9)
    long_wall_placed = s3d.at(long_wall(), x=-202.3, y=6.4, z=7)
    long_wall_image = s3d.transform(s3d.copy(long_wall_placed), mirror="x", x=-8.6)
    end_wall_placed = s3d.at(end_wall(), x=-4.3, y=-291.6, z=7)
    opposite_end_wall_placed = s3d.at(opposite_end_wall(), x=-4.3, y=304.4, z=7)
    return s3d.assembly("lattice_tray", floor_placed, rim_placed, long_wall_placed, long_wall_image, end_wall_placed, opposite_end_wall_placed)


def floor(w=390, d=590, h=5, border=10, px=38.4, py=15, hw=30, hd=24):
    mesh = diamond_mesh(w=w-border*2, d=d-border*2, t=h, px=px, py=py, hw=hw, hd=hd)
    band = s3d.box("floor_band", w=w, d=d, h=h)
    band = s3d.cut(band, s3d.box("inside", w=w-border*2, d=d-border*2, h=h*2))
    mesh = s3d.join(band, mesh)
    s3d.material(mesh, "plastic", color="#777b78")
    return s3d.group("floor_group", mesh)


def diamond_mesh(w, d, t, px, py, hw, hd):
    sheet = s3d.box("lattice", w=w, d=d, h=t)
    diamond = s3d.poly(pts=[(-hw/2,0),(0,-hd/2),(hw/2,0),(0,hd/2)])
    tool = s3d.extrude("diamond", diamond, h=t*3)
    tools = s3d.at(tool, on=s3d.grid(nx=int(w/px)+2, ny=int(d/py)+2, px=px, py=py, stagger=True), z=-t)
    return s3d.cut(sheet, tools)


def rim(w=413.7, d=613.4, h=8, band=16):
    lip = s3d.extrude("rim", s3d.rect(w=w, d=d, r=6), h=h)
    lip = s3d.cut(lip, s3d.box("opening", w=w-band*2, d=d-band*2, h=h*2))
    s3d.material(lip, "plastic", color="#777b78")
    return s3d.group("rim_group", lip)


def long_wall(w=17.7, d=600, h=80, skin=3, panel=180, corner=53, rail=9, px=14.1, py=9, hw=11, hd=13):
    wall = s3d.box("wall", w=skin, d=d, h=h)
    for sign in [-1,1]:
        span = (d-panel)/2-corner
        y = sign*(panel/2+span/2)
        opening = s3d.at(s3d.box("window", w=w*2, d=span, h=h-rail*2), y=y, z=rail)
        wall = s3d.cut(wall, opening)
        mesh = diamond_mesh(w=span, d=h-rail*2, t=skin, px=px, py=py, hw=hw, hd=hd)
        mesh = s3d.at(mesh, rx=90, rz=90, x=w/2-skin, y=y, z=h/2)
        wall = s3d.join(wall, mesh)
    lower = s3d.box("lower_band", w=w, d=d, h=rail)
    wall = s3d.join(wall, lower)
    s3d.material(wall, "plastic", color="#999999")
    return s3d.group("long_wall_group", wall)


def end_wall(w=396, d=17.4, h=80, skin=3, center=174, corner=53, rail=9, handle_w=145, handle_h=28, px=14.1, py=9, hw=11, hd=13):
    wall = s3d.box("end", w=w, d=skin, h=h)
    for sign in [-1,1]:
        span = (w-center)/2-corner
        x = sign*(center/2+span/2)
        wall = s3d.cut(wall, s3d.at(s3d.box("window", w=span, d=d*2, h=h-rail*2), x=x, z=rail))
        mesh = diamond_mesh(w=span, d=h-rail*2, t=skin, px=px, py=py, hw=hw, hd=hd)
        mesh = s3d.at(mesh, rx=90, x=x, y=d/2-skin/2, z=h/2)
        wall = s3d.join(wall, mesh)
    wall = s3d.cut(wall, s3d.at(s3d.box("hand_opening", w=handle_w, d=d*2, h=handle_h), z=h-rail-handle_h))
    wall = s3d.join(wall, s3d.box("lower_band", w=w, d=d, h=rail))
    s3d.material(wall, "plastic", color="#999999")
    return s3d.group("end_wall_group", wall)


def opposite_end_wall(w=396, d=17.4, h=80, skin=3, center=174, corner=53, rail=9, handle_w=145, handle_h=28, px=14.1, py=9, hw=11, hd=13):
    wall = s3d.box("opposite_end", w=w, d=skin, h=h)
    for sign in [-1,1]:
        span = (w-center)/2-corner
        x = sign*(center/2+span/2)
        wall = s3d.cut(wall, s3d.at(s3d.box("window", w=span, d=d*2, h=h-rail*2), x=x, z=rail))
        mesh = diamond_mesh(w=span, d=h-rail*2, t=skin, px=px, py=py, hw=hw, hd=hd)
        mesh = s3d.at(mesh, rx=90, x=x, y=-d/2+skin, z=h/2)
        wall = s3d.join(wall, mesh)
    wall = s3d.cut(wall, s3d.at(s3d.box("hand_opening", w=handle_w, d=d*2, h=handle_h), z=h-rail-handle_h))
    wall = s3d.join(wall, s3d.box("lower_band", w=w, d=d, h=rail))
    s3d.material(wall, "plastic", color="#999999")
    return s3d.group("opposite_end_wall_group", wall)
