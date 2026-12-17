# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-food_prepared_bar_g01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "food_prepared_bar_g01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/food_prepared_bar_g01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def bowed_sheet():
    placed = s3d.at(sheet(), x=1, y=-2.299, z=0.08)
    return s3d.assembly('bowed_sheet', placed)


def sheet(w=19.37, d=188, h=60.96):
    sections = []
    for i, (width, height, shift, power) in enumerate(((1, h, 0, 1.2), (15, 56, 0, 3.1), (17, 57, 1, 2.3), (18, 56, 0, 2.4), (17, 56, 0, 2.5), (18, 56, 0, 2.4), (17, 56, -1, 2.1), (16, 57, -1, 2.3), (1, h, 0, 1.2))):
        sections.append(s3d.station(z=d*i/8, w=width, d=height, x=shift, n=power))
    solid = s3d.loft('sheet', *sections)
    solid = s3d.at(solid, rx=-90, y=-d/2, z=h/2)
    s3d.material(solid, 'plastic', color='#e6e6e6')
    return s3d.group('sheet_group', solid)
