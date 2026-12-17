# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_mushroom_d01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_mushroom_d01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_mushroom_d01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def rounded_mass():
    main = s3d.at(body(), x=-0.9, y=-0.2)
    return s3d.assembly('rounded_mass', main)


def body(sections=((0.2, 12, 5, -13), (5, 45, 21, -13), (9, 53, 30, -10), (17, 60, 42, -5), (22, 61, 48, -2), (32, 55, 47, 3), (39, 41, 33, 6), (45, 18, 15, 7), (46.1, 2, 2, 7)), n=2.2, drift=0.04, taper=-0.2):
    spans = []
    for a, b in zip(sections, sections[1:]):
        spans.append(s3d.loft('contour', *[s3d.station(z=z, w=w, d=d, y=y, x=0.9-drift*z, n=n, taper=taper if z <= 17 else 0) for z, w, d, y in (a, b)]))
    mass = s3d.join(spans[0], *spans[1:])
    s3d.material(mass, 'ceramic', color='#deddd7')
    foot = s3d.at(underside_projection(), x=0.9, y=11.2)
    return s3d.group('body', mass, foot)


def underside_projection(sections=((0.4, 8, 4, -1), (2, 13, 10, 0), (5, 17, 14, 0), (8, 21, 19, 0), (12, 16, 12, -1), (17, 21, 11, -2), (21, 28, 14, -4)), n=1.4):
    spans = []
    for a, b in zip(sections, sections[1:]):
        spans.append(s3d.loft('foot_span', *[s3d.station(z=z, w=w, d=d, y=y, n=n) for z, w, d, y in (a, b)]))
    foot = s3d.join(spans[0], *spans[1:])
    s3d.material(foot, 'ceramic', color='#deddd7')
    return s3d.group('underside_projection', foot)