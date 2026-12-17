# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-consumable_air_filter_cylindrical_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "consumable_air_filter_cylindrical_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/consumable_air_filter_cylindrical_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def cartridge():
    body = s3d.at(cylindrical_body(), z=23)
    mouth = s3d.at(mouth_collar(), z=299.1)
    bottom = s3d.at(bottom_rim(), z=-1.5)
    return s3d.assembly('cartridge', body, mouth, bottom)


def cylindrical_body(d=224, bore=208, h=285, liner_d=198, liner_bore=192):
    solid = s3d.tube('body', d=d, d_in=bore, h=h)
    liner = s3d.tube('inner_liner', d=liner_d, d_in=liner_bore, h=h)
    s3d.material(solid, 'aluminium', color='#b6b6b6')
    s3d.material(liner, 'aluminium', color='#b6b6b6')
    return s3d.group('cylindrical_body', solid, liner)


def mouth_collar(r=115.5, neck=93, bore=80, h=33, shoulder=11, lip=10):
    solid = s3d.revolve('collar', s3d.poly([(bore,0),(r-4,0),(r,shoulder/2),(r,shoulder),(neck+10,shoulder),(neck,h),(bore+3,h),(bore,h-lip),(bore+2,h-lip-6),(bore,0)]))
    s3d.material(solid, 'aluminium', color='#858585')
    tabs = s3d.at(upper_tabs(), z=6.9)
    return s3d.group('mouth_collar', solid, tabs)


def upper_tabs(w=48, d=226, h=20, t=2):
    tab = s3d.at(s3d.box('tab', w=w, d=t, h=h), y=(d-t)/2)
    other = s3d.transform(s3d.copy(tab), mirror='y')
    s3d.material(tab, 'steel', color='#777777')
    s3d.material(other, 'steel', color='#777777')
    return s3d.group('upper_tabs', tab, other)


def bottom_rim(r=115.5, neck=93, bore=80, h=31, shoulder=10):
    solid = s3d.revolve('rim', s3d.poly([(bore+2,0),(neck,0),(neck+2,shoulder),(r-4,h-shoulder),(r,h-shoulder),(r,h-4),(r-4,h),(bore,h),(bore+2,0)]))
    s3d.material(solid, 'aluminium', color='#858585')
    tabs = s3d.at(lower_tabs(), z=5.5)
    return s3d.group('bottom_rim', solid, tabs)


def lower_tabs(w=48, d=226, h=20, t=2):
    tab = s3d.at(s3d.box('tab', w=w, d=t, h=h), y=(d-t)/2)
    other = s3d.transform(s3d.copy(tab), mirror='y')
    s3d.material(tab, 'steel', color='#777777')
    s3d.material(other, 'steel', color='#777777')
    return s3d.group('lower_tabs', tab, other)
