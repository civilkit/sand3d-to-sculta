# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_processed_chips_o01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_processed_chips_o01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_processed_chips_o01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def pillow():
    placed = s3d.at(cushion())
    return s3d.assembly("pillow", placed)


def cushion(w=111.5, d=159.5, h=65):
    sections = []
    samples = [(0, 2, 8, 0, 0.32), (1, 26, 61, 0, 0.32), (5, 53, 98, 0, 0.3), (9, 68, 110, 0, 0.18), (13, 77, 117, 1, 0.08), (17, 85, 126, 2, 0.07), (23, 97, 137, 5, 0.05), (h/2, w, d, 11, 0.02)]
    levels = samples + [(h-z, width, depth, inset, rounding) for z, width, depth, inset, rounding in reversed(samples[:-1])]
    for z, width, depth, inset, rounding in levels:
        x = width/2
        y = depth/2
        r = width*rounding
        soften = r*rounding/2
        corner = x-soften
        end = y-r/3
        side = x-inset
        shoulder = y-inset*inset/11-soften
        outline = s3d.spline([(side, 0), (side-soften, y/2), (corner, y-r), (x-r, end), (x/3, shoulder), (0, y-inset), (-x/3, shoulder), (-x+r, end), (-corner, y-r), (-side+soften, y/2), (-side, 0), (-side+soften, -y/2), (-corner, -y+r), (-x+r, -end), (-x/3, -shoulder), (0, -y+inset), (x/3, -shoulder), (x-r, -end), (corner, -y+r), (side-soften, -y/2)], closed=True)
        sections.append(s3d.at(outline, z=z))
    body = s3d.loft("stuffed_fabric", *sections)
    s3d.material(body, "fabric", color="#e6e6e6")
    return s3d.group("cushion", body)
