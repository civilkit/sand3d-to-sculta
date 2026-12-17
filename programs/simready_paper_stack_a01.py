# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-paper_stack_a01).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "paper_stack_a01" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/paper_stack_a01, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def sheet_stack():
    block = s3d.at(laminated_block(), z=0.9)
    return s3d.assembly("sheet_stack", block)


def laminated_block(w=210, d=297, h=31.59, layers=8, turn=2.7, ledge=0.35):
    sheets = []
    for i in range(layers):
        sheet = s3d.box("sheet", w=w, d=d, h=h/layers+ledge)
        sheet = s3d.at(sheet, y=0.5, z=i*h/layers, rz=-turn*i/(layers-1))
        sheets.append(sheet)
    block = s3d.join(sheets[0], *sheets[1:])
    s3d.material(block, "plastic", color="#b6b6b2")
    return s3d.group("laminated_block", block)
