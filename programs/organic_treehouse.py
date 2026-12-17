import sand3d as s3d
import numpy as np
import random
import math


def toy_treehouse(seed=0):
    ground = ground_part(seed + 1)
    tree = tree_part(seed + 2)
    deck = deck_part(seed + 3)
    hut = hut_part(seed + 4)
    roof = roof_part(seed + 5)
    ladder = ladder_part(seed + 6)
    rocks = rocks_part(ground, seed + 7)
    shrubs = shrubs_part(ground, seed + 8)
    lamp = lantern_part(seed + 9)
    return s3d.assembly('toy_treehouse', ground, tree, deck, hut, roof, ladder, rocks, shrubs, lamp)


def ground_part(seed, size=3000, thick=120):
    with s3d.facets(16, smooth=True):
        ground = s3d.box('mossy_ground', size, size, thick)
    ground = s3d.displace(ground, 18, 400, seed=seed, step=40)
    s3d.material(ground, 'moss', color='#5d7a32')
    return ground


def tree_part(seed, height=2400, base=520, top=300, z0=120):
    rng = random.Random(seed)
    sway = [s3d.noise(0, 0, z, seed=seed) * 40 for z in (0, 0.3, 0.6, 1)]
    with s3d.facets(10, smooth=True):
        trunk = s3d.loft('oak_trunk',
                         s3d.station(0, base * 1.25, base * 1.1),
                         s3d.station(height * .15, base, base * .95, x=sway[1]),
                         s3d.station(height * .6, base * .78, base * .74, x=sway[2], y=rng.uniform(-20, 20)),
                         s3d.station(height, top, top * .96, x=sway[3]))
    trunk = s3d.displace(trunk, 12, 90, seed=seed + 1, step=25)
    s3d.material(trunk, 'bark', color='#6b4a2f')
    sites = s3d.ring(4, base * .3, start=20).jitter(rz=12, seed=seed + 3)
    reach = s3d.vary(900, 0.27 * 900, len(sites), seed=seed + 4)
    limbs = []
    for f, r in zip(sites, reach):
        k = r / (base * .3)
        path = [(f.origin.x, f.origin.y, height * .7), (f.origin.x * k * .6, f.origin.y * k * .6, height * .82), (f.origin.x * k, f.origin.y * k, height * .95)]
        limbs.append(s3d.wire('limb', s3d.spline(path), d=[(0, 150), (0.6, 90), (1, 30)]))
    return s3d.at(s3d.group('tree', trunk, limbs), z=z0)


def deck_part(seed, z=1500, size=1900, plank_w=140, gap=12):
    rng = random.Random(seed)
    count = int(size / (plank_w + gap))
    planks = []
    for f in s3d.grid(count, px=plank_w + gap):
        plank = s3d.box('deck_plank', plank_w, size * rng.uniform(.97, 1.0), 40)
        planks.append(s3d.at(plank, x=f.origin.x + rng.uniform(-2, 2), z=z))
    joists = [s3d.at(s3d.box('joist', 90, size, 140), x=x, z=z - 140) for x in (-size * .4, 0, size * .4)]
    corners = s3d.Frames([s3d.Frame((x, y, z + 40)) for x in (-size / 2 + 50, size / 2 - 50) for y in (-size / 2 + 50, size / 2 - 50)])
    posts = s3d.at(s3d.cylinder('rail_post', 70, 900), on=corners)
    names = {side: 'left_rail'.replace('left', side) for side in ('left', 'right')}
    rails = [s3d.at(s3d.box(names[side], 50, size, 50), x=sx * (size / 2 - 50), z=z + 900) for side, sx in (('left', -1), ('right', 1))]
    return s3d.group('deck', planks, joists, posts, rails)


def hut_part(seed, z=1540, w=1300, d=1100, h=1000, wall=60):
    shell = s3d.box('hut_walls', w, d, h)
    room = s3d.at(s3d.box('room', w - 2 * wall, d - 2 * wall, h), z=wall)
    door = s3d.at(s3d.box('door_gap', 420, wall * 3, 760), y=-d / 2, z=wall)
    s3d.cut(shell, room)
    s3d.cut(shell, door)
    window = s3d.extrude('round_window', s3d.circle(220), wall * 3, both=True)
    windows = s3d.at(window, on=s3d.ring(2, w / 2, start=0), z=600, ry=90)
    s3d.cut(shell, windows)
    s3d.material(shell, 'wood', color='#b98a55')
    return s3d.at(shell, z=z)


def roof_part(seed, z=2540, w=1600, rise=600):
    profile = [(0, 0), (w / 2, 0), (w / 2 * .2, rise), (0, rise)]
    roof = s3d.revolve('cone_roof', s3d.poly(profile))
    roof = s3d.scale(roof, 1.05)
    cap = s3d.at(s3d.sphere('roof_knob', 90), z=rise * 1.05 - 20)
    s3d.join(roof, cap)
    s3d.material(roof, 'wood', color='#7a4f2a')
    return s3d.at(roof, z=z)


def ladder_part(seed, z=1500, width=420, y=-1150):
    rails = [s3d.at(s3d.tube('ladder_rail', 60, 40, z), x=x, y=y) for x in (-width / 2, width / 2)]
    rung = s3d.at(s3d.cylinder('rung', 28, width), ry=90, x=-width / 2)
    steps = s3d.at(rung, on=s3d.along([(0, y, 200), (0, y, z - 150)], count=6))
    return s3d.group('ladder', rails, steps)


def rocks_part(ground, seed):
    spots = s3d.snap(ground, [(x, y, 500) for x, y in ((900, 700), (-1000, 800), (1100, -900))], direction='-Z')
    sizes = s3d.vary(1, 0.27, len(spots), seed=seed)
    rocks = []
    for i, f in enumerate(spots):
        rock = s3d.displace(s3d.sphere('rock', 260 * sizes[i]), 20, 60, seed=seed + i)
        rocks.append(s3d.at(rock, on=f.offset(-40)))
    return s3d.group('rocks', rocks)


def shrubs_part(ground, seed):
    sites = s3d.scatter(12, ground, seed=seed)
    return s3d.group('shrubs', [s3d.at(s3d.sphere('shrub', 200), on=f) for f in sites])


def lantern_part(seed, z=1540 + 1000):
    glow = np.array([1.0, 0.8, 0.4])
    total = sum(c for c in glow)
    with s3d.facets(8, smooth=True):
        body = s3d.loft('lantern', s3d.station(0, 120, 120), s3d.station(80, 160, 160), s3d.station(200, 0, 0), tip='sharp')
    hook = s3d.wire('hook', [(0, 0, 200), (0, 0, 320)], 12)
    s3d.material(body, 'glass', color=lambda x, y, z, n: glow * total)
    return s3d.at(s3d.group('lantern', body, hook), x=500, y=-400, z=z)
