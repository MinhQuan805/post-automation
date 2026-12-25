"""Reusable, data-driven graphics for Format 2."""

import json
from math import isfinite
from pathlib import Path

from PIL import Image, ImageFont, ImageOps

from .visual_components import draw_component
from .visual_minimal import draw_minimal_component


CATALOG = Path(__file__).resolve().parents[1] / "assets" / "visuals" / "catalog.json"
RULE = "#C6B5A7"
TINT = "#EBDCD0"
STROKE = 6


def resolve_graphic(spec):
    if isinstance(spec, str):
        spec = {"preset": spec}
    if not isinstance(spec, dict):
        raise ValueError("graphic must be a preset ID or an object")
    preset = spec.get("preset")
    if not preset:
        return spec
    presets = json.loads(CATALOG.read_text(encoding="utf-8"))
    if not isinstance(preset, str) or preset not in presets:
        raise ValueError(f"Unknown graphic preset: {preset}")
    return {**presets[preset]["graphic"], **spec}


def draw_graphic(draw, graphic, box, renderer, image=None):
    x, y, width, height = box
    accent = renderer.accent_color
    ink = renderer.text_dark

    def horizontal(left, right, cy, color):
        draw.line((left, cy, right, cy), fill=color, width=STROKE)

    def vertical(cx, top, bottom, color):
        draw.line((cx, top, cx, bottom), fill=color, width=STROKE)

    def node(cx, cy, w, h, color):
        draw.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), 28, fill=color)

    def label(text, cx, cy, available, size=66, color=None, anchor="mm"):
        text = str(text)
        if not text.strip() or len(text.splitlines()) != 1:
            raise ValueError("Graphic labels must be non-empty and use one line")
        font, fitted_size = renderer.get_fitted_font(text, renderer.font_title_path, size, available, min_size=40)
        for candidate in range(fitted_size, 39, -1):
            if candidate != fitted_size:
                font = ImageFont.truetype(renderer.font_title_path, candidate)
            left, _, right, _ = draw.textbbox((0, 0), text, font=font)
            if right - left <= available:
                draw.text((cx, cy), text, fill=color or renderer.text_dark, font=font, anchor=anchor)
                return
        raise ValueError(f"Graphic label is too long: {text}")

    def fit_text_font(text, font_path, target_size, max_w, min_size=30):
        text = str(text)
        for s in range(target_size, min_size - 1, -2):
            f = ImageFont.truetype(font_path, s)
            bbox = draw.textbbox((0, 0), text, font=f)
            if (bbox[2] - bbox[0]) <= max_w:
                return f, s
        return ImageFont.truetype(font_path, min_size), min_size

    def draw_pill(bounds, fill=None, outline=None, width=4, radius=24):
        draw.rounded_rectangle(bounds, radius=radius, fill=fill, outline=outline, width=width)

    kind = graphic.get("type")

    if draw_minimal_component(draw, graphic, box, renderer):
        return

    if kind == "list_cards":
        items = graphic.get("items")
        if not isinstance(items, list) or not 2 <= len(items) <= 4:
            raise ValueError("list_cards requires 2 to 4 items")
        if any(
            not isinstance(item, dict) or not isinstance(item.get("label"), str) or not item["label"].strip()
            for item in items
        ):
            raise ValueError("Every list_cards item requires a non-empty label")

        row_height = (height - 42) // len(items)
        for index, item in enumerate(items):
            top = y + 20 + index * row_height
            bottom = top + row_height - 18
            left, right = x + 24, x + width - 24
            draw.rounded_rectangle((left, top, right, bottom), 32, fill="#FFFCF8", outline=RULE, width=4)

            icon_size = min(122, bottom - top - 32)
            ix = left + 34
            iy = (top + bottom - icon_size) // 2
            draw.rounded_rectangle((ix, iy, ix + icon_size, iy + icon_size), 24, fill=accent)
            cx, cy = ix + icon_size // 2, iy + icon_size // 2
            icon = item.get("icon", "check")

            if icon == "target":
                for radius in (34, 18):
                    draw.ellipse((cx - radius, cy - radius, cx + radius, cy + radius), outline="white", width=6)
                draw.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill="white")
            elif icon == "scope":
                for offset in (18, 0, -18):
                    draw.rounded_rectangle((cx - 35, cy - 20 + offset, cx + 35, cy + 12 + offset), 7, outline="white", width=5)
            elif icon == "calendar":
                draw.rounded_rectangle((cx - 38, cy - 34, cx + 38, cy + 38), 9, outline="white", width=5)
                draw.line((cx - 38, cy - 12, cx + 38, cy - 12), fill="white", width=5)
                draw.line((cx - 20, cy - 44, cx - 20, cy - 25), fill="white", width=6)
                draw.line((cx + 20, cy - 44, cx + 20, cy - 25), fill="white", width=6)
            elif icon == "proof":
                draw.polygon(((cx, cy - 40), (cx + 38, cy - 20), (cx + 28, cy + 34), (cx, cy + 47), (cx - 28, cy + 34), (cx - 38, cy - 20)), outline="white", width=5)
                draw.line((cx - 20, cy + 4, cx - 5, cy + 20, cx + 23, cy - 13), fill="white", width=7)
            elif icon == "handoff":
                draw.line((cx - 40, cy - 18, cx + 26, cy - 18), fill="white", width=7)
                draw.line((cx + 6, cy - 38, cx + 28, cy - 18, cx + 6, cy + 2), fill="white", width=7)
                draw.line((cx + 40, cy + 20, cx - 26, cy + 20), fill="white", width=7)
                draw.line((cx - 6, cy, cx - 28, cy + 20, cx - 6, cy + 40), fill="white", width=7)
            else:
                draw.line((cx - 34, cy + 2, cx - 10, cy + 28, cx + 39, cy - 28), fill="white", width=9)

            label(item["label"], ix + icon_size + 48, cy, right - (ix + icon_size + 72), 84, anchor="lm")

    elif kind == "bar_chart":
        items = graphic.get("items")
        if not isinstance(items, list) or not 2 <= len(items) <= 5:
            raise ValueError("bar_chart requires 2 to 5 items")
        if any(
            not isinstance(item, dict) or not isinstance(item.get("label"), str)
            or type(item.get("value")) not in (int, float) or not isfinite(item["value"])
            or item["value"] < 0 for item in items
        ):
            raise ValueError("Each bar requires a label and a finite, nonnegative value")
        maximum = graphic.get("max", max(item["value"] for item in items) or 1)
        if type(maximum) not in (int, float) or not isfinite(maximum) or maximum <= 0 or any(
            item["value"] > maximum for item in items
        ):
            raise ValueError("Chart max must be positive and at least as large as every value")
        bar_left, bar_right = x + width * 34 // 100, x + width * 79 // 100
        row_height = (height - 96) // len(items)
        unit = graphic.get("unit", "")
        for index, item in enumerate(items):
            cy = y + 48 + row_height * index + row_height // 2
            label(item["label"], x + 48, cy, bar_left - x - 80, anchor="lm")
            draw.rounded_rectangle((bar_left, cy - 24, bar_right, cy + 24), 24, fill=TINT)
            fill_width = round((bar_right - bar_left) * (item["value"] / maximum))
            if fill_width:
                draw.rounded_rectangle((bar_left, cy - 24, bar_left + fill_width, cy + 24), min(24, fill_width // 2), fill=accent)
            label(f"{item['value']:g}{unit}", bar_right + 32, cy, x + width - bar_right - 76, 60, anchor="lm")

    elif kind == "mind_map":
        branches = graphic.get("branches")
        center = graphic.get("center")
        if not isinstance(center, str) or not isinstance(branches, list) or not 2 <= len(branches) <= 4 or any(
            not isinstance(branch, str) for branch in branches
        ):
            raise ValueError("mind_map requires a center label and 2 to 4 branches")
        cx, cy = x + width // 2, y + height // 2
        node_width = width * 29 // 100
        node_height = 126
        positions = [
            (x + 52 + node_width // 2, y + height * 28 // 100),
            (x + width - 52 - node_width // 2, y + height * 72 // 100),
            (x + width - 52 - node_width // 2, y + height * 28 // 100),
            (x + 52 + node_width // 2, y + height * 72 // 100),
        ]
        for bx, by in positions[:len(branches)]:
            branch_edge = bx + node_width // 2 if bx < cx else bx - node_width // 2
            center_edge = cx - node_width // 2 if bx < cx else cx + node_width // 2
            elbow = (branch_edge + center_edge) // 2
            branch_rule_y = by + 54
            horizontal(min(branch_edge, elbow), max(branch_edge, elbow), branch_rule_y, RULE)
            vertical(elbow, min(branch_rule_y, cy), max(branch_rule_y, cy), RULE)
            horizontal(min(center_edge, elbow), max(center_edge, elbow), cy, RULE)
        for branch, (bx, by) in zip(branches, positions):
            horizontal(bx - node_width // 2, bx + node_width // 2, by + 54, ink)
            label(branch, bx, by, node_width - 40)
        node(cx, cy, node_width, node_height, accent)
        label(center, cx, cy, node_width - 40, 70, "white")

    elif kind == "table":
        columns, rows = graphic.get("columns"), graphic.get("rows")
        if not isinstance(columns, list) or not 2 <= len(columns) <= 3 or not isinstance(rows, list) or not 1 <= len(rows) <= 4:
            raise ValueError("table requires 2 to 3 columns and 1 to 4 rows")
        if any(not isinstance(row, list) or len(row) != len(columns) for row in rows):
            raise ValueError("Each table row must match the number of columns")
        left, top = x + 42, y + 36
        cell_width = (width - 84) // len(columns)
        row_height = (height - 72) // (len(rows) + 1)
        for index, row in enumerate([columns, *rows]):
            row_top = top + index * row_height
            if index < len(rows):
                horizontal(
                    left, left + len(columns) * cell_width, row_top + row_height - STROKE,
                    accent if index == 0 else RULE,
                )
            for column, value in enumerate(row):
                label(
                    value, left + column * cell_width + cell_width // 2, row_top + row_height // 2,
                    cell_width - 40, 60, accent if index == 0 else None,
                )

    elif kind in ("timeline", "process", "flow_cards", "journey"):
        items = graphic.get("items") or graphic.get("steps")
        key = "when" if (kind == "timeline" and not graphic.get("steps")) else "step"
        if kind in ("flow_cards", "journey") or (kind == "timeline" and "when" not in (items[0] if items and isinstance(items, list) and isinstance(items[0], dict) else {})):
            key = "when" if (items and isinstance(items, list) and isinstance(items[0], dict) and "when" in items[0]) else "tag" if (items and isinstance(items, list) and isinstance(items[0], dict) and "tag" in items[0]) else "step"
        if not isinstance(items, list) or not 2 <= len(items) <= 4 or any(
            not isinstance(item, dict) or not all(isinstance(item.get(field), str) for field in (key, "label"))
            for item in items
        ):
            raise ValueError(f"{kind} requires 2 to 4 items with {key} and label")
        
        style = graphic.get("style", "cards" if kind in ("flow_cards", "journey") or graphic.get("cards") else "classic")
        
        if style in ("cards", "card", "flow"):
            n = len(items)
            gap = 36
            card_w = (width - 48 - (n - 1) * gap) // n
            card_h = height - 60
            top_y = y + 30
            for i, item in enumerate(items):
                left = x + 24 + i * (card_w + gap)
                right = left + card_w
                bottom = top_y + card_h
                cx = (left + right) // 2
                
                is_last = (i == n - 1)
                is_accent = item.get("status") in ("accent", "highlight", "danger") or (is_last and graphic.get("highlight_last", False))
                
                card_fill = "#FFFCF8"
                card_border = accent if is_accent else RULE
                border_w = 6 if is_accent else 4
                draw.rounded_rectangle((left, top_y, right, bottom), radius=32, fill=card_fill, outline=card_border, width=border_w)
                
                when_text = item.get(key, f"Bước {i+1}")
                f_pill, _ = fit_text_font(when_text, renderer.font_title_path, 48, card_w - 60, min_size=34)
                bbox_p = draw.textbbox((0, 0), when_text, font=f_pill)
                pw = bbox_p[2] - bbox_p[0] + 46
                ph = bbox_p[3] - bbox_p[1] + 28
                py = top_y + 45
                pill_fill = accent if is_accent else TINT
                pill_text_col = "white" if is_accent else accent
                draw_pill((cx - pw // 2, py, cx + pw // 2, py + ph), fill=pill_fill, radius=ph // 2)
                draw.text((cx, py + ph // 2), when_text, font=f_pill, fill=pill_text_col, anchor="mm")
                
                label_text = item.get("label", "")
                label_y = py + ph + 80
                f_lbl, _ = fit_text_font(label_text, renderer.font_title_path, 72, card_w - 48, min_size=42)
                draw.text((cx, label_y), label_text, font=f_lbl, fill=accent if is_accent else ink, anchor="mm")
                
                detail_text = item.get("detail") or item.get("sub", "")
                if detail_text:
                    det_y = label_y + 80
                    f_det, _ = fit_text_font(detail_text, renderer.font_body_path, 48, card_w - 40, min_size=32)
                    draw.text((cx, det_y), detail_text, font=f_det, fill="#736E69", anchor="mm")
                
                if i < n - 1:
                    arr_x = right + gap // 2
                    arr_y = top_y + card_h // 2
                    draw.line((arr_x - 14, arr_y - 14, arr_x + 10, arr_y, arr_x - 14, arr_y + 14), fill=accent, width=7, joint="curve")
        elif kind == "process":
            cell_width = (width - 64) // len(items)
            centers = [x + 32 + cell_width * index + cell_width // 2 for index in range(len(items))]
            cy = y + height // 2
            for index, (cx, item) in enumerate(zip(centers, items)):
                node(cx, cy - 46, 112, 112, accent)
                label(item[key], cx, cy - 46, 96, 66, "white")
                label(item["label"], cx, cy + 116, cell_width - 32, 64)
                if index < len(items) - 1:
                    arrow = cx + cell_width // 2
                    ay = cy - 46
                    horizontal(arrow - 54, arrow + 54, ay, RULE)
                    draw.line((arrow + 26, ay - 28, arrow + 54, ay, arrow + 26, ay + 28), fill=ink, width=STROKE)
        else:
            # Elevated classic timeline: refined track + double ring nodes + pill badges
            cell_width = (width - 64) // len(items)
            centers = [x + 32 + cell_width * index + cell_width // 2 for index in range(len(items))]
            cy = y + height // 2
            
            draw_pill((centers[0], cy - 5, centers[-1], cy + 5), fill=TINT, radius=5)
            draw.line((centers[0], cy, centers[-1], cy), fill=ink, width=5)
            
            for index, (cx, item) in enumerate(zip(centers, items)):
                when_text = item.get(key, f"Mốc {index+1}")
                label_text = item.get("label", "")
                detail_text = item.get("detail", "")
                
                f_when, _ = fit_text_font(when_text, renderer.font_title_path, 64, cell_width - 40, min_size=40)
                bbox_w = draw.textbbox((0, 0), when_text, font=f_when)
                pw = bbox_w[2] - bbox_w[0] + 48
                ph = bbox_w[3] - bbox_w[1] + 28
                wy = cy - 130
                draw_pill((cx - pw // 2, wy - ph // 2, cx + pw // 2, wy + ph // 2), fill=TINT, radius=ph // 2)
                draw.text((cx, wy), when_text, font=f_when, fill=accent, anchor="mm")
                
                draw.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill="white", outline=accent, width=6)
                draw.ellipse((cx - 15, cy - 15, cx + 15, cy + 15), fill=accent)
                
                f_lbl, _ = fit_text_font(label_text, renderer.font_title_path, 64, cell_width - 32, min_size=38)
                draw.text((cx, cy + 95), label_text, font=f_lbl, fill=ink, anchor="mm")
                
                if detail_text:
                    f_det, _ = fit_text_font(detail_text, renderer.font_body_path, 44, cell_width - 32, min_size=30)
                    draw.text((cx, cy + 155), detail_text, font=f_det, fill="#736E69", anchor="mm")

    elif kind == "matrix":
        quadrants = graphic.get("quadrants")
        axes = graphic.get("axes")
        if not isinstance(quadrants, list) or len(quadrants) != 4 or not isinstance(axes, list) or len(axes) != 2 or any(
            not isinstance(value, str) for value in [*quadrants, *axes]
        ):
            raise ValueError("matrix requires four quadrant labels and two axis labels")
        left, right = x + 320, x + width - 80
        top, bottom = y + 42, y + height - 130
        cx, cy = (left + right) // 2, (top + bottom) // 2
        draw.rounded_rectangle((left, top, right, bottom), 24, outline=ink, width=STROKE)
        horizontal(left, right, cy, RULE)
        vertical(cx, top + STROKE, bottom - STROKE, RULE)
        for index, value in enumerate(quadrants):
            qx = (left + cx) // 2 if index % 2 == 0 else (cx + right) // 2
            qy = (top + cy) // 2 if index < 2 else (cy + bottom) // 2
            label(value, qx, qy, (right - left) // 2 - 56, 62)
        label(axes[0], cx, bottom + 72, right - left, 62, accent)
        label(axes[1], x + 144, cy, 272, 58, accent)

    elif kind == "annotated_image":
        path = Path(graphic["image"])
        if not path.is_absolute():
            path = CATALOG.parents[2] / path
        with Image.open(path) as source:
            preview = ImageOps.contain(ImageOps.exif_transpose(source).convert("RGB"), (width * 3 // 5, height - 40))
        left, top = x + 24, y + (height - preview.height) // 2
        image.paste(preview, (left, top))
        notes = graphic["notes"]
        if not 1 <= len(notes) <= 2:
            raise ValueError("annotated_image requires one or two notes")
        for i, note in enumerate(notes, 1):
            px, py = note["x"], note["y"]
            if not (0 <= px <= 1 and 0 <= py <= 1):
                raise ValueError("Annotation coordinates must be between 0 and 1")
            xx, yy = left + round(px * preview.width), top + round(py * preview.height)
            draw.ellipse((xx - 35, yy - 35, xx + 35, yy + 35), fill=accent, outline="white", width=4)
            label(i, xx, yy, 60, 45, "white")
            start = x + width * 2 // 3
            label(f"{i}. {note['label']}", start, y + height * i // (len(notes) + 1), x + width - start - 16, 58, anchor="lm")
    elif kind == "before_after":
        for index, key in enumerate(("before", "after")):
            left = x + index * width // 2
            label(graphic.get(f"{key}_label", ("Trước", "Sau")[index]), left + width // 4, y + 54, width // 2 - 100, 66, accent)
            panel = resolve_graphic(graphic[key])
            if panel.get("type") not in ("button", "badge", "chip", "tabs"):
                raise ValueError("before_after panels support button, badge, chip or tabs")
            draw_graphic(draw, panel, (left + 18, y + 110, width // 2 - 36, height - 110), renderer)
        vertical(x + width // 2, y + 90, y + height - 30, RULE)
    elif kind == "metric_trend":
        label(graphic["value"], x + width // 5, y + height // 2 - 65, width * 2 // 5 - 48, 146, accent)
        label(graphic["label"], x + width // 5, y + height // 2 + 70, width * 2 // 5 - 48, 59)
        draw_graphic(draw, {"type": "line_chart", "items": graphic["items"], "unit": graphic.get("unit", "")},
                     (x + width * 2 // 5, y, width * 3 // 5, height), renderer)

    elif kind in ("versus", "contrast_cards"):
        cx, cy = x + width // 2, y + height // 2
        left_data = graphic.get("left", {})
        right_data = graphic.get("right", {})
        if not isinstance(left_data, dict) or not isinstance(right_data, dict):
            raise ValueError(f"{kind} requires 'left' and 'right' objects")
        
        gap = 80
        card_w = (width - gap - 40) // 2
        card_h = height - 40
        top_y = y + 20
        bottom_y = top_y + card_h
        
        lx1 = x + 20
        lx2 = lx1 + card_w
        draw.rounded_rectangle((lx1, top_y, lx2, bottom_y), radius=32, fill="#FFFCF8", outline=RULE, width=4)
        
        rx1 = x + width - 20 - card_w
        rx2 = rx1 + card_w
        draw.rounded_rectangle((rx1, top_y, rx2, bottom_y), radius=32, fill="#FFFFFF", outline=accent, width=6)
        
        def render_versus_side(x1, x2, data, is_right):
            card_cx = (x1 + x2) // 2
            badge_text = data.get("badge", "Mới" if is_right else "Cũ")
            f_badge, _ = fit_text_font(badge_text, renderer.font_title_path, 46, card_w - 120, min_size=34)
            bbox = draw.textbbox((0, 0), badge_text, font=f_badge)
            bw = bbox[2] - bbox[0] + 46
            bh = bbox[3] - bbox[1] + 26
            by = top_y + 36
            draw_pill((card_cx - bw // 2, by, card_cx + bw // 2, by + bh), fill=accent if is_right else "#E8E2DD", radius=bh // 2)
            draw.text((card_cx, by + bh // 2), badge_text, font=f_badge, fill="white" if is_right else "#736E69", anchor="mm")
            
            title_text = data.get("title", "")
            f_title, _ = fit_text_font(title_text, renderer.font_title_path, 76, card_w - 60, min_size=46)
            ty = by + bh + 48
            draw.text((card_cx, ty), title_text, font=f_title, fill=accent if is_right else ink, anchor="mm")
            
            div_y = ty + 42
            draw.line((x1 + 40, div_y, x2 - 40, div_y), fill=accent if is_right else RULE, width=4 if is_right else 3)
            
            points = data.get("points", [])
            if isinstance(points, list):
                start_py = div_y + 50
                row_gap = min(110, (bottom_y - start_py - 20) // max(1, len(points)))
                for idx, pt in enumerate(points):
                    py = start_py + idx * row_gap
                    ix = x1 + 60
                    if is_right:
                        draw.ellipse((ix - 20, py - 20, ix + 20, py + 20), fill=accent)
                        draw.line((ix - 10, py, ix - 2, py + 8, ix + 10, py - 8), fill="white", width=5, joint="curve")
                    else:
                        draw.ellipse((ix - 20, py - 20, ix + 20, py + 20), fill="#D1C7BD")
                        draw.line((ix - 8, py - 8, ix + 8, py + 8), fill="white", width=5)
                        draw.line((ix - 8, py + 8, ix + 8, py - 8), fill="white", width=5)
                    
                    f_pt, _ = fit_text_font(pt, renderer.font_body_path, 56, card_w - 150, min_size=36)
                    draw.text((ix + 40, py), pt, font=f_pt, fill=ink, anchor="lm")
        
        render_versus_side(lx1, lx2, left_data, is_right=False)
        render_versus_side(rx1, rx2, right_data, is_right=True)
        
        vs_r = 54
        draw.ellipse((cx - vs_r, cy - vs_r, cx + vs_r, cy + vs_r), fill=ink, outline="white", width=8)
        f_vs, _ = fit_text_font("VS", renderer.font_title_path, 54, 80)
        draw.text((cx, cy), "VS", font=f_vs, fill="white", anchor="mm")

    elif kind in ("chat_dialogue", "chat"):
        messages = graphic.get("messages", [])
        if not isinstance(messages, list) or not 2 <= len(messages) <= 4 or any(
            not isinstance(m, dict) or not isinstance(m.get("text"), str) for m in messages
        ):
            raise ValueError(f"{kind} requires 2 to 4 messages with text")
        
        n = len(messages)
        row_h = (height - 30) // n
        
        for i, msg in enumerate(messages):
            side = msg.get("side", "left" if i % 2 == 0 else "right")
            sender = msg.get("sender", "Khách" if side == "left" else "Bạn")
            text = msg.get("text", "")
            
            row_top = y + 15 + i * row_h
            row_mid = row_top + row_h // 2
            
            f_txt, _ = fit_text_font(text, renderer.font_body_path, 54, width * 65 // 100, min_size=36)
            bbox_t = draw.textbbox((0, 0), text, font=f_txt)
            txt_w = bbox_t[2] - bbox_t[0]
            txt_h = bbox_t[3] - bbox_t[1]
            
            bw = max(240, min(width * 72 // 100, txt_w + 70))
            bh = max(100, txt_h + 54)
            avatar_r = 44
            
            if side == "left":
                av_cx = x + 70
                av_cy = row_mid
                draw.ellipse((av_cx - avatar_r, av_cy - avatar_r, av_cx + avatar_r, av_cy + avatar_r), fill=TINT, outline=RULE, width=3)
                ini = sender[:2].upper()
                f_ini, _ = fit_text_font(ini, renderer.font_title_path, 38, 60)
                draw.text((av_cx, av_cy), ini, font=f_ini, fill=accent, anchor="mm")
                
                bx1 = av_cx + avatar_r + 28
                by1 = row_mid - bh // 2 + 10
                bx2 = bx1 + bw
                by2 = by1 + bh
                draw.rounded_rectangle((bx1, by1, bx2, by2), radius=28, fill="#FFFFFF", outline=RULE, width=4)
                
                f_send, _ = fit_text_font(sender, renderer.font_title_path, 38, bw, min_size=28)
                draw.text((bx1 + 10, by1 - 24), sender, font=f_send, fill="#736E69", anchor="ls")
                draw.text(((bx1 + bx2) // 2, (by1 + by2) // 2), text, font=f_txt, fill=ink, anchor="mm")
            else:
                av_cx = x + width - 70
                av_cy = row_mid
                draw.ellipse((av_cx - avatar_r, av_cy - avatar_r, av_cx + avatar_r, av_cy + avatar_r), fill=accent, outline="white", width=3)
                ini = sender[:2].upper()
                f_ini, _ = fit_text_font(ini, renderer.font_title_path, 38, 60)
                draw.text((av_cx, av_cy), ini, font=f_ini, fill="white", anchor="mm")
                
                bx2 = av_cx - avatar_r - 28
                bx1 = bx2 - bw
                by1 = row_mid - bh // 2 + 10
                by2 = by1 + bh
                draw.rounded_rectangle((bx1, by1, bx2, by2), radius=28, fill=accent)
                
                f_send, _ = fit_text_font(sender, renderer.font_title_path, 38, bw, min_size=28)
                draw.text((bx2 - 10, by1 - 24), sender, font=f_send, fill="#736E69", anchor="rs")
                draw.text(((bx1 + bx2) // 2, (by1 + by2) // 2), text, font=f_txt, fill="white", anchor="mm")

    elif kind in ("code_terminal", "terminal", "prompt_box"):
        term_x1, term_y1 = x + 30, y + 10
        term_x2, term_y2 = x + width - 30, y + height - 10
        
        term_bg = (35, 31, 32)
        draw.rounded_rectangle((term_x1, term_y1, term_x2, term_y2), radius=32, fill=term_bg)
        
        header_h = 76
        draw.line((term_x1, term_y1 + header_h, term_x2, term_y1 + header_h), fill="#3E3836", width=3)
        
        btn_r = 13
        btn_y = term_y1 + header_h // 2
        draw.ellipse((term_x1 + 45 - btn_r, btn_y - btn_r, term_x1 + 45 + btn_r, btn_y + btn_r), fill="#FF5F56")
        draw.ellipse((term_x1 + 85 - btn_r, btn_y - btn_r, term_x1 + 85 + btn_r, btn_y + btn_r), fill="#FFBD2E")
        draw.ellipse((term_x1 + 125 - btn_r, btn_y - btn_r, term_x1 + 125 + btn_r, btn_y + btn_r), fill="#27C93F")
        
        title = graphic.get("title", "system_prompt.md")
        f_title, _ = fit_text_font(title, renderer.font_title_path, 42, 600)
        draw.text(((term_x1 + term_x2) // 2, btn_y), title, font=f_title, fill="#A89E96", anchor="mm")
        
        lines = graphic.get("lines", [])
        if not isinstance(lines, list) or not lines:
            lines = ["> AI Automation System initialized."]
        
        content_top = term_y1 + header_h + 40
        avail_h = term_y2 - content_top - 30
        line_spacing = min(96, avail_h // max(1, len(lines)))
        
        for i, line in enumerate(lines):
            ly = content_top + i * line_spacing + line_spacing // 2
            lx = term_x1 + 55
            if ":" in line:
                parts = line.split(":", 1)
                kw = parts[0] + ":"
                val = parts[1]
                f_kw, _ = fit_text_font(kw, renderer.font_title_path, 52, 480, min_size=36)
                draw.text((lx, ly), kw, font=f_kw, fill="#E07A5F", anchor="lm")
                bbox_k = draw.textbbox((lx, ly), kw, font=f_kw, anchor="lm")
                val_x = bbox_k[2] + 16
                f_val, _ = fit_text_font(val, renderer.font_body_path, 50, term_x2 - val_x - 40, min_size=34)
                draw.text((val_x, ly), val, font=f_val, fill="#F4ECE1", anchor="lm")
            else:
                f_line, _ = fit_text_font(line, renderer.font_body_path, 52, term_x2 - lx - 40, min_size=36)
                draw.text((lx, ly), line, font=f_line, fill="#F4ECE1", anchor="lm")
                
        last_y = content_top + len(lines) * line_spacing - 10
        draw.line((term_x1 + 55, last_y, term_x1 + 80, last_y), fill="#E07A5F", width=6)

    elif kind in ("bento_metrics", "stat_grid"):
        cards = graphic.get("cards", [])
        if not isinstance(cards, list) or not 2 <= len(cards) <= 3 or any(
            not isinstance(c, dict) or not any(k in c for k in ("number", "value")) for c in cards
        ):
            raise ValueError(f"{kind} requires 2 to 3 card objects with number or value")
        
        n = len(cards)
        gap = 36
        card_w = (width - 40 - (n - 1) * gap) // n
        card_h = height - 40
        top_y = y + 20
        bottom_y = top_y + card_h
        
        for i, card in enumerate(cards):
            cx1 = x + 20 + i * (card_w + gap)
            cx2 = cx1 + card_w
            center_x = (cx1 + cx2) // 2
            
            is_highlight = card.get("highlight", i == 0)
            draw.rounded_rectangle((cx1, top_y, cx2, bottom_y), radius=32, fill="#FFFCF8", outline=accent if is_highlight else RULE, width=5 if is_highlight else 4)
            
            badge = card.get("badge", "")
            if badge:
                f_bg, _ = fit_text_font(badge, renderer.font_title_path, 40, card_w - 80)
                bbox = draw.textbbox((0, 0), badge, font=f_bg)
                bw = bbox[2] - bbox[0] + 36
                bh = bbox[3] - bbox[1] + 20
                draw_pill((center_x - bw // 2, top_y + 35, center_x + bw // 2, top_y + 35 + bh), fill=accent if is_highlight else TINT, radius=bh // 2)
                draw.text((center_x, top_y + 35 + bh // 2), badge, font=f_bg, fill="white" if is_highlight else accent, anchor="mm")
                
            num = str(card.get("number", card.get("value", "0")))
            unit = str(card.get("unit", ""))
            disp = f"{num}{unit}"
            num_y = top_y + card_h // 2 - 10
            f_num, _ = fit_text_font(disp, renderer.font_title_path, 120, card_w - 50, min_size=60)
            draw.text((center_x, num_y), disp, font=f_num, fill=accent if is_highlight else ink, anchor="mm")
            
            lbl = str(card.get("label", ""))
            lbl_y = num_y + 105
            f_lbl, _ = fit_text_font(lbl, renderer.font_title_path, 54, card_w - 40, min_size=36)
            draw.text((center_x, lbl_y), lbl, font=f_lbl, fill=ink, anchor="mm")

    elif kind in ("notification_stack", "notifications"):
        notifs = graphic.get("notifications", [])
        if not isinstance(notifs, list) or not 2 <= len(notifs) <= 3 or any(
            not isinstance(n, dict) or not isinstance(n.get("title"), str) for n in notifs
        ):
            raise ValueError(f"{kind} requires 2 to 3 notification objects with title")
        
        n = len(notifs)
        card_w = width - 120
        card_h = min(160, (height - 30) // n)
        start_x = x + 60
        
        for i, notif in enumerate(notifs):
            top_y = y + 15 + i * (card_h + 20)
            bot_y = top_y + card_h
            
            draw.rounded_rectangle((start_x + 4, top_y + 4, start_x + card_w + 4, bot_y + 4), radius=28, fill="#E3D7CC")
            draw.rounded_rectangle((start_x, top_y, start_x + card_w, bot_y), radius=28, fill="#FFFFFF", outline=RULE, width=3)
            
            app_name = str(notif.get("app", "App"))
            time_text = str(notif.get("time", "Vừa xong"))
            title = str(notif.get("title", ""))
            detail = str(notif.get("detail", ""))
            
            icon_cx = start_x + 60
            icon_cy = top_y + 44
            draw.ellipse((icon_cx - 24, icon_cy - 24, icon_cx + 24, icon_cy + 24), fill=accent)
            draw.text((icon_cx, icon_cy), app_name[:1].upper(), font=ImageFont.truetype(renderer.font_title_path, 28), fill="white", anchor="mm")
            
            f_app, _ = fit_text_font(app_name, renderer.font_title_path, 42, 300)
            draw.text((icon_cx + 40, icon_cy), app_name, font=f_app, fill=ink, anchor="lm")
            
            f_time, _ = fit_text_font(time_text, renderer.font_body_path, 36, 200)
            draw.text((start_x + card_w - 40, icon_cy), time_text, font=f_time, fill="#736E69", anchor="rm")
            
            f_title, _ = fit_text_font(title, renderer.font_title_path, 48, card_w - 120, min_size=36)
            draw.text((start_x + 36, top_y + 88), title, font=f_title, fill=accent, anchor="lm")
            
            if detail:
                f_det, _ = fit_text_font(detail, renderer.font_body_path, 42, card_w - 120, min_size=32)
                draw.text((start_x + 36, top_y + 132), detail, font=f_det, fill="#4A4543", anchor="lm")

    elif kind in ("cycle", "flywheel"):
        steps = graphic.get("steps", [])
        if not isinstance(steps, list) or not 3 <= len(steps) <= 4 or any(not isinstance(s, str) for s in steps):
            raise ValueError(f"{kind} requires 3 or 4 step string labels")
        
        cx, cy = x + width // 2, y + height // 2
        center_text = str(graphic.get("center", "Bánh đà"))
        
        # Center core hub
        hub_r = 75
        draw.ellipse((cx - hub_r, cy - hub_r, cx + hub_r, cy + hub_r), fill=accent, outline="white", width=6)
        f_hub, _ = fit_text_font(center_text, renderer.font_title_path, 44, 120)
        draw.text((cx, cy), center_text, font=f_hub, fill="white", anchor="mm")
        
        # Positions for 4 or 3 steps
        node_w = min(460, width // 3)
        node_h = 100
        if len(steps) == 4:
            positions = [
                (cx, y + 65),                          # Top
                (x + width - node_w // 2 - 30, cy),    # Right
                (cx, y + height - 65),                 # Bottom
                (x + node_w // 2 + 30, cy)             # Left
            ]
        else: # 3 steps: triangle
            positions = [
                (cx, y + 65),
                (x + width - node_w // 2 - 50, y + height - 85),
                (x + node_w // 2 + 50, y + height - 85)
            ]
            
        for i, (step_text, (nx, ny)) in enumerate(zip(steps, positions)):
            # Step card
            draw.rounded_rectangle((nx - node_w // 2, ny - node_h // 2, nx + node_w // 2, ny + node_h // 2), radius=28, fill="#FFFCF8", outline=RULE, width=4)
            # Step number circle
            num_x = nx - node_w // 2 + 40
            draw.ellipse((num_x - 22, ny - 22, num_x + 22, ny + 22), fill=TINT)
            draw.text((num_x, ny), str(i + 1), font=ImageFont.truetype(renderer.font_title_path, 32), fill=accent, anchor="mm")
            # Step label
            f_step, _ = fit_text_font(step_text, renderer.font_title_path, 48, node_w - 110, min_size=32)
            draw.text((num_x + 36, ny), step_text, font=f_step, fill=ink, anchor="lm")

    elif kind in ("kanban_board", "pipeline"):
        cols = graphic.get("columns", [])
        if not isinstance(cols, list) or not 2 <= len(cols) <= 3:
            raise ValueError(f"{kind} requires 2 or 3 columns")
        
        n = len(cols)
        gap = 32
        col_w = (width - 40 - (n - 1) * gap) // n
        col_h = height - 40
        top_y = y + 20
        bottom_y = top_y + col_h
        
        for i, col in enumerate(cols):
            cx1 = x + 20 + i * (col_w + gap)
            cx2 = cx1 + col_w
            is_high = col.get("highlight", i == n - 1)
            
            draw.rounded_rectangle((cx1, top_y, cx2, bottom_y), radius=28, fill="#F5EFE6", outline=accent if is_high else RULE, width=4 if is_high else 2)
            
            col_name = str(col.get("name", f"Cột {i+1}"))
            count = col.get("count", len(col.get("cards", [])))
            
            hy = top_y + 40
            f_name, _ = fit_text_font(col_name, renderer.font_title_path, 48, col_w - 120, min_size=32)
            draw.text((cx1 + 30, hy), col_name, font=f_name, fill=accent if is_high else ink, anchor="lm")
            
            count_str = str(count)
            f_cnt, _ = fit_text_font(count_str, renderer.font_title_path, 36, 60)
            cw = 52
            draw.ellipse((cx2 - 30 - cw, hy - cw // 2, cx2 - 30, hy + cw // 2), fill=accent if is_high else TINT)
            draw.text((cx2 - 30 - cw // 2, hy), count_str, font=f_cnt, fill="white" if is_high else accent, anchor="mm")
            
            draw.line((cx1 + 25, top_y + 80, cx2 - 25, top_y + 80), fill=RULE, width=2)
            
            cards = col.get("cards", [])
            card_start_y = top_y + 105
            avail_card_h = bottom_y - card_start_y - 20
            c_len = max(1, len(cards))
            c_h = min(150, (avail_card_h - (c_len - 1) * 20) // c_len)
            
            for ci, card_text in enumerate(cards[:3]):
                cy1 = card_start_y + ci * (c_h + 20)
                cy2 = cy1 + c_h
                draw.rounded_rectangle((cx1 + 20, cy1, cx2 - 20, cy2), radius=20, fill="#FFFFFF", outline=RULE, width=2)
                dot_y = cy1 + c_h // 2
                draw.ellipse((cx1 + 42, dot_y - 8, cx1 + 58, dot_y + 8), fill=accent if is_high else "#A89E96")
                f_card, _ = fit_text_font(str(card_text), renderer.font_body_path, 46, col_w - 110, min_size=30)
                draw.text((cx1 + 75, dot_y), str(card_text), font=f_card, fill=ink, anchor="lm")

    elif kind == "iceberg":
        tip = graphic.get("tip", {})
        deep = graphic.get("deep", {})
        top_y = y + 20
        bottom_y = y + height - 20
        waterline_y = y + int(height * 0.38)
        
        draw.rounded_rectangle((x + 20, top_y, x + width - 20, bottom_y), radius=32, fill="#FFFCF8", outline=RULE, width=4)
        
        water_y = waterline_y
        for wx in range(x + 40, x + width - 40, 36):
            draw.line((wx, water_y, wx + 20, water_y), fill="#4A7C94", width=4)
        
        wl_text = "MẶT NƯỚC (NHẬN THỨC BỀ NỔI)"
        f_wl, _ = fit_text_font(wl_text, renderer.font_title_path, 38, 500)
        bbox_wl = draw.textbbox((0, 0), wl_text, font=f_wl)
        wlw = bbox_wl[2] - bbox_wl[0] + 40
        wlh = bbox_wl[3] - bbox_wl[1] + 18
        draw_pill((x + width // 2 - wlw // 2, water_y - wlh // 2, x + width // 2 + wlw // 2, water_y + wlh // 2), fill="#E6F2F7", outline="#4A7C94", width=2, radius=wlh // 2)
        draw.text((x + width // 2, water_y), wl_text, font=f_wl, fill="#235A72", anchor="mm")
        
        tip_title = tip.get("title", "Phần nổi (10%)")
        tip_sub = tip.get("subtitle", "Những gì người khác nhìn thấy")
        f_tt, _ = fit_text_font(tip_title, renderer.font_title_path, 54, width - 120, min_size=38)
        draw.text((x + 60, top_y + 40), tip_title, font=f_tt, fill=ink, anchor="lm")
        f_ts, _ = fit_text_font(tip_sub, renderer.font_body_path, 42, width - 120, min_size=30)
        draw.text((x + 60, top_y + 92), tip_sub, font=f_ts, fill="#736E69", anchor="lm")
        
        tip_pts = tip.get("points", [])
        if tip_pts:
            pts_str = "  •  ".join(tip_pts[:3])
            f_pts, _ = fit_text_font(pts_str, renderer.font_body_path, 46, width - 120, min_size=32)
            draw.text((x + 60, top_y + 150), pts_str, font=f_pts, fill=ink, anchor="lm")
            
        draw.rounded_rectangle((x + 24, water_y + 24, x + width - 24, bottom_y - 4), radius=28, fill="#EFE8DD")
        
        deep_title = deep.get("title", "Phần chìm (90%)")
        deep_sub = deep.get("subtitle", "Hệ thống vận hành thực sự bên dưới")
        f_dt, _ = fit_text_font(deep_title, renderer.font_title_path, 64, width - 120, min_size=42)
        draw.text((x + 60, water_y + 60), deep_title, font=f_dt, fill=accent, anchor="lm")
        f_ds, _ = fit_text_font(deep_sub, renderer.font_body_path, 44, width - 120, min_size=32)
        draw.text((x + 60, water_y + 115), deep_sub, font=f_ds, fill="#736E69", anchor="lm")
        
        deep_pts = deep.get("points", [])
        start_dy = water_y + 165
        avail_dy = bottom_y - start_dy - 20
        d_gap = min(80, avail_dy // max(1, len(deep_pts)))
        for di, pt in enumerate(deep_pts[:4]):
            py = start_dy + di * d_gap
            ix = x + 70
            draw.ellipse((ix - 16, py - 16, ix + 16, py + 16), fill=accent)
            draw.line((ix - 8, py, ix - 2, py + 6, ix + 8, py - 6), fill="white", width=4, joint="curve")
            f_pt, _ = fit_text_font(str(pt), renderer.font_title_path, 50, width - 200, min_size=34)
            draw.text((ix + 35, py), str(pt), font=f_pt, fill=ink, anchor="lm")

    elif kind in ("myth_truth", "myth_fact"):
        myth = graphic.get("myth", {})
        truth = graphic.get("truth", {})
        card_h = (height - 60) // 2
        top1 = y + 15
        top2 = top1 + card_h + 30
        
        draw.rounded_rectangle((x + 20, top1, x + width - 20, top1 + card_h), radius=28, fill="#FFFAF8", outline="#D9534F", width=4)
        myth_lbl = myth.get("label", "❌ LẦM TƯỞNG THƯỜNG GẶP")
        f_ml, _ = fit_text_font(myth_lbl, renderer.font_title_path, 44, 600)
        bbox_m = draw.textbbox((0, 0), myth_lbl, font=f_ml)
        mw, mh = bbox_m[2] - bbox_m[0] + 40, bbox_m[3] - bbox_m[1] + 24
        draw_pill((x + 50, top1 + 30, x + 50 + mw, top1 + 30 + mh), fill="#FBEAE5", outline="#D9534F", width=2, radius=mh // 2)
        draw.text((x + 50 + mw // 2, top1 + 30 + mh // 2), myth_lbl, font=f_ml, fill="#C0392B", anchor="mm")
        
        myth_txt = str(myth.get("text", ""))
        f_mt, _ = fit_text_font(myth_txt, renderer.font_title_path, 64, width - 140, min_size=38)
        draw.text((x + 50, top1 + card_h // 2 + 35), myth_txt, font=f_mt, fill=ink, anchor="lm")
        
        draw.rounded_rectangle((x + 20, top2, x + width - 20, top2 + card_h), radius=28, fill="#FFFFFF", outline=accent, width=6)
        truth_lbl = truth.get("label", "💡 SỰ THẬT THỰC CHIẾN")
        f_tl, _ = fit_text_font(truth_lbl, renderer.font_title_path, 44, 600)
        bbox_t = draw.textbbox((0, 0), truth_lbl, font=f_tl)
        tw, th = bbox_t[2] - bbox_t[0] + 40, bbox_t[3] - bbox_t[1] + 24
        draw_pill((x + 50, top2 + 30, x + 50 + tw, top2 + 30 + th), fill=accent, radius=th // 2)
        draw.text((x + 50 + tw // 2, top2 + 30 + th // 2), truth_lbl, font=f_tl, fill="white", anchor="mm")
        
        truth_txt = str(truth.get("text", ""))
        f_tt, _ = fit_text_font(truth_txt, renderer.font_title_path, 64, width - 140, min_size=38)
        draw.text((x + 50, top2 + card_h // 2 + 35), truth_txt, font=f_tt, fill=accent, anchor="lm")

    elif kind in ("checklist_progress", "checklist_card"):
        pct = graphic.get("progress", 75)
        title_lbl = str(graphic.get("label", "Tiến độ chuẩn hóa"))
        items = graphic.get("items", [])
        
        draw.rounded_rectangle((x + 20, y + 15, x + width - 20, y + height - 15), radius=32, fill="#FFFCF8", outline=RULE, width=4)
        
        f_tl, _ = fit_text_font(title_lbl, renderer.font_title_path, 54, width - 360, min_size=38)
        draw.text((x + 60, y + 60), title_lbl, font=f_tl, fill=ink, anchor="lm")
        
        pct_str = f"{pct}%"
        f_pct, _ = fit_text_font(pct_str, renderer.font_title_path, 64, 200)
        draw.text((x + width - 60, y + 60), pct_str, font=f_pct, fill=accent, anchor="rm")
        
        bar_x1 = x + 60
        bar_x2 = x + width - 60
        bar_y = y + 105
        bar_h = 24
        draw_pill((bar_x1, bar_y, bar_x2, bar_y + bar_h), fill=TINT, radius=bar_h // 2)
        fill_w = int((bar_x2 - bar_x1) * (pct / 100))
        if fill_w > 0:
            draw_pill((bar_x1, bar_y, bar_x1 + fill_w, bar_y + bar_h), fill=accent, radius=bar_h // 2)
            
        start_iy = y + 170
        avail_h = (y + height - 30) - start_iy
        row_h = min(110, avail_h // max(1, len(items)))
        
        for i, it in enumerate(items[:4]):
            iy = start_iy + i * row_h + row_h // 2
            is_done = it.get("done", True)
            it_txt = str(it.get("text", ""))
            
            cb_x = x + 80
            draw.rounded_rectangle((cb_x - 22, iy - 22, cb_x + 22, iy + 22), radius=10, fill=accent if is_done else None, outline=accent if is_done else RULE, width=3)
            if is_done:
                draw.line((cb_x - 10, iy, cb_x - 2, iy + 8, cb_x + 11, iy - 8), fill="white", width=5, joint="curve")
                
            f_it, _ = fit_text_font(it_txt, renderer.font_title_path if is_done else renderer.font_body_path, 54, width - 240, min_size=36)
            draw.text((cb_x + 45, iy), it_txt, font=f_it, fill=ink if is_done else "#736E69", anchor="lm")

    elif kind in ("receipt_bill", "time_receipt", "invoice"):
        header = str(graphic.get("header", "HÓA ĐƠN LÃNG PHÍ THỜI GIAN"))
        subtitle = str(graphic.get("subtitle", "Chi phí vận hành thủ công mỗi ngày"))
        items = graphic.get("items", [])
        total = graphic.get("total", {})
        
        card_w = min(1400, width - 80)
        card_x1 = x + (width - card_w) // 2
        card_x2 = card_x1 + card_w
        top_y = y + 15
        bottom_y = y + height - 15
        
        draw.rounded_rectangle((card_x1, top_y, card_x2, bottom_y), radius=28, fill="#FFFCF8", outline=RULE, width=4)
        
        cx = (card_x1 + card_x2) // 2
        f_hd, _ = fit_text_font(header, renderer.font_title_path, 56, card_w - 80, min_size=38)
        draw.text((cx, top_y + 50), header, font=f_hd, fill=ink, anchor="mm")
        
        f_sub, _ = fit_text_font(subtitle, renderer.font_body_path, 42, card_w - 80, min_size=30)
        draw.text((cx, top_y + 100), subtitle, font=f_sub, fill="#736E69", anchor="mm")
        
        div_y = top_y + 135
        for dx in range(card_x1 + 40, card_x2 - 40, 30):
            draw.line((dx, div_y, dx + 18, div_y), fill=RULE, width=3)
            
        start_iy = div_y + 45
        avail_h = bottom_y - start_iy - 140
        row_h = min(85, avail_h // max(1, len(items)))
        
        for i, it in enumerate(items[:4]):
            iy = start_iy + i * row_h + row_h // 2
            lbl = str(it.get("label", ""))
            cost = str(it.get("cost", ""))
            f_lbl, _ = fit_text_font(lbl, renderer.font_body_path, 48, card_w * 65 // 100, min_size=32)
            draw.text((card_x1 + 50, iy), lbl, font=f_lbl, fill=ink, anchor="lm")
            f_c, _ = fit_text_font(cost, renderer.font_title_path, 50, card_w * 25 // 100, min_size=34)
            draw.text((card_x2 - 50, iy), cost, font=f_c, fill=ink, anchor="rm")
            
        tot_y = bottom_y - 75
        draw.line((card_x1 + 40, tot_y - 45, card_x2 - 40, tot_y - 45), fill=RULE, width=3)
        draw.line((card_x1 + 40, tot_y - 37, card_x2 - 40, tot_y - 37), fill=RULE, width=3)
        
        tot_lbl = str(total.get("label", "TỔNG THỜI GIAN LÃNG PHÍ"))
        tot_val = str(total.get("value", "7.0 GIỜ / NGÀY"))
        f_tl, _ = fit_text_font(tot_lbl, renderer.font_title_path, 48, card_w * 55 // 100, min_size=32)
        draw.text((card_x1 + 50, tot_y), tot_lbl, font=f_tl, fill=ink, anchor="lm")
        f_tv, _ = fit_text_font(tot_val, renderer.font_title_path, 64, card_w * 40 // 100, min_size=40)
        draw.text((card_x2 - 50, tot_y), tot_val, font=f_tv, fill=accent, anchor="rm")

    elif kind in ("decision_tree", "flowchart_tree"):
        question = str(graphic.get("question", "Tình trạng hiện tại của bạn?"))
        branches = graphic.get("branches", [])
        if not isinstance(branches, list) or not 2 <= len(branches) <= 3:
            raise ValueError(f"{kind} requires 2 or 3 branches")
            
        cx = x + width // 2
        q_w = min(1300, width - 120)
        q_h = 110
        qy1 = y + 25
        qy2 = qy1 + q_h
        draw.rounded_rectangle((cx - q_w // 2, qy1, cx + q_w // 2, qy2), radius=28, fill=ink)
        f_q, _ = fit_text_font(question, renderer.font_title_path, 52, q_w - 60, min_size=36)
        draw.text((cx, (qy1 + qy2) // 2), question, font=f_q, fill="white", anchor="mm")
        
        stem_bot = qy2 + 50
        draw.line((cx, qy2, cx, stem_bot), fill=RULE, width=6)
        
        n = len(branches)
        gap = 40
        card_w = (width - 40 - (n - 1) * gap) // n
        card_top = stem_bot + 40
        card_h = (y + height - 20) - card_top
        
        centers_x = []
        for i in range(n):
            bx1 = x + 20 + i * (card_w + gap)
            bx2 = bx1 + card_w
            centers_x.append((bx1 + bx2) // 2)
            
        draw.line((centers_x[0], stem_bot, centers_x[-1], stem_bot), fill=RULE, width=6)
        
        for i, (bcx, b) in enumerate(zip(centers_x, branches)):
            bx1 = bcx - card_w // 2
            bx2 = bcx + card_w // 2
            draw.line((bcx, stem_bot, bcx, card_top), fill=RULE, width=6)
            
            is_high = b.get("highlight", i == n - 1)
            draw.rounded_rectangle((bx1, card_top, bx2, card_top + card_h), radius=28, fill="#FFFCF8", outline=accent if is_high else RULE, width=5 if is_high else 3)
            
            cond = str(b.get("condition", ""))
            f_c, _ = fit_text_font(cond, renderer.font_title_path, 44, card_w - 60, min_size=32)
            bbox_c = draw.textbbox((0, 0), cond, font=f_c)
            cw = bbox_c[2] - bbox_c[0] + 36
            ch = bbox_c[3] - bbox_c[1] + 20
            c_py = card_top + 35
            draw_pill((bcx - cw // 2, c_py, bcx + cw // 2, c_py + ch), fill=accent if is_high else TINT, radius=ch // 2)
            draw.text((bcx, c_py + ch // 2), cond, font=f_c, fill="white" if is_high else accent, anchor="mm")
            
            act = str(b.get("action", ""))
            f_a, _ = fit_text_font(act, renderer.font_title_path, 56, card_w - 50, min_size=36)
            draw.text((bcx, card_top + card_h // 2 + 20), act, font=f_a, fill=accent if is_high else ink, anchor="mm")

    else:
        draw_component(draw, graphic, box, label, accent, ink, RULE, TINT)
