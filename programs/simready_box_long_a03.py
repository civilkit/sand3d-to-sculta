# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-box_long_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "box_long_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/box_long_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def enclosure():
    body = s3d.at(box_body(), z=0)
    top = s3d.at(stepped_top(), z=151)
    return s3d.assembly("enclosure", body, top)


def box_body(w=156, d=511, h=152, lip_h=12, lip=0.5, bevel=1.5):
    main = s3d.box("case", w=w, d=d, h=h)
    s3d.fillet(main, r=bevel)
    rim = s3d.box("lower_lip", w=w+lip, d=d, h=lip_h)
    s3d.fillet(rim, r=bevel)
    s3d.join(main, rim)
    s3d.material(main, kind="painted_metal", color="#858583", roughness=0.65)
    return s3d.group("box_body", main)


def stepped_top(w=155, d=510, h=6, band_w=32, band_x=1, edge_h=2, shoulder_h=3, ridge_h=5):
    outline = s3d.poly([(-w/2, 0), (w/2, 0), (w/2, edge_h), (band_x+band_w/2, shoulder_h), (band_x+band_w/2, ridge_h), (band_x-band_w/2, ridge_h), (band_x-band_w/2, shoulder_h), (-w/2, shoulder_h)])
    cap = s3d.extrude("stepped_lid", outline, h=d)
    cap = s3d.at(cap, y=d/2, rx=90)
    s3d.material(cap, kind="painted_metal", color="#858583", roughness=0.65)
    return s3d.group("stepped_top", cap)
