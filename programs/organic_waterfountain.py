import sand3d as s3d
import numpy as np
 
def quiet_tiered_garden_fountain(seed=0):
    ground = ground_patch(seed=seed + 1)
    foot_site = s3d.snap(ground, [(0, 0, 300)], direction='-Z')[0]
    pedestal = s3d.at(squat_pedestal(seed=seed + 2), on=s3d.Frame(foot_site.origin))
    basin = s3d.at(collecting_basin(seed=seed + 3), on=pedestal.face('top'))
    column = s3d.at(stout_central_column(seed=seed + 4), z=s3d.bbox(basin, '-Z').origin.z + 90)
    middle = s3d.at(middle_bowl(seed=seed + 5), on=s3d.local(column, z=505))
    upper = s3d.at(upper_bowl(seed=seed + 6), on=s3d.local(column, z=955))
    finial = s3d.at(rounded_finial(seed=seed + 7), on=column.face('top'))
    lower_water = collecting_pool(basin, seed=seed + 8)
    middle_water = middle_pool(middle, seed=seed + 9)
    upper_water = upper_pool(upper, seed=seed + 10)
    spills = gentle_tier_spills(upper, upper_water, middle_water, middle, lower_water, seed=seed + 11)
    moss = subtle_moss_patches(pedestal, column, seed=seed + 12)
    left = left_low_plant_cluster(ground, seed=seed + 13)
    right = rear_right_plant_cluster(ground, seed=seed + 14)
    leaves = scattered_fallen_leaves(ground, seed=seed + 15)
    return s3d.assembly('quiet_tiered_garden_fountain', ground, pedestal, basin, column, middle, upper, finial, lower_water, middle_water, upper_water, spills, moss, left, right, leaves)
 
def ground_patch(seed=0, width=2300, depth=2100, height=100):
    with s3d.facets(96, smooth=True):
        ground = s3d.loft('earth_patch', s3d.station(0, width - 130, depth - 130), s3d.station(height * 0.35, width, depth), s3d.station(height * 0.8, width - 35, depth - 35), s3d.station(height, width - 150, depth - 150))
        s3d.displace(ground, 90, 650, seed=seed, direction='radial', step=110)
 
    def earth(x, y, z):
        t = np.clip(0.5 + s3d.noise(x / 390, y / 390, z / 220, seed=seed + 1), 0, 1)
        earth_base = np.array([0.32, 0.25, 0.17])
        loam_tint = np.array([0.1, 0.09, 0.06])
        return earth_base + t[:, None] * loam_tint
    s3d.material(ground, 'soil', color=earth, roughness=0.95)
    return ground
 
def squat_pedestal(seed=0, diameter=680, height=310):
    r = diameter / 2
    with s3d.facets(96, smooth=True):
        profile = s3d.poly([(0, 0), (r * 0.83, 0), s3d.spline([(r * 0.83, 0), (r, 25), (r * 0.97, 70), (r * 0.72, 105), (r * 0.53, 170), (r * 0.51, 245), (r * 0.67, height)]), (0, height)])
        foot = s3d.revolve('squat_stone_pedestal', profile)
    return stone_finish(foot, seed, height, 270)
 
def stone_finish(ob, seed, height, stain_depth=85):
 
    def stone(x, y, z, n):
        patch = np.clip((s3d.noise(x / 210, y / 210, z / 140, seed=seed) + 0.23) * 3, 0, 1)
        band = np.exp(-((z - (height - stain_depth * 0.8)) / (stain_depth * 0.5)) ** 2)
        damp = band * patch * np.clip((0.65 - n[2]) * 2, 0, 1)
        return np.array([0.66, 0.65, 0.61]) - damp[:, None] * np.array([0.31, 0.32, 0.27])
    s3d.material(ob, 'rock', color=stone, roughness=0.88)
    return ob
 
def collecting_basin(seed=0):
    return rounded_bowl('collecting_basin', seed, 1500, 310, 36, 74)
 
def rounded_bowl(name, seed, diameter, height, wall, roll):
    r = diameter / 2
    with s3d.facets(96, smooth=True):
        profile = s3d.poly([(0, 0), (r * 0.25, 0), s3d.spline([(r * 0.25, 0), (r * 0.51, height * 0.12), (r * 0.78, height * 0.43), (r * 0.94, height * 0.76), (r, height)]), (0, height)])
        bowl = s3d.shell(s3d.revolve(name, profile), wall, open='top')
        rim = s3d.at(s3d.torus('thick_rolled_rim', diameter - roll * 0.55, roll), z=height - roll * 0.72)
        bowl = s3d.join(bowl, rim)
    return stone_finish(bowl, seed, height)
 
def stout_central_column(seed=0, height=1110, diameter=240):
    r = diameter / 2
    with s3d.facets(96, smooth=True):
        profile = s3d.poly([(0, 0), (r, 0), s3d.spline([(r, 0), (r * 1.13, 60), (r * 0.85, 135), (r * 0.78, 390), (r * 0.97, 470), (r * 0.94, 535), (r * 0.65, 625), (r * 0.59, 860), (r * 0.77, 945), (r * 0.72, 1010), (r * 0.56, height)]), (0, height)])
        col = s3d.revolve('stout_central_column', profile)
    return stone_finish(col, seed, height, 180)
 
def middle_bowl(seed=0):
    return rounded_bowl('middle_bowl', seed, 960, 250, 28, 60)
 
def upper_bowl(seed=0):
    return rounded_bowl('upper_bowl', seed, 560, 190, 24, 48)
 
def rounded_finial(seed=0, diameter=215, height=190):
    r = diameter / 2
    with s3d.facets(96, smooth=True):
        profile = s3d.poly([(0, 0), (r * 0.48, 0), s3d.spline([(r * 0.48, 0), (r * 0.65, height * 0.18), (r, height * 0.48), (r * 0.79, height * 0.8), (0, height)])])
        finial = s3d.revolve('rounded_finial', profile)
    return stone_finish(finial, seed, height)
 
def collecting_pool(bowl, seed=0):
    return bowl_water('collecting_pool', bowl, 24, seed)
 
def bowl_water(name, bowl, depth_below_lip, seed):
    bottom = s3d.bbox(bowl, '-Z').origin.z
    height = s3d.bbox(bowl, '+Z').origin.z - bottom
    radius = s3d.bbox(bowl, '+X').origin.x
    level = height - depth_below_lip
    with s3d.facets(96, smooth=True):
        profile = s3d.poly([(0, height * 0.14), (radius * 0.26, height * 0.14), s3d.spline([(radius * 0.26, height * 0.14), (radius * 0.52, height * 0.25), (radius * 0.77, height * 0.54), (radius * 0.925, level)]), (0, level)])
        water = s3d.at(s3d.revolve(name, profile), z=bottom)
    tint = np.random.default_rng(seed).uniform(0.98, 1.02)
    s3d.material(water, 'water', color=tuple(np.array([0.51, 0.73, 0.69]) * tint), roughness=0.2, transmission=0.38, absorb='#a3d6cb', absorb_distance=700)
    return water
 
def middle_pool(bowl, seed=0):
    return bowl_water('middle_pool', bowl, 21, seed)
 
def upper_pool(bowl, seed=0):
    return bowl_water('upper_pool', bowl, 18, seed)
 
def gentle_tier_spills(upper, upper_water, middle_water, middle, lower_water, seed=0):
    a = spill_set(upper, upper_water, middle_water, 3, 17, 12, seed + 1)
    b = spill_set(middle, middle_water, lower_water, 4, 21, 36, seed + 2)
    return s3d.group('gentle_tier_spills', a, b)
 
def spill_set(bowl, source, receiver, count, width, start, seed=0):
    rim_z = s3d.bbox(bowl, '+Z').origin.z
    radius = s3d.bbox(bowl, '+X').origin.x
    source_z = s3d.bbox(source, '+Z').origin.z
    end_z = s3d.bbox(receiver, '+Z').origin.z
    sites = s3d.ring(count, radius, start=start).jitter(rz=7, seed=seed)
    spills = []
    with s3d.facets(16, smooth=True):
        for f in sites:
            x, y = (f.origin.x, f.origin.y)
            path = s3d.spline([(x * 0.83, y * 0.83, source_z), (x * 0.97, y * 0.97, rim_z + 3), (x * 1.07, y * 1.07, rim_z - 35), (x * 1.16, y * 1.16, (rim_z + end_z) / 2), (x * 1.22, y * 1.22, end_z - 5)])
            flow = s3d.wire('gentle_spill', path, [(0, width), (0.23, width), (1, width * 0.65)])
            s3d.material(flow, 'water', color='#9dcec7', roughness=0.14, transmission=0.3)
            spills.append(flow)
    return s3d.group('tier_spills', *spills)
 
def subtle_moss_patches(pedestal, column, seed=0, count=5):
    bottom = s3d.bbox(pedestal, '-Z').origin.z
    sites = s3d.scatter(260, pedestal, seed=seed)
    kept = s3d.Frames([f for f in sites if f.normal.z > 0.15 and f.origin.z < bottom + 88])[:count]
    sizes = s3d.vary(72, 19, len(kept), seed=seed + 1)
    patches = [s3d.at(moss_patch(seed=seed + 20 + i, diameter=d), on=f.offset(-2)) for i, (f, d) in enumerate(zip(kept, sizes))]
    colsites = s3d.scatter(160, column, seed=seed + 2)
    z = s3d.bbox(column, '-Z').origin.z
    collars = s3d.Frames([f for f in colsites if z + 440 < f.origin.z < z + 505])[:4]
    patches += [s3d.at(moss_patch(seed=seed + 50 + i, diameter=43), on=f.offset(-2)) for i, f in enumerate(collars)]
    return s3d.group('subtle_moss_patches', *patches)
 
def moss_patch(seed=0, diameter=50):
    with s3d.facets(24, smooth=True):
        moss = s3d.sphere('small_moss_patch', diameter)
        s3d.displace(moss, diameter * 0.17, diameter * 0.45, seed=seed, step=diameter / 8)
        moss = s3d.scale(moss, (1, 0.75, 0.1))
    s3d.material(moss, 'moss', color='#687655', roughness=0.95)
    return moss
 
def left_low_plant_cluster(ground, seed=0):
    site = s3d.snap(ground, [(-730, 180, 400)], direction='-Z')[0]
    return s3d.at(plant_cluster(seed=seed, length=260), on=s3d.Frame(site.origin))
 
def plant_cluster(seed=0, length=250, spread=85):
    leavesites = s3d.ring(7, 18, start=15).turn(ry=54).jitter(rx=9, ry=9, rz=12, seed=seed)
    lengths = s3d.vary(length, length * 0.22, len(leavesites), seed=seed + 1)
    leaves = [s3d.at(soft_leaf(seed=seed + 30 + i, length=l, width=l * 0.29), on=f) for i, (f, l) in enumerate(zip(leavesites, lengths))]
    grass = s3d.at(grass_spray(seed=seed + 2, height=length * 0.74), on=s3d.ring(3, spread, start=20))
    return s3d.group('low_plant_cluster', *leaves, grass)
 
def soft_leaf(seed=0, length=240, width=65):
    with s3d.facets(20, smooth=True):
        leaf = s3d.loft('soft_rounded_leaf', s3d.station(0, 4, 3), s3d.station(length * 0.25, width * 0.7, 7, x=length * 0.06), s3d.station(length * 0.57, width, 8, x=length * 0.15), s3d.station(length * 0.84, width * 0.5, 5, x=length * 0.2), s3d.station(length, 0, 0, x=length * 0.18))
    tint = np.random.default_rng(seed).uniform(0.94, 1.06)
    s3d.material(leaf, 'leaf', color=tuple(np.array([0.39, 0.51, 0.36]) * tint), roughness=0.68)
    return leaf
 
def grass_spray(seed=0, height=185):
    with s3d.facets(12, smooth=True):
        path = s3d.spline([(0, 0, 0), (10, 0, height * 0.5), (height * 0.33, 0, height)])
        blade = s3d.wire('rounded_grass_blade', path, [(0, 6), (0.55, 5), (1, 0)])
    s3d.material(blade, 'grass', color='#7c8b5c', roughness=0.82)
    blades = s3d.at(blade, on=s3d.ring(5, 9).jitter(rx=12, ry=12, rz=15, seed=seed))
    return s3d.group('grass_spray', blades)
 
def rear_right_plant_cluster(ground, seed=0):
    site = s3d.snap(ground, [(680, 420, 400)], direction='-Z')[0]
    return s3d.at(plant_cluster(seed=seed, length=215), on=s3d.Frame(site.origin), rz=55)
 
def scattered_fallen_leaves(ground, seed=0, count=14):
    sites = s3d.scatter(count * 14, ground, seed=seed)
    kept = s3d.Frames([f for f in sites if f.normal.z > 0.85 and f.origin.x ** 2 + f.origin.y ** 2 > 430 ** 2])[:count]
    kept = kept.jitter(rz=180, seed=seed + 1)
    lengths = s3d.vary(61, 15, len(kept), seed=seed + 2)
    leaves = [s3d.lay(s3d.at(fallen_leaf(seed=seed + 30 + i, length=l), on=f), ground) for i, (f, l) in enumerate(zip(kept, lengths))]
    return s3d.group('scattered_fallen_leaves', *leaves)
 
def fallen_leaf(seed=0, length=60):
    with s3d.facets(16, smooth=True):
        leaf = s3d.loft('fallen_leaf', s3d.station(0, 0, 0), s3d.station(length * 0.3, length * 0.43, 3, x=2), s3d.station(length * 0.6, length * 0.46, 4, x=4), s3d.station(length, 0, 0, x=7))
    leaf = s3d.at(leaf, ry=90, rx=90)
    tint = np.random.default_rng(seed).uniform(0.91, 1.09)
    s3d.material(leaf, 'leaf', color=tuple(np.array([0.55, 0.45, 0.31]) * tint), roughness=0.9)
    return s3d.group('resting_leaf', leaf)
