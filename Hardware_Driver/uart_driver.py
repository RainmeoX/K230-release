# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

from machine import FPIOA, UART
import _thread

_uart = None
_tx_queue = []
_queue_lock = _thread.allocate_lock()
_running = False

def _send_thread():
    global _running, _uart, _tx_queue, _queue_lock
    while _running:
        with _queue_lock:
            if _tx_queue:
                data = _tx_queue.pop(0)
            else:
                data = None
        if data and _uart:
            _uart.write(data)

def init():
    global _uart, _running
    fpioa = FPIOA()
    fpioa.set_function(11, FPIOA.UART2_TXD)
    fpioa.set_function(12, FPIOA.UART2_RXD)
    _uart = UART(UART.UART2, 115200)
    _running = True
    _thread.start_new_thread(_send_thread, ())

def send(data):
    global _tx_queue, _queue_lock
    with _queue_lock:
        _tx_queue.append(data)

def send_number(tens, ones):
    data = bytearray([0xFF, 0x03, tens, ones, 0x00, 0xFE])
    send(data)

def send_empty():
    send(bytearray([0xFF, 0x00, 0x00, 0x00, 0x00, 0xFE]))

def deinit():
    global _running
    _running = False