# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_lemon_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_lemon_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_lemon_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def lemon():
    fruit = s3d.at(fruit_body(), x=-0.7, y=-35.05, z=29.8)
    return s3d.assembly("lemon", fruit)


def fruit_body(w=60.2, h=59.4, length=74.45):
    def section(along, width):
        return s3d.station(z=along, w=width, d=width*h/w, y=-max(0, (length/2-along)/length)*2, n=2)
    body = s3d.loft("lemon_skin",
        section(along=0, width=1),
        section(along=1, width=18),
        section(along=6, width=36),
        section(along=11, width=47),
        section(along=16, width=53),
        section(along=22, width=57),
        section(along=27, width=59),
        section(along=32, width=w),
        section(along=37, width=60),
        section(along=42, width=58),
        section(along=48, width=55),
        section(along=53, width=51),
        section(along=58, width=45),
        section(along=63, width=34),
        section(along=68, width=18),
        section(along=73, width=7),
        section(along=length, width=1))
    body = s3d.at(body, rx=-90)
    s3d.material(body, "plastic", color="#e5be27", roughness=0.65)
    return s3d.group("fruit_body", body)
