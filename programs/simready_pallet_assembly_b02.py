# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_assembly_b02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_assembly_b02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_assembly_b02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet_load():
    base = s3d.at(pallet(), x=46, y=-22, rz=-1.5)
    load = s3d.at(body(), x=43, y=-23, z=101, rz=-1.5)
    return s3d.assembly('pallet_load', base, load)


def pallet(w=900, d=904, h=101, runner=112, t=18, support=54):
    runners = s3d.at(s3d.box('runners', w=runner, d=d, h=t), on=s3d.grid(nx=3, px=(w-runner)/2))
    rails = s3d.at(s3d.box('cross_rails', w=w, d=support, h=h-2*t), on=s3d.grid(nx=1, ny=3, py=(d-support)/2), z=t-1)
    boards = s3d.at(s3d.box('deck_boards', w=runner, d=d, h=t), on=s3d.grid(nx=6, px=(w-runner)/5), z=h-t-2)
    for ob in (runners, rails, boards):
        s3d.material(ob, 'pine', color='#ad9169')
    return s3d.group('pallet', runners, rails, boards)


def body(w=883, d=890, h=1198):
    solid = s3d.box('load', w=w, d=d, h=h)
    s3d.material(solid, 'plastic', color='#aaa69a')
    a = s3d.at(broad_diagonal(), y=d/2, z=-1)
    b = s3d.at(end_triangles(), y=-d/2, z=-1)
    c = s3d.at(side_triangles(), x=-w/2, z=-1)
    e = s3d.at(side_band(), x=w/2, z=-1)
    return s3d.group('body', solid, a, b, c, e)


def broad_diagonal(w=883, d=55, h=630, band=85, t=6):
    profile = s3d.poly([(-w/2,0),(-w/2,h),(w/2,60),(w/2,0)])
    panel = s3d.at(s3d.extrude('wrap_panel', profile, h=t), rx=85, y=t-2)
    edge = s3d.poly([(-w/2,h-band),(-w/2,h),(w/2,60),(w/2,0)])
    hem = s3d.at(s3d.extrude('diagonal_hem', edge, h=t*2), rx=85, y=t-2)
    s3d.join(panel, hem)
    s3d.material(panel, 'plastic', color='#d0cec4')
    return s3d.group('broad_diagonal', panel)


def end_triangles(w=883, d=52, h=340, t=6):
    outline = s3d.poly([(-w/2,0),(-w/3,h),(-w/4,h/2),(w/2,0)])
    panel = s3d.at(s3d.extrude('front_wrap', outline, h=t), rx=99, y=2)
    fold = s3d.poly([(-w/2,0),(-w/3,h),(-w/4,h/2),(-w/3,0)])
    hem = s3d.at(s3d.extrude('front_fold', fold, h=t*2), rx=99, y=2)
    s3d.join(panel, hem)
    s3d.material(panel, 'plastic', color='#d0cec4')
    return s3d.group('end_triangles', panel)


def side_triangles(w=42, d=890, h=350, t=6):
    profile = s3d.poly([(-d/2,0),(d/2,h),(d/2,0)])
    panel = s3d.at(s3d.extrude('side_wrap', profile, h=t), rx=85, rz=90, x=-t/2)
    fold_profile = s3d.poly([(-d/3,0),(d/2-60,h),(d/2-150,h-30),(0,0)])
    fold = s3d.at(s3d.extrude('raised_side_fold', fold_profile, h=t*2), rx=85, rz=90, x=-t)
    s3d.join(panel, fold)
    s3d.material(panel, 'plastic', color='#d0cec4')
    return s3d.group('side_triangles', panel)


def side_band(w=26, d=890, h=130, t=6):
    profile = s3d.poly([(-d/2,0),(-d/2,h),(d/2,h/2),(d/2,0)])
    ob = s3d.at(s3d.extrude('low_side_wrap', profile, h=t), rx=95, rz=90, x=-2)
    s3d.material(ob, 'plastic', color='#d0cec4')
    return s3d.group('side_band', ob)
