# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

from media.display import Display
from media.media import MediaManager

lcd_width = 800
lcd_height = 480

def init(width=lcd_width, height=lcd_height):
    Display.init(Display.ST7701, width=width, height=height, to_ide=True)
    MediaManager.init()

def show_image(img, x=0, y=0):
    Display.show_image(img, x=x, y=y)

def deinit():
    Display.deinit()
    MediaManager.deinit()