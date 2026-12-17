# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-drivetrain_axle_shaft_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "drivetrain_axle_shaft_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/drivetrain_axle_shaft_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def driveshaft():
    main = s3d.at(shaft(), z=37.5)
    end = s3d.at(end_coupling(), y=172, z=0)
    other = s3d.at(opposite_coupling(), y=-172, z=0)
    return s3d.assembly('driveshaft', main, end, other)


def shaft(d=33, length=224, middle=80, neck=26):
    profile = [(0,-length/2),(d/2,-length/2),(d/2,-95),(neck/2,-90),(neck/2,-75),(d/2,-middle/2),(d/2,middle/2),(neck/2,75),(neck/2,90),(d/2,95),(d/2,length/2),(0,length/2)]
    ob = s3d.revolve('shaft', profile=profile)
    ob = s3d.at(ob, rx=-90, z=d/2)
    s3d.material(ob, 'steel', color='#696b6d')
    return s3d.group('shaft', ob)


def end_coupling(radius=53, axis_h=54, inner=30, rim=40, rib=49, bolt_d=19, bolt_h=12, bolt_circle=43):
    profile = [(0,108),(17,108),(21,115),(rim,117),(rim,121),(28,130),(rib,132),(rib,136),(38,145),(radius,148),(radius,158),(inner,167),(inner,189),(radius,190),(radius,224),(36,224),(32,216),(0,216)]
    drum = s3d.revolve('ribbed_drum', profile=profile)
    bolt = s3d.extrude('rim_bolt', s3d.polygon(n=6, d=bolt_d), h=bolt_h)
    bolts = s3d.at(bolt, on=s3d.ring(n=6, r=bolt_circle, start=30), z=224)
    drum = s3d.join(drum, bolts)
    drum = s3d.at(drum, rx=-90, y=-172, z=axis_h)
    s3d.material(drum, 'steel', color='#626466')
    return s3d.group('end_coupling', drum)


def opposite_coupling():
    ob = s3d.transform(end_coupling(), mirror='y')
    return s3d.group('opposite_coupling', ob)
