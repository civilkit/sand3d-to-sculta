# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-container_system_sterilising_d02).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "container_system_sterilising_d02" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/container_system_sterilising_d02, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowl():
    placed = s3d.at(bowl_body(), x=0.8443, y=-0.778, z=0.03)
    return s3d.assembly("bowl", placed)


def bowl_body(h=69.34, rim_r=85.95, wall=3, floor_z=8):
    pts = [(0, floor_z), (20, 4), (40, 0), (46, 1), (62, 15), (74, 33), (82, 66)]
    inside = [(0, floor_z+wall), (20, 8), (43, 3), (48, 6), (60, 19), (70, 34), (77, 50), (80.5, 68)]
    lip = [pts[-1], (rim_r, h-wall/2), (rim_r-wall/3, h), (inside[-1][0]+wall/3, h), inside[-1]]
    outline = s3d.poly([s3d.spline(pts), s3d.spline(lip), s3d.spline(list(reversed(inside))), pts[0]])
    skin = s3d.revolve("bowl_skin", outline)
    s3d.material(skin, "ceramic", color="#dedbd3")
    return s3d.group("bowl_body", skin)
