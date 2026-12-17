# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-structure_beam_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "structure_beam_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/structure_beam_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def truss():
    base = s3d.at(lower_rail(), x=-30.57, y=-33.32, z=0)
    return s3d.assembly('truss', base)


def lower_rail(w=269.6, d=5400, h=399, flange=50, web=101):
    rail = rail_section(w=w, d=d, h=h, flange=flange, web=web)
    top = s3d.at(upper_rail(), x=0, y=0, z=1497)
    upright = s3d.at(central_upright(), x=0, y=4.32, z=388)
    diagonal = s3d.at(rising_brace(), x=0, y=-1260.68, z=292)
    other = s3d.at(returning_brace(), x=0, y=1269.32, z=292)
    return s3d.group('lower_rail', rail, top, upright, diagonal, other)


def rail_section(w, d, h, flange, web, plate_w=218, plate_d=100, plate_t=13, plate_z=110, end_pitch=5284):
    bottom = s3d.box('flange', w=w, d=d, h=flange)
    middle = s3d.at(s3d.box('web', w=web, d=d, h=h-flange), z=flange/2)
    upper = s3d.at(s3d.box('flange_top', w=w, d=d, h=flange), z=h-flange)
    rail = s3d.join(bottom, middle, upper)
    plate = s3d.box('connection_plate', w=plate_w, d=plate_d, h=plate_t)
    plates = s3d.at(plate, on=s3d.grid(nx=1, ny=2, py=end_pitch), z=plate_z)
    next_plates = s3d.at(s3d.box('connection_plate', w=plate_w, d=plate_d, h=plate_t), on=s3d.grid(nx=1, ny=2, py=end_pitch), z=h-plate_z-plate_t)
    rail = s3d.join(rail, plates, next_plates)
    s3d.material(rail, 'steel', color='#808386')
    return rail


def upper_rail(w=269.6, d=5400, h=399, flange=50, web=101):
    rail = rail_section(w=w, d=d, h=h, flange=flange, web=web)
    return s3d.group('upper_rail', rail)


def central_upright(w=145, d=99, h=1120, flange=21, web=24):
    outline = s3d.poly([(-w/2,-d/2),(w/2,-d/2),(w/2,-d/2+flange),(web/2,-d/2+flange),(web/2,d/2-flange),(w/2,d/2-flange),(w/2,d/2),(-w/2,d/2),(-w/2,d/2-flange),(-web/2,d/2-flange),(-web/2,-d/2+flange),(-w/2,-d/2+flange)])
    post = s3d.extrude('upright', outline, h=h)
    s3d.material(post, 'steel', color='#808386')
    return s3d.group('central_upright', post)


def rising_brace(w=150, length=2830, thickness=138, angle=24.1, center_h=640):
    bar = s3d.extrude('diagonal', s3d.rect(w=w, d=length, r=12), h=thickness, both=True)
    bar = s3d.at(bar, rx=-angle, z=center_h)
    s3d.material(bar, 'steel', color='#808386')
    return s3d.group('rising_brace', bar)


def returning_brace(w=150, length=2830, thickness=138, angle=24.1, center_h=640):
    bar = s3d.extrude('diagonal', s3d.rect(w=w, d=length, r=12), h=thickness, both=True)
    bar = s3d.at(bar, rx=angle, z=center_h)
    s3d.material(bar, 'steel', color='#808386')
    return s3d.group('returning_brace', bar)
