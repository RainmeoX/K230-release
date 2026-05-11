# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

from .data_center import get_qr_result, get_shape_result
from .state_machine import set_state, STATE_IDLE, STATE_DETECTING, STATE_SENDING
from Hardware_Driver.uart_driver import send_number, send_empty
import time

_running = False

def start():
    global _running
    _running = True
    while _running:
        qr_result = get_qr_result()
        
        if qr_result and qr_result.get('detected', False):
            set_state(STATE_DETECTING)
            tens = qr_result.get('tens', 0)
            ones = qr_result.get('ones', 0)
            set_state(STATE_SENDING)
            send_number(tens, ones)
        else:
            set_state(STATE_IDLE)
            send_empty()
        
        time.sleep(0.1)

def stop():
    global _running
    _running = False