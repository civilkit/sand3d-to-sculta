# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_x01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_x01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_x01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    blade_placed = s3d.at(blade(), x=7.8, y=77.1, z=11.2)
    return s3d.assembly("knife", blade_placed)


def blade(w=51.6, d=198, h=2.4):
    outline = s3d.poly([(-19.8, -d/2), (26, -d/2), s3d.spline([(26, -d/2), (16, -23), (10, 24), (-1, 67), (-17.8, d/2)]), s3d.spline([(-17.8, d/2), (-25, 62), (-25.8, 18), (-19.8, -d/2)])])
    metal = s3d.extrude("blade", outline, h=h)
    metal = s3d.chamfer(metal, d=h/3, edges="top bottom")
    s3d.material(metal, "steel", color="#b7bbc0")
    grip = s3d.at(handle(), x=-8.8, y=-166.2, z=-10.8)
    return s3d.group("blade_group", metal, grip)


def handle(w=30, d=134, h=23.9):
    sections = []
    widths = [15, 16, 17, 18, 19, 21, 23, 26, 1]
    depths = [17, 19, 19, 20, 21, 21, 22, h, 1]
    for i, (width, depth) in enumerate(zip(widths, depths)):
        sections.append(s3d.station(z=-d/2+i*d/(len(widths)-1), w=width, d=depth, x=-7+i))
    grip = s3d.loft("grip", *sections)
    grip = s3d.at(grip, rx=90, z=h/2)
    s3d.material(grip, "plastic", color="#292522")
    return s3d.group("handle_group", grip)
