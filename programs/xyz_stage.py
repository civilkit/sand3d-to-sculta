"""A7 — an XYZ Cartesian stage: an X carriage on the base's rails, a Y stage on the
carriage, a column welded to the Y stage, and a table sliding up the column.
 
Source: Articraft `rec_xyz_cartesian_stage_9569f7654fbc435db20ac8bc588765a1`
(Articraft-10K, CC-BY-4.0; `ref/A7/`). Every visual is a box, centred on its origin in
its link frame; the links stack at z = 0, 57, 108, 174 and 199 mm, so each box here is
placed in the world at rest with its bottom at its centre minus half its height. Each
slide is read on the face its parent carries it on: the X carriage on the top of the
base's X rails (z = 57), the Y stage on the top of the carriage's cross plate
(z = 108), the table on the column's foot (its axis is vertical, so the origin may slide
along it from Articraft's z = 199). The source's `fixed` joint `y_to_column` is no joint
here: the column is a group welded inside the Y stage's group.
"""
import sand3d as s3d
 
 
def _block(name, w, d, h, x, y, zc, kind, color):
    """A box of w × d × h centred on (x, y, zc) in the world, as a URDF box visual."""
    ob = s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=zc - h / 2)
    s3d.material(ob, kind, color=color)
    return ob
 
 
DARK, MILLED, RAIL, STOP, BLUE = "#14171a", "#b8bdc2", "#5c6166", "#050505", "#0d33d9"
 
 
def build():
    # base, link at z = 0
    plate = _block("base_plate", 500, 320, 35, 0, 0, 17.5, "aluminium", DARK)
    x_rail_neg = _block("x_rail_neg", 400, 26, 22, 0, -90, 46, "steel", RAIL)
    x_rail_pos = _block("x_rail_pos", 400, 26, 22, 0, 90, 46, "steel", RAIL)
    stops = [_block(f"x_stop_{s}", 25, 240, 30, x, 0, 50, "plastic", STOP)
             for s, x in (("neg", -225), ("pos", 225))]
    base = s3d.group("base", plate, x_rail_neg, x_rail_pos, *stops)
 
    # x_carriage, link at z = 57
    z = 57
    cross = _block("x_cross_plate", 200, 220, 25, 0, 0, z + 38.5, "aluminium", MILLED)
    x_parts = [cross]
    for sx, x in (("neg", -65), ("pos", 65)):
        for sy, y in (("neg", -90), ("pos", 90)):
            x_parts.append(_block(f"x_bearing_{sx}_{sy}", 70, 46, 26, x, y, z + 13, "plastic", STOP))
    x_parts.append(_block("x_axis_cover", 70, 25, 10, 0, 0, z + 56, "painted_metal", BLUE))
    x_carriage = s3d.group("x_carriage", *x_parts)
 
    # y_stage, link at z = 108
    z = 108
    y_parts = [_block("y_carriage_plate", 220, 180, 25, 0, 0, z + 38.5, "aluminium", MILLED)]
    for s, x in (("neg", -70), ("pos", 70)):
        y_parts.append(_block(f"y_rail_{s}", 20, 205, 15, x, 0, z + 58.5, "steel", RAIL))
    for sx, x in (("neg", -65), ("pos", 65)):
        for sy, y in (("neg", -50), ("pos", 50)):
            y_parts.append(_block(f"y_bearing_{sx}_{sy}", 46, 70, 26, x, y, z + 13, "plastic", STOP))
    y_parts.append(_block("y_axis_cover", 160, 20, 10, 0, -92.5, z + 71, "painted_metal", BLUE))
 
    # z_column, link at z = 174: fixed to the Y stage, so welded into its group
    z = 174
    foot = _block("column_foot", 160, 160, 20, 0, 0, z + 10, "aluminium", DARK)
    column = s3d.group(
        "z_column",
        foot,
        _block("vertical_backbone", 120, 30, 220, 0, 65, z + 110, "aluminium", MILLED),
        _block("z_rail_neg", 18, 12, 180, -45, 44, z + 115, "steel", RAIL),
        _block("z_rail_pos", 18, 12, 180, 45, 44, z + 115, "steel", RAIL),
        _block("z_top_stop", 140, 35, 25, 0, 55, z + 232.5, "plastic", STOP),
    )
    y_stage = s3d.group("y_stage", *y_parts, column)
 
    # top_table, link at z = 199
    z = 199
    table = s3d.group(
        "top_table",
        _block("z_slide_plate", 130, 12, 100, 0, 24, z + 50, "plastic", STOP),
        _block("z_bearing_neg", 26, 8, 45, -45, 34, z + 60, "steel", RAIL),
        _block("z_bearing_pos", 26, 8, 45, 45, 34, z + 60, "steel", RAIL),
        _block("top_table_plate", 160, 120, 18, 0, -30, z + 109, "aluminium", MILLED),
        _block("table_neck", 90, 35, 20, 0, -2, z + 100, "aluminium", MILLED),
    )
 
    s3d.joint("base_to_x", x_carriage, x_rail_neg.face("+Z"), kind="prismatic", axis="+X",
              range=(-75, 75))
    s3d.joint("x_to_y", y_stage, cross.face("+Z"), kind="prismatic", axis="+Y", range=(-75, 75))
    s3d.joint("column_to_table", table, foot.face("+Z"), kind="prismatic", axis="+Z",
              range=(0, 120))
    return s3d.assembly("xyz_cartesian_stage", base, x_carriage, y_stage, table)
