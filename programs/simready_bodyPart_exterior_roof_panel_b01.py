# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-bodyPart_exterior_roof_panel_b01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "bodyPart_exterior_roof_panel_b01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/bodyPart_exterior_roof_panel_b01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowed_panel():
    main = s3d.at(panel(), z=22)
    return s3d.assembly("bowed_panel", main)


def panel(w=1851, d=1372, rise=143, t=9, band_d=330, band_y=465, extra=23):
    sheet = arch_sheet("sheet", w=w, depth=d, rise=rise, t=t)
    band = s3d.at(arch_sheet("raised_band", w=w-75, depth=band_d, rise=rise, t=extra), y=band_y, z=t-1)
    twin = s3d.at(s3d.copy(band), y=-band_y)
    s3d.join(sheet, band, twin)
    s3d.material(sheet, "painted_metal", color="#b0b2b3")
    tabs = s3d.at(corner_tabs(), x=952, z=-22)
    image = s3d.transform(s3d.copy(tabs), mirror="x")
    return s3d.group("panel", sheet, tabs, image)


def arch_sheet(name, w, depth, rise, t):
    outline = s3d.poly([(-w/2, 0), s3d.spline([(-w/2, 0), (-w/4, rise*0.75), (0, rise), (w/4, rise*0.75), (w/2, 0)]), (w/2, t), s3d.spline([(w/2, t), (w/4, rise*0.75+t), (0, rise+t), (-w/4, rise*0.75+t), (-w/2, t)])])
    return s3d.at(s3d.extrude(name, outline, h=depth, both=True), rx=90)


def corner_tabs(w=83, d=80, t=5, pitch=1292, h=24):
    tab = s3d.at(s3d.box("tab", w=w, d=d, h=t), y=pitch/2, z=h/2, ry=17)
    other = s3d.at(s3d.copy(tab), y=-pitch/2)
    s3d.material(tab, "painted_metal", color="#929596")
    s3d.material(other, "painted_metal", color="#929596")
    return s3d.group("corner_tabs", tab, other)
