# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-detector_thermal_fire_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "detector_thermal_fire_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/detector_thermal_fire_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cushion_block():
    part = s3d.at(rounded_block(), y=0.3184)
    return s3d.assembly("cushion_block", part)


def rounded_block(w=112, d=110.7, h=47.34, n=2.9):
    body = s3d.loft("block",
        s3d.station(z=0, w=96, d=94, n=n),
        s3d.station(z=6, w=107, d=105, n=n),
        s3d.station(z=10, w=w, d=d, n=n),
        s3d.station(z=12, w=w, d=d, n=n),
        s3d.station(z=20, w=w, d=d, n=n),
        s3d.station(z=30, w=w, d=d, n=n),
        s3d.station(z=39, w=w, d=d, n=n),
        s3d.station(z=41, w=w, d=d, n=n),
        s3d.station(z=42, w=w, d=d, n=2.2),
        s3d.station(z=43, w=102, d=100, n=1.7),
        s3d.station(z=45, w=79, d=77, n=1.8),
        s3d.station(z=46, w=57, d=56, n=1.9),
        s3d.station(z=h, w=0.1, d=0.1, n=2))
    s3d.material(body, "plastic", color="#e6e6e6")
    return s3d.group("rounded_block", body)
