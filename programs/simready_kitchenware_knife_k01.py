# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-kitchenware_knife_k01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "kitchenware_knife_k01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/kitchenware_knife_k01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def knife():
    grip = s3d.at(handle(), x=0.3, y=-32.93, z=0.01)
    return s3d.assembly("knife", grip)


def handle(w=18.2, d=120, h=8.69, end_r=6, edge_r=3.4, rim=1):
    core = s3d.extrude("handle", s3d.rect(w=w, d=d, r=end_r), h=h)
    core = s3d.fillet(core, r=edge_r, edges="top bottom")
    s3d.material(core, "plastic", color="#292725", roughness=0.35)
    band = s3d.at(s3d.extrude("perimeter_rim", s3d.rect(w=w, d=d, r=end_r), h=rim), z=(h-rim)/2)
    band = s3d.fillet(band, r=rim/3)
    s3d.material(band, "steel", color="#777a7c", roughness=0.35)
    core = s3d.join(core, band)
    edge = s3d.at(blade(), x=0.2113, y=117.16, z=3.6)
    return s3d.group("handle_group", core, edge)


def blade(w=18.64, d=116.4, h=0.7, tip_x=-6.5):
    outline = s3d.poly([(-w/2, -d/2), (w/2, -d/2), s3d.spline([(w/2,-d/2),(7.5,-11),(5.5,17),(2.5,36),(-1.5,51),(tip_x,d/2)]), s3d.spline([(tip_x,d/2),(-7,54),(-8,20),(-w/2,-d/2)])])
    steel = s3d.extrude("blade", outline, h=h)
    s3d.material(steel, "steel", color="#a7a9ab", roughness=0.25)
    return s3d.group("blade_group", steel)