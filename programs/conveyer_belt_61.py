import sand3d as s3d


def conveyor():
    bed = s3d.at(conveyor_bed(), x=443, y=-1865, z=600)
    ends = s3d.at(end_supports(), x=443, y=-1865, z=0)
    frame = s3d.at(overhead_frame(), x=443, y=-1865, z=0)
    platform = s3d.at(side_platform(), x=434, y=-2605, z=0)
    drive = s3d.at(underbed_drive(), x=640, y=-1530, z=330)
    return s3d.assembly('conveyor', bed, ends, frame, platform, drive)


def conveyor_bed(w=4017, d=1003, h=198, rail=45, t=5, roller_d=57, pitch=60, middle=1497, slab_h=148, slab_z=23):
    solids=[]
    for side in (-1, 1):
        y=side*(d/2-rail/2)
        web=s3d.at(s3d.box('rail_web', w=w, d=t, h=h), y=side*(d/2-rail))
        for z in (0, h-t):
            flange=s3d.at(s3d.box('rail_flange', w=w, d=rail, h=t), y=y, z=z)
            s3d.join(web, flange)
        solids.append(web)
    length=(w-middle)/2
    count=round(length/pitch)
    roller=s3d.at(s3d.cylinder('roller', d=roller_d, h=d-rail*2), rx=90, y=(d-rail*2)/2, z=h-roller_d)
    for x in (-(middle+length)/2, (middle+length)/2):
        rollers=s3d.at(s3d.copy(roller), on=s3d.grid(nx=count, px=length/count), x=x)
        solids.extend(rollers if isinstance(rollers,list) else [rollers])
    s3d.delete(roller)
    solids.append(s3d.at(s3d.box('transfer_slab', w=middle, d=d-rail*2, h=slab_h), z=slab_z))
    for x in (-middle/2, middle/2):
        solids.append(s3d.at(s3d.box('bed_crossmember', w=rail, d=d, h=75), x=x))
    result=s3d.group('conveyor_bed', *solids)
    s3d.material(result, kind='steel', color='#92989b')
    return result


def end_supports(span=3795, depth=1080, h=1175, post_w=76, post_d=49, foot_w=180, foot_d=90, foot_t=8, bar=42, bar_h=66):
    solids=[]
    for x in (-span/2, span/2):
        for y in (-depth/2, depth/2):
            post=s3d.at(s3d.box('end_post', w=post_w, d=post_d, h=h-foot_t), x=x, y=y, z=foot_t)
            foot=s3d.at(s3d.box('end_foot', w=foot_w, d=foot_d, h=foot_t), x=x, y=y)
            s3d.join(post, foot)
            solids.append(post)
        for z in (108, 530):
            solids.append(s3d.at(s3d.box('end_tie', w=bar, d=depth, h=bar_h), x=x, z=z))
    result=s3d.group('end_supports', *solids)
    s3d.material(result, kind='steel', color='#858b8e')
    return result


def overhead_frame(span=1112, depth=1080, h=2330, post_w=85, post_d=49, foot_w=207, foot_d=90, t=8, beam_w=43, beam_h=66, top=2155):
    solids=[]
    for x in (-span/2, span/2):
        for y in (-depth/2, depth/2):
            post=s3d.at(s3d.box('frame_post', w=post_w, d=post_d, h=h-t), x=x, y=y, z=t)
            foot=s3d.at(s3d.box('frame_foot', w=foot_w, d=foot_d, h=t), x=x, y=y)
            s3d.join(post, foot)
            solids.append(post)
        for z in (108, top):
            solids.append(s3d.at(s3d.box('frame_depth_tie', w=beam_w, d=depth, h=beam_h), x=x, z=z))
    for y in (-depth/2, depth/2):
        for z in (108, top):
            solids.append(s3d.at(s3d.box('frame_crossbar', w=span, d=beam_w, h=beam_h), y=y, z=z))
    result=s3d.group('overhead_frame', *solids)
    s3d.material(result, kind='steel', color='#81888c')
    return result


def side_platform(w=1200, d=398, h=1088, t=14, span=1112, post_w=77, post_d=49):
    solids=[s3d.at(s3d.box('worktop', w=w, d=d, h=t), z=h-t)]
    for x in (-span/2, span/2):
        post=s3d.at(s3d.box('platform_leg', w=post_w, d=post_d, h=h-t/2), x=x, y=-d/2)
        foot=s3d.at(s3d.box('platform_foot', w=post_w*2, d=post_d*2, h=t/2), x=x, y=-d/2)
        s3d.join(post, foot)
        solids.append(post)
    solids.append(s3d.at(s3d.box('platform_tie', w=span, d=post_d, h=post_w), y=-d/2, z=h-post_w*2))
    solid=s3d.group('platform_structure', *solids)
    s3d.material(solid, kind='steel', color='#92989b')
    hanging_cabinet_placed=s3d.at(hanging_cabinet(), x=-11, y=197, z=170)
    inclined_panel_placed=s3d.at(inclined_panel(), x=46, y=75, z=1267.5)
    return s3d.group('side_platform', solid, hanging_cabinet_placed, inclined_panel_placed)


def hanging_cabinet(w=821, d=436, h=430, t=8):
    box=s3d.box('cabinet', w=w, d=d, h=h)
    s3d.material(box, kind='painted_metal', color='#737d83')
    return s3d.group('hanging_cabinet', box)


def inclined_panel(w=607, d=280, h=375, t=8, panel_h=350, lean=-10, panel_y=-110, span=1112, brace_y=125, low=0, upper=214):
    panel=s3d.at(s3d.box('inclined_sheet', w=w, d=t, h=panel_h), y=panel_y, rx=lean)
    solids=[panel]
    profile=s3d.poly([(panel_y, h/12), (panel_y+d/6, h*2/3), (d/4, h/6)])
    for x in (-w/2, w/2-t):
        bracket=s3d.extrude('triangular_bracket', profile, h=t, on=s3d.Frame(origin=(x,0,0), normal=(1,0,0), up=(0,0,1)))
        solids.append(bracket)
    for z in (low,upper):
        solids.append(s3d.at(s3d.box('panel_crossbar', w=span, d=43, h=66), x=-37, y=brace_y, z=z))
    result=s3d.group('inclined_panel', *solids)
    s3d.material(result, kind='painted_metal', color='#69747a')
    return result


def underbed_drive(w=373, d=317, h=270):
    housing=s3d.box('drive_housing', w=w, d=d, h=h)
    s3d.material(housing, kind='painted_metal', color='#687176')
    return s3d.group('underbed_drive', housing)

