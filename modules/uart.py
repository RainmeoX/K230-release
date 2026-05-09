# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

from machine import FPIOA, UART

_uart = None

def init():
    global _uart
    fpioa = FPIOA()
    fpioa.set_function(11, FPIOA.UART2_TXD)
    fpioa.set_function(12, FPIOA.UART2_RXD)
    _uart = UART(UART.UART2, 115200)

def send_number(tens, ones):
    if _uart is None:
        return
    data = bytearray([0xFF, 0x03, tens, ones, 0x00, 0xFE])
    _uart.write(data)

def send_empty():
    if _uart is None:
        return
    _uart.write(bytearray([0xFF, 0x00, 0x00, 0x00, 0x00, 0xFE]))
