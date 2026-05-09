# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

import time, os, sys

from media.sensor import *
from media.display import *
from media.media import *

from modules import triangle, circle, rectangle, qrcode, uart

PICTURE_WIDTH = 320
PICTURE_HEIGHT = 240
lcd_width = 800
lcd_height = 480

sensor = Sensor(width=1280, height=960)
sensor.reset()
sensor.set_framesize(width=PICTURE_WIDTH, height=PICTURE_HEIGHT)
sensor.set_pixformat(Sensor.RGB565)

Display.init(Display.ST7701, width=lcd_width, height=lcd_height, to_ide=True)
MediaManager.init()
sensor.run()

uart.init()

clock = time.clock()
x_offset = round((lcd_width - PICTURE_WIDTH) / 2)
y_offset = round((lcd_height - PICTURE_HEIGHT) / 2)

print("多功能视觉检测系统启动成功...")

try:
    while True:
        clock.tick()
        os.exitpoint()

        img = sensor.snapshot()

        rect_count = rectangle.detect(img)
        tri_count = triangle.detect(img)
        circ_count = circle.detect(img, print_circles=True)
        qr_result = qrcode.detect(img)

        if qr_result['found']:
            uart.send_number(qr_result['tens'], qr_result['ones'])
        else:
            uart.send_empty()

        fps = clock.fps()
        img.draw_string_advanced(10, 10, 15, "FPS:{:.1f} R:{} T:{} C:{}".format(
            fps, rect_count, tri_count, circ_count), color=(255, 255, 255), scale=2)

        Display.show_image(img, x=x_offset, y=y_offset)

except KeyboardInterrupt:
    print("停止运行")
finally:
    sensor.stop()
    Display.deinit()
    os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
    time.sleep_ms(100)
    MediaManager.deinit()
