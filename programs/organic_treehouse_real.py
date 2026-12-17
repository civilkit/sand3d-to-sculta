import sand3d as s3d
import numpy as np

def old_jungle_castle_treehouse(seed=0):
    ground = soil_patch(seed=seed + 1)
    trunk = mature_tree_trunk(seed=seed + 2)
    roots = exposed_buttress_roots(ground, seed=seed + 3)
    limbs = supporting_tree_limbs(seed=seed + 4)
    platform = s3d.at(timber_platform(seed=seed + 5), z=3180)
    braces = old_support_braces(seed=seed + 6)
    cabin = s3d.at(enclosed_timber_cabin(seed=seed + 7), z=3410)
    openings = s3d.at(cabin_door_and_windows(seed=seed + 8), z=3410)
    roof = s3d.at(roof_and_battlement_parapets(seed=seed + 9), z=5060)
    towers = s3d.at(rounded_corner_turrets(seed=seed + 10), on=s3d.grid(2, 2, 2940, 2280), z=3330)
    stairs = attached_wooden_stairway(ground, seed=seed + 11)
    rails = stair_and_landing_railings(seed=seed + 12)
    vines = trailing_castle_vines(seed=seed + 13)
    moss = moss_and_epiphytic_ferns([platform, roof, limbs] + towers, seed=seed + 14)
    crown = upper_jungle_foliage(seed=seed + 15)
    understory = ground_jungle_plants(ground, seed=seed + 16)
    litter = fallen_leaf_litter(ground, seed=seed + 17)
    return s3d.transform(s3d.assembly('old_jungle_castle_treehouse', ground, trunk, roots, limbs, platform, braces, cabin, openings, roof, towers, stairs, rails, vines, moss, crown, understory, litter), rz=180)

def soil_patch(seed=1, w=7200, d=6500, h=240):
    with s3d.facets(64, smooth=True):
        ob = s3d.loft('irregular_earth', s3d.station(0, w * 0.92, d * 0.92, n=3), s3d.station(h * 0.5, w, d, n=3), s3d.station(h, w * 0.98, d * 0.98, n=3))
    s3d.displace(ob, 90, 1800, seed=seed, step=220)
    s3d.material(ob, 'soil', color=lambda x, y, z: np.where(((s3d.noise(x / 450, y / 450, z / 250, seed=seed + 3) > 0.15) & (z > 130))[:, None], np.array([0.19, 0.23, 0.095]), np.stack((0.18 + 0.06 * s3d.noise(x / 500, y / 500, z / 500, seed=seed + 1), 0.13 + 0.045 * s3d.noise(x / 500, y / 500, z / 500, seed=seed + 1), 0.075 + 0.03 * s3d.noise(x / 500, y / 500, z / 500, seed=seed + 1)), axis=-1)), roughness=0.97)
    return ob

def mature_tree_trunk(seed=2, h=7850):
    with s3d.facets(32, smooth=True):
        ob = s3d.loft('ancient_trunk', s3d.station(130, 1550, 1380, x=180, y=500), s3d.station(700, 1180, 1100, x=120, y=540), s3d.station(2300, 850, 900, x=260, y=550), s3d.station(4200, 790, 780, x=370, y=640), s3d.station(5900, 620, 600, x=560, y=850), s3d.station(h, 180, 220, x=850, y=1100))
    s3d.displace(ob, 100, 750, seed=seed, step=160)
    s3d.smooth(ob, 110)
    s3d.displace(ob, 22, 160, seed=seed + 2, step=0)
    s3d.material(ob, 'bark', color=lambda x, y, z: np.stack((0.24 + 0.11 * s3d.noise(x / 90, y / 90, z / 1250, seed=seed + 1), 0.225 + 0.1 * s3d.noise(x / 90, y / 90, z / 1250, seed=seed + 1), 0.165 + 0.075 * s3d.noise(x / 90, y / 90, z / 1250, seed=seed + 1)), axis=-1), roughness=0.98)
    return ob

def exposed_buttress_roots(ground, seed=3):
    roots = []
    ends = [(-2350, -1000), (-1100, -2400), (1900, -1700), (2570, 400), (1500, 2380), (-1700, 1900)]
    with s3d.facets(18, smooth=True):
        for i, (x, y) in enumerate(ends):
            hit = s3d.snap(ground, [(x, y, 1500)], direction='-Z')[0]
            end = hit.origin
            pts = [(180, 540, 650), (x * 0.32, y * 0.32 + 330, 480), (x * 0.72, y * 0.72, end.z + 100), (x, y, end.z - 25)]
            ob = s3d.wire('buttress_root', s3d.spline(pts), [(0, 640), (0.3, 390), (0.75, 180), (1, 20)])
            s3d.material(ob, 'bark', color='#4b4935', roughness=0.96)
            roots.append(ob)
    return s3d.group('exposed_buttress_roots', *roots)

def supporting_tree_limbs(seed=4):
    paths = [[(260, 560, 2050), (-450, 550, 2700), (-1500, 650, 3120), (-2480, 950, 4070), (-3000, 1100, 6500)], [(280, 600, 2150), (1050, 660, 2750), (1670, 700, 3140), (2500, 1000, 4490), (2960, 1100, 6690)], [(280, 650, 2600), (280, 1320, 3100), (120, 2120, 4420), (-250, 2460, 6610)], [(450, 700, 5550), (-420, 850, 6320), (-1500, 800, 6990), (-2230, 750, 7550)], [(650, 850, 6250), (1440, 1350, 7030), (2040, 1550, 7710)]]
    obs = []
    with s3d.facets(20, smooth=True):
        for i, pts in enumerate(paths):
            ob = s3d.wire('supporting_limb', s3d.spline(pts), [(0, 650 if i < 3 else 360), (0.42, 430 if i < 3 else 240), (1, 30)])
            s3d.smooth(ob, 110)
            s3d.material(ob, 'bark', color='#4b4a38', roughness=0.94)
            obs.append(ob)
    return s3d.group('supporting_tree_limbs', *obs)

def timber_platform(seed=5, w=3900, d=3100, t=175):
    plank = s3d.extrude('deck_board', s3d.rect(w, d / 19 - 9, r=12), t)
    s3d.material(plank, 'walnut', color='#65513a', roughness=0.87)
    boards = s3d.at(plank, on=s3d.grid(1, 19, 0, d / 19))
    beam = s3d.extrude('deck_fascia', s3d.rect(w + 90, 135, r=18), 260)
    s3d.material(beam, 'walnut', color='#453b2c', roughness=0.9)
    front = s3d.at(beam, y=-d / 2, z=-90)
    back = s3d.transform(s3d.copy(front), mirror='y')
    return s3d.group('timber_platform', boards, front, back)

def old_support_braces(seed=6):
    obs = []
    pairs = [((250, 500, 1620), (-1590, -800, 3160)), ((320, 550, 1700), (1660, -800, 3160)), ((260, 600, 2060), (-1620, 1000, 3160)), ((340, 650, 2060), (1640, 1000, 3160))]
    for a, b in pairs:
        ob = beam_between('old_diagonal_brace', a, b, 170, 210)
        s3d.material(ob, 'walnut', color='#4c3b28', roughness=0.91)
        obs.append(ob)
    return s3d.group('old_support_braces', *obs)

def beam_between(name, a, b, w=100, d=100):
    v = np.asarray(b) - np.asarray(a)
    ob = s3d.extrude(name, s3d.rect(w, d, r=min(w, d) * 0.1), float(np.linalg.norm(v)))
    return s3d.at(ob, on=s3d.Frame(a, normal=tuple(v)))

def enclosed_timber_cabin(seed=7, w=2900, d=2300, h=1650):
    front = s3d.at(cabin_wall(seed + 1, w, h), y=-d / 2)
    back = s3d.at(cabin_wall(seed + 2, w, h, front=False), y=d / 2, rz=180)
    left = s3d.at(cabin_wall(seed + 3, d, h, front=False), x=-w / 2, rz=-90)
    right = s3d.transform(s3d.copy(left), mirror='x')
    post = s3d.extrude('corner_post', s3d.rect(180, 180, r=24), h + 40)
    s3d.material(post, 'walnut', color='#403728', roughness=0.9)
    posts = s3d.at(post, on=s3d.grid(2, 2, w - 90, d - 90))
    return s3d.group('enclosed_timber_cabin', front, back, left, right, posts)

def cabin_wall(seed=20, w=2900, h=1650, t=110, front=True):
    ob = s3d.extrude('weathered_wall', s3d.rect(w, t, r=16), h)
    slots = s3d.at(s3d.box('board_joint', 6, 16, h + 2), on=s3d.grid(18, 1, w / 18), y=-t / 2, z=-1)
    ob = s3d.cut(ob, slots)
    positions = [(-930, 560, 440, 780), (930, 560, 440, 780), (0, 0, 710, 1430)] if front else [(0, 570, 510, 800)]
    for x, z, ww, hh in positions:
        tool = s3d.at(s3d.extrude('arched_opening', arched_profile(ww, hh), t * 3), x=x, y=t, z=z, rx=90)
        ob = s3d.cut(ob, tool)
    s3d.material(ob, 'walnut', color=lambda x, y, z: np.stack((0.35 + 0.045 * s3d.noise(x / 130, y / 100, z / 950, seed=seed), 0.285 + 0.04 * s3d.noise(x / 130, y / 100, z / 950, seed=seed), 0.205 + 0.03 * s3d.noise(x / 130, y / 100, z / 950, seed=seed)), axis=-1), roughness=0.9)
    return ob

def arched_profile(w, h):
    return s3d.poly([(-w / 2, 0), (w / 2, 0), (w / 2, h - w / 2), s3d.arc(center=(0, h - w / 2), r=w / 2, start=0, end=180), (-w / 2, 0)])

def cabin_door_and_windows(seed=8, d=2300):
    door = s3d.at(arched_insert(seed + 1, 710, 1430, True), y=-d / 2 - 68, rx=90)
    wins = s3d.at(arched_insert(seed + 2), on=s3d.grid(2, 1, 1860), y=-d / 2 - 68, z=560, rx=90)
    left = s3d.at(arched_insert(seed + 3, 510, 800), x=-1518, z=570, rx=90, rz=-90)
    right = s3d.transform(s3d.copy(left), mirror='x')
    return s3d.group('cabin_door_and_windows', door, wins, left, right)

def arched_insert(seed=30, w=440, h=780, door=False):
    with s3d.facets(32, smooth=True):
        rim = s3d.extrude('worn_arch_frame', arched_profile(w + 110, h + 75), 65)
        tool = s3d.at(s3d.extrude('arch_void', arched_profile(w, h), 90), z=-10)
        rim = s3d.cut(rim, tool)
        s3d.material(rim, 'walnut', color='#74634b' if door else '#847d65', roughness=0.93)
        inset = s3d.at(s3d.extrude('closed_door' if door else 'dark_window_recess', arched_profile(w, h), 25), z=-22)
        s3d.material(inset, 'walnut' if door else 'plastic', color='#443a29' if door else '#18211b', roughness=0.98)
    details = []
    if door:
        seam = s3d.box('door_plank_seam', 5, h - 220, 3)
        s3d.material(seam, 'walnut', color='#28261e')
        details += s3d.at(seam, on=s3d.grid(5, 1, w / 6), y=(h - 220) / 2, z=4)
        for yy in [h * 0.25, h * 0.63]:
            strap = s3d.at(s3d.box('old_iron_strap', w * 0.8, 46, 18), y=yy, z=5)
            s3d.material(strap, 'steel', color='#33372e', roughness=0.85)
            details.append(strap)
        with s3d.facets(18, smooth=True):
            handle = s3d.at(s3d.torus('iron_ring_handle', 90, 14), x=w * 0.28, y=h * 0.48, z=24)
        s3d.material(handle, 'steel', color='#38392d', roughness=0.86)
        details.append(handle)
    else:
        mullion = s3d.at(s3d.box('window_mullion', 30, h - 90, 34), y=(h - 90) / 2, z=0)
        cross = s3d.at(s3d.box('window_crossbar', w, 30, 34), y=h * 0.49)
        s3d.material(mullion, 'walnut', color='#726549')
        s3d.material(cross, 'walnut', color='#726549')
        details += [mullion, cross]
    return s3d.group('arched_insert', rim, inset, *details)

def roof_and_battlement_parapets(seed=9, w=3000, d=2400):
    roof = s3d.extrude('low_roof', s3d.rect(w, d, r=55), 155)
    slots = s3d.at(s3d.box('old_roof_board_seam', 7, d - 220, 12), on=s3d.grid(17, 1, (w - 220) / 17), z=148)
    roof = s3d.cut(roof, slots)
    s3d.material(roof, 'walnut', color=lambda x, y, z: np.stack((0.29 + 0.06 * s3d.noise(x / 200, y / 900, z / 90, seed=seed + 1), 0.29 + 0.05 * s3d.noise(x / 200, y / 900, z / 90, seed=seed + 1), 0.19 + 0.04 * s3d.noise(x / 200, y / 900, z / 90, seed=seed + 1)), axis=-1), roughness=0.96)
    obs = [roof]
    for yy in [-d / 2, d / 2]:
        base = s3d.at(s3d.extrude('timber_parapet', s3d.rect(w, 170, r=32), 230), y=yy, z=100)
        s3d.material(base, 'walnut', color='#655c43', roughness=0.91)
        block = s3d.extrude('soft_wood_merlon', s3d.rect(300, 195, r=40), 290)
        s3d.material(block, 'walnut', color='#766b50', roughness=0.91)
        blocks = s3d.at(block, on=s3d.grid(7, 1, 420), y=yy, z=290)
        obs.extend([base, blocks])
    for xx in [-w / 2, w / 2]:
        side = s3d.at(s3d.extrude('side_parapet', s3d.rect(170, d, r=32), 230), x=xx, z=100)
        s3d.material(side, 'walnut', color='#655c43', roughness=0.91)
        block = s3d.extrude('side_merlon', s3d.rect(195, 300, r=40), 290)
        s3d.material(block, 'walnut', color='#766b50', roughness=0.91)
        blocks = s3d.at(block, on=s3d.grid(1, 5, 0, 420), x=xx, z=290)
        obs.extend([side, blocks])
    return s3d.group('roof_and_battlement_parapets', *obs)

def rounded_corner_turrets(seed=10, d=910, h=2240, course=320):
    r = d / 2
    with s3d.facets(48, smooth=True):
        profile = [(0, 0), (r - 15, 0)]
        for row in range(int(h / course)):
            z0 = row * course
            profile.extend([(r - 8, z0 + 8), (r + 3, z0 + 35), (r + 5, z0 + course * 0.55), (r - 8, z0 + course - 8)])
        profile.extend([(r - 8, h), (0, h)])
        tower = s3d.revolve('stone_clad_turret', s3d.poly(profile))
        tool = s3d.at(s3d.extrude('turret_window_tool', arched_profile(245, 660), 230), y=-r + 170, z=1040, rx=90)
        tower = s3d.cut(tower, tool)
        s3d.material(tower, 'rock', color=lambda x, y, z: np.where(((s3d.noise(x / 260, y / 260, z / 540, seed=seed + 7) > 0.18) & (z > h * 0.4))[:, None], np.array([0.28, 0.33, 0.19]), np.stack((0.4 + 0.09 * s3d.noise(x / 190, y / 190, z / 280, seed=seed), 0.4 + 0.085 * s3d.noise(x / 190, y / 190, z / 280, seed=seed), 0.32 + 0.07 * s3d.noise(x / 190, y / 190, z / 280, seed=seed)), axis=-1)), roughness=0.98)
        joints = []
        for k in range(1, int(h / course)):
            joint = s3d.at(s3d.tube('age_darkened_course', d + 3, d - 5, 9), z=k * course)
            s3d.material(joint, 'rock', color='#4e5042', roughness=0.98)
            joints.append(joint)
            with s3d.facets(8, smooth=True):
                seam = s3d.cylinder('staggered_stone_joint', 10, course - 10)
            s3d.material(seam, 'rock', color='#515444', roughness=1)
            seams = s3d.at(seam, on=s3d.ring(9, r - 1, start=k % 2 * 20), z=(k - 1) * course + 8)
            joints.extend(seams)
        crown = s3d.at(s3d.tube('turret_crown', d + 130, d - 230, 170), z=h - 85)
        s3d.material(crown, 'rock', color='#777965', roughness=0.95)
        well = s3d.at(s3d.cylinder('recessed_turret_roof', d - 225, 30), z=h - 40)
        s3d.material(well, 'walnut', color='#414834', roughness=0.96)
        with s3d.facets(16, smooth=True):
            block = s3d.extrude('rounded_stone_crenel', s3d.rect(250, 220, r=52), 300)
            block = s3d.fillet(block, 18, edges='top')
        s3d.material(block, 'rock', color='#84856e', roughness=0.96)
        blocks = s3d.at(block, on=s3d.ring(7, r - 12).turn(rz=90), z=h + 45)
        sill = s3d.at(arched_insert(seed + 1, 245, 660), y=-r - 2, z=1040, rx=90)
        footing = s3d.at(s3d.cylinder('tower_foot_ring', d + 70, 130), z=-25)
        s3d.material(footing, 'rock', color='#656956', roughness=0.96)
    return s3d.group('rounded_corner_turrets', tower, joints, crown, well, blocks, sill, footing)

def attached_wooden_stairway(ground, seed=11):
    lower = s3d.at(stair_flight(seed + 1), x=-2440, y=-2860, z=270)
    upper = s3d.at(stair_flight(seed + 2, length=2140, rise=1530, count=11), x=-2440, y=-1300, z=1780, rz=-90)
    landing = s3d.at(s3d.extrude('half_landing', s3d.rect(800, 800, r=20), 120), x=-2440, y=-1300, z=1660)
    top = s3d.at(s3d.extrude('door_landing', s3d.rect(1000, 700, r=20), 120), x=-260, y=-1440, z=3190)
    s3d.material(landing, 'walnut', color='#5b4a33', roughness=0.93)
    s3d.material(top, 'walnut', color='#5b4a33', roughness=0.93)
    posts = []
    for x, y, z in [(-2740, -1300, 1660), (-2140, -1300, 1660), (-650, -1700, 3190)]:
        hit = s3d.snap(ground, [(x, y, 1200)], direction='-Z')[0]
        p = beam_between('grounded_stair_support', tuple(hit.origin), (x, y, z), 140, 140)
        s3d.material(p, 'walnut', color='#4d402a', roughness=0.96)
        posts.append(p)
    return s3d.group('attached_wooden_stairway', lower, upper, landing, top, *posts)

def stair_flight(seed=40, length=1560, rise=1510, width=700, count=10):
    tread = s3d.extrude('worn_stair_tread', s3d.rect(width, length / count + 50, r=16), 70)
    s3d.material(tread, 'walnut', color='#6e5a3f', roughness=0.93)
    sites = s3d.Frames([s3d.Frame((0, length * (i + 1) / count, rise * (i + 1) / count - 70)) for i in range(count)])
    steps = s3d.at(tread, on=sites)
    stringer = beam_between('stair_stringer', (-width / 2 + 50, 0, -110), (-width / 2 + 50, length, rise - 100), 95, 170)
    s3d.material(stringer, 'walnut', color='#4b3e2b', roughness=0.91)
    twin = s3d.transform(s3d.copy(stringer), mirror='x')
    return s3d.group('stair_flight', steps, stringer, twin)

def stair_and_landing_railings(seed=12):
    with s3d.facets(12, smooth=True):
        low = s3d.at(flight_railing(seed + 1), x=-2440, y=-2860, z=270)
        high = s3d.at(flight_railing(seed + 2, length=2140, rise=1530, count=8), x=-2440, y=-1300, z=1780, rz=-90)
    return s3d.group('stair_and_landing_railings', low, high)

def flight_railing(seed=50, length=1560, rise=1510, width=700, count=6):
    posts = []
    for side in [-1, 1]:
        frames = s3d.Frames([s3d.Frame((side * (width / 2 - 25), length * i / (count - 1), rise * i / (count - 1))) for i in range(count)])
        post = s3d.extrude('rail_baluster', s3d.rect(60, 60, r=14), 780)
        s3d.material(post, 'walnut', color='#655940', roughness=0.9)
        posts.extend(s3d.at(post, on=frames))
        rail = s3d.wire('worn_handrail', [(side * (width / 2 - 25), 0, 780), (side * (width / 2 - 25), length, rise + 780)], 75)
        s3d.material(rail, 'walnut', color='#716247', roughness=0.87)
        posts.append(rail)
    return s3d.group('flight_railing', *posts)

def trailing_castle_vines(seed=13):
    paths = [[(1620, -820, 5750), (1860, -1180, 5510), (1840, -1350, 4740), (1900, -1250, 3880), (1660, -1320, 3580)], [(-1540, -900, 5660), (-1870, -1170, 5420), (-1940, -1290, 4780), (-2040, -1190, 4060)], [(1250, 1130, 5480), (1740, 1320, 5070), (1930, 1470, 4180), (1780, 1420, 3580)], [(-1160, -1200, 5500), (-740, -1290, 5330), (-520, -1300, 4950), (-620, -1350, 4580)], [(-2750, -2490, 1470), (-2780, -2010, 1780), (-2720, -1630, 2120), (-2720, -1280, 2600), (-2500, -1170, 2700)]]
    obs = [leafy_path('trailing_vine', p, seed + 10 * i, 13, 260, 105) for i, p in enumerate(paths)]
    with s3d.facets(18, smooth=True):
        curl_path = s3d.spline([(0, 0, 0), (95, 0, -120), (210, 0, -70), (170, 0, 70), (70, 0, 65), (65, 0, -5)])
        curl = s3d.wire('curled_tendril', curl_path, 12)
        s3d.material(curl, 'bark', color='#5b6140', roughness=0.94)
        tips = s3d.Frames([s3d.Frame(p[-1]) for p in paths])
        obs.extend(s3d.at(curl, on=tips))
    return s3d.group('trailing_castle_vines', *obs)

def leafy_path(name, pts, seed=70, count=16, leaf_l=300, leaf_w=120, vine=True):
    with s3d.facets(14, smooth=True):
        path = s3d.spline(pts)
        stem = s3d.wire(name, path, 18 if vine else 32)
        s3d.material(stem, 'bark', color='#4c5130', roughness=0.95)
        sites = s3d.along(path, count=count, spin=137.508, span=(0.18, 0.85)).turn(ry=65).jitter(rx=14, ry=16, rz=22, seed=seed + 1)
        leaves = s3d.at(broad_leaf(seed + 2, leaf_l, leaf_w, '#344e29' if vine else '#304e31'), on=sites, scale=s3d.vary(1, 0.27, len(sites), seed=seed + 3))
    details = []
    if not vine:
        shoot = leafy_path('secondary_canopy_shoot', [(0, 0, 0), (100, 0, 350), (150, 0, 760)], seed + 10, 9, 620, 260, True)
        attachments = s3d.along(path, count=3, spin=137.508, span=(0.48, 0.86)).turn(ry=58)
        details = s3d.at(shoot, on=attachments, scale=s3d.vary(1, 0.2, len(attachments), seed=seed + 11))
    return s3d.group(name, stem, leaves, details)

def broad_leaf(seed=60, length=430, width=150, color='#355133'):
    with s3d.facets(8, smooth=True):
        leaf = s3d.loft('curved_jungle_leaf', s3d.station(0, 0, 0), s3d.station(length * 0.26, width * 0.7, 14, y=length * 0.08), s3d.station(length * 0.58, width, 20, y=length * 0.13), s3d.station(length * 0.84, width * 0.5, 13, y=length * 0.1), s3d.station(length, 0, 0, y=0))
        s3d.smooth(leaf, 120)
    s3d.material(leaf, 'leaf', color=color, roughness=0.68)
    return leaf

def moss_and_epiphytic_ferns(hosts, seed=14):
    obs = []
    patches = [(-1350, -1000, 5530, 390, 150), (1350, -1100, 5600, 400, 190), (1700, 1050, 5700, 430, 230), (-1620, 1200, 5690, 420, 210), (1150, -1170, 5260, 500, 210), (-100, 1200, 5270, 820, 190), (-1900, 930, 3590, 460, 230), (1400, 850, 3260, 520, 280)]
    with s3d.facets(16, smooth=True):
        for x, y, z, w, d in patches:
            hits = s3d.snap(hosts, [(x, y, 7000)], direction='-Z')
            if hits:
                ob = s3d.at(s3d.loft('moss_cushion', s3d.station(0, w, d), s3d.station(35, w * 0.95, d * 0.95), s3d.station(60, 0, 0)), on=hits[0].offset(-10))
                s3d.material(ob, 'moss', color='#53642e', roughness=1)
                obs.append(ob)
    for i, (x, y, z) in enumerate([(-1950, 970, 3790), (1980, 1000, 3910), (50, 1740, 3880), (1400, 800, 5400), (-1250, 980, 5410)]):
        hits = s3d.snap(hosts, [(x, y, 7000)], direction='-Z')
        if hits:
            obs.append(s3d.at(fern_rosette(seed + 10 + i, scale=0.8), on=s3d.Frame(hits[0].origin)))
    with s3d.facets(24, smooth=True):
        mossring = s3d.wire('moss_on_worn_crowns', s3d.arc(r=500, start=15, end=235), 100)
        s3d.scale(mossring, (1, 1, 0.4))
        s3d.material(mossring, 'moss', color=lambda x, y, z: np.stack((0.27 + 0.04 * s3d.noise(x / 120, y / 120, z / 100, seed=seed + 30), 0.34 + 0.04 * s3d.noise(x / 120, y / 120, z / 100, seed=seed + 30), 0.14 + 0 * x), axis=-1), roughness=1)
        crowns = s3d.at(mossring, on=s3d.grid(2, 2, 2940, 2280), z=5635)
        obs.extend(crowns)
    return s3d.group('moss_and_epiphytic_ferns', *obs)

def fern_rosette(seed=80, scale=1):
    with s3d.facets(8, smooth=True):
        path = s3d.spline([(0, 0, 0), (0, 130, 260), (0, 350, 390), (0, 620, 280)])
        stem = s3d.wire('fern_rachis', path, 9)
        s3d.material(stem, 'leaf', color='#5b6b33', roughness=0.8)
        sites = s3d.along(path, count=6, span=(0.15, 0.9)).turn(ry=70)
        left = s3d.at(broad_leaf(seed + 1, 150, 43, '#3d602f'), on=sites)
        right = s3d.transform(s3d.copy(left), mirror='x')
        frond = s3d.group('fern_frond', stem, left, right)
        obs = s3d.at(frond, on=s3d.ring(6, 12).turn(ry=15), scale=scale)
    return s3d.group('fern_rosette', obs)

def upper_jungle_foliage(seed=15):
    paths = [[(-2800, 1090, 5700), (-3220, 1050, 6610), (-3200, 800, 7250)], [(-2880, 1100, 6300), (-2400, 500, 7270), (-2750, 140, 7800)], [(2700, 1100, 5830), (3280, 1020, 6800), (3430, 700, 7290)], [(2900, 1150, 6480), (2470, 650, 7330), (2830, 300, 7860)], [(-900, 830, 6620), (-1880, 700, 7380), (-2130, 300, 7940)], [(680, 950, 7120), (1400, 1100, 7850), (2200, 1200, 8160)], [(790, 1100, 7370), (500, 1400, 7900), (-280, 1700, 8190)], [(-180, 2100, 5650), (-850, 2520, 6670), (-1300, 2600, 7450)], [(100, 2250, 6220), (900, 2530, 7210), (1540, 2500, 7670)]]
    obs = [leafy_path('canopy_spray', p, seed + 20 * i, 34, 760, 330, False) for i, p in enumerate(paths)]
    return s3d.group('upper_jungle_foliage', *obs)

def ground_jungle_plants(ground, seed=16):
    sites = [f for f in s3d.scatter(150, ground, seed=seed + 1) if f.normal.z > 0.75 and (abs(f.origin.x) > 2200 or f.origin.y > 1800) and (f.origin.y > -1700)][:9]
    obs = [s3d.at(fern_rosette(seed + 10 + i, scale=0.9), on=s3d.Frame(f.origin)) for i, f in enumerate(sites)]
    for i, f in enumerate(sites[::2]):
        plant = tropical_understory(seed + 100 + i)
        obs.append(s3d.at(plant, on=s3d.Frame(f.origin)))
    return s3d.group('ground_jungle_plants', *obs)

def tropical_understory(seed=200):
    sites = s3d.ring(7, 20).turn(ry=53).jitter(rx=12, ry=16, rz=10, seed=seed + 1)
    leaves = s3d.at(broad_leaf(seed + 2, 950, 360, '#355331'), on=sites, scale=s3d.vary(1, 0.25, len(sites), seed=seed + 3))
    return s3d.group('tropical_understory', leaves)

def fallen_leaf_litter(ground, seed=17):
    sites = s3d.Frames((f for f in s3d.scatter(360, ground, seed=seed + 1) if f.normal.z > 0.85 and f.origin.x ** 2 + (f.origin.y - 500) ** 2 > 1600 ** 2))[:37]
    leaf = broad_leaf(seed + 2, 230, 90, '#786036')
    leaves = s3d.at(leaf, on=sites.offset(10).turn(ry=83).jitter(rz=180, seed=seed + 3), scale=s3d.vary(1, 0.3, len(sites), seed=seed + 4))
    return s3d.group('fallen_leaf_litter', leaves)
