# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-furniture_table_coffee_low_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "furniture_table_coffee_low_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/furniture_table_coffee_low_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bench():
    top_placed = s3d.at(top(), z=407.8)
    corner_posts_placed = s3d.at(corner_posts(), x=298.5, z=1)
    corner_posts_image = s3d.transform(s3d.copy(corner_posts_placed), mirror="x")
    lower_shelf_placed = s3d.at(lower_shelf(), z=137)
    end_bars_placed = s3d.at(end_bars(), z=311.5)
    bent_stretchers_placed = s3d.at(bent_stretchers(), z=1)
    return s3d.assembly("bench", top_placed, corner_posts_placed, corner_posts_image, lower_shelf_placed, end_bars_placed, bent_stretchers_placed)


def top(w=600, d=1200, h=36):
    slab = s3d.box("top", w=w, d=d, h=h)
    s3d.material(slab, "painted_metal", color="#898b89")
    return s3d.group("top_group", slab)


def corner_posts(w=3, d=1200, h=412, end_depth=59):
    posts = s3d.at(s3d.box("posts", w=w, d=end_depth, h=h), on=s3d.grid(nx=1, ny=2, py=d-end_depth))
    s3d.material(posts, "painted_metal", color="#898b89")
    return s3d.group("corner_posts_group", posts)


def lower_shelf(w=600, d=1200, h=30, inset=3, slab_h=11, slab_z=15):
    shelf = s3d.at(s3d.box("shelf", w=w-2*inset, d=d, h=slab_h), z=slab_z)
    s3d.material(shelf, "painted_metal", color="#898b89")
    return s3d.group("lower_shelf_group", shelf)


def end_bars(w=600, d=1200, h=11, bar_depth=20):
    bars = s3d.at(s3d.box("bars", w=w, d=bar_depth, h=h), on=s3d.grid(nx=1, ny=2, py=d-bar_depth))
    s3d.material(bars, "painted_metal", color="#898b89")
    return s3d.group("end_bars_group", bars)


def bent_stretchers(w=600, d=1200, h=30, band_depth=59, t=3, bend_x=232, raised_x=190, foot_z=5, rise=22):
    outline = s3d.poly([(-w/2,foot_z),(-bend_x,foot_z),(-raised_x,foot_z+rise),(raised_x,foot_z+rise),(bend_x,foot_z),(w/2,foot_z),(w/2,foot_z+t),(bend_x,foot_z+t),(raised_x,foot_z+rise+t),(-raised_x,foot_z+rise+t),(-bend_x,foot_z+t),(-w/2,foot_z+t)])
    band = s3d.at(s3d.extrude("bent_band", outline, h=band_depth), rx=90, y=d/2)
    other = s3d.at(s3d.copy(band), y=-d/2+band_depth)
    s3d.material(band, "painted_metal", color="#898b89")
    s3d.material(other, "painted_metal", color="#898b89")
    return s3d.group("bent_stretchers_group", band, other)
