# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

import math

def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def calculate_angle(p1, p2, p3):
    try:
        v1 = (p1[0] - p2[0], p1[1] - p2[1])
        v2 = (p3[0] - p2[0], p3[1] - p2[1])
        len1 = math.sqrt(v1[0]**2 + v1[1]**2)
        len2 = math.sqrt(v2[0]**2 + v2[1]**2)
        if len1 == 0 or len2 == 0:
            return 0
        cos_angle = (v1[0]*v2[0] + v1[1]*v2[1]) / (len1 * len2)
        cos_angle = max(-1, min(1, cos_angle))
        angle = math.acos(cos_angle) * 180 / math.pi
        return angle
    except:
        return 0

def is_equilateral_triangle(corners, side_tolerance=0.3, angle_tolerance=25):
    if len(corners) != 3:
        return False
    side1 = distance(corners[0], corners[1])
    side2 = distance(corners[1], corners[2])
    side3 = distance(corners[2], corners[0])
    if side1 < 8 or side2 < 8 or side3 < 8:
        return False
    avg_side = (side1 + side2 + side3) / 3
    side1_diff = abs(side1 - avg_side) / avg_side
    side2_diff = abs(side2 - avg_side) / avg_side
    side3_diff = abs(side3 - avg_side) / avg_side
    sides_equal = (side1_diff <= side_tolerance and
                   side2_diff <= side_tolerance and
                   side3_diff <= side_tolerance)
    angle1 = calculate_angle(corners[0], corners[1], corners[2])
    angle2 = calculate_angle(corners[1], corners[2], corners[0])
    angle3 = calculate_angle(corners[2], corners[0], corners[1])
    angles_equal = (abs(angle1 - 60) <= angle_tolerance and
                    abs(angle2 - 60) <= angle_tolerance and
                    abs(angle3 - 60) <= angle_tolerance)
    return sides_equal and angles_equal

def is_valid_triangle(corners, min_area=50, max_area=35000):
    if len(corners) != 3:
        return False
    side1 = distance(corners[0], corners[1])
    side2 = distance(corners[1], corners[2])
    side3 = distance(corners[2], corners[0])
    avg_side = (side1 + side2 + side3) / 3
    if avg_side < 6:
        return False
    area = abs((corners[1][0] - corners[0][0]) * (corners[2][1] - corners[0][1]) -
               (corners[2][0] - corners[0][0]) * (corners[1][1] - corners[0][1])) / 2
    if area < min_area or area > max_area:
        return False
    angle1 = calculate_angle(corners[0], corners[1], corners[2])
    angle2 = calculate_angle(corners[1], corners[2], corners[0])
    angle3 = calculate_angle(corners[2], corners[0], corners[1])
    angle_sum = angle1 + angle2 + angle3
    if abs(angle_sum - 180) > 45:
        return False
    if angle1 < 12 or angle2 < 12 or angle3 < 12:
        return False
    rect_angle_count = 0
    for a in (angle1, angle2, angle3):
        if 80 < a < 100:
            rect_angle_count += 1
    if rect_angle_count >= 2:
        return False
    return True

def find_triangles(img):
    triangles = []
    try:
        img_binary = img.binary([(123, 162)], invert=True)
        rects = img_binary.find_rects(threshold=1000, roi=None)
        for rect in rects:
            corners = rect.corners()
            if corners is not None and len(corners) >= 3:
                for i in range(len(corners)):
                    for j in range(i+1, len(corners)):
                        for k in range(j+1, len(corners)):
                            triangle_corners = [corners[i], corners[j], corners[k]]
                            if is_valid_triangle(triangle_corners):
                                center = ((triangle_corners[0][0] + triangle_corners[1][0] + triangle_corners[2][0]) // 3,
                                         (triangle_corners[0][1] + triangle_corners[1][1] + triangle_corners[2][1]) // 3)
                                area = abs((triangle_corners[1][0] - triangle_corners[0][0]) *
                                          (triangle_corners[2][1] - triangle_corners[0][1]) -
                                          (triangle_corners[2][0] - triangle_corners[0][0]) *
                                          (triangle_corners[1][1] - triangle_corners[0][1])) / 2
                                is_equilateral = is_equilateral_triangle(triangle_corners)
                                triangles.append({
                                    'corners': triangle_corners,
                                    'center': center,
                                    'area': area,
                                    'is_equilateral': is_equilateral,
                                    'type': 'equilateral' if is_equilateral else 'general'
                                })
                                break
    except:
        pass
    
    unique = []
    for t in triangles:
        dup = False
        for u in unique:
            if distance(t['center'], u['center']) < 20:
                dup = True
                break
        if not dup:
            unique.append(t)
    unique.sort(key=lambda x: x['area'], reverse=True)
    return unique[:5]

def detect(img):
    triangles = find_triangles(img)
    equilateral_count = 0
    results = []
    for triangle in triangles:
        if triangle.get('is_equilateral', False):
            equilateral_count += 1
            results.append({
                'corners': triangle['corners'],
                'center': triangle['center'],
                'area': triangle['area'],
                'is_equilateral': True,
                'type': 'equilateral'
            })
    return {
        'count': equilateral_count,
        'triangles': results
    }