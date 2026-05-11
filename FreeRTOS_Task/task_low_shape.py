# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

from Algorithm_Lib.triangle import detect as triangle_detect
from Algorithm_Lib.circle import detect as circle_detect
from Algorithm_Lib.rectangle import detect as rectangle_detect
from .global_buffer import get_gray_image
from App_Logic.data_center import update_shape_result
import time

_running = False

def start():
    global _running
    _running = True
    while _running:
        img = get_gray_image()
        if img:
            triangle_result = triangle_detect(img)
            circle_result = circle_detect(img)
            rectangle_result = rectangle_detect(img)
            
            result = {
                'triangle': triangle_result,
                'circle': circle_result,
                'rectangle': rectangle_result
            }
            update_shape_result(result)
        time.sleep(0.3)

def stop():
    global _running
    _running = False