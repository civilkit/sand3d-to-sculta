# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paint_container_jar_violet_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paint_container_jar_violet_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paint_container_jar_violet_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def can():
    body = s3d.at(can_body(), z=0)
    return s3d.assembly('can', body)


def can_body(d=94, h=74, wall=3.5, base=4, foot=2, neck=57, bead=65, bead_h=2):
    r = d / 2
    body = s3d.revolve('body', s3d.poly([(0, 0), (r-foot, 0), (r, foot), (r, neck-8), (r-1, neck), (r, bead), (r+1, bead), (r+1, bead+bead_h), (r-1, bead+bead_h), (r-2, h), (r-wall, h), (r-wall, base+foot), (r-wall-foot, base), (0, base)]))
    s3d.material(body, 'painted_metal', color='#b6aaa0')
    cap = s3d.at(lid(), x=-0.5, z=67)
    return s3d.group('can_body', body, cap)


def lid(d=97, h=10, wall=1.2, skirt=2, inset_d=72, inset=0.8):
    r = d / 2
    inner = inset_d / 2
    cap = s3d.revolve('lid', s3d.poly([(r-skirt, 0), (r, skirt), (r, h-wall), (r-wall, h), (inner+skirt, h), (inner, h-inset), (inner-skirt, h), (0, h), (0, h-wall-inset), (r-wall, h-wall-inset), (r-wall, skirt), (r-skirt-wall, 0)]))
    s3d.material(cap, 'painted_metal', color='#b6aaa0')
    return s3d.group('lid', cap)
