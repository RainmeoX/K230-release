# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

from Hardware_Driver.camera_driver import snapshot
from Hardware_Driver.lcd_driver import show_image
from .global_buffer import set_image, get_color_image
import time

_running = False

def init():
    pass

def start():
    global _running
    _running = True
    while _running:
        img = snapshot()
        if img:
            set_image(img)
            show_image(img)

def stop():
    global _running
    _running = False