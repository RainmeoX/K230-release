# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

from Algorithm_Lib.qrcode import detect as qrcode_detect
from .global_buffer import get_gray_image
from App_Logic.data_center import update_qr_result
import time

_running = False

def start():
    global _running
    _running = True
    while _running:
        img = get_gray_image()
        if img:
            result = qrcode_detect(img)
            update_qr_result(result)
        time.sleep(0.1)

def stop():
    global _running
    _running = False