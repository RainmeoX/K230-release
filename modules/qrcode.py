# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

def detect(img):
    qr_codes = img.find_qrcodes()
    if qr_codes:
        qr_code = qr_codes[0]
        qr_payload = qr_code.payload().strip()
        qr_corners = qr_code.corners()

        min_x = min(point[0] for point in qr_corners)
        max_x = max(point[0] for point in qr_corners)
        min_y = min(point[1] for point in qr_corners)
        max_y = max(point[1] for point in qr_corners)
        cx = (min_x + max_x) // 2
        cy = (min_y + max_y) // 2

        img.draw_rectangle(min_x, min_y, max_x - min_x, max_y - min_y, color=(0, 0, 255), thickness=3)
        img.draw_cross(cx, cy, color=(0, 0, 255))

        try:
            digital_value = int(qr_payload)
            tens = max(0, min(9, digital_value // 10))
            ones = max(0, min(9, digital_value % 10))
        except ValueError:
            digital_value = 0
            tens = 0
            ones = 0

        # 状态帧为 1，第四位默认 0（电机转动）
        status_frame = 1
        control_signal = 0

        # 返回二进制数据帧
        return bytes([status_frame, tens, ones, control_signal])

    # 未检测到二维码，状态帧为 0，其他位填充 0
    status_frame = 0
    tens = 0
    ones = 0
    control_signal = 0

    return bytes([status_frame, tens, ones, control_signal])
