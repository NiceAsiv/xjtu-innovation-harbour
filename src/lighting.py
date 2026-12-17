# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Prepare scene data only, with no engine or hardware selection."""
from materials import *
from options import first, last
from fly import fly_camera
from dome import skydome
from air import air

shot = 'flight'

def setup():
    layer('12  摄影机')
    scene.frame_start, scene.frame_end = first, last
    scene.render.fps = 30
    scene.render.resolution_x = 3840
    scene.render.resolution_y = 2160
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Medium High Contrast'
    scene.view_settings.exposure = {'rain':-.22, 'day':0, 'snow':.015,
                                    'gold':-.16, 'blue':.01}[MODE]
    fly_camera(scene, put)
    scene.frame_set(first)
    skydome()
    air()
