# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

import sys

def init_all():
    try:
        from .camera_driver import init as camera_init
        from .lcd_driver import init as lcd_init
        from .uart_driver import init as uart_init
        
        camera_init()
        lcd_init()
        uart_init()
        
        return True
    except Exception as e:
        print(f"System init failed: {e}", file=sys.stderr)
        return False

def deinit_all():
    try:
        from .camera_driver import stop as camera_stop
        from .lcd_driver import deinit as lcd_deinit
        from .uart_driver import deinit as uart_deinit
        
        camera_stop()
        lcd_deinit()
        uart_deinit()
        
        return True
    except Exception as e:
        print(f"System deinit failed: {e}", file=sys.stderr)
        return False