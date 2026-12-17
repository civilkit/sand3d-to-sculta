# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-extractor_ceiling_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "extractor_ceiling_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/extractor_ceiling_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def plate():
    part = s3d.at(stepped_plate(), z=0.2)
    return s3d.assembly("plate", part)


def stepped_plate(w=945.1, h=80.94, edge=22, floor=53, crest=77, crest_w=638, recess_w=508, platform_w=522, platform_t=9, stem_d=264, n=8):
    outer = s3d.loft("border", s3d.station(z=0, w=w, d=w, n=n), s3d.station(z=edge, w=w, d=w, n=n), s3d.station(z=crest, w=crest_w, d=crest_w, n=n))
    cavity = s3d.loft("channel", s3d.station(z=floor, w=recess_w, d=recess_w, n=n), s3d.station(z=floor+3, w=recess_w+24, d=recess_w+24, n=n), s3d.station(z=crest, w=crest_w-14, d=crest_w-14, n=n), s3d.station(z=h+platform_t, w=crest_w-14, d=crest_w-14, n=n))
    outer = s3d.cut(outer, cavity)
    stem = s3d.at(s3d.cone("support", d=stem_d, d2=stem_d+30, h=h-platform_t-floor+1), z=floor-1)
    platform = s3d.at(s3d.extrude("platform", s3d.rect(w=platform_w, d=platform_w, r=40), h=platform_t), z=h-platform_t)
    s3d.fillet(platform, r=3)
    outer = s3d.join(outer, stem, platform)
    s3d.material(outer, kind="ceramic", color="#b0b0ac")
    return s3d.group("stepped_plate", outer)
