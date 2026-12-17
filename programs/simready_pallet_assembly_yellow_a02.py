# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pallet_assembly_yellow_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pallet_assembly_yellow_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pallet_assembly_yellow_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pallet_stack():
    base = s3d.at(pallet_base(), z=0)
    stack = s3d.at(layered_stack(), y=-3, z=106)
    return s3d.assembly("pallet_stack", base, stack)


def pallet_base(w=900, d=900, h=118, runner_w=107, runner_h=21, rail_w=32, rail_h=88, deck_t=8, board_w=90):
    runners = s3d.at(s3d.box("runners", w=runner_w, d=d, h=runner_h), on=s3d.grid(nx=3, px=396))
    rails = s3d.at(s3d.box("rails", w=w, d=rail_w, h=rail_h), on=s3d.grid(nx=1, ny=3, py=432), z=runner_h-1)
    deck = s3d.at(s3d.box("deck", w=board_w, d=d, h=deck_t), on=s3d.grid(nx=4, px=200), z=h-deck_t)
    solid = s3d.join(runners[0], runners[1:], rails)
    s3d.material(solid, kind="pine", color="#9a896a")
    s3d.material(deck, kind="pine", color="#9a896a")
    return s3d.group("pallet_base", solid, deck)


def layered_stack(w=902, d=908, h=384, n=40, wall=5):
    levels = [(0,w,d),(16,w,d),(48,858,870),(146,858,870),(161,876,900),(176,854,870),(270,850,864),(h,850,866)]
    sections = []
    for low, high in zip(levels, levels[1:]):
        z, width, depth = low
        zz, ww, dd = high
        for fraction in (0,0.15,0.85):
            sections.append(s3d.station(z=z+(zz-z)*fraction,w=width+(ww-width)*fraction,d=depth+(dd-depth)*fraction,n=n))
    sections.append(s3d.station(z=h,w=levels[-1][1],d=levels[-1][2],n=n))
    solid = s3d.loft("stack", *sections)
    cavity = s3d.at(s3d.extrude("cavity", s3d.rect(w=830,d=842,r=15), h=h), z=wall)
    solid = s3d.cut(solid, cavity)
    s3d.material(solid, kind="plastic", color="#a3a39a", roughness=0.8)
    border = s3d.at(top_border(), z=h-1)
    return s3d.group("layered_stack", solid, border)


def top_border(w=850, d=866, h=24, inset_w=640, inset_d=680, recess=12, slope=65, n=40):
    solid = s3d.loft("rim", s3d.station(z=0,w=w,d=d,n=n), s3d.station(z=h/2,w=w,d=d,n=n), s3d.station(z=h,w=w-18,d=d-18,n=n))
    opening = s3d.loft("inset", s3d.station(z=h-recess,w=inset_w,d=inset_d,n=12), s3d.station(z=h+1,w=inset_w+slope,d=inset_d+slope,n=12))
    solid = s3d.cut(solid, opening)
    s3d.material(solid, kind="plastic", color="#a3a39a", roughness=0.8)
    return s3d.group("top_border", solid)
