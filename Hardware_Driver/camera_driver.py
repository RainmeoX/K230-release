# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

from media.sensor import Sensor

_sensor = None
PICTURE_WIDTH = 120
PICTURE_HEIGHT = 120

def init(width=PICTURE_WIDTH, height=PICTURE_HEIGHT):
    global _sensor
    _sensor = Sensor(width=1280, height=960)
    _sensor.reset()
    _sensor.set_framesize(width=width, height=height)
    _sensor.set_pixformat(Sensor.RGB565)
    _sensor.run()

def snapshot():
    if _sensor is None:
        return None
    return _sensor.snapshot()

def stop():
    if _sensor is not None:
        _sensor.stop()