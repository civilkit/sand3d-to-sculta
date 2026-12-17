import sand3d as s3d
import numpy as np
import random
 
def alpine_tech_punk_timber_windmill(seed=0, base_w=4700, top_w=3000, tower_h=7600, foundation_h=720, hub_z=8500):
    s3d.facets(6, smooth=False)
    ground = rocky_ground_apron(seed=seed + 1)
    mountains = mountain_backdrop(seed=seed + 2)
    soils = angular_soil_patches(ground, seed=seed + 3)
    foundation = s3d.at(stone_foundation(w=base_w + 700, h=foundation_h, seed=seed + 4), z=380)
    foot = s3d.bbox(foundation, '+Z')
    frame = s3d.at(tapered_timber_frame(base_w, top_w, tower_h, seed=seed + 5), on=foot)
    braces = s3d.at(exposed_diagonal_braces(base_w, top_w, tower_h, seed=seed + 6), on=foot)
    infill = s3d.at(angular_infill_panels(base_w, top_w, tower_h, seed=seed + 7), on=foot)
    roof = s3d.at(steep_faceted_roof(w=top_w + 1300, seed=seed + 8), on=s3d.bbox(frame, '+Z'))
    entry = s3d.at(recessed_entry(seed=seed + 9), on=foot.move(y=-base_w / 2 - 30))
    rotor = s3d.at(rotor_mount_and_hub(seed=seed + 10), y=-2100, z=hub_z)
    sails = s3d.at(four_lattice_sails(seed=seed + 11), y=-3410, z=hub_z)
    brackets = s3d.at(steel_frame_brackets(base_w, top_w, tower_h, seed=seed + 12), on=foot)
    conduits = s3d.at(copper_conduit_network(base_w, top_w, tower_h, seed=seed + 13), on=foot)
    patches = s3d.at(patched_service_panels(base_w, top_w, tower_h, seed=seed + 14), on=foot)
    indicators = s3d.at(turquoise_status_indicators(seed=seed + 15), on=foot.move(x=1200, y=-base_w / 2 - 235, z=1500))
    moss = foundation_moss(foundation, ground, seed=seed + 16)
    stones = embedded_ground_stones(ground, seed=seed + 17)
    pebbles = scattered_pebbles(ground, seed=seed + 18)
    grasses = mountain_grass_clusters(ground, seed=seed + 19)
    shrubs = low_alpine_shrubs(ground, seed=seed + 20)
    flowers = hardy_flowering_plants(ground, seed=seed + 21)
    return s3d.transform(s3d.assembly('alpine_tech_punk_timber_windmill', ground, mountains, soils, foundation, frame, braces, infill, roof, entry, rotor, sails, brackets, conduits, patches, indicators, moss, stones, pebbles, grasses, shrubs, flowers), rz=115)
 
def rocky_ground_apron(seed=0, w=22000, d=21000, h=480, corner=2400, relief=220):
    ground = s3d.extrude('angular_rocky_apron', s3d.rect(w, d, chamfer=corner), h)
    ground = s3d.displace(ground, relief, 4800, seed=seed, faces='top', direction='+Z', step=1500)
 
    def colour(x, y, z, n):
        q = s3d.noise(x / 2300, y / 2300, z / 2300, seed=seed + 1)
        return np.where((n[2] < 0.2)[:, None], [0.28, 0.28, 0.25], np.where((q > 0.1)[:, None], [0.42, 0.43, 0.36], np.where((q < -0.15)[:, None], [0.28, 0.32, 0.24], [0.36, 0.37, 0.3])))
    s3d.material(ground, 'rock', color=colour, roughness=1)
    return ground
 
def mountain_backdrop(seed=0):
    peaks = [(-7800, 6900, 6200, 5200, 6500), (-4600, 8600, 6200, 4100, 5000), (0, 9000, 6500, 3300, 3600), (4500, 8500, 6300, 4200, 5600), (7900, 6700, 5900, 5100, 7400)]
    parts = [s3d.at(mountain_mass(w, d, h, seed + 100 + i), x=x, y=y, z=300) for i, (x, y, w, d, h) in enumerate(peaks)]
    return s3d.group('mountain_backdrop', *parts)
 
def mountain_mass(w, d, h, seed=0):
    rng = random.Random(seed)
    pts = [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0), (-w * 0.4, -d * 0.2, h * 0.38), (w * 0.32, -d * 0.28, h * 0.29), (-w * 0.15, d * 0.1, h), (w * 0.23, d * 0.08, h * 0.68), (-w * 0.32, d * 0.27, h * 0.61)]
    pts = [(x + rng.uniform(-w * 0.05, w * 0.05), y, z) for x, y, z in pts]
    ob = s3d.hull('broken_alpine_peak', pts)
    s3d.material(ob, 'rock', color=lambda x, y, z: np.where((z > h * 0.78)[:, None], [0.64, 0.67, 0.65], np.where((x > w * 0.05)[:, None], [0.38, 0.44, 0.45], [0.46, 0.49, 0.47])))
    return ob
 
def angular_soil_patches(ground, seed=0, count=9, size=1900):
    sites = ground_sites(ground, count, seed, clear=2900)
    patches = []
    for i, site in enumerate(sites):
        outline = s3d.ring(6, size / 2).jitter(x=size * 0.16, y=size * 0.16, seed=seed + 100 + i)
        ob = s3d.extrude('angular_earth_patch', s3d.poly([tuple(f.origin)[:2] for f in outline]), 18)
        s3d.material(ob, 'soil', color='#4d4938')
        ob = s3d.lay(s3d.at(ob, on=s3d.Frame(site.origin)), ground, step=0)
        patches.append(ob)
    return s3d.group('angular_soil_patches', *patches)
 
def ground_sites(ground, count, seed=0, clear=3100):
    sites = s3d.scatter(min(4096, count * 14), ground, seed=seed)
    return s3d.Frames([f for f in sites if f.normal.z > 0.85 and f.origin.y < 5300 and (max(abs(f.origin.x), abs(f.origin.y)) > clear)])[:count]
 
def stone_foundation(w=5400, h=720, course=360, seed=0):
    core = s3d.extrude('stone_plinth_core', s3d.rect(w - 100, w - 100, chamfer=350), h)
    s3d.material(core, 'rock', color='#3c4240')
    parts = [core]
    for level in range(2):
        block = s3d.box('large_foundation_ashlar', w / 4 - 35, 450, course - 35)
        block = s3d.chamfer(block, 45)
        s3d.material(block, 'rock', color=['#77796b', '#62695f'][level])
        row = s3d.at(block, on=s3d.grid(4, 1, px=w / 4).move(y=-w / 2 + 200, z=level * course))
        row = s3d.group('stone_course', *row)
        parts += [s3d.at(s3d.copy(row), rz=a) for a in (90, 180, 270)]
        parts.append(row)
    cap = s3d.at(s3d.extrude('foundation_coping', s3d.rect(w + 80, w + 80, chamfer=390), 75), z=h - 75)
    s3d.material(cap, 'rock', color='#8a8a76')
    return s3d.group('stone_foundation', *parts, cap)
 
def tapered_timber_frame(base_w=4700, top_w=3000, h=7600, post=260, rail=220, seed=0):
    parts = []
    for i, f in enumerate(s3d.grid(2, 2, px=base_w, py=base_w)):
        x, y, _ = f.origin
        parts.append(beam_between('tapered_corner_post', (x, y, 0), (x * top_w / base_w, y * top_w / base_w, h), post, post, color=['#705640', '#96785a', '#80684f', '#675642'][i], bevel=18))
    for tier in range(4):
        z = tier * h / 3
        w = base_w + (top_w - base_w) * z / h
        rail_ob = beam_between('tower_ring_beam', (-w / 2, -w / 2, z), (w / 2, -w / 2, z), rail, rail, color='#6a5140', bevel=12)
        parts += s3d.at(s3d.group('positioned_ring_beam', rail_ob), on=facade_frames())
    return s3d.group('tapered_timber_frame', *parts)
 
def beam_between(name, a, b, w=220, d=220, kind='oak', color='#796047', bevel=0):
    v = np.array(b, dtype=float) - np.array(a, dtype=float)
    length = float(np.linalg.norm(v))
    beam = s3d.box(name, w, d, length)
    if bevel:
        beam = s3d.chamfer(beam, bevel)
    if name in ('tapered_corner_post', 'exposed_diagonal'):
        chip = min(w, d) * 0.38
        tool = s3d.hull('long_corner_splinter', [(w / 2 + 1, -d / 2 - 1, length * 0.18), (w / 2 - chip, -d / 2 - 1, length * 0.3), (w / 2 + 1, -d / 2 + chip, length * 0.3), (w / 2 + 1, -d / 2 - 1, length * 0.58)])
        beam = s3d.cut(beam, tool)
    if kind == 'oak':
        base = np.array([int(color[j:j + 2], 16) / 255 for j in (1, 3, 5)])
 
        def aged_wood(x, y, z, n):
            end = np.abs(n[2]) > 0.8
            faded = (x > w * 0.18) & ~end
            split = (np.abs(n[0]) > 0.35) & (np.abs(n[1]) > 0.35)
            return np.where(end[:, None], base * 0.48, np.where(split[:, None], base * 0.65 + np.array([0.26, 0.24, 0.2]), np.where(faded[:, None], base * 0.69 + np.array([0.21, 0.2, 0.17]), base)))
        s3d.material(beam, kind, color=aged_wood, roughness=0.96)
    else:
        s3d.material(beam, kind, color=color)
    return s3d.at(beam, on=s3d.Frame(tuple(a), normal=tuple(v)))
 
def facade_frames():
    return s3d.Frames([s3d.Frame().turn(rz=a) for a in (0, 90, 180, 270)])
 
def exposed_diagonal_braces(base_w=4700, top_w=3000, h=7600, thick=170, seed=0):
    parts = []
    for tier in range(3):
        lo = tier * h / 3 + 140
        hi = (tier + 1) * h / 3 - 140
        a = base_w + (top_w - base_w) * lo / h
        b = base_w + (top_w - base_w) * hi / h
        for sign in (-1, 1):
            beam = beam_between('exposed_diagonal', (sign * (a / 2 - 160), -a / 2 - 70, lo), (-sign * (b / 2 - 160), -b / 2 - 70, hi), thick, thick, color='#8e7150', bevel=12)
            parts += s3d.at(s3d.group('positioned_diagonal', beam), on=facade_frames())
    return s3d.group('exposed_diagonal_braces', *parts)
 
def angular_infill_panels(base_w=4700, top_w=3000, h=7600, recess=110, seed=0):
    walls = []
    for tier in range(3):
        lo = tier * h / 3
        hi = (tier + 1) * h / 3
        a = base_w + (top_w - base_w) * lo / h - 180
        b = base_w + (top_w - base_w) * hi / h - 180
        pts = [(-a / 2, -a / 2 + recess, lo), (a / 2, -a / 2 + recess, lo), (b / 2, -b / 2 + recess, hi), (-b / 2, -b / 2 + recess, hi)]
        panel = s3d.hull('angular_plaster_infill', pts + [(x, y + 90, z) for x, y, z in pts])
        s3d.material(panel, 'concrete', color=['#b2a58b', '#9d9e85', '#c0b59c'][tier])
        walls += s3d.at(panel, on=facade_frames())
        patch_pts = [(-a * 0.43, -a / 2 + recess - 7, lo + 150), (-a * 0.07, -a / 2 + recess - 7, lo + 150), (-b * 0.15, -b / 2 + recess - 7, hi - 220), (-b * 0.37, -b / 2 + recess - 7, hi - 600)]
        weather = s3d.hull('broad_angular_plaster_weathering', patch_pts + [(x, y + 12, z) for x, y, z in patch_pts])
        s3d.material(weather, 'concrete', color=['#92947b', '#a9a58c', '#aa9b7c'][tier])
        walls += s3d.at(weather, on=facade_frames())
    window_frame = s3d.at(s3d.box('upper_window_surround', 700, 150, 1100), y=-top_w / 2 - 250, z=h - 1900)
    s3d.material(window_frame, 'oak', color='#453e33')
    window = s3d.at(s3d.box('recessed_dark_window', 540, 30, 900), y=-top_w / 2 - 335, z=h - 1800)
    s3d.material(window, 'glass', color='#28494b', roughness=0.45, transmission=0)
    mullion = s3d.at(s3d.box('window_mullion', 65, 60, 900), y=-top_w / 2 - 365, z=h - 1800)
    s3d.material(mullion, 'oak', color='#7a6246')
    windows = s3d.group('loft_window', window_frame, window, mullion)
    walls += s3d.at(windows, on=facade_frames())
    return s3d.group('angular_infill_panels', *walls)
 
def steep_faceted_roof(w=4300, h=3200, seed=0):
    pts = [(-w / 2, -w / 2, 0), (w / 2, -w / 2, 0), (w / 2, w / 2, 0), (-w / 2, w / 2, 0), (0, 200, h)]
    ob = s3d.hull('steep_hipped_roof', pts)
    s3d.material(ob, 'painted_metal', color=lambda x, y, z: np.where((x > 0)[:, None], [0.22, 0.3, 0.3], [0.29, 0.35, 0.33]), roughness=0.8)
    ribs = [beam_between('copper_roof_seam', p, (0, 200, h + 10), 65, 65, 'copper', '#776f52') for p in pts[:4]]
    eave = beam_between('roof_eave_fascia', (-w / 2, -w / 2, 0), (w / 2, -w / 2, 0), 190, 190, color='#443c31')
    eaves = s3d.at(s3d.group('positioned_eave', eave), on=facade_frames())
    cap = s3d.at(s3d.cone('roof_finial', 220, 460, d2=70), y=200, z=h - 50)
    s3d.material(cap, 'copper', color='#a77549', roughness=0.7)
    return s3d.group('steep_faceted_roof', ob, *ribs, *eaves, cap)
 
def recessed_entry(seed=0, w=1120, h=2120):
    surround = s3d.box('deep_door_jamb', w + 250, 190, h + 130)
    s3d.material(surround, 'oak', color='#3a3229')
    panel = s3d.at(s3d.box('closed_door', w, 65, h), y=-120)
    s3d.material(panel, 'oak', color='#6f7158')
    seams = s3d.at(s3d.box('door_board_joint', 18, 10, h), on=s3d.grid(4, 1, px=w / 5).move(y=-158))
    s3d.material(seams, 'oak', color='#454737')
    strap = s3d.box('door_steel_strap', w + 60, 50, 120)
    s3d.material(strap, 'steel', color='#303d3c')
    straps = [s3d.at(strap, y=-175, z=350)]
    straps.append(s3d.at(s3d.copy(straps[0]), z=h - 350))
    latch = s3d.at(s3d.box('door_latch', 240, 90, 65), x=w / 3, y=-220, z=h / 2)
    s3d.material(latch, 'copper', color='#b57d4f')
    step = s3d.at(s3d.extrude('entry_step', s3d.rect(w + 500, 1000, chamfer=140), 350), y=-450, z=-350)
    s3d.material(step, 'rock', color='#7c7d6a')
    return s3d.group('recessed_entry', surround, panel, *seams, *straps, latch, step)
 
def rotor_mount_and_hub(seed=0, hub_d=1080, axle=420, projection=1400):
    mount = s3d.box('front_bearing_cradle', 1900, 550, 360)
    s3d.material(mount, 'steel', color='#293b3c', roughness=0.65)
    shaft = s3d.at(s3d.cylinder('rotor_axle', axle, projection), rx=90)
    s3d.material(shaft, 'steel', color='#485251')
    bearing = s3d.at(s3d.cylinder('heavy_bearing', 700, 440), rx=90, y=-300, z=-170)
    s3d.material(bearing, 'copper', color='#9b704c', roughness=0.7)
    hub = s3d.at(s3d.cylinder('hexagonal_metal_hub', hub_d, 460), rx=90, y=-1100)
    s3d.material(hub, 'steel', color='#35484b', roughness=0.55)
    collar = s3d.at(s3d.tube('hub_copper_rim', hub_d + 100, hub_d - 60, 110), rx=90, y=-1560)
    s3d.material(collar, 'copper', color='#b88855', roughness=0.6)
    center = s3d.at(s3d.cylinder('turquoise_hub_lens', 300, 65), rx=90, y=-1680)
    s3d.material(center, 'glossy_plastic', color='#43c6bb', emission=0.25)
    bolt = s3d.cylinder('hub_hex_bolt', 100, 75)
    s3d.material(bolt, 'steel', color='#87918a')
    bolts = s3d.at(bolt, on=s3d.ring(6, 380, on=s3d.Frame((0, -1680, 0), normal=(0, -1, 0))))
    support = beam_between('bearing_diagonal_support', (-1000, 0, -800), (-620, -1000, -150), 210, 210, 'steel', '#303b39')
    twin = s3d.transform(s3d.copy(support), mirror='x')
    return s3d.group('rotor_mount_and_hub', mount, shaft, bearing, hub, collar, center, *bolts, support, twin)
 
def four_lattice_sails(seed=0, turn=45):
    sail = lattice_sail(seed=seed + 1)
    sites = s3d.Frames([s3d.Frame().turn(ry=turn + a) for a in (0, 90, 180, 270)])
    return s3d.group('four_lattice_sails', *s3d.at(sail, on=sites))
 
def lattice_sail(seed=0, length=5600, root=900, width=1520, depth=110):
    spar = beam_between('radial_sail_spar', (0, 0, 200), (0, 0, length + 120), 175, depth + 50, color='#786045', bevel=10)
    parts = [spar]
    for x in (0, width / 2, width):
        parts.append(beam_between('sail_longitudinal_rail', (x * 0.63, -10, root), (x, -10, length), 80, depth, color='#c0ad7b'))
    for j in range(10):
        z = root + (length - root) * j / 9
        w = width * (0.63 + 0.37 * j / 9)
        parts.append(beam_between('open_lattice_crossbar', (-75, -25, z), (w + 90, -25, z), 85, depth, color='#baa778'))
    diagonal = beam_between('sail_tension_tie', (width * 0.63, 35, root), (0, 35, length), 38, 38, 'steel', '#59635b')
    parts.append(diagonal)
    shoe = s3d.at(s3d.box('sail_root_steel_shoe', 330, depth + 110, 620), z=250)
    s3d.material(shoe, 'steel', color='#344345')
    parts.append(shoe)
    tip = s3d.at(s3d.box('copper_spar_tip', 240, depth + 40, 280), z=length - 130)
    s3d.material(tip, 'copper', color='#aa7950')
    parts.append(tip)
    return s3d.group('lattice_sail', *parts)
 
def steel_frame_brackets(base_w=4700, top_w=3000, h=7600, seed=0):
    parts = []
    for tier in range(4):
        z = tier * h / 3
        w = base_w + (top_w - base_w) * tier / 3
        plate = s3d.at(s3d.box('steel_joint_strap', 520, 65, 330), x=-w / 2 + 120, y=-w / 2 - 160, z=z - 100)
        s3d.material(plate, 'steel', color='#303e3b')
        bolt = s3d.cylinder('timber_joint_bolt', 85, 75)
        s3d.material(bolt, 'steel', color='#8d9181')
        bolts = s3d.at(bolt, on=s3d.grid(2, 1, px=290, on=s3d.Frame((-w / 2 + 120, -w / 2 - 205, z + 65), normal=(0, -1, 0))))
        detail = s3d.group('strapped_post_joint', plate, *bolts)
        pair = s3d.transform(s3d.copy(detail), mirror='x')
        both = s3d.group('bracket_pair', detail, pair)
        parts += s3d.at(both, on=facade_frames())
    return s3d.group('steel_frame_brackets', *parts)
 
def copper_conduit_network(base_w=4700, top_w=3000, h=7600, seed=0, d=95):
    parts = []
    for offset in (0, 210):
        path = [(base_w / 2 + 110, -1200 + offset, 900), (base_w / 2 + 110, -1200 + offset, 2100), (base_w / 2 - 150, -1200 + offset, 2500), (top_w / 2 + 210, -900 + offset, h - 1100), (top_w / 2 + 210, -top_w / 2 - 200, h - 1100)]
        ob = s3d.wire('copper_power_conduit', path, d, fillet=130)
        s3d.material(ob, 'copper', color='#ab7850', roughness=0.72)
        parts.append(ob)
    clamp = s3d.at(s3d.box('pipe_clamp', 230, 440, 85), x=base_w / 2 + 100, y=-1090, z=1550)
    s3d.material(clamp, 'steel', color='#30423f')
    parts.append(clamp)
    return s3d.group('copper_conduit_network', *parts)
 
def patched_service_panels(base_w=4700, top_w=3000, h=7600, seed=0):
    case = s3d.at(s3d.box('closed_service_cabinet', 1000, 330, 1300), x=1200, y=-base_w / 2 - 80, z=850)
    s3d.material(case, 'painted_metal', color='#435853', roughness=0.85)
    lid = s3d.at(s3d.box('cabinet_patch_plate', 870, 30, 850), x=1200, y=-base_w / 2 - 260, z=970)
    s3d.material(lid, 'copper', color='#8b7652', roughness=0.85)
    vent = s3d.box('cabinet_vent', 550, 35, 45)
    s3d.material(vent, 'steel', color='#273b39')
    vents = s3d.at(vent, on=s3d.grid(1, 4, py=120, on=s3d.Frame((1200, -base_w / 2 - 290, 1240), normal=(0, 0, 1))))
    patch = s3d.at(s3d.box('right_wall_repair_plate', 65, 1100, 1500), x=base_w / 2 - 170, y=400, z=1300, ry=-6)
    s3d.material(patch, 'painted_metal', color='#7b7961', roughness=0.95)
    patch2 = s3d.at(s3d.box('upper_copper_repair', 850, 60, 950), x=630, y=-1950, z=h / 2 + 200, rx=-6)
    s3d.material(patch2, 'copper', color='#8b704c', roughness=0.9)
    return s3d.group('patched_service_panels', case, lid, *vents, patch, patch2)
 
def turquoise_status_indicators(seed=0):
    backing = s3d.box('indicator_panel', 620, 45, 190)
    s3d.material(backing, 'steel', color='#283b39')
    bar = s3d.box('turquoise_status_bar', 105, 32, 75)
    s3d.material(bar, 'glossy_plastic', color='#4ec7b9', emission=0.3)
    bars = s3d.at(bar, on=s3d.grid(3, 1, px=175).move(y=-35, z=60))
    return s3d.group('turquoise_status_indicators', backing, *bars)
 
def foundation_moss(foundation, ground, seed=0, count=38):
    candidates = s3d.scatter(400, foundation, seed=seed)
    sites = [f for f in candidates if f.normal.z > 0.7 and f.origin.z > 1000 and (max(abs(f.origin.x), abs(f.origin.y)) > 2250)][:count]
    base_sites = ground_sites(ground, 150, seed + 1, clear=2700)
    sites += [f for f in base_sites if max(abs(f.origin.x), abs(f.origin.y)) < 3500]
    parts = []
    for i, f in enumerate(sites):
        ob = rough_stone('foundation_moss_cushion', d=540, seed=seed + 100 + i, color='#59653b')
        ob = s3d.scale(ob, (1.8, 1, 0.35))
        s3d.material(ob, 'moss', color='#667941')
        parts.append(s3d.at(ob, on=f.offset(-60)))
    return s3d.group('foundation_moss', *parts)
 
def rough_stone(name, d=700, seed=0, color='#737c6d'):
    pts = s3d.ring(6, d / 2).jitter(x=d * 0.13, y=d * 0.13, seed=seed)
    points = [(f.origin.x, f.origin.y, 0) for f in pts]
    points += [(f.origin.x * 0.65, f.origin.y * 0.65, d * v) for f, v in zip(pts, s3d.vary(0.55, 0.15, len(pts), seed=seed + 1))]
    ob = s3d.hull(name, points)
    s3d.material(ob, 'rock', color=color)
    return ob
 
def embedded_ground_stones(ground, seed=0, count=26):
    sites = ground_sites(ground, count, seed)
    sizes = s3d.vary(820, 380, len(sites), seed=seed + 1)
    parts = [s3d.at(rough_stone('embedded_angular_boulder', d, seed + 100 + i), on=f.offset(-d * 0.18)) for i, (f, d) in enumerate(zip(sites, sizes))]
    return s3d.group('embedded_ground_stones', *parts)
 
def scattered_pebbles(ground, seed=0, count=23):
    sites = ground_sites(ground, count, seed)
    sizes = s3d.vary(290, 110, len(sites), seed=seed + 1)
    parts = [s3d.at(rough_stone('scattered_pebble', d, seed + 100 + i, color='#92917c'), on=f.offset(-d * 0.13)) for i, (f, d) in enumerate(zip(sites, sizes))]
    return s3d.group('scattered_pebbles', *parts)
 
def mountain_grass_clusters(ground, seed=0):
    samples = s3d.scatter(4096, ground, seed=seed)
    kept = s3d.Frames([f for f in samples if f.normal.z > 0.85 and f.origin.y < 5700 and (max(abs(f.origin.x), abs(f.origin.y)) > 2900) and (s3d.noise(f.origin.x / 1500, f.origin.y / 1500, 0, seed=seed + 1) > 0.02)])
    grass = s3d.tufts('alpine_grass_clumps', kept, height=330, width=48, blades=7, lean=35, seed=seed + 2)
    s3d.material(grass, 'grass', color=lambda x, y, z: np.where((s3d.noise(x / 1400, y / 1400, z / 1400, seed=seed + 3) > 0.05)[:, None], [0.55, 0.53, 0.32], [0.35, 0.43, 0.27]))
    return grass
 
def low_alpine_shrubs(ground, seed=0, count=21):
    sites = ground_sites(ground, count, seed, clear=2900)
    sizes = s3d.vary(760, 230, len(sites), seed=seed + 1)
    plants = [s3d.at(alpine_shrub(d, seed + 100 + i), on=s3d.Frame(f.origin)) for i, (f, d) in enumerate(zip(sites, sizes))]
    return s3d.group('low_alpine_shrubs', *plants)
 
def alpine_shrub(d=760, seed=0):
    axes = s3d.branches(d * 0.67, 65, levels=2, children=4, angle=48, length_ratio=0.6, diameter_ratio=0.55, jitter=0.25, seed=seed)
    stems = [s3d.wire(a.name, a.path, a.d) for a in axes]
    stem = s3d.group('shrub_woody_stems', *stems)
    s3d.material(stem, 'bark', color='#60563d')
    foliage = s3d.at(s3d.scale(s3d.sphere('angular_sage_foliage', d * 0.46), (1, 1, 0.7)), on=axes.tips, scale=s3d.vary(1, 0.2, len(axes.tips), seed=seed + 1))
    s3d.material(foliage, 'leaf', color='#657451', roughness=0.95)
    return s3d.group('alpine_shrub', stem, *foliage)
 
def hardy_flowering_plants(ground, seed=0, count=17):
    sites = ground_sites(ground, count, seed, clear=2900)
    parts = [s3d.at(flowering_clump(seed + 100 + i), on=s3d.Frame(f.origin)) for i, f in enumerate(sites)]
    return s3d.group('hardy_flowering_plants', *parts)
 
def flowering_clump(seed=0, h=460):
    axes = s3d.branches(h, 35, levels=2, children=3, attach=(0.35, 0.65), angle=32, jitter=0.2, seed=seed)
    stems = [s3d.wire(a.name, a.path, a.d) for a in axes]
    stem = s3d.group('flower_stems', *stems)
    s3d.material(stem, 'leaf', color='#647646')
    bloom = s3d.cone('hardy_alpine_blossom', 190, 100, d2=110)
    s3d.material(bloom, 'leaf', color=['#b5a6c1', '#d3bd7a'][seed % 2])
    blooms = s3d.at(bloom, on=axes.tips)
    leaves = s3d.tufts('basal_flower_leaves', s3d.Frames([s3d.Frame()]), height=h * 0.65, width=95, blades=5, lean=55, seed=seed + 1)
    s3d.material(leaves, 'leaf', color='#758354')
    return s3d.group('flowering_clump', stem, leaves, *blooms)
