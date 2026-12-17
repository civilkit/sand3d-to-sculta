import sand3d as s3d
import numpy as np
import random
 
def old_amethyst_cathedral_cluster(seed=0):
    ground = ground_patch(seed=seed + 1)
    tall = s3d.at(tall_cathedral_shell(seed=seed + 100), x=-65, y=115, z=36, rz=-22, anchor='-Z')
    right = s3d.at(right_cathedral_shell(seed=seed + 200), x=280, y=-5, z=36, rz=10, anchor='-Z')
    left = s3d.at(left_cathedral_shell(seed=seed + 300), x=-345, y=-105, z=36, rz=-36, anchor='-Z')
    gravel = angular_gravel_bed(ground, seed=seed + 400)
    pebbles = rounded_pebbles(ground, seed=seed + 500)
    cluster = s3d.assembly('old_amethyst_cathedral_cluster', ground, gravel, pebbles, tall, right, left)
    return s3d.transform(cluster, rz=180)
 
def ground_patch(seed=0, width=1060, depth=820, height=40):
    s3d.facets(10, smooth=False)
    sites = s3d.ring(14, width / 2).jitter(x=18, y=18, seed=seed)
    profile = s3d.poly([(f.origin.x, f.origin.y * depth / width) for f in sites])
    ground = s3d.extrude('low_irregular_gravel_ground', profile, height)
    s3d.material(ground, 'soil', color='#55504b', roughness=1)
    return ground
 
def tall_cathedral_shell(seed=0):
    return cathedral_shell(seed, width=425, height=1000, depth=315, lining=tall_cathedral_agate, lean=-0.08)
 
def cathedral_shell(seed, width, height, depth, lining, lean, wall=24):
    profile = cathedral_outline(seed, width, height, lean)
    shell = s3d.extrude('chipped_charcoal_outer_shell', profile, depth)
    shell = s3d.chamfer(shell, width * 0.018, edges='top')
    aperture = s3d.offset(profile, -wall)
    cut = s3d.at(s3d.extrude('outer_arch_void', aperture, depth), z=wall)
    shell = s3d.cut(shell, cut)
    shell = chipped_rim(shell, seed=seed + 9, diameter=width * 0.22, count=9)
 
    def aged_stone(x, y, z):
        weather = s3d.noise(x / (width * 0.4), y / (height * 0.3), z / (depth * 0.6), seed=seed + 1)
        earth = (weather > 0.14) | (y < height * 0.42) & (weather > -0.08)
        return np.where(earth[:, None], np.array([0.42, 0.34, 0.25]), np.where((weather < -0.18)[:, None], np.array([0.2, 0.215, 0.24]), np.array([0.275, 0.28, 0.3])))
    s3d.material(shell, 'rock', color=aged_stone, roughness=1)
    inside = lining(aperture, width, height, depth, seed=seed + 2)
    cathedral = s3d.group('aged_cathedral_geode', shell, inside)
    upright = s3d.transform(cathedral, rx=90, y=depth / 2)
    return s3d.group('upright_geode_placement_frame', upright)
 
def cathedral_outline(seed, width, height, lean):
    rng = random.Random(seed)
    shoulder = 0.67 + rng.uniform(-0.03, 0.03)
    peak = rng.uniform(-0.08, 0.08)
    pts = [(-0.47, 0), (0.44, 0), (0.5, 0.08), (0.48, shoulder), (0.29, 0.88), (peak, 1), (-0.23, 0.94), (-0.42, 0.78), (-0.5, 0.57), (-0.5, 0.1)]
    return s3d.poly([(x * width + y * height * lean, y * height) for x, y in pts])
 
def chipped_rim(stone, seed=0, diameter=30, count=11):
    edge = stone.edge('top')
    frames = s3d.along(edge, count=count).jitter(rx=25, ry=25, rz=180, seed=seed)
    tool = gravel_stone(seed=seed + 1, diameter=diameter, points=8, height_ratio=0.8)
    tools = s3d.at(tool, on=frames, scale=s3d.vary(1, 0.35, len(frames), seed=seed + 2))
    return s3d.cut(stone, tools)
 
def gravel_stone(seed=0, diameter=32, points=9, height_ratio=0.65):
    sites = s3d.scatter(points, (diameter, diameter * 0.82, diameter * height_ratio), surface=True, seed=seed)
    return s3d.hull('faceted_stone', [tuple(f.origin) for f in sites])
 
def tall_cathedral_agate(aperture, width, height, depth, seed=0):
    return agate_bands(aperture, width, height, depth, seed, tall_cathedral_crystals)
 
def agate_bands(aperture, width, height, depth, seed, crystals, cream=13, lilac=10, back=40):
    inner = s3d.offset(aperture, -cream)
    innermost = s3d.offset(inner, -lilac)
    front = depth - 3
    cream_band = s3d.at(s3d.extrude('ivory_agate_band', aperture, front - back), z=back)
    cream_cut = s3d.at(s3d.extrude('ivory_band_void', inner, depth), z=back - 1)
    cream_band = s3d.cut(cream_band, cream_cut)
    cream_band = chipped_rim(cream_band, seed=seed + 7, diameter=width * 0.16, count=7)
 
    def worn_agate(x, y, z):
        stain = s3d.noise(x / (width * 0.28), y / (height * 0.24), z / depth, seed=seed + 11)
        return np.where(((stain > 0.19) | (y < height * 0.16) & (stain > -0.15))[:, None], np.array([0.62, 0.51, 0.36]), np.array([0.79, 0.77, 0.71]))
    s3d.material(cream_band, 'rock', color=worn_agate, roughness=0.9)
    lavender_band = s3d.at(s3d.extrude('pale_lavender_agate_band', inner, front - back + 1), z=back)
    lavender_cut = s3d.at(s3d.extrude('lavender_band_void', innermost, depth), z=back - 1)
    lavender_band = s3d.cut(lavender_band, lavender_cut)
    s3d.material(lavender_band, 'rock', color='#a399bb', roughness=0.74)
    matrix_outer = s3d.offset(innermost, 1)
    matrix = s3d.extrude('crystalline_inner_cavity_matrix', matrix_outer, front - 5)
    hollow = s3d.at(s3d.extrude('deep_arch_cavity', s3d.offset(innermost, -8), depth), z=back)
    matrix = s3d.cut(matrix, hollow)
    s3d.material(matrix, 'rock', color='#695287', roughness=0.74)
    gems = crystals(matrix, width, height, depth, back, seed=seed + 1)
    return s3d.group('agate_and_crystal_interior', cream_band, lavender_band, matrix, gems)
 
def tall_cathedral_crystals(matrix, width, height, depth, back, seed=0):
    return cavity_crystals(matrix, width, height, depth, back, seed, count=570, diameter=28, length=53)
 
def cavity_crystals(matrix, width, height, depth, back, seed, count, diameter, length, variants=8):
    sample_count = min(4096, int(width * height / diameter ** 2 * 10))
    samples = s3d.scatter(sample_count, matrix, seed=seed)
    kept = []
    for f in samples:
        p, n = (f.origin, f.normal)
        inward = -p.x * n.x + (height * 0.47 - p.y) * n.y
        if back - 1 <= p.z < depth - 17 and (n.z > 0.75 or (abs(n.z) < 0.4 and inward > 0)):
            kept.append(f)
    sites = s3d.Frames(kept[:count])
    result = []
    for k in range(variants):
        frames = s3d.Frames(sites[k::variants]).offset(-diameter * 0.12).jitter(rx=13, ry=13, rz=180, seed=seed + 10 + k)
        gem = quartz_crystal(seed=seed + 30 + k, diameter=diameter, length=length)
        sizes = s3d.vary(1, 0.4, len(frames), seed=seed + 50 + k)
        result.extend(s3d.at(gem, on=frames, scale=sizes))
    return s3d.group('dense_inward_pointing_quartz', result)
 
def quartz_crystal(seed=0, diameter=28, length=53):
    rng = random.Random(seed)
    gem = s3d.loft('chunky_amethyst_crystal', s3d.station(0, diameter * 0.85, diameter * 0.85), s3d.station(length * 0.18, diameter, diameter), s3d.station(length * 0.65, diameter * 0.92, diameter * 0.92), s3d.station(length, 0, 0), tip='sharp')
    violets = [(0.4, 0.17, 0.65), (0.49, 0.25, 0.73), (0.34, 0.13, 0.55), (0.52, 0.3, 0.71)]
    violet = np.array(violets[rng.randrange(len(violets))])
 
    def quartz_colour(x, y, z, n, u):
        return np.where((u < 0.2)[:, None], np.array([0.75, 0.67, 0.83]), np.where((u < 0.6)[:, None], np.array([0.6, 0.44, 0.74]), violet))
    s3d.material(gem, 'rock', color=quartz_colour, roughness=0.3, metallic=0)
    return gem
 
def right_cathedral_shell(seed=0):
    return cathedral_shell(seed, width=335, height=645, depth=275, lining=right_cathedral_agate, lean=0.15)
 
def right_cathedral_agate(aperture, width, height, depth, seed=0):
    return agate_bands(aperture, width, height, depth, seed, right_cathedral_crystals)
 
def right_cathedral_crystals(matrix, width, height, depth, back, seed=0):
    return cavity_crystals(matrix, width, height, depth, back, seed, count=330, diameter=25, length=45)
 
def left_cathedral_shell(seed=0):
    return cathedral_shell(seed, width=285, height=475, depth=235, lining=left_cathedral_agate, lean=-0.13)
 
def left_cathedral_agate(aperture, width, height, depth, seed=0):
    return agate_bands(aperture, width, height, depth, seed, left_cathedral_crystals)
 
def left_cathedral_crystals(matrix, width, height, depth, back, seed=0):
    return cavity_crystals(matrix, width, height, depth, back, seed, count=220, diameter=23, length=39)
 
def angular_gravel_bed(ground, seed=0, count=1450, diameter=32, variants=7):
    sites = s3d.Frames([f for f in s3d.scatter(4096, ground, seed=seed) if f.normal.z > 0.9])[:count]
    tones = ['#69635e', '#827c73', '#4e5054', '#989084', '#716a6c', '#5d5a56', '#807a7a']
    batches = []
    for k in range(variants):
        frames = s3d.Frames(sites[k::variants]).offset(-diameter * 0.15).jitter(rz=180, seed=seed + 10 + k)
        proto = gravel_stone(seed=seed + 20 + k, diameter=diameter, points=9, height_ratio=0.65)
        s3d.material(proto, 'rock', color=tones[k % len(tones)], roughness=0.96)
        sizes = s3d.vary(1, 0.42, len(frames), seed=seed + 30 + k)
        batches.extend(s3d.at(proto, on=frames, scale=sizes, anchor='-Z'))
    return s3d.group('dense_angular_gravel_bed', batches)
 
def rounded_pebbles(ground, seed=0, count=165, diameter=57, variants=5):
    sites = s3d.Frames([f for f in s3d.scatter(800, ground, seed=seed) if f.normal.z > 0.9])[:count]
    tones = ['#8e8b86', '#66666c', '#a29887', '#77716f', '#aaa49a']
    batches = []
    for k in range(variants):
        frames = s3d.Frames(sites[k::variants]).offset(-diameter * 0.18).jitter(rz=180, seed=seed + 10 + k)
        proto = gravel_stone(seed=seed + 20 + k, diameter=diameter, points=22, height_ratio=0.62)
        s3d.material(proto, 'rock', color=tones[k], roughness=0.9)
        sizes = s3d.vary(1, 0.35, len(frames), seed=seed + 30 + k)
        batches.extend(s3d.at(proto, on=frames, scale=sizes, anchor='-Z'))
    return s3d.group('worn_rounded_pebbles', batches)
