# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_produce_banana_bunch_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_produce_banana_bunch_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_produce_banana_bunch_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bananas():
    stub = s3d.at(stalk_junction(), x=-70, y=-32)
    high = s3d.at(high_banana(), x=10, y=-39)
    crown = s3d.at(crown_banana(), x=10, y=0)
    forward = s3d.at(forward_banana(), x=0, y=30)
    low = s3d.at(low_banana(), x=0, y=45)
    return s3d.assembly('bananas', stub, high, crown, forward, low)


def stalk_junction(d=9,h=10,stalk_d=8, branches=(((-3,-1,18),(-4,-2,35)),((0,10,18),(-3,16,35)),((1,24,15),(5,35,30)),((-1,38,6),(-5,49,12)))):
    stub = s3d.sphere('stub', d=d)
    stalks = [s3d.wire('stalk', s3d.spline([(0,0,h/2),mid,end]),d=stalk_d) for mid,end in branches]
    s3d.join(stub,stalks)
    s3d.material(stub,'plastic',color='#8f813b',roughness=0.8)
    return s3d.group('stalk_junction',stub)


def high_banana(sections=((-87,5,30,4,8),(-81,3,50,8,13),(-69,3,57,28,36),(-44,2,68,34,39),(-13,0,72,35,37),(30,-3,60,35,40),(67,-8,39,31,35),(90,-9,25,5,10))):
    fruit = banana_body('high', sections)
    return s3d.group('high_banana', fruit)

def banana_body(name, sections, n=2.2):
    fruit = s3d.loft(name, *[s3d.station(z=x, x=-z, y=y, w=h, d=w, n=n) for x,y,z,w,h in sections])
    fruit = s3d.at(fruit, ry=90)
    s3d.material(fruit, 'plastic', color='#e8c333', roughness=0.65)
    return fruit


def crown_banana(sections=((-87,-17,30,4,8),(-81,-10,52,20,22),(-69,-7,55,30,41),(-44,-1,68,34,39),(-13,1,73,34,37),(30,-4,67,34,37),(67,-12,54,30,32),(91,-17,43,5,8))):
    fruit = banana_body('crown', sections,n=2)
    return s3d.group('crown_banana', fruit)


def forward_banana(sections=((-77,-46,17,4,6),(-71,-16,36,29,29),(-59,-11,42,40,37),(-34,4,51,37,35),(-3,9,55,36,35),(40,0,49,36,35),(70,-16,40,22,18),(83,-25,35,3,4))):
    fruit = banana_body('forward', sections,n=1.85)
    return s3d.group('forward_banana', fruit)


def low_banana(sections=((-78,-57,8,4,5),(-77,-25,12,25,22),(-59,-13,16,47,30),(-34,3,19,41,32),(-3,10,19,40,34),(40,0,16,41,33),(77,-23,15,26,16),(84,-32,17,3,4))):
    fruit = banana_body('low', sections,n=2)
    return s3d.group('low_banana', fruit)
