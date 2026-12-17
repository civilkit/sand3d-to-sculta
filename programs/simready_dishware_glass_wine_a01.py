# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-dishware_glass_wine_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "dishware_glass_wine_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/dishware_glass_wine_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def wineglass():
    foot_placed = s3d.at(foot(), z=0)
    stem_placed = s3d.at(stem(), z=10)
    return s3d.assembly("wineglass", foot_placed, stem_placed)


def foot(r=35, h=15, edge=1):
    profile = s3d.poly([(0, edge), (r, edge), (r, 3), s3d.spline([(r, 3), (33, 4), (11, 11), (8, 13), (6, h)]), (0, h)])
    solid = s3d.revolve("foot", profile)
    s3d.material(solid, "glass", color="#e4f0f3")
    return s3d.group("foot_group", solid)


def stem(h=88):
    profile = s3d.poly([(0, 0), (9, 0), s3d.spline([(9, 0), (6, 6), (4, 30), (3, 52), (4, 71), (6, 85), (8, h)]), (0, h)])
    solid = s3d.revolve("stem", profile)
    s3d.material(solid, "glass", color="#e4f0f3")
    bowl_placed = s3d.at(bowl(), z=86)
    return s3d.group("stem_group", solid, bowl_placed)


def bowl(h=131.1, r=40.91, t=1):
    profile = s3d.poly([(0, 0), s3d.spline([(0, 0), (9, 3), (26, 18), (37, 37), (r, 59), (38, 85), (28, h)]), (28-t, h), s3d.spline([(28-t, h), (38-t, 85), (r-t, 59), (36, 37), (25, 21), (12, 13), (0, 13)])])
    solid = s3d.revolve("bowl", profile)
    s3d.material(solid, "glass", color="#e4f0f3")
    return s3d.group("bowl_group", solid)
