# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_packaged_pasta_spaghetti_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_packaged_pasta_spaghetti_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_packaged_pasta_spaghetti_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def packet():
    body = s3d.at(packet_body(), z=0.2)
    end = s3d.at(sealed_end(), x=165.5, z=8.5)
    twin = s3d.transform(s3d.copy(end), mirror="x")
    return s3d.assembly("packet", body, end, twin)


def packet_body(w=330, d=103, h=20.8, shoulder=146, taper=154, tip=4, n=5):
    core = s3d.extrude("wrapper", s3d.superellipse(w=h, d=d, n=n), h=shoulder*2, both=True)
    end = s3d.loft("shoulder", s3d.station(z=shoulder-2, w=h-1, d=d-1, n=n), s3d.station(z=shoulder+1, w=h+0.3, d=d+0.3, n=n), s3d.station(z=taper, w=h*0.8, d=d, n=n), s3d.station(z=w/2, w=tip, d=d, n=n))
    twin = s3d.transform(s3d.copy(end), mirror="z")
    body = s3d.join(core, end, twin)
    body = s3d.at(body, ry=90, z=h/2)
    s3d.material(body, "plastic", color="#eeeeea", roughness=0.65)
    return s3d.group("packet_body", body)


def sealed_end(w=18.9, d=105.8, h=2):
    strip = s3d.box("seal", w=w, d=d, h=h)
    strip = s3d.fillet(strip, r=h/3)
    s3d.material(strip, "plastic", color="#b7b8b5", roughness=0.65)
    return s3d.group("sealed_end", strip)
