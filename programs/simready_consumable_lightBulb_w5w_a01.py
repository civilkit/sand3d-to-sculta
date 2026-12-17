# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_lightBulb_w5w_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_lightBulb_w5w_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_lightBulb_w5w_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def capsule():
    body = s3d.at(capsule_body(), x=2.661, y=3.028, z=0.019)
    return s3d.assembly("capsule", body)


def capsule_body(w=9.88, h=9.925, center_y=3.03, tongue_h=3.2, middle_pitch=2.5):
    # Measured axial positions and circular diameters at the rounded ends.
    axial_diameters = [(-5.7,5.0),(-5,7.8),(-4,9.3),(-2.7,w),(7.5,w),(9,9.3),(10,8.3),(11,6.6),(12,4.1),(12.60,0.3)]
    # Equal sections keep the long cylindrical middle straight.
    axial_diameters.extend([(0,w),(middle_pitch,w),(2*middle_pitch,w)])
    sections = [s3d.station(z=y-center_y, w=diam, d=diam, n=1.95) for y, diam in sorted(axial_diameters)]
    solid = s3d.loft("rounded_body", *sections)
    solid = s3d.at(solid, rx=-90, z=h/2)
    s3d.material(solid, "rubber", color="#303035")
    tongue = s3d.at(ribbed_tongue(), y=-9.342-center_y, z=(h-tongue_h)/2)
    return s3d.group("capsule_body", solid, tongue)


def ribbed_tongue(w=8, d=8.8, h=3.2, strip_w=2.5, core_h=2.2, rail_w=0.25, rail_h=0.6, rail_l=6.4, rail_pitch=1.15):
    base = s3d.box("tongue_base", w=w, d=d-0.5, h=core_h*0.7)
    base = s3d.fillet(base, r=core_h/3)
    base = s3d.at(base, z=(h-core_h*0.7)/2, y=0.25)
    strips = []
    # Measured strip offsets and staggered lengths.
    strip_lengths = [(-2.6,8.1),(0,8.8),(2.6,7.9)]
    for x, length in strip_lengths:
        strip = s3d.box("rounded_strip", w=strip_w, d=length, h=core_h)
        strip = s3d.fillet(strip, r=core_h/2-0.05)
        strips.append(s3d.at(strip, x=x, y=(d-length)/2, z=(h-core_h)/2))
    solid = s3d.join(base, *strips)
    rail = s3d.box("raised_rail", w=rail_w, d=rail_l, h=rail_h)
    tip = s3d.at(s3d.box("square_terminal", w=rail_w, d=rail_w, h=rail_h*2), y=-(rail_l-rail_w)/2, z=-rail_h)
    rail = s3d.join(rail, tip)
    rails = s3d.at(rail, on=s3d.grid(nx=2, px=rail_pitch), x=-strip_w+rail_pitch/2, y=-(d-rail_l)/2, z=(h+core_h)/2-rail_h*0.7)
    bottom = [s3d.transform(s3d.transform(s3d.copy(r), mirror="x"), mirror="z", z=h) for r in rails]
    solid = s3d.join(solid, rails, bottom)
    s3d.material(solid, "plastic", color="#45454a")
    return s3d.group("ribbed_tongue", solid)
