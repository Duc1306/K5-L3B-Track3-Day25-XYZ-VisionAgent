"""converter.py — quy đổi box thô của model về chuẩn DUY NHẤT của Lab 25:
[xmin, ymin, xmax, ymax] trong hệ 0–1000.

Điền 2 hằng số theo KẾT QUẢ convention_probe.json (đừng đoán!), rồi hoàn thiện to_standard_box.
Script chấm của TA import file này và kiểm tra nó khớp với convention_probe.json.
"""

# Kết quả thăm dò trên Qwen3-VL-4B (xem convention_probe.json -> inferred_scale / inferred_order)
INFERRED_SCALE = "norm1000"  # "norm1000" | "relative01" | "absolute_pixels" (tạm theo tài liệu Qwen3-VL; cập nhật theo probe)
INFERRED_ORDER = "xyxy"  # "xyxy" | "yxyx"


def to_standard_box(raw_box, img_w, img_h):
    """raw_box (4 số theo quy ước của model) -> [xmin, ymin, xmax, ymax] 0–1000 (float).

    - Đổi thứ tự trục theo INFERRED_ORDER, đổi thang đo theo INFERRED_SCALE
      (absolute_pixels: chia cho img_w / img_h rồi × 1000).
    - Sắp xếp lại để xmin <= xmax, ymin <= ymax; clip vào [0, 1000].
    """
    a, b, c, d = (float(v) for v in raw_box)
    if INFERRED_ORDER == "yxyx":
        a, b, c, d = b, a, d, c
    if INFERRED_SCALE == "relative01":
        kx = ky = 1000.0
    elif INFERRED_SCALE == "absolute_pixels":
        kx, ky = 1000.0 / img_w, 1000.0 / img_h
    else:
        kx = ky = 1.0
    x1, x2 = sorted((a * kx, c * kx))
    y1, y2 = sorted((b * ky, d * ky))
    return [round(min(1000.0, max(0.0, v)), 1) for v in (x1, y1, x2, y2)]
