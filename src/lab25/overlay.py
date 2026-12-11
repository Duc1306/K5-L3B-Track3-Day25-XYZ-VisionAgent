"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = box
    return [
        round(x1 * img_w / 1000),
        round(y1 * img_h / 1000),
        round(x2 * img_w / 1000),
        round(y2 * img_h / 1000),
    ]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")

    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()
    line_width = max(3, round(min(image.size) / 200))

    for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
        if box is None:
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, image.width, image.height)
        draw.rectangle((x1, y1, x2, y2), outline=color, width=line_width)
        label_bounds = draw.textbbox((0, 0), label, font=font)
        label_height = label_bounds[3] - label_bounds[1]
        label_y = max(0, y1 - label_height - 2)
        draw.rectangle(
            (x1, label_y, x1 + draw.textlength(label, font=font) + 4, label_y + label_height + 2),
            fill=color,
        )
        draw.text((x1 + 2, label_y + 1), label, fill=(255, 255, 255), font=font)

    if caption:
        bounds = draw.textbbox((0, 0), caption, font=font)
        draw.rectangle((0, 0, bounds[2] + 8, bounds[3] - bounds[1] + 6), fill=(0, 0, 0))
        draw.text((4, 3), caption, fill=(255, 255, 255), font=font)

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(out_path, format="PNG")
    return out_path
