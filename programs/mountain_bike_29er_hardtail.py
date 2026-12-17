import math
import sand3d as s3d

# ==============================================================================
# GIANT TALON-INSPIRED 29er HARDTAIL XC/TRAIL MTB — HIGH-DETAIL MILESTONE 02
# ==============================================================================
# Coordinate system:
#   +Y = Forward (Rear Axle Y = 0.0, Front Axle Y = 1152.0)
#   +Z = Up      (Ground Z = 0.0, Axle Z = 368.0 for 29x2.25" tires)
#   +X = Right / Drive Side (1x12 cassette, chainring, derailleur on +X;
#                            180/160 mm slotted disc brakes on -X)

FRAME_COLOR = "#7f98a8"   # Giant Glacier Slate Blue
TIRE_TAN = "#ad7b4d"      # Maxxis tan-wall sidewall
TIRE_BLK = "#181a1e"      # Knobby tread carcass
DARK_ANO = "#1a1d22"      # Matte-black anodized components
PEDAL_RED = "#d63638"     # Syncros anodized crimson-red platform pedals

WHEEL_R = 368.0           # 29x2.25" tire outer radius (OD = 736 mm)
R_AXLE_Y = 0.0
F_AXLE_Y = 1152.0         # Size L 29er wheelbase
AXLE_Z = WHEEL_R

BB_DROP = 60.0            # 60 mm BB drop
BB_Z = AXLE_Z - BB_DROP   # 308.0 mm
BB_Y = 436.0              # 440 mm chainstay length

# 68.5 deg Head Tube Angle + 100 mm travel XC fork (510 mm A-to-C, 46 mm offset)
HTA = math.radians(68.5)
ST_DIR = (0.0, -math.cos(HTA), math.sin(HTA))
FWD_DIR = (0.0, math.sin(HTA), math.cos(HTA))

FORK_AC = 510.0
FORK_OFF = 46.0
HT_BOT = (
    0.0,
    F_AXLE_Y + FORK_AC * ST_DIR[1] - FORK_OFF * FWD_DIR[1],
    AXLE_Z + FORK_AC * ST_DIR[2] - FORK_OFF * FWD_DIR[2],
)
HT_LEN = 115.0
HT_TOP = (HT_BOT[0] + ST_DIR[0] * HT_LEN, HT_BOT[1] + ST_DIR[1] * HT_LEN, HT_BOT[2] + ST_DIR[2] * HT_LEN)

# 74.0 deg Seat Tube Angle, 470 mm Size L seat tube
STA = math.radians(74.0)
SEAT_DIR = (0.0, -math.cos(STA), math.sin(STA))
ST_LEN = 470.0
ST_TOP = (0.0, BB_Y + SEAT_DIR[1] * ST_LEN, BB_Z + SEAT_DIR[2] * ST_LEN)
ST_SS = (0.0, BB_Y + SEAT_DIR[1] * (ST_LEN - 72.0), BB_Z + SEAT_DIR[2] * (ST_LEN - 72.0))


def _add(a, b, s=1.0):
    return (a[0] + b[0] * s, a[1] + b[1] * s, a[2] + b[2] * s)


def _gear_poly(n_teeth, r_tip, r_root):
    pts = []
    step = 2.0 * math.pi / n_teeth
    for i in range(n_teeth):
        a = i * step
        pts.append((r_root * math.cos(a), r_root * math.sin(a)))
        pts.append((r_tip * math.cos(a + step * 0.22), r_tip * math.sin(a + step * 0.22)))
        pts.append((r_tip * math.cos(a + step * 0.50), r_tip * math.sin(a + step * 0.50)))
        pts.append((r_root * math.cos(a + step * 0.72), r_root * math.sin(a + step * 0.72)))
    return s3d.poly(pts)


def make_cartridge_bearing(tag, od=32.0, id_=17.0, width=8.0, origin=(0.0, 0.0, 0.0), axis=(1.0, 0.0, 0.0), seal_col="#1e68c8"):
    f = s3d.Frame(origin, axis)
    rw = (od - id_) / 4.0
    parts = [
        s3d.material(s3d.at(s3d.tube(f"{tag}_or", od, od - rw * 1.1, width), on=f, z=-width / 2.0), "chrome", color="#cfd5dd"),
        s3d.material(s3d.at(s3d.tube(f"{tag}_ir", id_ + rw * 1.1, id_, width), on=f, z=-width / 2.0), "chrome", color="#dfe4ea"),
    ]
    for si, sz in enumerate((-width * 0.42, width * 0.30)):
        parts.append(s3d.material(s3d.at(s3d.tube(f"{tag}_sl{si}", od - rw * 1.0, id_ + rw * 1.0, width * 0.12), on=f, z=sz), "rubber", color=seal_col))
    return parts


def make_slotted_rotor(tag, od=180.0, thk=2.0, origin=(0.0, 0.0, 0.0)):
    f = s3d.Frame(origin, (1, 0, 0))
    r_out = od / 2.0
    r_trk_in = r_out - 15.0
    r_hub = 27.0
    ring = s3d.at(s3d.tube(f"{tag}_ring", od, 2.0 * r_trk_in, thk), on=f, z=-thk / 2.0)
    cuts = []
    for i in range(12):
        a = 2.0 * math.pi * i / 12.0
        rm = (r_out + r_trk_in) / 2.0
        cy, cz = rm * math.cos(a), rm * math.sin(a)
        sa = a + 0.62
        sf = s3d.Frame((origin[0], origin[1] + cy, origin[2] + cz), (1, 0, 0), (0, math.cos(sa), math.sin(sa)))
        cuts.append(s3d.at(s3d.box(f"{tag}_sl{i}", 11.0, 3.2, thk + 4.0), on=sf, z=-(thk + 4.0) / 2.0))
    s3d.cut(ring, *cuts)
    parts = [
        s3d.material(ring, "brushed_steel", color="#d4dae2"),
        s3d.material(s3d.at(s3d.tube(f"{tag}_hub", 2.0 * r_hub, 30.0, thk), on=f, z=-thk / 2.0), "brushed_steel", color="#c6cdd6"),
    ]
    for i in range(6):
        a0 = 2.0 * math.pi * i / 6.0
        a1 = a0 + 0.34
        p0 = (origin[0], origin[1] + (r_hub - 2.0) * math.cos(a0), origin[2] + (r_hub - 2.0) * math.sin(a0))
        p1 = (origin[0], origin[1] + (r_trk_in + 3.0) * math.cos(a1), origin[2] + (r_trk_in + 3.0) * math.sin(a1))
        parts.append(s3d.material(s3d.wire(f"{tag}_arm{i}", s3d.spline([p0, p1]), 6.5), "brushed_steel", color="#cfd5dd"))
        bf = s3d.Frame((origin[0] + thk / 2.0, origin[1] + 22.0 * math.cos(a0), origin[2] + 22.0 * math.sin(a0)), (1, 0, 0))
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"{tag}_blt{i}", 7.0, 2.5), on=bf), "chrome", color="#e8edf2"))
    return parts


def make_disc_caliper(tag, origin=(0.0, 0.0, 0.0), rot_deg=0.0):
    a = math.radians(rot_deg)
    f = s3d.Frame(origin, (1, 0, 0), (0, math.cos(a), math.sin(a)))
    return [
        s3d.material(s3d.at(s3d.box(f"{tag}_in", 42.0, 28.0, 14.0), on=f, x=0.0, y=0.0, z=3.0), "painted_metal", color="#1c2026"),
        s3d.material(s3d.at(s3d.box(f"{tag}_out", 42.0, 28.0, 14.0), on=f, x=0.0, y=0.0, z=-17.0), "painted_metal", color="#1c2026"),
        s3d.material(s3d.at(s3d.box(f"{tag}_brg", 36.0, 12.0, 34.0), on=f, x=0.0, y=12.0, z=-17.0), "painted_metal", color="#22262e"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_pis0", 20.0, 3.0), on=f, x=0.0, y=-2.0, z=17.0), "aluminium", color="#aeb5be"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_pis1", 20.0, 3.0), on=f, x=0.0, y=-2.0, z=-20.0), "aluminium", color="#aeb5be"),
        s3d.material(s3d.at(s3d.box(f"{tag}_pad0", 30.0, 18.0, 3.5), on=f, x=0.0, y=-2.0, z=1.5), "painted_metal", color="#c62228"),
        s3d.material(s3d.at(s3d.box(f"{tag}_pad1", 30.0, 18.0, 3.5), on=f, x=0.0, y=-2.0, z=-5.0), "painted_metal", color="#c62228"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_ear0", 13.0, 18.0), on=f, x=-24.0, y=4.0, z=-9.0), "painted_metal", color="#1c2026"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_ear1", 13.0, 18.0), on=f, x=24.0, y=4.0, z=-9.0), "painted_metal", color="#1c2026"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_bnj", 11.0, 10.0), on=f, x=14.0, y=14.0, z=6.0), "brass", color="#c69c3d"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_bld", 7.0, 9.0), on=f, x=-12.0, y=16.0, z=-10.0), "chrome", color="#dfe4ea"),
    ]


def make_cassette_12spd(tag, origin=(24.0, 0.0, 0.0)):
    f = s3d.Frame(origin, (1, 0, 0))
    cogs = [
        (51, 104.0, "#242830"), (45, 91.5, "#1f232a"), (39, 79.5, "#1f232a"),
        (33, 67.5, "#262b33"), (28, 57.5, "#262b33"), (24, 49.5, "#262b33"),
        (21, 43.5, "#2c323c"), (18, 37.5, "#2c323c"), (16, 33.5, "#2c323c"),
        (14, 29.5, "#323842"), (12, 25.5, "#323842"), (10, 21.5, "#383f4a"),
    ]
    parts = [
        s3d.material(s3d.at(s3d.tube(f"{tag}_core", 36.0, 24.0, 41.0), on=f, z=0.0), "aluminium", color="#9fa6b0"),
        s3d.material(s3d.at(s3d.tube(f"{tag}_lkr", 38.0, 22.0, 4.0), on=f, z=41.0), "painted_metal", color=DARK_ANO),
        s3d.material(s3d.at(s3d.tube(f"{tag}_spd", 158.0, 40.0, 3.0), on=f, z=-2.5), "aluminium", color="#aeb5be"),
    ]
    for idx, (teeth, r_tip, col) in enumerate(cogs):
        cog = s3d.at(s3d.extrude(f"{tag}_c{idx}", _gear_poly(min(teeth, 28), r_tip, r_tip - 3.6), 1.8), on=f, z=idx * 3.55)
        parts.append(s3d.material(cog, "painted_metal", color=col))
    return parts


def make_rear_derailleur(tag, origin=(76.0, R_AXLE_Y, AXLE_Z)):
    ox, oy, oz = origin
    parts = [
        s3d.material(s3d.at(s3d.box(f"{tag}_hng", 7.0, 26.0, 38.0), x=ox, y=oy - 4.0, z=oz - 24.0), "aluminium", color="#9fa6b0"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_bkn", 22.0, 14.0), on=s3d.Frame((ox + 2.0, oy - 8.0, oz - 34.0), (1, 0, 0))), "painted_metal", color="#1c2026"),
        s3d.material(s3d.wire(f"{tag}_p1", s3d.spline([(ox + 10, oy - 8, oz - 34), (ox + 16, oy + 12, oz - 74), (ox + 8, oy + 22, oz - 102)]), 11.0), "painted_metal", color="#22262e"),
        s3d.material(s3d.wire(f"{tag}_p2", s3d.spline([(ox + 10, oy - 18, oz - 44), (ox + 16, oy + 2, oz - 84), (ox + 8, oy + 12, oz - 112)]), 10.0), "aluminium", color="#9fa6b0"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_clt", 30.0, 20.0), on=s3d.Frame((ox - 2.0, oy + 18.0, oz - 108.0), (1, 0, 0))), "painted_metal", color="#181b20"),
        s3d.material(s3d.at(s3d.box(f"{tag}_csw", 6.0, 18.0, 8.0), x=ox + 18.0, y=oy + 22.0, z=oz - 104.0), "aluminium", color="#cfd5dd"),
    ]
    p_up = (ox - 10.0, oy + 6.0, oz - 118.0)
    p_lo = (ox - 10.0, oy + 38.0, oz - 192.0)
    for si, dx in enumerate((-7.0, 7.0)):
        parts.append(s3d.material(s3d.wire(f"{tag}_cg{si}", s3d.spline([(p_up[0] + dx, p_up[1], p_up[2]), (p_lo[0] + dx, p_lo[1], p_lo[2])]), 10.0), "aluminium", color="#c6cdd6"))
    for pi, pp in enumerate((p_up, p_lo)):
        pf = s3d.Frame((pp[0] - 2.5, pp[1], pp[2]), (1, 0, 0))
        parts.append(s3d.material(s3d.at(s3d.extrude(f"{tag}_jp{pi}", _gear_poly(12, 23.0, 19.0), 5.0), on=pf), "painted_metal", color=DARK_ANO))
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"{tag}_jb{pi}", 8.0, 18.0), on=s3d.Frame((pp[0] - 9.0, pp[1], pp[2]), (1, 0, 0))), "chrome", color="#dfe4ea"))
    return parts


def _fig8_plate(pitch=12.7, r_end=4.0, w_waist=2.7):
    hp = pitch / 2.0
    pts = []
    for k in range(5):
        a = math.radians(-72.0 + 36.0 * k)
        pts.append((hp + r_end * math.cos(a), r_end * math.sin(a)))
    pts.append((0.0, w_waist))
    for k in range(5):
        a = math.radians(108.0 + 36.0 * k)
        pts.append((-hp + r_end * math.cos(a), r_end * math.sin(a)))
    pts.append((0.0, -w_waist))
    return s3d.poly(pts)


def _sample_closed_chain_pins(bb_origin, rear_origin, r_cr=66.5, r_cog=49.0, pitch=12.7):
    by, bz = bb_origin[1], bb_origin[2]
    ry, rz = rear_origin[1], rear_origin[2]
    p_up = (ry + 6.0, rz - 118.0)
    p_lo = (ry + 38.0, rz - 192.0)
    r_pul = 21.5
    dense = []
    for k in range(19):
        a = -math.pi / 2.0 + math.pi * k / 18.0
        dense.append((by + r_cr * math.cos(a), bz + r_cr * math.sin(a)))
    for k in range(17):
        a = math.pi / 2.0 + math.radians(145.0) * k / 16.0
        dense.append((ry + r_cog * math.cos(a), rz + r_cog * math.sin(a)))
    for k in range(9):
        a = math.radians(40.0 - 105.0 * k / 8.0)
        dense.append((p_up[0] + r_pul * math.cos(a), p_up[1] + r_pul * math.sin(a)))
    for k in range(11):
        a = math.radians(150.0 + 125.0 * k / 10.0)
        dense.append((p_lo[0] + r_pul * math.cos(a), p_lo[1] + r_pul * math.sin(a)))
    dense.append(dense[0])
    cum = [0.0]
    for i in range(1, len(dense)):
        cum.append(cum[-1] + math.hypot(dense[i][0] - dense[i - 1][0], dense[i][1] - dense[i - 1][1]))
    total = cum[-1]
    n_links = int(round(total / pitch))
    if n_links % 2 == 1:
        n_links += 1
    step = total / n_links
    pins, j = [], 0
    for i in range(n_links):
        s = i * step
        while j < len(cum) - 2 and cum[j + 1] < s:
            j += 1
        seg = cum[j + 1] - cum[j]
        t = (s - cum[j]) / seg if seg > 1e-6 else 0.0
        pins.append((dense[j][0] + t * (dense[j + 1][0] - dense[j][0]), dense[j][1] + t * (dense[j + 1][1] - dense[j][1])))
    return pins


def make_roller_chain(tag, bb_origin, rear_origin, x_chain=52.0, r_cr=66.5, r_cog=49.0):
    """True 12.7 mm (1/2\") pitch KMC-style bicycle roller chain: alternating figure-8 inner/outer side plates, cylindrical steel rollers & rivet pins!"""
    pins = _sample_closed_chain_pins(bb_origin, rear_origin, r_cr, r_cog, 12.7)
    n = len(pins)
    p_out = _fig8_plate(12.7, 4.0, 2.65)
    p_in = _fig8_plate(12.7, 3.7, 2.45)
    parts = []
    for i in range(n):
        a = pins[i]
        b = pins[(i + 1) % n]
        my, mz = (a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0
        ang = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2.0
        ca, sa = math.cos(ang), math.sin(ang)
        pf = s3d.Frame((x_chain, a[0], a[1]), (1, 0, 0))
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"{tag}_rl{i}", 7.7, 2.3), on=pf, z=-1.15), "painted_metal", color="#4a525e"))
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"{tag}_pn{i}", 3.6, 5.8), on=pf, z=-2.90), "chrome", color="#dfe4ea"))
        if i % 2 == 0:
            for si, dx in enumerate((-2.55, 1.75)):
                lf = s3d.Frame((x_chain + dx, my, mz), (1, 0, 0), (0, ca, sa))
                parts.append(s3d.material(s3d.at(s3d.extrude(f"{tag}_op{i}_{si}", p_out, 0.82), on=lf), "brushed_steel", color="#b8bec6"))
        else:
            for si, dx in enumerate((-1.78, 1.00)):
                lf = s3d.Frame((x_chain + dx, my, mz), (1, 0, 0), (0, ca, sa))
                parts.append(s3d.material(s3d.at(s3d.extrude(f"{tag}_ip{i}_{si}", p_in, 0.78), on=lf), "brushed_steel", color="#7e8691"))
    return parts


def make_mtb_wheel_29(tag, hub_w=110.0, is_rear=False, rotor_od=180.0):
    """High-detail 29x2.25\" Tan-Wall MTB Wheel: revolved aero V-rim, revolved ballooned tan-wall casing, curved black tread cap & 44 staggered Maxxis center + angled shoulder knobs!"""
    f = s3d.Frame((0.0, 0.0, 0.0), (1, 0, 0))
    # 1. Revolved double-wall aero V-section 29er alloy rim (r = 295..316, width +/-15 mm)
    rim_prof = s3d.poly([(295.0, -7.5), (305.0, -14.5), (316.5, -15.5), (316.5, 15.5), (305.0, 14.5), (295.0, 7.5)])
    # 2. Revolved ballooned tan-wall tire casing (true rounded U-balloon cross-section bulging to +/-28.5 mm!)
    tan_prof = s3d.poly([
        (314.0, -14.0), (324.0, -23.5), (336.0, -28.5), (347.0, -27.5), (355.0, -22.5),
        (355.0, 22.5), (347.0, 27.5), (336.0, 28.5), (324.0, 23.5), (314.0, 14.0),
    ])
    # 3. Revolved curved black rubber tread crown cap (smoothly rounded across +/-23 mm, r = 351..364.5 mm!)
    trd_prof = s3d.poly([
        (351.0, -23.0), (357.5, -18.5), (362.5, -10.5), (364.5, 0.0),
        (362.5, 10.5), (357.5, 18.5), (351.0, 23.0), (349.5, 16.0), (349.5, -16.0),
    ])
    parts = [
        s3d.material(s3d.at(s3d.revolve(f"{tag}_rim", rim_prof), on=f), "painted_metal", color="#181b20"),
        s3d.material(s3d.at(s3d.revolve(f"{tag}_tan", tan_prof), on=f), "rubber", color=TIRE_TAN),
        s3d.material(s3d.at(s3d.revolve(f"{tag}_trd", trd_prof), on=f), "rubber", color=TIRE_BLK),
    ]
    # 4. 44 Staggered Maxxis Rekon Race tread clusters: alternating center ramping pairs + canted cornering shoulder knobs!
    for i in range(44):
        a = 2.0 * math.pi * i / 44.0
        ca, sa = math.cos(a), math.sin(a)
        if i % 2 == 0:
            # Dual center ramping blocks (x = +/-5.5 mm)
            for s_c in (-1.0, 1.0):
                kf = s3d.Frame((s_c * 5.5, 363.8 * ca, 363.8 * sa), (0, ca, sa))
                parts.append(s3d.material(s3d.at(s3d.box(f"{tag}_kc{i}_{int(s_c)}", 7.5, 10.0, 4.2), on=kf, z=-1.0), "rubber", color="#14161a"))
        else:
            # Angled cornering side shoulder knobs (x = +/-18.5 mm, canted 28 deg outward along tire shoulder!)
            for s_k in (-1.0, 1.0):
                kf = s3d.Frame((s_k * 18.5, 357.5 * ca, 357.5 * sa), (s_k * 0.45, 0.89 * ca, 0.89 * sa))
                parts.append(s3d.material(s3d.at(s3d.box(f"{tag}_ks{i}_{int(s_k)}", 8.5, 11.0, 5.0), on=kf, z=-1.5), "rubber", color="#14161a"))

    # Asymmetric Boost hub flange spacing: real Boost 148 rear hub dishes drive-side flange INBOARD to +21 mm so 12-spd cassette (+28..+68) sits 100% OUTBOARD of spokes!
    fl_l = -38.0 if is_rear else -(hub_w / 2.0 - 20.0)
    fl_r = 21.0 if is_rear else (hub_w / 2.0 - 20.0)
    parts.extend([
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_hub", 34.0, hub_w - 8.0), on=f, z=-(hub_w - 8.0) / 2.0), "painted_metal", color="#1c2026"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_fl_l", 58.0, 6.0), on=f, z=fl_l - 3.0), "painted_metal", color="#22262e"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_fl_r", 58.0, 6.0), on=f, z=fl_r - 3.0), "painted_metal", color="#22262e"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_axl", 15.0 if not is_rear else 12.0, hub_w + 10.0), on=f, z=-(hub_w + 10.0) / 2.0), "chrome", color="#cfd5dd"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_valv", 6.0, 36.0), x=0.0, y=0.0, z=-296.0), "brass", color="#c69c3d"),
    ])
    parts.extend(make_cartridge_bearing(f"{tag}_bl", 30.0, 15.0, 7.0, (fl_l - 8.0, 0, 0), (1, 0, 0)))
    parts.extend(make_cartridge_bearing(f"{tag}_br", 30.0, 15.0, 7.0, (fl_r + 6.0, 0, 0), (1, 0, 0)))
    # 24 crossed stainless spokes + silver alloy spoke nipples at rim bed!
    for i in range(24):
        is_l = (i % 2 == 0)
        fx = fl_l if is_l else fl_r
        s_side = -1.0 if is_l else 1.0
        a_rim = 2.0 * math.pi * i / 24.0
        a_hub = a_rim + (0.38 if (i // 2) % 2 == 0 else -0.38)
        p0 = (fx, 25.0 * math.cos(a_hub), 25.0 * math.sin(a_hub))
        p1 = (s_side * 2.5, 297.0 * math.cos(a_rim), 297.0 * math.sin(a_rim))
        parts.append(s3d.material(s3d.wire(f"{tag}_spk{i}", s3d.spline([p0, p1]), 2.4), "painted_metal", color="#262b33"))
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"{tag}_nip{i}", 4.2, 10.0), on=s3d.Frame((s_side * 2.5, 291.0 * math.cos(a_rim), 291.0 * math.sin(a_rim)), (0, math.cos(a_rim), math.sin(a_rim)))), "chrome", color="#cfd5dd"))
    rotor_x = -(hub_w / 2.0 - 11.0)
    parts.extend(make_slotted_rotor(f"{tag}_rot", rotor_od, 2.0, (rotor_x, 0.0, 0.0)))
    if is_rear:
        parts.extend(make_cassette_12spd(f"{tag}_cas", (28.0, 0.0, 0.0)))
    return parts


def make_hydraulic_brake_lever(tag, origin, side=1.0):
    """High-detail Shimano/Tianeraus hydraulic MTB brake lever with all edges smoothly rounded/filleted."""
    ox, oy, oz = origin
    s = side
    clmp = s3d.at(s3d.tube(f"{tag}_clmp", 33.0, 22.0, 18.0), on=s3d.Frame((ox - 9.0, oy, oz), (1, 0, 0)))
    s3d.fillet(clmp, 1.8)
    cbos = s3d.at(s3d.extrude(f"{tag}_cbos", s3d.rect(18.0, 20.0, r=4.5), 14.0), x=ox, y=oy - 14.0, z=oz - 7.0)
    s3d.fillet(cbos, 2.2)
    rcap = s3d.at(s3d.extrude(f"{tag}_rcap", s3d.rect(44.0, 14.0, r=5.0), 4.0), x=ox - s * 22.0, y=oy + 24.0, z=oz + 9.0)
    s3d.fillet(rcap, 1.2)
    parts = [
        s3d.material(clmp, "painted_metal", color="#181b20"),
        s3d.material(cbos, "painted_metal", color="#1c2026"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_cblt", 7.0, 18.0), x=ox, y=oy - 18.0, z=oz - 9.0), "chrome", color="#cfd5dd"),
        s3d.material(s3d.wire(f"{tag}_mcb", s3d.spline([(ox + s * 10.0, oy + 18.0, oz - 2.0), (ox - s * 22.0, oy + 26.0, oz - 2.0), (ox - s * 58.0, oy + 30.0, oz - 2.0)]), 22.0), "painted_metal", color="#1a1d22"),
        s3d.material(s3d.at(s3d.sphere(f"{tag}_mcbe", 22.0), x=ox + s * 10.0, y=oy + 18.0, z=oz - 2.0), "painted_metal", color="#1a1d22"),
        s3d.material(s3d.wire(f"{tag}_boot", s3d.spline([(ox - s * 56.0, oy + 30.0, oz - 2.0), (ox - s * 80.0, oy + 32.0, oz - 2.0)]), 12.0), "rubber", color="#14161a"),
        s3d.material(rcap, "painted_metal", color="#242933"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_bld", 6.5, 4.0), x=ox - s * 36.0, y=oy + 26.0, z=oz + 11.0), "chrome", color="#cfd5dd"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_rcp", 14.0, 4.0), on=s3d.Frame((ox + s * 18.0, oy + 18.0, oz - 2.0), (s, 0, 0))), "painted_metal", color="#c62228"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_piv", 11.0, 26.0), x=ox + s * 8.0, y=oy + 24.0, z=oz - 15.0), "chrome", color="#e4e9ef"),
    ]
    # Smoothly lofted ergonomic S-curved 2-finger blade (elliptical cross-sections -> 100% smooth rounded edges, zero sharp corners!)
    bx0, by0, bz0 = ox + s * 8.0, oy + 22.0, oz - 2.0
    blade_pts = [
        (0.0, 4.0, 11.5, 16.0),
        (20.0, 7.0, 9.0, 14.5),
        (48.0, 5.5, 8.2, 13.5),
        (78.0, -3.5, 7.8, 13.0),
        (100.0, -1.0, 8.2, 13.5),
        (113.0, 8.5, 9.5, 14.0),
    ]
    secs = []
    for dx, dy, w_fb, h_z in blade_pts:
        secs.append(s3d.at(s3d.ellipse(w_fb, h_z), on=s3d.Frame((bx0 + s * dx, by0 + dy, bz0), (s, 0, 0), (0, 1, 0))))
    blade = s3d.loft(f"{tag}_blade", *secs)
    tip_ball = s3d.at(s3d.sphere(f"{tag}_btip", 12.5), x=bx0 + s * 114.0, y=by0 + 9.2, z=bz0)
    parts.append(s3d.material(blade, "painted_metal", color="#1c2026"))
    parts.append(s3d.material(tip_ball, "painted_metal", color="#1c2026"))
    return parts


def make_syncros_pedal(tag, origin=(0.0, 0.0, 0.0), side=1.0, body_col=PEDAL_RED):
    ox, oy, oz = origin
    cx = ox + side * 67.0
    outer_p = s3d.poly([(-50, -34), (-32, -52), (32, -52), (50, -34), (50, 34), (32, 52), (-32, 52), (-50, 34)])
    body = s3d.at(s3d.extrude(f"{tag}_body", outer_p, 14.0, both=True), x=cx, y=oy, z=oz)
    cut_polys = [
        s3d.poly([(-38, 12), (-8, 14), (-14, 40), (-36, 32)]),
        s3d.poly([(8, 14), (38, 12), (36, 32), (14, 40)]),
        s3d.poly([(-38, -12), (-36, -32), (-14, -40), (-8, -14)]),
        s3d.poly([(8, -14), (14, -40), (36, -32), (38, -12)]),
    ]
    s3d.cut(body, *[s3d.at(s3d.extrude(f"{tag}_cut{i}", cp, 24.0, both=True), x=cx, y=oy, z=oz) for i, cp in enumerate(cut_polys)])
    parts = [
        s3d.material(body, "painted_metal", color=body_col),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_brl", 20.0, 96.0), on=s3d.Frame((ox + side * 18.0, oy, oz), (side, 0, 0))), "painted_metal", color=body_col),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_col", 18.0, 10.0), on=s3d.Frame((ox + side * 8.0, oy, oz), (side, 0, 0))), "painted_metal", color="#181b20"),
        s3d.material(s3d.at(s3d.extrude(f"{tag}_hex", s3d.polygon(6, 7.5), 14.0), on=s3d.Frame((ox - side * 4.0, oy, oz), (side, 0, 0))), "painted_metal", color="#1c2026"),
    ]
    for pi, (dx, dy) in enumerate([(-42, -30), (-24, -45), (0, -45), (24, -45), (42, -30), (-42, 30), (-24, 45), (0, 45), (24, 45), (42, 30)]):
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"{tag}_pin{pi}", 3.6, 22.0), x=cx + dx, y=oy + dy, z=oz - 11.0), "painted_metal", color=body_col))
    return parts


def make_forged_crank_arm(tag, x_in, oy, oz, side=1.0, dy_dir=1.0, crank_len=175.0):
    """Smoothly lofted forged MTB crank arm (rounded n=2.2 superellipse sections — zero sharp ankle-scraping edges!)."""
    L = crank_len
    s = dy_dir
    cx = x_in + side * 8.0
    raw_st = [
        (-16.0, 11.0, 22.0), (0.0, 16.5, 38.0), (45.0, 15.5, 32.0),
        (115.0, 14.0, 26.0), (L, 15.5, 30.0), (L + 15.0, 10.5, 18.0),
    ]
    if s < 0:
        raw_st = [(-y, w, h) for (y, w, h) in reversed(raw_st)]
    secs = [s3d.station(y, w, h, n=2.2) for (y, w, h) in raw_st]
    arm = s3d.at(s3d.loft(f"{tag}_arm", *secs), on=s3d.Frame((cx, oy, oz), (0, 1, 0), (1, 0, 0)))
    return [
        s3d.material(arm, "painted_metal", color="#1c2026"),
        s3d.material(s3d.at(s3d.cylinder(f"{tag}_cap", 22.0, 5.0), on=s3d.Frame((x_in + side * 14.0, oy, oz), (side, 0, 0))), "painted_metal", color="#2a303a"),
        s3d.material(s3d.at(s3d.extrude(f"{tag}_bro", s3d.polygon(6, 5.5), 6.0), on=s3d.Frame((x_in + side * 15.0, oy, oz), (side, 0, 0))), "chrome", color="#9fa6b0"),
    ]


def make_chainring_32t(tag, x_cl, oy, oz, r_tip=68.0):
    rf = s3d.Frame((x_cl - 2.2, oy, oz), (1, 0, 0))
    ring = s3d.at(s3d.extrude(f"{tag}_ring", _gear_poly(32, r_tip, r_tip - 4.5), 4.4), on=rf)
    cuts = [s3d.at(s3d.cylinder(f"{tag}_bore", 34.0, 12.0), on=rf, z=-3.0)]
    for i in range(4):
        a0 = i * math.pi / 2.0 + 0.24
        a1 = (i + 1) * math.pi / 2.0 - 0.24
        am = (a0 + a1) / 2.0
        r_in, r_out = 24.0, r_tip - 13.0
        win_p = s3d.poly([
            (r_in * math.cos(a0), r_in * math.sin(a0)),
            (r_out * math.cos(a0 + 0.06), r_out * math.sin(a0 + 0.06)),
            (r_out * math.cos(am), r_out * math.sin(am)),
            (r_out * math.cos(a1 - 0.06), r_out * math.sin(a1 - 0.06)),
            (r_in * math.cos(a1), r_in * math.sin(a1)),
            (r_in * math.cos(am), r_in * math.sin(am)),
        ])
        cuts.append(s3d.at(s3d.extrude(f"{tag}_win{i}", win_p, 12.0), on=rf, z=-3.0))
    s3d.cut(ring, *cuts)
    parts = [s3d.material(ring, "painted_metal", color="#1a1d22")]
    for i in range(4):
        ab = i * math.pi / 2.0
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"{tag}_blt{i}", 9.5, 6.5), on=s3d.Frame((x_cl - 3.2, oy + 46.0 * math.cos(ab), oz + 46.0 * math.sin(ab)), (1, 0, 0))), "chrome", color="#cfd5dd"))
    return parts


def _coped_tube(name, p0, p1, od, cutters):
    """Build a round frame tube from centerline p0 to p1 and fishmouth-cope both ends flush against mating round cylinders."""
    v = (p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2])
    length = math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2])
    d = (v[0] / length, v[1] / length, v[2] / length)
    t = s3d.at(s3d.cylinder(name, od, length), on=s3d.Frame(p0, d))
    if cutters:
        s3d.cut(t, *cutters)
    return t


def build_hardtail_frame():
    """Glacier Slate-Blue Aluminum Hardtail Frame: exact 3D fishmouth-coped main triangle (0.00 mm gap at head tube, seat tube & BB!) + solid welded stays."""
    p_bb = (0.0, BB_Y, BB_Z)
    # Centerline landing points on Ø50 mm head tube with full weld margin inside [HT_BOT, HT_TOP]
    p_ht_dn = _add(HT_BOT, ST_DIR, 32.0)
    p_ht_up = _add(HT_TOP, ST_DIR, -24.0)

    # 1. Hollow Head tube (Ø50 x 2.2), fishmouth-coped Seat tube (Ø35), Down tube (Ø42), Top tube (Ø32)
    ht_tube = s3d.at(s3d.tube("mtb_ht", 50.0, 45.6, HT_LEN), on=s3d.Frame(HT_BOT, ST_DIR))

    # Cylindrical fishmouth coping tools matching exact outer diameters of the through-tubes
    ht_cut_dt = s3d.at(s3d.cylinder("cut_ht_dt", 50.0, HT_LEN + 40.0), on=s3d.Frame(_add(HT_BOT, ST_DIR, -20.0), ST_DIR))
    ht_cut_tt = s3d.at(s3d.cylinder("cut_ht_tt", 50.0, HT_LEN + 40.0), on=s3d.Frame(_add(HT_BOT, ST_DIR, -20.0), ST_DIR))
    st_cut_tt = s3d.at(s3d.cylinder("cut_st_tt", 35.0, ST_LEN + 40.0), on=s3d.Frame(_add(p_bb, SEAT_DIR, -20.0), SEAT_DIR))
    bb_cut_st = s3d.at(s3d.cylinder("cut_bb_st", 48.0, 90.0), on=s3d.Frame((-45.0, BB_Y, BB_Z), (1, 0, 0)))
    bb_cut_dt = s3d.at(s3d.cylinder("cut_bb_dt", 48.0, 90.0), on=s3d.Frame((-45.0, BB_Y, BB_Z), (1, 0, 0)))

    st_tube = _coped_tube("mtb_st", p_bb, ST_TOP, 35.0, [bb_cut_st])
    dt_tube = _coped_tube("mtb_dt", p_bb, p_ht_dn, 42.0, [bb_cut_dt, ht_cut_dt])
    tt_tube = _coped_tube("mtb_tt", ST_SS, p_ht_up, 32.0, [st_cut_tt, ht_cut_tt])

    # Emit coped tubes BEFORE their mating through-tubes (mtb_st, mtb_ht, bb_shell) so the cylindrical
    # coping cuts only trim their intended tube and never overlap an already-emitted through-tube!
    parts = [
        s3d.material(tt_tube, "painted_metal", color=FRAME_COLOR),
        s3d.material(dt_tube, "painted_metal", color=FRAME_COLOR),
        s3d.material(st_tube, "painted_metal", color=FRAME_COLOR),
        s3d.material(ht_tube, "painted_metal", color=FRAME_COLOR),
    ]
    # Solid hydroformed dropped seatstays & tucked Boost chainstays (clears 32T chainring teeth by ~8 mm AND 29x2.25" tire!)
    for s in (-1.0, 1.0):
        st = "l" if s < 0 else "r"
        p_drp = (s * 74.0, R_AXLE_Y, AXLE_Z)
        ss_pts = [(s * 8.0, ST_SS[1], ST_SS[2]), (s * 36.0, ST_SS[1] - 48.0, ST_SS[2] - 32.0), (s * 64.0, R_AXLE_Y + 95.0, AXLE_Z + 90.0), p_drp]
        parts.append(s3d.material(s3d.wire(f"ss_{st}", s3d.spline(ss_pts), 18.0), "painted_metal", color=FRAME_COLOR))
        # Tucked chainstay yoke: stays inboard (X = 24..35 mm) & slightly dropped past Y=355 (32T chainring rear), then sweeps out to Boost 148 dropout!
        cs_pts = [
            (s * 24.0, BB_Y - 4.0, BB_Z - 4.0),
            (s * 35.0, BB_Y - 82.0, BB_Z - 6.0),
            (s * 56.0, BB_Y - 175.0, BB_Z + 22.0),
            (s * 68.0, R_AXLE_Y + 95.0, AXLE_Z - 12.0),
            p_drp,
        ]
        parts.append(s3d.material(s3d.wire(f"cs_{st}", s3d.spline(cs_pts), 20.0), "painted_metal", color=FRAME_COLOR))
        parts.append(s3d.material(s3d.at(s3d.box(f"drop_{st}", 9.0, 48.0, 44.0), x=s * 74.0, y=R_AXLE_Y + 6.0, z=AXLE_Z - 16.0), "painted_metal", color=FRAME_COLOR))

    # Welded seatstay bridge behind the seat tube
    parts.append(s3d.material(s3d.wire("ss_bridge", s3d.spline([(-42.0, ST_SS[1] - 72.0, ST_SS[2] - 50.0), (42.0, ST_SS[1] - 72.0, ST_SS[2] - 50.0)]), 14.0), "painted_metal", color=FRAME_COLOR))

    # Flush Ø48 mm BSA 73 mm BB shell (encloses Ø46 mm down tube cleanly!) + external cups + ribbed chainstay protector
    parts.append(s3d.material(s3d.at(s3d.tube("bb_shell", 48.0, 35.0, 73.0), on=s3d.Frame((-36.5, BB_Y, BB_Z), (1, 0, 0))), "painted_metal", color=FRAME_COLOR))
    parts.append(s3d.material(s3d.at(s3d.cylinder("bbc_l", 45.0, 11.0), on=s3d.Frame((-47.5, BB_Y, BB_Z), (1, 0, 0))), "painted_metal", color=DARK_ANO))
    parts.append(s3d.material(s3d.at(s3d.cylinder("bbc_r", 45.0, 11.0), on=s3d.Frame((36.5, BB_Y, BB_Z), (1, 0, 0))), "painted_metal", color=DARK_ANO))
    parts.append(s3d.material(s3d.wire("cs_prot", s3d.spline([(68.0, 95.0, AXLE_Z - 12.0), (56.0, BB_Y - 175.0, BB_Z + 22.0)]), 24.0), "rubber", color="#15171b"))

    # Tapered ZS44/ZS56 headset cups & spacers
    parts.extend([
        s3d.material(s3d.at(s3d.tube("hs_lcup", 58.0, 42.0, 10.0), on=s3d.Frame(_add(HT_BOT, ST_DIR, -10.0), ST_DIR)), "painted_metal", color=DARK_ANO),
        s3d.material(s3d.at(s3d.tube("hs_ucup", 48.0, 30.0, 10.0), on=s3d.Frame(HT_TOP, ST_DIR)), "painted_metal", color=DARK_ANO),
        s3d.material(s3d.at(s3d.tube("hs_cone", 46.0, 28.6, 10.0), on=s3d.Frame(_add(HT_TOP, ST_DIR, 10.0), ST_DIR)), "painted_metal", color="#22262e"),
        s3d.material(s3d.at(s3d.tube("hs_spc", 35.0, 28.6, 16.0), on=s3d.Frame(_add(HT_TOP, ST_DIR, 20.0), ST_DIR)), "painted_metal", color="#181b20"),
    ])
    for bi, bt in enumerate((0.40, 0.56)):
        bp = (0.0, BB_Y + bt * (p_ht_dn[1] - BB_Y), BB_Z + bt * (p_ht_dn[2] - BB_Z))
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"btl_b{bi}", 8.0, 12.0), on=s3d.Frame(_add(bp, (0.0, -0.7, 0.7), 22.0), (0, -0.7, 0.7))), "chrome", color="#dfe4ea"))

    # Seat collar, seatpost, saddle rails & race saddle
    parts.append(s3d.material(s3d.at(s3d.cylinder("st_clmp", 40.0, 16.0), on=s3d.Frame(_add(ST_TOP, SEAT_DIR, -8.0), SEAT_DIR)), "painted_metal", color=DARK_ANO))
    sp_top = _add(ST_TOP, SEAT_DIR, 195.0)
    parts.append(s3d.material(s3d.wire("seatpost", s3d.spline([ST_TOP, sp_top]), 30.9), "painted_metal", color="#1c2026"))
    parts.append(s3d.material(s3d.at(s3d.box("sp_head", 32.0, 44.0, 22.0), x=0.0, y=sp_top[1] - 4.0, z=sp_top[2] - 4.0), "painted_metal", color=DARK_ANO))
    for s in (-1.0, 1.0):
        parts.append(s3d.material(s3d.wire(f"sad_rl_{int(s)}", s3d.spline([(s * 22.0, sp_top[1] - 75.0, sp_top[2] + 18.0), (s * 22.0, sp_top[1] + 55.0, sp_top[2] + 18.0)]), 7.0), "chrome", color="#cfd5dd"))
    sad_secs = [
        s3d.at(s3d.ellipse(142.0, 22.0), on=s3d.Frame((0.0, sp_top[1] - 115.0, sp_top[2] + 34.0), (0, 1, 0))),
        s3d.at(s3d.ellipse(128.0, 24.0), on=s3d.Frame((0.0, sp_top[1] - 40.0, sp_top[2] + 28.0), (0, 1, 0))),
        s3d.at(s3d.ellipse(62.0, 20.0), on=s3d.Frame((0.0, sp_top[1] + 55.0, sp_top[2] + 26.0), (0, 1, 0))),
        s3d.at(s3d.ellipse(38.0, 16.0), on=s3d.Frame((0.0, sp_top[1] + 135.0, sp_top[2] + 24.0), (0, 1, 0))),
    ]
    parts.append(s3d.material(s3d.loft("mtb_saddle", sad_secs), "rubber", color="#181b20"))

    # Rear caliper, 1x12 clutch derailleur, razor-taut roller chain & rear cable/hose exits!
    r_cal_pt = (-63.0, R_AXLE_Y + 62.0, AXLE_Z + 44.0)
    parts.extend(make_disc_caliper("rcal", r_cal_pt, rot_deg=-35.0))
    parts.extend(make_rear_derailleur("rder", (76.0, R_AXLE_Y, AXLE_Z)))
    parts.extend(make_roller_chain("chn", (0.0, BB_Y, BB_Z), (0.0, R_AXLE_Y, AXLE_Z), x_chain=55.0))
    parts.append(s3d.material(s3d.wire("cbl_shf_r", s3d.spline([(62.0, 120.0, 354.0), (78.0, 42.0, 356.0), (86.0, R_AXLE_Y - 12.0, AXLE_Z - 28.0)]), 4.8), "rubber", color=DARK_ANO))
    parts.append(s3d.material(s3d.wire("cbl_brk_r", s3d.spline([(-62.0, 145.0, 358.0), (-64.0, 95.0, 412.0), r_cal_pt]), 5.5), "rubber", color="#15171b"))
    return s3d.group("frame_and_chassis", *parts)


def build_steerable_fork_and_cockpit():
    hx = 65.0
    parts = [
        s3d.material(s3d.at(s3d.cylinder("fk_st", 28.6, HT_LEN + 76.0), z=0.0), "aluminium", color="#aeb5be"),
        s3d.material(s3d.at(s3d.box("fk_crn", 164.0, 44.0, 32.0), x=0.0, y=6.0, z=-18.0), "painted_metal", color="#181b20"),
        s3d.material(s3d.at(s3d.cylinder("fk_lck", 26.0, 14.0), x=hx, y=8.0, z=12.0), "painted_metal", color="#1e68c8"),
        s3d.material(s3d.at(s3d.cylinder("fk_air", 24.0, 12.0), x=-hx, y=8.0, z=12.0), "painted_metal", color="#22262e"),
    ]
    for s in (-1.0, 1.0):
        st = "l" if s < 0 else "r"
        p_top, p_mid, p_ax = (s * hx, 12.0, -16.0), (s * hx, 24.0, -150.0), (s * hx, FORK_OFF, -FORK_AC)
        parts.append(s3d.material(s3d.wire(f"fk_stn_{st}", s3d.spline([p_top, p_mid]), 32.0), "chrome", color="#dfe4ea"))
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"fk_wpr_{st}", 42.0, 12.0), x=s * hx, y=24.0, z=-154.0), "rubber", color="#15171b"))
        parts.append(s3d.material(s3d.wire(f"fk_low_{st}", s3d.spline([p_mid, p_ax]), 40.0), "painted_metal", color="#181b20"))
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"fk_drp_{st}", 34.0, 14.0), on=s3d.Frame((s * (hx - 7.0), FORK_OFF, -FORK_AC), (1, 0, 0))), "painted_metal", color="#181b20"))
    arch_pts = [(-hx, 34.0, -142.0), (-hx * 0.65, 42.0, -96.0), (0.0, 44.0, -86.0), (hx * 0.65, 42.0, -96.0), (hx, 34.0, -142.0)]
    parts.append(s3d.material(s3d.wire("fk_arch", s3d.spline(arch_pts), 18.0), "painted_metal", color="#181b20"))
    f_cal_pt = (-44.0, FORK_OFF - 82.0, -FORK_AC + 20.0)
    parts.extend(make_disc_caliper("fcal", f_cal_pt, rot_deg=105.0))

    z_sb = HT_LEN + 36.0
    parts.extend([
        s3d.material(s3d.at(s3d.cylinder("st_clmp", 38.0, 38.0), z=z_sb), "painted_metal", color=DARK_ANO),
        s3d.material(s3d.at(s3d.cylinder("st_tcap", 33.0, 4.0), z=z_sb + 38.0), "painted_metal", color="#22262e"),
        s3d.material(s3d.at(s3d.cylinder("st_tbolt", 8.0, 4.0), z=z_sb + 40.0), "chrome", color="#dfe4ea"),
        s3d.material(s3d.wire("st_ext", s3d.spline([(0.0, 0.0, z_sb + 19.0), (0.0, 50.0, z_sb + 19.0)]), 30.0), "painted_metal", color="#1c2026"),
        s3d.material(s3d.at(s3d.cylinder("st_bcl", 40.0, 44.0), on=s3d.Frame((-22.0, 50.0, z_sb + 19.0), (1, 0, 0))), "painted_metal", color=DARK_ANO),
    ])
    by, bz = 50.0, z_sb + 19.0
    bar_pts = [(-380.0, by - 36.0, bz + 22.0), (-160.0, by - 10.0, bz + 18.0), (-55.0, by, bz), (0.0, by, bz), (55.0, by, bz), (160.0, by - 10.0, bz + 18.0), (380.0, by - 36.0, bz + 22.0)]
    parts.append(s3d.material(s3d.wire("hb_bar", s3d.spline(bar_pts), 24.0), "painted_metal", color="#1c2026"))
    for s in (-1.0, 1.0):
        st = "l" if s < 0 else "r"
        p0, p1 = (s * 245.0, by - 20.0, bz + 19.5), (s * 380.0, by - 36.0, bz + 22.0)
        parts.append(s3d.material(s3d.wire(f"hb_grp_{st}", s3d.spline([p0, p1]), 31.0), "rubber", color="#15171b"))
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"hb_glk_{st}", 33.0, 8.0), on=s3d.Frame((p0[0] - s * 4.0, p0[1], p0[2]), (s, 0, 0))), "aluminium", color="#9fa6b0"))
        parts.extend(make_hydraulic_brake_lever(f"hb_hbl_{st}", (s * 224.0, by - 17.5, bz + 19.0), side=s))
    parts.append(s3d.material(s3d.at(s3d.box("hb_shf", 38.0, 46.0, 28.0), x=186.0, y=by - 16.0, z=bz - 16.0), "painted_metal", color=DARK_ANO))
    parts.append(s3d.material(s3d.at(s3d.box("hb_shf_p1", 18.0, 32.0, 8.0), x=202.0, y=by - 38.0, z=bz - 12.0), "aluminium", color="#9fa6b0"))
    parts.append(s3d.material(s3d.wire("cbl_fbrk", s3d.spline([(-148.0, by + 15.0, bz + 17.0), (-88.0, by + 68.0, bz - 55.0), (-58.0, 68.0, -90.0), (-56.0, FORK_OFF - 30.0, -340.0), f_cal_pt]), 5.5), "rubber", color="#15171b"))
    parts.append(s3d.material(s3d.wire("cbl_rbrk_f", s3d.spline([(148.0, by + 15.0, bz + 17.0), (80.0, by + 64.0, bz - 55.0), (22.0, -8.0, HT_LEN - 42.0)]), 5.5), "rubber", color="#15171b"))
    parts.append(s3d.material(s3d.wire("cbl_shf_f", s3d.spline([(172.0, by + 12.0, bz - 12.0), (68.0, by + 62.0, bz - 72.0), (-22.0, -8.0, HT_LEN - 48.0)]), 4.8), "rubber", color=DARK_ANO))
    return s3d.group("front_fork_cockpit", *parts)


def build_spinning_crankset():
    bb_w = 73.0
    parts = [
        s3d.material(s3d.at(s3d.cylinder("crk_spn", 24.0, bb_w + 36.0), on=s3d.Frame((-(bb_w + 36.0) / 2.0, 0, 0), (1, 0, 0))), "chrome", color="#cfd5dd"),
    ]
    parts.extend(make_chainring_32t("crk_cr", 55.0, 0.0, 0.0, 68.0))
    parts.extend(make_forged_crank_arm("crk_ar", bb_w / 2.0 + 21.0, 0.0, 0.0, side=1.0, dy_dir=1.0, crank_len=175.0))
    parts.extend(make_forged_crank_arm("crk_al", -bb_w / 2.0 - 21.0, 0.0, 0.0, side=-1.0, dy_dir=-1.0, crank_len=175.0))
    parts.extend(make_syncros_pedal("crk_pr", (bb_w / 2.0 + 37.0, 175.0, 0.0), side=1.0))
    parts.extend(make_syncros_pedal("crk_pl", (-bb_w / 2.0 - 37.0, -175.0, 0.0), side=-1.0))
    return s3d.group("crankset_1x12", *parts)


def build_mtb_29er_hardtail():
    frame = build_hardtail_frame()

    fork_cockpit = build_steerable_fork_and_cockpit()
    j_steer = s3d.local(frame, HT_BOT[0], HT_BOT[1], HT_BOT[2], rx=21.5)
    fork_cockpit = s3d.at(fork_cockpit, on=j_steer)
    s3d.joint("steer_fork", fork_cockpit, j_steer, kind="revolute", axis="+Z", range=(-28, 28))

    f_wheel = s3d.group("front_wheel_29", *make_mtb_wheel_29("fw", 110.0, False, 180.0))
    j_fw = s3d.local(fork_cockpit, 0.0, FORK_OFF, -FORK_AC)
    f_wheel = s3d.at(f_wheel, on=j_fw)
    s3d.joint("front_wheel_spin", f_wheel, j_fw, kind="continuous", axis="+X")

    r_wheel = s3d.group("rear_wheel_29", *make_mtb_wheel_29("rw", 148.0, True, 160.0))
    j_rw = s3d.local(frame, 0.0, R_AXLE_Y, AXLE_Z)
    r_wheel = s3d.at(r_wheel, on=j_rw)
    s3d.joint("rear_wheel_spin", r_wheel, j_rw, kind="continuous", axis="+X", follows="front_wheel_spin", ratio=1.0)

    cranks = build_spinning_crankset()
    j_bb = s3d.local(frame, 0.0, BB_Y, BB_Z)
    cranks = s3d.at(cranks, on=j_bb)
    s3d.joint("crank_spin", cranks, j_bb, kind="continuous", axis="+X", follows="front_wheel_spin", ratio=0.55)

    return s3d.assembly("mtb_29er_hardtail", frame, fork_cockpit, f_wheel, r_wheel, cranks)


model = build_mtb_29er_hardtail()
