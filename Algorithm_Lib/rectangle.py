# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

def detect(img):
    rectangles = []
    for r in img.find_rects(threshold=10000):
        rectangles.append({
            'rect': r.rect(),
            'corners': r.corners()
        })
    return {
        'count': len(rectangles),
        'rectangles': rectangles
    }