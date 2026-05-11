# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

from Hardware_Driver import init_all
from FreeRTOS_Task import cam_lcd_init, cam_lcd_start, qrcode_start, shape_start
from App_Logic import business_start
import _thread

def main():
    init_all()
    cam_lcd_init()
    
    _thread.start_new_thread(cam_lcd_start, ())
    _thread.start_new_thread(qrcode_start, ())
    _thread.start_new_thread(shape_start, ())
    _thread.start_new_thread(business_start, ())
    
    while True:
        pass

if __name__ == "__main__":
    main()