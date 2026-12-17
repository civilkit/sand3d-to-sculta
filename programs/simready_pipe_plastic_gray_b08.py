# Source: NVIDIA SimReady assets, rewritten as a Sand3D program (dataset Sandflow/sand3d-simready, id simready-pipe_plastic_gray_b08).
# License: CC-BY-4.0 (source CC-BY-4.0). Attribution: NVIDIA SimReady assets: "pipe_plastic_gray_b08" by NVIDIA, https://huggingface.co/datasets/nvidia/simready-assets/tree/653d91e182011f357cf1644013cc94ddf194d349/pipe_plastic_gray_b08, CC BY 4.0; modified: rewritten as a sand3d program
import sand3d as s3d


def tube_bundle():
    bundle = s3d.at(tubes(), x=0, y=0, z=0)
    return s3d.assembly("tube_bundle", bundle)


def tubes(length=6768, diameter=222, wall=35, pitch=237, rise=207, bottom=30, lower_y=-461, middle_x=140, upper_y=-228, collar=12, collar_length=32):
    solids = []
    for count, y_start, z_start, x_shift in [(4, lower_y, bottom, 0), (4, lower_y + pitch / 2, bottom + rise, middle_x), (2, upper_y, bottom + rise * 2, 0)]:
        for index in range(count):
            tube = s3d.tube("pipe", d=diameter, d_in=diameter-wall*2, h=length)
            end = s3d.tube("collar", d=diameter+collar, d_in=diameter-wall*2, h=collar_length)
            far_end = s3d.at(s3d.copy(end), z=length-collar_length)
            tube = s3d.join(tube, end, far_end)
            tube = s3d.at(tube, ry=90, rz=0.25, x=x_shift-length/2, y=y_start+index*pitch, z=z_start+diameter/2)
            s3d.material(tube, "steel", color="#808484")
            solids.append(tube)
    frames = s3d.at(retaining_frames(), x=104, y=-45.7, z=0)
    return s3d.group("tubes_group", *solids, frames)


def retaining_frames(w=5396, d=1090, h=684, bar_w=43, bar_t=20, count=6):
    upright = s3d.box("upright", w=bar_w, d=bar_t, h=h)
    upright = s3d.at(upright, y=(d-bar_t)/2)
    other = s3d.transform(s3d.copy(upright), mirror="y")
    crossbar = s3d.box("crossbar", w=bar_w, d=d, h=bar_t)
    top = s3d.at(s3d.copy(crossbar), z=h-bar_t)
    frame = s3d.join(upright, other, crossbar, top)
    frames = s3d.at(frame, on=s3d.grid(nx=count, px=(w-bar_w)/(count-1)))
    s3d.material(frames, "steel", color="#777d7d")
    return s3d.group("retaining_frames_group", frames)
