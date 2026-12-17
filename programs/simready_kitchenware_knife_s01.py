# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_s01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_s01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_s01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sweeping_knife():
    blade_placed = s3d.at(blade(), x=-8, y=89, z=6)
    return s3d.assembly('sweeping_knife', blade_placed)


def blade(h=3.2, cx=-8, cy=89, bevel=1.3):
    pts = [(22,12), (13,56), (9,100), (10,134), (20,170), (-10,141), (-30,93), (-36,26), (-19,25), (-7,17), (-3,8)]
    outline = s3d.spline([(x-cx,y-cy) for x,y in pts], closed=True)
    steel = s3d.extrude('blade', outline, h=h)
    steel = s3d.chamfer(steel, d=bevel, edges='top bottom')
    s3d.material(steel, kind='steel', color='#a4a9ad')
    handle = s3d.at(curved_handle(), x=-cx, y=-41-cy, z=0.2-6)
    return s3d.group('blade_group', steel, handle)


def curved_handle(h=14.75, cy=-41, rounding=2, strip=1.8):
    pts = [(22,15), (24,-22), (17,-60), (5,-89), (-6,-100), (-20,-92), (-26,-80), (-12,-55), (-2,-15), (-3,9)]
    outline = s3d.spline([(x,y-cy) for x,y in pts], closed=True)
    tang = s3d.extrude('tang', outline, h=strip)
    tang = s3d.at(tang, z=(h-strip)/2)
    scale = s3d.extrude('scales', outline, h=h)
    scale = s3d.fillet(scale, r=rounding, edges='top bottom')
    s3d.material(scale, kind='rubber', color='#252321')
    s3d.material(tang, kind='steel', color='#a4a9ad')
    return s3d.group('curved_handle_group', scale, tang)
