# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

def detect(img, print_circles=True):
    count = 0
    for c in img.find_circles(threshold=4000, x_margin=10, y_margin=10,
                              r_margin=10, r_min=6, r_max=120, r_step=2):
        img.draw_circle(c.x(), c.y(), c.r(), color=(255, 0, 0), thickness=2)
        if print_circles:
            print(c)
        count += 1
    return count
