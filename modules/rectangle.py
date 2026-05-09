# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

def detect(img):
    count = 0
    for r in img.find_rects(threshold=10000):
        img.draw_rectangle(r.rect(), color=(255, 0, 0), thickness=2)
        for p in r.corners():
            img.draw_circle(p[0], p[1], 5, color=(0, 255, 0))
        count += 1
    return count
