# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_mango_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_mango_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_mango_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def mango():
    body = s3d.at(fruit_body(), x=0, y=0, z=0)
    return s3d.assembly("mango", body)


def fruit_body(n=2.05, bend=3, broad_h=40, tip_h=41, end_h=35, tip_x=8, low_h=38, cap_y=69, narrow=55, shoulder_y=66, shoulder_d=50, stem_d=6, stem_x=-13):
    body = s3d.loft("fruit", fruit_section(-cap_y, 1, 1, x=bend, center_h=end_h, n=n), fruit_section(-shoulder_y, 33, 23, x=bend, center_h=end_h, n=n), fruit_section(-58, 57, shoulder_d, x=4, center_h=broad_h, n=n), fruit_section(-43, 85, 70, x=bend, center_h=broad_h, n=n), fruit_section(-31, 94, 76, x=bend, center_h=broad_h, n=n), fruit_section(-10, 99, 77, n=n), fruit_section(10, 93, 74, x=-bend, center_h=low_h, n=n), fruit_section(25, 87, cap_y, x=-bend, center_h=low_h-1, n=n), fruit_section(narrow, 68, narrow, x=1, center_h=low_h, n=n), fruit_section(cap_y, shoulder_d, 40, x=bend, n=n), fruit_section(77, 32, 26, x=tip_x, center_h=tip_h, n=n), fruit_section(81, 1, 1, x=tip_x, center_h=tip_h, n=n))
    body = s3d.at(body, rx=90)
    stem = s3d.at(s3d.sphere("stem", d=stem_d), x=stem_x, y=shoulder_y-bend/2, z=shoulder_d-bend)
    body = s3d.join(body, stem)
    s3d.material(body, kind="plastic", color="#e5ac32")
    return s3d.group("fruit_body", body)


def fruit_section(z, w, d, *, n, x=0, center_h=39):
    return s3d.station(z=z, w=w, d=d, x=x, y=center_h, n=n)
