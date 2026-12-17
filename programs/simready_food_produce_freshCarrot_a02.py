# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_freshCarrot_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_freshCarrot_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_freshCarrot_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def carrot():
    root = s3d.at(tapered_root(), y=15.5, z=0.9)
    return s3d.assembly("carrot", root)


def tapered_root(length=114, height=41.8, base_y=-57, stem_y=-39, stem_z=7.1):
    profile = s3d.poly([(0, 0), (4, 0), s3d.spline([(4, 0), (12, 2.5), (17, 7.5), (19, 16), (20.8, 30), (21, 38), (20, 53), (17, 70), (12.5, 85.5), (7.5, 98), (0.1, length)]), (0, length)])
    root = s3d.revolve("root", profile)
    root = s3d.at(root, rx=-90, y=base_y, z=height / 2)
    s3d.material(root, kind="plastic", color="#db7929", roughness=0.7)
    stems = s3d.at(cut_stems(), y=stem_y-15.5, z=stem_z)
    return s3d.group("tapered_root", root, stems)


def cut_stems(length=34, wide=7, thin=2, root_z=14, end_x=-1, drop=-10, short=20, rise=6, spread=7):
    a = stem_strip(length=length, width=wide, thickness=thin, end_x=end_x, end_z=drop)
    b = stem_strip(length=short, width=wide-2, thickness=thin, end_x=2, end_z=rise)
    c = stem_strip(length=short+2, width=wide-4, thickness=thin, end_x=-spread, end_z=3)
    d = stem_strip(length=short+3, width=wide-4, thickness=thin, end_x=spread, end_z=-1)
    stems = s3d.at(s3d.group("strips", a, b, c, d), z=root_z)
    s3d.material(stems, kind="plastic", color="#63823c", roughness=0.8)
    return s3d.group("cut_stems", stems)


def stem_strip(length, width, thickness, end_x, end_z):
    strip = s3d.loft("strip", s3d.station(z=0, w=width/2, d=thickness, n=4), s3d.station(z=length/2, w=width*0.75, d=thickness, x=end_x/3, y=end_z/3, n=4), s3d.station(z=length, w=width, d=thickness, x=end_x, y=end_z, n=4))
    return s3d.at(strip, rx=90)
