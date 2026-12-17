"""A12 — a bevel-to-spur transfer: an endless vertical input shaft drives, through an
18/18 bevel pair, a horizontal transfer shaft, which drives a parallel output shaft through
an 18/24 spur pair.
 
Source: Articraft `rec_gear_assemblies_65e1d6ce16ad4dd58dffa5c555c5680b` (Articraft-10K,
CC-BY-4.0; `ref/A12/`). The coupled joints are URDF mimics: `transfer_axis` follows
`input_axis` × −1, `output_axis` follows `transfer_axis` × −18/24 (degrees per degree).
Each joint is read on the bearing its shaft runs in, as a side of its bounding box (a
face's frame starts at the projected origin, off the axis): the input's on the lower
bearing's top, the two horizontal ones on the +X side of their first bearing; the
origins slide along the axes from Articraft's (160, 0, 205), (160, 0, 263.5),
(160, 127, 263.5), which are the same joints. Geometry along X is built on frames whose
normal is +X and up +Y: Articraft's rpy (0, 90°, 0).
 
The spur gears are `s3d.gear` with the source's module (6 mm), teeth (18, 24), widths (36,
40 mm) and 14 mm bores, a tooth on the local +X as in the source meshes; the source's
backlash (1.2 mm) and 1 mm chamfers are left out. The bevel gears (cq_gears' BevelGearPair,
module 6, 18/18 at 90°) have no sand3d verb: each is a loft of an 18-tooth outline measured
on the source's heel face (tip r 69.1, root r 48.5, teeth at 10° + 20° k) to the same
outline scaled toward the cone apex 59 mm away, stopped flat at 31.5 mm, with its 14 mm
bore; the source's toe cone (the tooth tips rising to 35.4 mm) is flattened. The pinion's
axis sits 0.52 mm above the transfer axis, as in the source mesh.
"""
import math
 
import sand3d as s3d
 
APEX = 59.02      # heel face to cone apex, mm
BEVEL_H = 31.5    # heel face to the flat toe
# One tooth of the bevel's heel outline: (radius, angle from the tooth's centre in degrees).
FLANK = [(48.6, 8.0), (50.0, 6.6), (52.5, 5.45), (57.5, 4.55), (62.1, 3.4), (65.2, 2.45), (69.08, 1.35)]
 
 
def bevel_outline(scale):
    pts = []
    for k in range(18):
        c = 10 + 20 * k
        side = [(r, c - a) for r, a in FLANK] + [(r, c + a) for r, a in reversed(FLANK)] + [(48.5, c + 10)]
        pts += [(scale * r * math.cos(math.radians(t)), scale * r * math.sin(math.radians(t))) for r, t in side]
    return s3d.poly(pts)
 
 
def bevel(name, heel):
    """A straight bevel gear standing on the frame `heel`, narrowing along its normal."""
    gear = s3d.loft(name, s3d.at(bevel_outline(1.0), on=heel),
                    s3d.at(bevel_outline((APEX - BEVEL_H) / APEX), on=heel.offset(BEVEL_H)))
    s3d.cut(gear, s3d.at(s3d.cylinder(name + "_bore", 14, BEVEL_H + 2), on=heel.offset(-1)))
    return gear
 
 
def along_x(ob, x, y, z, length):
    """`ob`, built along +X, centred on x: Articraft's rpy (0, 90°, 0) at (x, y, z)."""
    return s3d.at(ob, on=s3d.Frame((x - length / 2, y, z), normal=(1, 0, 0), up=(0, 1, 0)))
 
 
def build():
    shaft_z = 263.5
    out_y = 127
 
    # base: plate, the vertical bearing, four pillow blocks
    plate = s3d.at(s3d.box("base_plate", 860, 380, 40), x=360, y=70)
    lower = s3d.at(s3d.tube("lower_vertical_bearing", 72, 28, 52), x=160, y=0, z=40)
    blocks, bearings = [], {}
    for x, y, ped, brg in ((280, 0, "transfer_pedestal_0", "transfer_bearing_0"),
                           (660, 0, "transfer_pedestal_1", "transfer_bearing_1"),
                           (370, out_y, "output_pedestal_0", "output_bearing_0"),
                           (640, out_y, "output_pedestal_1", "output_bearing_1")):
        blocks.append(s3d.at(s3d.box(ped, 52, 66, shaft_z - 78), x=x, y=y, z=40))
        bearings[brg] = along_x(s3d.tube(brg, 78, 31, 40), x, y, shaft_z, 40)
    s3d.material(plate, "painted_metal", color=(0.12, 0.14, 0.15))
    s3d.material(blocks, "painted_metal", color=(0.12, 0.14, 0.15))
    s3d.material([lower] + list(bearings.values()), "painted_metal", color=(0.025, 0.027, 0.03))
    base = s3d.group("base", plate, lower, blocks, list(bearings.values()))
 
    # input shaft, origin (160, 0, 205), vertical
    z0 = 205
    bar = s3d.at(s3d.cylinder("input_shaft_bar", 20, 194), x=160, y=0, z=z0 - 67 - 97)
    in_bevel = bevel("input_bevel", s3d.Frame((160, 0, z0)))
    hub = s3d.at(s3d.cylinder("input_hub", 42, 34), x=160, y=0, z=z0 + 32 - 17)
    collar = s3d.at(s3d.cylinder("input_bearing_collar", 40, 8), x=160, y=0, z=z0 - 109 - 4)
    s3d.material([bar, hub, collar], "brushed_steel")
    s3d.material(in_bevel, "brass")
    input_shaft = s3d.group("input_shaft", bar, in_bevel, hub, collar)
 
    # transfer shaft, origin (160, 0, 263.5), along +X
    x0 = 160
    t_bar = along_x(s3d.cylinder("transfer_shaft_bar", 20, 620), x0 + 230, 0, shaft_z, 620)
    t_bevel = bevel("transfer_bevel", s3d.Frame((x0 - APEX, 0, shaft_z + 0.52), normal=(1, 0, 0), up=(0, 0, 1)))
    t_hub = along_x(s3d.cylinder("bevel_hub", 40, 30), x0 - 41, 0, shaft_z, 30)
    t_collars = [along_x(s3d.cylinder(f"transfer_collar_{i}", 36, 8), x0 + x, 0, shaft_z, 8)
                 for i, x in enumerate((96, 144, 476, 524))]
    t_spur = along_x(s3d.gear("transfer_spur", 18, 6, 36, bore=14), x0 + 340, 0, shaft_z, 36)
    t_spur_hub = along_x(s3d.cylinder("transfer_spur_hub", 42, 44), x0 + 340, 0, shaft_z, 44)
    s3d.material([t_bar, t_hub, t_collars, t_spur_hub], "brushed_steel")
    s3d.material([t_bevel, t_spur], "brass")
    transfer = s3d.group("transfer_shaft", t_bar, t_bevel, t_hub, t_collars, t_spur, t_spur_hub)
 
    # output shaft, origin (160, 127, 263.5), along +X
    o_bar = along_x(s3d.cylinder("output_shaft_bar", 20, 430), x0 + 300, out_y, shaft_z, 430)
    o_collars = [along_x(s3d.cylinder(f"output_collar_{i}", 36, 8), x0 + x, out_y, shaft_z, 8)
                 for i, x in enumerate((186, 234, 456, 504))]
    o_spur = along_x(s3d.gear("output_spur", 24, 6, 40, bore=14), x0 + 340, out_y, shaft_z, 40)
    o_spur_hub = along_x(s3d.cylinder("output_spur_hub", 48, 50), x0 + 340, out_y, shaft_z, 50)
    s3d.material([o_bar, o_collars, o_spur_hub], "brushed_steel")
    s3d.material(o_spur, "painted_metal", color=(0.13, 0.25, 0.46))
    output = s3d.group("output_shaft", o_bar, o_collars, o_spur, o_spur_hub)
 
    s3d.joint("input_axis", input_shaft, s3d.bbox(lower, "+Z"), kind="continuous", axis="+Z")
    s3d.joint("transfer_axis", transfer, s3d.bbox(bearings["transfer_bearing_0"], "+X"),
              kind="continuous", axis="+X", follows="input_axis", ratio=-1)
    s3d.joint("output_axis", output, s3d.bbox(bearings["output_bearing_0"], "+X"),
              kind="continuous", axis="+X", follows="transfer_axis", ratio=-18 / 24)
    return s3d.assembly("bevel_to_spur_transfer", base, input_shaft, transfer, output)
