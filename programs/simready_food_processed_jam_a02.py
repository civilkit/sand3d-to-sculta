# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_jam_a02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_jam_a02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_jam_a02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tub():
    body = s3d.at(container_body(), z=0)
    return s3d.assembly("tub", body)


def container_body(bottom_d=93, top_d=108, h=94, foot_inner_d=88, recess=5, overlap=1):
    body = s3d.revolve("body", s3d.poly([(foot_inner_d / 2, 0), (bottom_d / 2, 0), (top_d / 2, h + overlap), (0, h + overlap), (0, recess), (foot_inner_d / 2, recess)]))
    s3d.material(body, kind="plastic", color="#eeeeea")
    cap = s3d.at(lid(), z=h)
    return s3d.group("container_body", body, cap)


def lid(band_d=112, outer_d=115.3, shoulder_d=108, rim_d=105, face_d=96, band_h=6, shoulder_h=13, h=20.4, face_h=17):
    cap = s3d.revolve("lid", s3d.poly([(0, 0), (band_d / 2, 0), (band_d / 2, band_h), (outer_d / 2, band_h), (band_d / 2, shoulder_h - 1), (shoulder_d / 2, shoulder_h), (rim_d / 2, h - 1), (rim_d / 2 - 1, h), (rim_d / 2 - 3, h), (face_d / 2, face_h), (0, face_h)]))
    s3d.material(cap, kind="plastic", color="#eeeeea")
    return s3d.group("lid", cap)
