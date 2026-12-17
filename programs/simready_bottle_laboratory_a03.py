# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-bottle_laboratory_a03).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "bottle_laboratory_a03" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/bottle_laboratory_a03, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bottle():
    body = s3d.at(bottle_body(), z=0)
    neck = s3d.at(neck_rings(), z=170.5)
    return s3d.assembly("bottle", body, neck)


def bottle_body(d=83, h=171, shoulder=146, neck_d=48, panel_w=71, panel_h=76, panel_z=90, inset_d=76, corner=9, ramp=12, base_recess=4):
    body = s3d.revolve("body", s3d.poly([(0,base_recess),(20,base_recess),(d/2-2,0),(d/2,2),(d/2,shoulder),s3d.spline([(d/2,shoulder),(d/2-1,154),(36,162),(neck_d/2,h)]),(0,h)]))
    low = panel_z-panel_h/2
    high = panel_z+panel_h/2
    band = s3d.revolve("recess_band",s3d.poly([(d/2,low),s3d.spline([(d/2,low),(inset_d/2+1,low+ramp/2),(inset_d/2,low+ramp)]),(inset_d/2,high-ramp/3),s3d.spline([(inset_d/2,high-ramp/3),(inset_d/2+1,high-ramp/6),(d/2,high)]),(d/2+5,high),(d/2+5,low)]))
    mask = s3d.extrude("panel_mask", s3d.rect(w=panel_w,d=panel_h,r=corner), h=d+10, both=True)
    mask = s3d.at(mask, rx=90, z=panel_z)
    tool = s3d.intersect(band, mask)
    body = s3d.cut(body, tool)
    s3d.material(body, "plastic", color="#e9e7df")
    return s3d.group("bottle_body", body)


def neck_rings(d=54, h=16, stem=44, tab_w=11, tab_l=14, tab_t=2):
    neck = s3d.revolve("neck", s3d.poly([(0,0),(stem/2,0),(d/2-2,2),(d/2,4),(d/2-1,6),(d/2-2,7),(d/2,9),(d/2-1,11),(stem/2,14),(stem/2,h),(0,h)]))
    tab = s3d.extrude("tab", s3d.rect(w=tab_w,d=tab_l,r=tab_t), h=tab_t)
    tab = s3d.at(tab,y=d/2+tab_l/2-5,z=2,rx=-12)
    neck = s3d.join(neck,tab)
    s3d.material(neck,"plastic",color="#e9e7df")
    cap = s3d.at(scalloped_cap(), z=15)
    return s3d.group("neck_rings",neck,cap)


def scalloped_cap(d=53,h=28.4, flute_d=6, flute_r=28, flute_n=16, flute_z=9, stem_d=44, skirt_h=3):
    cap = s3d.revolve("cap",s3d.poly([(0,0),(stem_d/2,0),(d/2,skirt_h),(d/2,h-1),(d/2-1,h),(0,h)]))
    tool = s3d.cone("flute",d=0,h=h-flute_z,d2=flute_d)
    tool = s3d.at(tool,z=flute_z)
    tool = s3d.at(tool,on=s3d.ring(n=flute_n,r=flute_r,start=11.25))
    cap = s3d.cut(cap,tool)
    s3d.material(cap,"plastic",color="#305d40")
    return s3d.group("scalloped_cap",cap)
