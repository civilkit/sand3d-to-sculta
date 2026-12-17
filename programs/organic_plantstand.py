import sand3d as s3d
import numpy as np
import random
 
def overgrown_garden_growing_rack(seed=0):
    levels = (210, 790, 1370)
    pots = [(-480, 20, levels[0], 260, 220), (-140, 45, levels[0], 210, 180), (120, 20, levels[1], 280, 240), (490, 25, levels[1], 230, 195), (-440, 15, levels[2], 250, 210), (0, 35, levels[2], 300, 240), (450, 10, levels[2], 260, 220)]
    trays = [(330, 15, levels[0], 470, 340, 110), (-380, 15, levels[1], 470, 340, 110)]
    ground = bare_earth_ground(seed=seed + 1)
    frame = galvanized_steel_frame(seed=seed + 2)
    feet = grounded_post_feet(seed=seed + 3)
    shelves = stacked_timber_shelves(levels, seed=seed + 4)
    hardware = shelf_brackets_and_bolts(levels, seed=seed + 5)
    clay = terracotta_pots(pots, seed=seed + 6)
    dishes = shallow_planting_trays(trays, seed=seed + 7)
    soil = container_soil(pots, trays, seed=seed + 8)
    plants = broad_leaf_growth(pots, trays, seed=seed + 9)
    paths = vine_paths(pots, trays, seed=seed + 10)
    vines = weaving_and_spilling_vines(paths, seed=seed + 11)
    small = small_trailing_leaves(paths, seed=seed + 12)
    grit = scattered_ground_grit(ground, seed=seed + 13)
    return s3d.assembly('overgrown_garden_growing_rack', ground, frame, feet, shelves, hardware, clay, dishes, soil, plants, vines, small, grit)
 
def bare_earth_ground(seed=1, width=2500, depth=2300, thickness=70):
    earth = s3d.extrude('bounded_bare_earth', s3d.rect(width, depth, r=70), thickness)
    s3d.displace(earth, 5, 180, faces='top', direction='+Z', seed=seed, step=65)
 
    def earth_color(x, y, z):
        patch = s3d.noise(x / 360, y / 360, z / 200, seed=seed + 1)
        grain = s3d.noise(x / 48, y / 48, z / 48, seed=seed + 2)
        return np.stack((0.285 + 0.043 * patch + 0.014 * grain, 0.195 + 0.032 * patch + 0.009 * grain, 0.119 + 0.023 * patch + 0.006 * grain), axis=-1)
    s3d.material(earth, 'soil', color=earth_color, roughness=0.97)
    return s3d.at(earth, z=-thickness)
 
def galvanized_steel_frame(seed=2, width=1400, depth=580, height=1800, post=40, rail=28):
    upright = s3d.box('square_steel_upright', post, post, height)
    upright = s3d.chamfer(upright, 1.4)
 
    def zinc_color(x, y, z):
        a = s3d.noise(x / 100, y / 100, z / 260, seed=seed)
        return np.stack((0.12 + 0.021 * a, 0.15 + 0.022 * a, 0.155 + 0.023 * a), axis=-1)
    s3d.material(upright, 'painted_metal', color=zinc_color, metallic=0.7, roughness=0.47)
    posts = s3d.at(upright, on=s3d.grid(2, 2, width - post, depth - post))
    long = s3d.box('upper_long_rail', width - post, rail, rail)
    s3d.material(long, 'steel', color='#343e3e', roughness=0.5)
    longs = s3d.at(long, on=s3d.grid(1, 2, 0, depth - post).move(z=height - rail))
    end = s3d.box('upper_side_rail', rail, depth - post, rail)
    s3d.material(end, 'steel', color='#343e3e', roughness=0.5)
    ends = s3d.at(end, on=s3d.grid(2, 1, width - post).move(z=height - rail))
    brace = s3d.wire('rear_diagonal_tension_brace', [(-width / 2 + post / 2, depth / 2 - post / 2, 150), (width / 2 - post / 2, depth / 2 - post / 2, height - rail)], d=11)
    s3d.material(brace, 'steel', color='#424a46', roughness=0.57)
    return s3d.group('galvanized_steel_frame', posts, longs, ends, brace)
 
def grounded_post_feet(seed=3, pitch_x=1360, pitch_y=540, width=115, depth=100, thick=12):
    plate = s3d.extrude('embedded_footplate', s3d.rect(width, depth, r=7), thick)
    s3d.material(plate, 'steel', color='#38433f', roughness=0.64)
    bolt = s3d.cylinder('foot_anchor_washer', 16, 2)
    s3d.material(bolt, 'steel', color='#67706a', roughness=0.55)
    with s3d.facets(6):
        head = s3d.at(s3d.cylinder('anchor_hex_head', 11, 7), z=2)
    s3d.material(head, 'steel', color='#74786e', roughness=0.5)
    bolt = s3d.group('soil_anchor', bolt, head)
    bolts = s3d.at(bolt, on=s3d.grid(2, 1, width - 30).move(z=thick))
    foot = s3d.group('foot_and_anchors', plate, bolts)
    return s3d.group('grounded_post_feet', s3d.at(foot, on=s3d.grid(2, 2, pitch_x, pitch_y).move(z=-4)))
 
def stacked_timber_shelves(levels, seed=4, width=1320, depth=520, slats=6, thick=28, gap=9):
    plank_d = (depth - (slats - 1) * gap) / slats
    boards = []
    for tier, h in enumerate(levels):
        frames = s3d.grid(1, slats, 0, plank_d + gap).move(z=h - thick)
        for index, frame in enumerate(frames):
            plank = weathered_timber_slat(width, plank_d, thick, seed + 100 * tier + index)
            boards.append(s3d.at(plank, on=frame))
    return s3d.group('stacked_timber_shelves', boards)
 
def weathered_timber_slat(length, width, thick, seed, sections=13, camber=1.3, edge_wander=1.1):
    rng = random.Random(seed)
    stations = []
    for u in np.linspace(0, 1, sections):
        bow = np.sin(np.pi * u)
        stations.append(s3d.station(length * u, width + edge_wander * bow * rng.uniform(-1, 1), thick, x=edge_wander * bow * rng.uniform(-1, 1), y=camber * bow, n=12))
    with s3d.facets(24, smooth=True):
        plank = s3d.loft('gently_bowed_weathered_slat', *stations)
    tone = rng.uniform(-0.025, 0.025)
 
    def timber_color(x, y, z):
        broad = s3d.noise(z / 290, x / 65, y / 50, seed=seed + 1)
        grain = s3d.noise(z / 210, x / 3, y / 20, seed=seed + 2)
        return np.stack((0.365 + tone + 0.055 * broad + 0.025 * grain, 0.252 + tone + 0.045 * broad + 0.02 * grain, 0.155 + tone + 0.033 * broad + 0.013 * grain), axis=-1)
    s3d.material(plank, 'oak', color=timber_color, roughness=0.86)
    plank = s3d.at(plank, on=s3d.Frame((-length / 2, 0, thick / 2), normal=(1, 0, 0), up=(0, 0, 1)))
    return s3d.group('weathered_timber_slat', plank)
 
def shelf_brackets_and_bolts(levels, seed=5, post_pitch=1360, depth=540, shelf_t=28, steel_t=5, runner_h=32):
    runner = s3d.box('shelf_side_angle_horizontal', 55, depth, steel_t)
    web = s3d.at(s3d.box('shelf_side_angle_web', steel_t, depth, runner_h), x=25, z=-runner_h + steel_t)
    runner = s3d.join(runner, web)
    s3d.material(runner, 'steel', color='#424a43', roughness=0.56)
    rf = s3d.Frames([f.move(z=h - shelf_t - steel_t) for h in levels for f in s3d.grid(2, 1, post_pitch - 40)])
    runners = s3d.at(runner, on=rf)
    bracket = s3d.box('upright_bracket_plate', 64, 6, 80)
    s3d.material(bracket, 'steel', color='#39443f', roughness=0.55)
    washer = s3d.cylinder('bracket_bolt_washer', 19, 2)
    s3d.material(washer, 'steel', color='#737a70', roughness=0.48)
    with s3d.facets(6):
        head = s3d.at(s3d.cylinder('bracket_hex_bolt', 12, 6), z=2)
    s3d.material(head, 'steel', color='#7e8479', roughness=0.42)
    bolt = s3d.group('fastener', washer, head)
    bolts = s3d.at(bolt, on=s3d.Frames([s3d.Frame((0, -3, z), normal=(0, -1, 0)) for z in (18, 60)]))
    bracket = s3d.group('bolted_angle_connection', bracket, bolts)
    bf = s3d.Frames([f.move(z=h - shelf_t - 55) for h in levels for f in s3d.grid(2, 2, post_pitch, depth + 46)])
    return s3d.group('shelf_brackets_and_bolts', runners, s3d.at(bracket, on=bf))
 
def terracotta_pots(specs, seed=6):
    pots = [s3d.at(clay_pot(d, h, seed + 100 + i), x=x, y=y, z=z) for i, (x, y, z, d, h) in enumerate(specs)]
    return s3d.group('terracotta_pots', pots)
 
def clay_pot(d=260, h=220, seed=10, wall=9, belly=1.8, sections=8):
    heights = np.linspace(0, h, sections)
    outline = [(0, 0)] + [(d * (0.36 + 0.14 * z / h) + belly * np.sin(np.pi * z / h), z) for z in heights] + [(0, h)]
    with s3d.facets(48, smooth=True):
        pot = s3d.shell(s3d.revolve('hand_thrown_terracotta_pot', s3d.poly(outline)), wall, open='top')
        foot = s3d.tube('clay_foot_ring', d * 0.7, d * 0.59, 9)
    with s3d.facets(24, smooth=True):
        rim = s3d.at(s3d.torus('thick_rolled_clay_lip', d - wall, wall * 1.7), z=h - wall * 0.7)
 
    def clay_color(x, y, z):
        patch = s3d.noise(x / 85, y / 85, z / 100, seed=seed)
        mineral = np.maximum(0, s3d.noise(x / 70, y / 70, z / 80, seed=seed + 1)) * (1 - np.clip(z / h, 0, 1))
        return np.stack((0.54 + 0.067 * patch + 0.09 * mineral, 0.273 + 0.05 * patch + 0.1 * mineral, 0.145 + 0.035 * patch + 0.085 * mineral), axis=-1)
    result = s3d.group('terracotta_planter', pot, rim, foot)
    s3d.material(result, 'ceramic', color=clay_color, roughness=0.91)
    return result
 
def shallow_planting_trays(specs, seed=7):
    return s3d.group('shallow_planting_trays', [s3d.at(tray_part(w, d, h, seed + i), x=x, y=y, z=z) for i, (x, y, z, w, d, h) in enumerate(specs)])
 
def tray_part(w=470, d=340, h=110, seed=7, wall=10):
    tray = s3d.extrude('shallow_terracotta_tray', s3d.rect(w, d, r=24), h, taper=-3)
    tray = s3d.shell(tray, wall, open='top')
    tray = s3d.fillet(tray, 3, edges='top')
 
    def tray_color(x, y, z):
        a = s3d.noise(x / 130, y / 130, z / 80, seed=seed)
        return np.stack((0.49 + 0.045 * a, 0.253 + 0.03 * a, 0.14 + 0.02 * a), axis=-1)
    s3d.material(tray, 'ceramic', color=tray_color, roughness=0.91)
    return tray
 
def container_soil(pots, trays, seed=8):
    pieces = []
    with s3d.facets(40, smooth=True):
        for x, y, z, d, h in pots:
            pieces.append(s3d.at(s3d.cylinder('pot_compost', d - 25, 18), x=x, y=y, z=z + h - 32))
        for x, y, z, w, d, h in trays:
            pieces.append(s3d.at(s3d.extrude('tray_compost', s3d.rect(w - 20, d - 20, r=16), 18), x=x, y=y, z=z + h - 32))
    soil = s3d.group('container_soil', pieces)
 
    def compost(x, y, z):
        a = s3d.noise(x / 37, y / 37, z / 37, seed=seed)
        return np.stack((0.115 + 0.024 * a, 0.08 + 0.019 * a, 0.045 + 0.012 * a), axis=-1)
    s3d.material(soil, 'soil', color=compost, roughness=0.97)
    return soil
 
def broad_leaf_growth(pots, trays, seed=9):
    plants = []
    rng = random.Random(seed + 1)
    for i, (x, y, z, d, h) in enumerate(pots):
        plants.append(s3d.at(plant_clump(seed + 100 * i, spread=d * rng.uniform(0.38, 0.55), height=rng.uniform(250, 325)), x=x, y=y, z=z + h - 15))
    for i, (x, y, z, w, d, h) in enumerate(trays):
        frames = s3d.grid(3, 1, (w - 160) / 2).move(x=x, y=y, z=z + h - 15)
        for j, f in enumerate(frames):
            plants.append(s3d.at(plant_clump(seed + 1000 + i * 100 + j, spread=75, height=260, shoots=6), on=f))
    return s3d.group('broad_leaf_growth', plants)
 
def plant_clump(seed=20, spread=110, height=300, shoots=8):
    rng = random.Random(seed)
    parts = []
    shoot_frames = s3d.ring(shoots, spread * 0.18).jitter(rz=16, rx=8, ry=8, seed=seed + 1)
    for j, frame in enumerate(shoot_frames):
        h = height * rng.uniform(0.5, 1.08)
        outward = spread * rng.uniform(0.4, 1.45)
        with s3d.facets(8, smooth=True):
            path = s3d.spline([(0, 0, 0), (outward * 0.2, 0, h * 0.35), (outward * 0.6, 5, h * 0.74), (outward, 12, h)])
            stem = s3d.wire('leafy_shoot', path, d=[(0, 3.7), (1, 1.3)])
            sites = s3d.along(path, count=4, spin=137.508, span=(0.24, 0.94))
        s3d.material(stem, 'leaf', color='#48602c', roughness=0.76)
        foliage = []
        for k, f in enumerate(sites):
            length = rng.uniform(105, 175) * (height / 300) ** 0.35
            leaf = leaf_part(length, length * rng.uniform(0.35, 0.53), length * 0.15, seed + 30 + j * 4 + k, dry=rng.random() < 0.13)
            foliage.append(s3d.at(leaf, on=f.turn(ry=rng.uniform(48, 95), rz=rng.uniform(-25, 25))))
        shoot = s3d.group('rooted_foliated_shoot', stem, foliage)
        parts.append(s3d.at(shoot, on=frame))
    return s3d.group('asymmetric_leafy_clump', parts)
 
def leaf_part(length=155, width=65, curve=24, seed=1, dry=False, vein=True):
    with s3d.facets(12, smooth=True):
        leaf = s3d.loft('curved_leaf_blade', s3d.station(0, 2, 1), s3d.station(length * 0.12, width * 0.37, 1.3, y=-curve * 0.03), s3d.station(length * 0.28, width * 0.8, 1.8, y=-curve * 0.16), s3d.station(length * 0.44, width, 2, y=-curve * 0.33), s3d.station(length * 0.6, width * 0.92, 1.8, y=-curve * 0.53), s3d.station(length * 0.77, width * 0.64, 1.4, y=-curve * 0.75), s3d.station(length * 0.92, width * 0.24, 1, y=-curve * 0.94), s3d.station(length, 0, 0, y=-curve))
    tint = random.Random(seed + 700).uniform(-0.035, 0.045)
 
    def green(x, y, z):
        a = s3d.noise(x / 70, y / 70, z / 100, seed=seed)
        base = np.stack((0.145 + tint * 0.65 + 0.025 * a, 0.31 + tint + 0.045 * a, 0.073 + tint * 0.3 + 0.016 * a), axis=-1)
        if dry:
            return np.where((z > length * 0.74)[..., None], np.array([0.41, 0.285, 0.115]), base)
        return base
    s3d.material(leaf, 'leaf', color=green, roughness=0.64)
    if not vein:
        return leaf
    with s3d.facets(6, smooth=True):
        rib = s3d.wire('subtle_leaf_midrib', [(0, -1, 0), (0, -curve * 0.12 - 1, length * 0.25), (0, -curve * 0.45 - 1, length * 0.5), (0, -curve * 0.85 - 1, length * 0.8)], d=0.8)
    s3d.material(rib, 'leaf', color='#61733c', roughness=0.76)
    return s3d.group('leaf_with_midrib', leaf, rib)
 
def vine_paths(pots, trays, seed=10):
    rng = random.Random(seed)
    paths = []
    with s3d.facets(16, smooth=True):
        for i, (x, y, z, d, h) in enumerate(pots):
            side = -1 if i % 2 else 1
            drop = min(z + h - 85, rng.uniform(390, 650))
            paths.append(s3d.spline([(x, y, z + h - 18), (x + side * 55, -d / 2, z + h - 4), (x + side * 75, -300, z + 65), (x + side * 115, -330, z + h - drop * 0.55), (x + side * 50, -350, z + h - drop), (x + side * 100, -320, z + h - drop - 25)]))
        for x, y, z, w, d, h in trays:
            paths.append(s3d.spline([(x, y, z + h - 18), (x - 90, -d / 2, z + h), (x - 150, -300, z + 20), (x - 190, -345, max(100, z - 200)), (x - 125, -320, max(90, z - 350))]))
        paths.append(s3d.spline([(490, 25, 970), (590, -120, 1040), (710, -245, 1130), (680, -305, 1230), (645, -270, 1330), (680, -235, 1430), (715, -270, 1540), (680, -305, 1650), (650, -275, 1740)]))
        paths.append(s3d.spline([(-440, 15, 1560), (-580, -100, 1530), (-710, -245, 1450), (-680, -305, 1320), (-645, -270, 1190), (-680, -235, 1060), (-715, -270, 930), (-680, -305, 800)]))
    return paths
 
def weaving_and_spilling_vines(paths, seed=11):
    vines = []
    with s3d.facets(8, smooth=True):
        for i, path in enumerate(paths):
            stem = s3d.wire('weaving_vine', path, d=[(0, 5), (1, 1.5)])
            s3d.material(stem, 'leaf', color='#485832' if i % 2 else '#566337', roughness=0.78)
            vines.append(stem)
    return s3d.group('weaving_and_spilling_vines', vines)
 
def small_trailing_leaves(paths, seed=12):
    rng = random.Random(seed)
    leaves = []
    for i, path in enumerate(paths):
        frames = s3d.along(path, count=25, spin=137.508, span=(0.09, 0.99))
        sizes = s3d.vary(68, 20, len(frames), seed=seed + 100 + i)
        for j, (f, length) in enumerate(zip(frames, sizes)):
            leaf = leaf_part(length, length * rng.uniform(0.58, 0.78), length * 0.15, seed + 1000 + i * 50 + j, dry=rng.random() < 0.12, vein=False)
            leaves.append(s3d.at(leaf, on=f.turn(ry=rng.uniform(53, 91), rz=rng.uniform(-30, 30))))
    return s3d.group('small_trailing_leaves', leaves)
 
def scattered_ground_grit(ground, seed=13, count=145):
    sites = s3d.scatter(count * 2, ground, seed=seed)
    kept = s3d.Frames([f for f in sites if f.normal.z > 0.8 and f.origin.z > -8][:count])
    with s3d.facets(7, smooth=True):
        stone = s3d.scale(s3d.sphere('earth_grit', 10), (1.3, 0.8, 0.55))
 
    def grit_color(x, y, z):
        a = s3d.noise(x / 8, y / 8, z / 8, seed=seed + 1)
        return np.stack((0.34 + 0.04 * a, 0.285 + 0.035 * a, 0.21 + 0.025 * a), axis=-1)
    s3d.material(stone, 'rock', color=grit_color, roughness=0.94)
    pieces = s3d.at(stone, on=kept, scale=s3d.vary(1, 0.55, len(kept), seed=seed + 2))
    return s3d.group('scattered_ground_grit', pieces)

