# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

def detect(img):
    circles = []
    for c in img.find_circles(threshold=4000, x_margin=10, y_margin=10,
                              r_margin=10, r_min=6, r_max=120, r_step=2):
        circles.append({
            'x': c.x(),
            'y': c.y(),
            'r': c.r()
        })
    return {
        'count': len(circles),
        'circles': circles
    }