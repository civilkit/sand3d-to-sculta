# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-mirror_bathroom_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "mirror_bathroom_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/mirror_bathroom_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def recessed_panel():
    placed = s3d.at(panel(), x=25.73, y=-5.51, z=1.3)
    return s3d.assembly("recessed_panel", placed)


def panel(w=800, d=36.14, h=500, r=175, back=4, rim_w=740, rim_h=440, rim_r=145, inner_w=674, inner_h=374, inner_r=112, step=11, rise=30):
    base = s3d.at(s3d.extrude("back", s3d.rect(w=w, d=h, r=r), h=back), rx=-90, z=h/2)
    rim = panel_ring(w=rim_w, h=rim_h, r=rim_r, iw=inner_w, ih=inner_h, ir=inner_r, depth=rise)
    rim = s3d.at(rim, y=back-1, z=h/2, rx=-90)
    lip = panel_ring(w=rim_w, h=rim_h, r=rim_r, iw=rim_w-2*step, ih=rim_h-2*step, ir=rim_r-step, depth=d-back+1)
    lip = s3d.at(lip, y=back-1, z=h/2, rx=-90)
    solid = s3d.join(base, rim, lip)
    s3d.material(solid, kind="plastic", color="#444648", roughness=0.65)
    ledge = s3d.at(upper_ledge(), x=-5.73, y=back-1, z=328)
    tab = s3d.at(lower_tab(), x=-5.73, y=back-1, z=61)
    return s3d.group("panel", solid, ledge, tab)


def panel_ring(w, h, r, iw, ih, ir, depth):
    outer = s3d.extrude("rim", s3d.rect(w=w, d=h, r=r), h=depth)
    inner = s3d.extrude("recess", s3d.rect(w=iw, d=ih, r=ir), h=depth*2, both=True)
    return s3d.cut(outer, inner)


def upper_ledge(w=300, d=32, h=70, t=2, shelf=22, drop=12):
    side = s3d.poly(pts=[(0,0),(t,0),(t,h-t),(shelf,h-t),(shelf,h-drop),(d-t,h-drop),(d-t,0),(d,0),(d,h-drop+t),(shelf+t,h-drop+t),(shelf+t,h),(0,h)])
    solid = s3d.extrude("ledge", side, h=w)
    solid = s3d.at(solid, rx=90, rz=90, x=-w/2)
    s3d.material(solid, kind="plastic", color="#bcbcbc", roughness=0.65)
    return s3d.group("upper_ledge", solid)


def lower_tab(w=145, d=22, h=93):
    solid = s3d.box("tab", w=w, d=d, h=h)
    solid = s3d.at(solid, y=d/2)
    s3d.material(solid, kind="plastic", color="#444648", roughness=0.65)
    return s3d.group("lower_tab", solid)
