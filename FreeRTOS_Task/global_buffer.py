# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

import _thread

_color_image = None
_gray_image = None
_qr_result = None
_shape_result = None
_image_lock = _thread.allocate_lock()
_result_lock = _thread.allocate_lock()

def set_image(color_img):
    global _color_image, _gray_image
    with _image_lock:
        _color_image = color_img
        if color_img is not None:
            _gray_image = color_img.to_grayscale()

def get_color_image():
    global _color_image
    with _image_lock:
        return _color_image

def get_gray_image():
    global _gray_image
    with _image_lock:
        return _gray_image

def set_qr_result(result):
    global _qr_result
    with _result_lock:
        _qr_result = result

def get_qr_result():
    global _qr_result
    with _result_lock:
        return _qr_result

def set_shape_result(result):
    global _shape_result
    with _result_lock:
        _shape_result = result

def get_shape_result():
    global _shape_result
    with _result_lock:
        return _shape_result