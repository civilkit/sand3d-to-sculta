# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-environment_fence_c01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "environment_fence_c01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/environment_fence_c01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def screen():
    first = s3d.at(panel(), x=8, y=-505.5, z=0)
    second = s3d.at(companion_panel(), x=8, y=505.5, z=0)
    return s3d.assembly("screen", first, second)


def panel(w=44, d=985, h=2106, lip=11, tab_w=32, tab_d=27, tab_h=50, tab_pitch=657):
    body = s3d.box("panel_body", w=w, d=d, h=h)
    lips = s3d.at(s3d.box("edge_lip", w=lip, d=lip, h=h), on=s3d.grid(nx=1, ny=2, py=d-lip), x=w/2-lip/2+lip/4)
    s3d.join(body, lips)
    tab = s3d.box("mounting_tab", w=tab_w, d=tab_d, h=tab_h)
    opening = s3d.at(s3d.box("tab_opening", w=tab_w-2*lip, d=tab_d+lip, h=tab_h-2*lip), z=lip)
    s3d.cut(tab, opening)
    tabs = s3d.at(tab, on=s3d.grid(nx=1, ny=2, py=tab_pitch), x=-w/2-tab_w/2+lip/2, z=h-lip)
    s3d.join(body, tabs)
    s3d.material(body, kind="painted_metal", color="#888a88", roughness=0.65)
    return s3d.group("panel", body)


def companion_panel(w=44, d=985, h=2106, lip=11, tab_w=32, tab_d=27, tab_h=50, tab_pitch=657):
    body = s3d.box("panel_body", w=w, d=d, h=h)
    lips = s3d.at(s3d.box("edge_lip", w=lip, d=lip, h=h), on=s3d.grid(nx=1, ny=2, py=d-lip), x=w/2-lip/2+lip/4)
    s3d.join(body, lips)
    tab = s3d.box("mounting_tab", w=tab_w, d=tab_d, h=tab_h)
    opening = s3d.at(s3d.box("tab_opening", w=tab_w-2*lip, d=tab_d+lip, h=tab_h-2*lip), z=lip)
    s3d.cut(tab, opening)
    tabs = s3d.at(tab, on=s3d.grid(nx=1, ny=2, py=tab_pitch), x=-w/2-tab_w/2+lip/2, z=h-lip)
    s3d.join(body, tabs)
    s3d.material(body, kind="painted_metal", color="#888a88", roughness=0.65)
    return s3d.group("companion_panel", body)
