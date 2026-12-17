# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-handTool_hammer_sledge_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "handTool_hammer_sledge_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/handTool_hammer_sledge_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rock_hammer():
    head_placed = s3d.at(head(), x=-41.6, y=-125.8, z=0.1)
    shaft_placed = s3d.at(shaft(), x=-36.5, y=-4.5, z=9.7)
    return s3d.assembly("rock_hammer", head_placed, shaft_placed)


def head(w=138.1, d=45, h=45.2, shoulder=29.6, wedge_root=-17.4, tip=5, striking_length=47, rim=1.2):
    outline = s3d.poly([(-w/2,-tip/2),(wedge_root,-d/2),(shoulder,-d/2),(shoulder,d/2),(wedge_root,d/2),(-w/2,tip/2)])
    blade = s3d.extrude("wedge", outline, h=h)
    end = s3d.cylinder("striking_end", d=d, h=striking_length)
    end = s3d.fillet(end, r=rim, edges="top")
    end = s3d.at(end, x=w/2-striking_length, z=h/2, ry=90)
    solid = s3d.join(blade, end)
    s3d.material(solid, "steel", color="#777b80")
    return s3d.group("head_group", solid)


def shaft(w=35, d=225, h=26, waist_w=26, waist_h=19, waist_y=0, grip_y=174):
    solid = s3d.loft("shaft", s3d.station(z=-d/2,w=w,d=h,n=2.2), s3d.station(z=waist_y,w=waist_w,d=waist_h,n=2.2), s3d.station(z=d/2,w=30,d=22,n=2.2))
    solid = s3d.at(solid, rx=-90, z=h/2)
    s3d.material(solid, "steel", color="#898d90")
    grip_placed = s3d.at(grip(), x=0.5, y=grip_y, z=-5)
    return s3d.group("shaft_group", solid, grip_placed)


def grip(w=46, d=152.2, h=36, start_w=29, start_h=24, middle_w=35, middle_h=26, flare_y=67, cap_y=76.1, cap_w=27, band_pitch=17, band_rise=1):
    sections = []
    for i in range(6):
        level = -d/2 + i*band_pitch
        width = start_w + (middle_w-start_w)*i/5
        depth = start_h + (middle_h-start_h)*i/5
        sections.append(s3d.station(z=level,w=width,d=depth))
        sections.append(s3d.station(z=level+band_rise*2,w=width+band_rise*2,d=depth+band_rise))
        sections.append(s3d.station(z=level+band_rise*5,w=width,d=depth))
    sections.extend([s3d.station(z=20,w=36,d=26), s3d.station(z=42,w=39,d=28), s3d.station(z=flare_y,w=w,d=h-2), s3d.station(z=cap_y-3,w=45,d=h-1), s3d.station(z=cap_y,w=cap_w,d=h)])
    solid = s3d.loft("grip", *sections)
    solid = s3d.at(solid, rx=-90, z=h/2)
    s3d.material(solid, "rubber", color="#292b2d")
    return s3d.group("grip_group", solid)
