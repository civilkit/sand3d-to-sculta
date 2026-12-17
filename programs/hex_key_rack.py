import sand3d as s3d


def hex_key_rack():
    base = s3d.at(rack(), x=0, y=-2, z=0)
    a = s3d.at(smallest_tool(), x=-4.8, y=-109, z=2)
    b = s3d.at(small_tool(), x=-4.8, y=-79, z=2)
    c = s3d.at(medium_small_tool(), x=-4.8, y=-49, z=2)
    d = s3d.at(medium_tool(), x=-4.8, y=-19, z=2)
    e = s3d.at(medium_large_tool(), x=-4.8, y=11, z=2)
    f = s3d.at(large_tool(), x=-4.8, y=41, z=2)
    g = s3d.at(larger_tool(), x=-4.8, y=71, z=2)
    h = s3d.at(largest_tool(), x=-4.8, y=104, z=2)
    return s3d.assembly('hex_key_rack', base, a, b, c, d, e, f, g, h)


def rack(w=61, d=264.8, h=91, t=1.5):
    foot = s3d.extrude('foot', s3d.rect(w=w, d=d, r=10), h=t)
    foot = s3d.at(foot, x=9)
    foot = s3d.hole(foot, d=7, on=s3d.grid(nx=1, ny=4, py=(d-20)/3).move(x=30))
    # Inner and outer runs of the measured folded sheet cross section.
    inner_run = [(-20,1),(-20,28),(-18,30),(7,24),(9,25),(17,80),(15,83),(-24,h-t)]
    outer_run = [(-24,h),(16,84),(19,80),(11,24),(8,22),(-18,28),(-18,1)]
    profile = s3d.poly(pts=inner_run + outer_run)
    sheet = s3d.extrude('folded_sheet', profile, h=d)
    sheet = s3d.at(sheet, rx=90, y=d/2)
    s3d.material(foot, kind='painted_metal', color='#777d80')
    s3d.material(sheet, kind='painted_metal', color='#777d80')
    return s3d.group('rack', foot, sheet)


def smallest_tool(length=104, depth=21, height=23, level=138, shaft=2):
    return s3d.group('smallest_tool', tool_shape(length=length, depth=depth, height=height, level=level, shaft=shaft))


def tool_shape(length, depth, height, level, shaft):
    # Measured normalized grip sections: rounded nose, full middle, and tapered tip end.
    grip = s3d.loft('grip',
        s3d.station(z=-length/2, w=height*0.4, d=depth*0.5, n=3),
        s3d.station(z=-length*0.38, w=height*0.94, d=depth*0.94, n=4.5),
        s3d.station(z=-length*0.25, w=height, d=depth, n=4.5),
        s3d.station(z=-length*0.13, w=height, d=depth, n=4.5),
        s3d.station(z=0, w=height, d=depth, n=4.5),
        s3d.station(z=length*0.13, w=height*0.97, d=depth, n=4.5),
        s3d.station(z=length*0.25, w=height*0.94, d=depth*0.97, n=4.5),
        s3d.station(z=length*0.38, w=height*0.85, d=depth*0.85, n=4.5),
        s3d.station(z=length/2, w=height*0.25, d=depth*0.25, n=3))
    grip = s3d.at(grip, x=-12, z=level, ry=90)
    rod = s3d.cylinder('shaft', d=shaft, h=level)
    collar = s3d.cone('collar', d=depth*0.55, d2=depth*0.6, h=height)
    collar = s3d.at(collar, z=level-height*1.65)
    flare = s3d.cone('flare', d=depth*0.6, d2=depth, h=height*0.5)
    flare = s3d.at(flare, z=level-height*0.7)
    tip = s3d.cylinder('tip', d=shaft, h=length*0.13)
    tip = s3d.at(tip, ry=90, x=length/2-13, z=level-3)
    s3d.material(grip, kind='rubber', color='#303337')
    s3d.material(collar, kind='plastic', color='#303337')
    s3d.material(flare, kind='plastic', color='#303337')
    s3d.material(rod, kind='chrome', color='#aeb4b8')
    s3d.material(tip, kind='chrome', color='#aeb4b8')
    return s3d.transform(s3d.group('tool', grip, rod, collar, flare, tip), ry=2.7)


def small_tool(length=110, depth=23, height=25, level=150, shaft=2.5):
    return s3d.group('small_tool', tool_shape(length=length, depth=depth, height=height, level=level, shaft=shaft))


def medium_small_tool(length=119, depth=24, height=26, level=162, shaft=3):
    return s3d.group('medium_small_tool', tool_shape(length=length, depth=depth, height=height, level=level, shaft=shaft))


def medium_tool(length=132, depth=27, height=30, level=177, shaft=3.5):
    return s3d.group('medium_tool', tool_shape(length=length, depth=depth, height=height, level=level, shaft=shaft))


def medium_large_tool(length=140, depth=28, height=31, level=190, shaft=4):
    return s3d.group('medium_large_tool', tool_shape(length=length, depth=depth, height=height, level=level, shaft=shaft))


def large_tool(length=145, depth=29, height=33, level=212, shaft=5):
    return s3d.group('large_tool', tool_shape(length=length, depth=depth, height=height, level=level, shaft=shaft))


def larger_tool(length=150, depth=30, height=34, level=234, shaft=7):
    return s3d.group('larger_tool', tool_shape(length=length, depth=depth, height=height, level=level, shaft=shaft))


def largest_tool(length=155, depth=31, height=35, level=256, shaft=9):
    return s3d.group('largest_tool', tool_shape(length=length, depth=depth, height=height, level=level, shaft=shaft))

