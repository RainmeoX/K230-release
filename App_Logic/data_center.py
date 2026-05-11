# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

import _thread

_qr_result = None
_shape_result = None
_data_lock = _thread.allocate_lock()

def update_qr_result(result):
    global _qr_result
    with _data_lock:
        _qr_result = result

def update_shape_result(result):
    global _shape_result
    with _data_lock:
        _shape_result = result

def get_qr_result():
    global _qr_result
    with _data_lock:
        return _qr_result

def get_shape_result():
    global _shape_result
    with _data_lock:
        return _shape_result

def get_all_results():
    global _qr_result, _shape_result
    with _data_lock:
        return {
            'qr_code': _qr_result,
            'shape': _shape_result
        }