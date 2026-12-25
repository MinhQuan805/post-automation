"""Format 2 components for illustrating interfaces and information."""

from math import isfinite


def draw_component(draw, graphic, box, label, accent, ink, rule, tint):
    x, y, width, height = box
    cx, cy = x + width // 2, y + height // 2
    kind = graphic.get("type")

    def pill(bounds, fill=None, outline=None, radius=36):
        draw.rounded_rectangle(bounds, radius, fill=fill, outline=outline, width=6)

    def texts(field, minimum, maximum):
        values = graphic.get(field)
        if not isinstance(values, list) or not minimum <= len(values) <= maximum or any(
            not isinstance(value, str) or not value.strip() for value in values
        ):
            raise ValueError(f"{kind} requires {minimum} to {maximum} text values in {field}")
        return values

    def selected(count):
        index = graphic.get("selected", 0)
        if type(index) is not int or not 0 <= index < count:
            raise ValueError(f"{kind} selected must be a valid item index")
        return index

    if kind in ("checkbox", "radio", "toggle", "list", "accordion", "dropdown", "menu"):
        items = texts("items", 1, 4)
        active = selected(len(items))
        checked = graphic.get("checked", [active])
        if kind == "checkbox" and (
            not isinstance(checked, list) or any(type(index) is not int or not 0 <= index < len(items) for index in checked)
        ):
            raise ValueError("checkbox checked must contain valid item indices")
        left, right = cx - 560, cx + 560
        # Use the whole allocated graphic zone.  Short checklists otherwise
        # collapse into a tiny cluster and leave an accidental visual void.
        if len(items) == 1:
            row_height = 126
        else:
            row_height = max(126, min(220, (height - 120) // (len(items) - 1)))
        for index, text in enumerate(items):
            yy = cy + (2 * index - len(items) + 1) * row_height // 2
            if kind == "checkbox":
                on = index in checked
                pill((left, yy - 34, left + 68, yy + 34), accent if on else None, accent if on else rule, 15)
                if on:
                    draw.line((left + 16, yy, left + 29, yy + 14, left + 54, yy - 15), fill="white", width=8, joint="curve")
            elif kind == "radio":
                draw.ellipse((left, yy - 34, left + 68, yy + 34), outline=accent if index == active else rule, width=6)
                if index == active:
                    draw.ellipse((left + 17, yy - 17, left + 51, yy + 17), fill=accent)
            elif kind == "toggle":
                on = index == active
                pill((right - 116, yy - 32, right, yy + 32), accent if on else tint)
                dot = right - (32 if on else 84)
                draw.ellipse((dot - 22, yy - 22, dot + 22, yy + 22), fill="white")
            elif kind in ("dropdown", "menu") and index == active:
                pill((left - 20, yy - 50, right, yy + 50), tint, radius=20)
            elif kind in ("list", "accordion"):
                draw.line((left, yy + 59, right, yy + 59), fill=rule, width=4)
            if kind == "accordion":
                draw.line((right - 50, yy, right - 12, yy), fill=accent, width=6)
                if index != active:
                    draw.line((right - 31, yy - 19, right - 31, yy + 19), fill=accent, width=6)
            if kind == "dropdown" and index == active:
                draw.line((right - 66, yy - 9, right - 46, yy + 12, right - 26, yy - 9), fill=accent, width=6)
            inset = 102 if kind in ("checkbox", "radio") else 12
            label(text, left + inset, yy, right - left - inset - 140, 64, anchor="lm")

    elif kind in ("button", "badge", "chip", "tabs", "segmented_control", "pagination", "breadcrumb", "stepper", "navbar"):
        items = texts("items", 1, 4)
        active = selected(len(items))
        cell = min(440, (width - 64) // len(items))
        left = cx - cell * len(items) // 2
        if kind == "segmented_control":
            pill((left, cy - 64, left + cell * len(items), cy + 64), tint)
        for index, text in enumerate(items):
            xx = left + cell * index + cell // 2
            current = index == active
            color = accent if current else ink
            if kind in ("button", "badge", "chip", "segmented_control", "pagination"):
                filled = current and kind in ("button", "segmented_control", "pagination")
                half_height = 42 if kind in ("badge", "chip") else 60
                if kind != "segmented_control" or current:
                    pill(
                        (xx - cell // 2 + 14, cy - half_height, xx + cell // 2 - 14, cy + half_height),
                        accent if filled else tint if kind == "badge" else None,
                        None if filled or kind == "badge" else rule,
                    )
                color = "white" if filled else color
            elif kind == "tabs":
                yy = cy + 65
                draw.line((xx - cell // 2, yy, xx + cell // 2, yy), fill=accent if current else rule, width=10 if current else 4)
            elif kind == "navbar" and current:
                pill((xx - cell // 2 + 14, cy - 64, xx + cell // 2 - 14, cy + 64), tint)
            elif kind == "breadcrumb" and index + 1 < len(items):
                edge = xx + cell // 2
                draw.line((edge - 10, cy - 18, edge + 8, cy, edge - 10, cy + 18), fill=rule, width=6)
            elif kind == "stepper":
                pill((xx - 37, cy - 124, xx + 37, cy - 50), accent if current else tint)
                label(index + 1, xx, cy - 87, 65, 48, "white" if current else ink)
                if index + 1 < len(items):
                    draw.line((xx + 62, cy - 87, xx + cell - 62, cy - 87), fill=rule, width=6)
            label(text, xx, cy, cell - 74, 58, color)

    elif kind in ("input", "search", "textarea", "file_upload", "password"):
        title = graphic.get("label")
        value = graphic.get("value")
        if not isinstance(title, str) or not isinstance(value, str):
            raise ValueError(f"{kind} requires label and value")
        left, right = cx - 620, cx + 620
        bottom = cy + (208 if kind == "textarea" else 80)
        label(title, left, cy - 142, 1200, 62, accent, "lm")
        pill((left, cy - 80, right, bottom), outline=rule)
        inset = 44
        if kind == "search":
            draw.ellipse((left + 44, cy - 29, left + 92, cy + 19), outline=accent, width=7)
            draw.line((left + 84, cy + 11, left + 109, cy + 36), fill=accent, width=7)
            inset = 144
        label(value, left + inset, cy, right - left - inset - 40, 60, anchor="lm")

    elif kind in ("slider", "progress", "rating"):
        value = graphic.get("value")
        if type(value) not in (int, float) or not isfinite(value) or not 0 <= value <= 100:
            raise ValueError(f"{kind} value must be between 0 and 100")
        left, right = cx - 580, cx + 580
        label(graphic.get("label", "Tiến độ"), cx, cy - 143, 1200, 68)
        if kind == "rating":
            for index in range(5):
                xx = cx + (index - 2) * 124
                diamond = [(xx, cy - 44), (xx + 44, cy), (xx, cy + 44), (xx - 44, cy)]
                draw.polygon(diamond, fill=accent if (index + 1) * 20 <= value else tint)
            label(f"{value / 20:g}/5", cx, cy + 128, 540, 68, accent)
        else:
            end = left + (right - left) * value / 100
            pill((left, cy - 22, right, cy + 22), tint)
            if end > left:
                pill((left, cy - 22, end, cy + 22), accent)
            if kind == "slider":
                draw.ellipse((end - 40, cy - 40, end + 40, cy + 40), fill="white", outline=accent, width=8)
            label(f"{value:g}%", cx, cy + 128, 540, 68, accent)

    elif kind in ("alert", "toast", "tooltip", "dialog", "empty_state", "kpi", "quote", "card", "avatar"):
        title, detail = graphic.get("title"), graphic.get("detail")
        if not isinstance(title, str) or not isinstance(detail, str):
            raise ValueError(f"{kind} requires title and detail")
        if kind == "alert":
            left = cx - 610
            draw.line((left, cy - 100, left, cy + 100), fill=accent, width=10)
            label(title, left + 42, cy - 52, 1140, 76, accent, "lm")
            label(detail, left + 42, cy + 53, 1140, 60, anchor="lm")
        elif kind in ("toast", "tooltip"):
            pill((cx - 590, cy - 120, cx + 590, cy + 120), tint if kind == "tooltip" else None, rule)
            if kind == "tooltip":
                draw.polygon(((cx - 28, cy + 118), (cx + 28, cy + 118), (cx, cy + 157)), fill=tint)
            label(title, cx, cy - 48, 1080, 72, accent)
            label(detail, cx, cy + 51, 1080, 58)
        elif kind == "avatar":
            initials = graphic.get("initials", title[:2].upper())
            draw.ellipse((cx - 89, cy - 202, cx + 89, cy - 24), fill=tint)
            label(initials, cx, cy - 113, 146, 72, accent)
            label(title, cx, cy + 61, 1420, 76, accent)
            label(detail, cx, cy + 162, 1420, 60)
        else:
            if kind in ("card", "dialog"):
                pill((cx - 660, cy - 176, cx + 660, cy + 186), outline=rule)
            if kind == "quote":
                label("“", cx, cy - 167, 250, 128, accent)
            if kind == "empty_state":
                pill((cx - 51, cy - 245, cx + 51, cy - 143), outline=rule, radius=22)
                draw.line((cx - 26, cy - 194, cx + 26, cy - 194), fill=accent, width=6)
            label(title, cx, cy - 47, 1420, 150 if kind == "kpi" else 88, accent)
            label(detail, cx, cy + 93, 1420, 62)

    elif kind in ("line_chart", "donut_chart", "funnel"):
        items = graphic.get("items")
        if not isinstance(items, list) or not 2 <= len(items) <= 5 or any(
            not isinstance(item, dict) or not isinstance(item.get("label"), str)
            or type(item.get("value")) not in (int, float) or not isfinite(item["value"])
            or item["value"] < 0 for item in items
        ):
            raise ValueError(f"{kind} requires 2 to 5 labeled, nonnegative values")
        values = [item["value"] for item in items]
        maximum = max(values) or 1
        unit = graphic.get("unit", "")
        if kind == "line_chart":
            left, right = x + 160, x + width - 160
            top, bottom = y + 110, y + height - 116
            draw.line((left - 68, bottom, right + 68, bottom), fill=rule, width=5)
            points = [
                (left + (right - left) * index // (len(items) - 1), bottom - round((bottom - top) * (value / maximum)))
                for index, value in enumerate(values)
            ]
            draw.line(points, fill=accent, width=10, joint="curve")
            for (xx, yy), item in zip(points, items):
                draw.ellipse((xx - 15, yy - 15, xx + 15, yy + 15), fill=accent)
                label(f"{item['value']:g}{unit}", xx, yy - 54, 250, 54, accent)
                label(item["label"], xx, bottom + 65, min(280, (right - left) // (len(items) - 1) - 20), 56)
        elif kind == "donut_chart":
            total = sum(values)
            if not total or not isfinite(total):
                raise ValueError("donut_chart requires a finite, positive total")
            colors = (accent, "#746E57", "#52706E", "#B0804D", "#746578")
            ring = (cx - 622, cy - 230, cx - 162, cy + 230)
            start = -90
            row = 94
            for index, (item, color) in enumerate(zip(items, colors)):
                end = start + 360 * (item["value"] / total)
                if end > start:
                    draw.arc(ring, start, end, fill=color, width=65)
                start = end
                yy = cy + (2 * index - len(items) + 1) * row // 2
                draw.ellipse((cx - 58, yy - 14, cx - 30, yy + 14), fill=color)
                label(item["label"], cx, yy, 560, 54, anchor="lm")
                label(f"{item['value']:g}{unit}", cx + 700, yy, 125, 54, anchor="rm")
        else:
            if values != sorted(values, reverse=True):
                raise ValueError("funnel values must be in descending order")
            row = min(116, (height - 70) // len(items))
            for index, item in enumerate(items):
                yy = cy + (2 * index - len(items) + 1) * row // 2
                band = round(740 * (item["value"] / maximum))
                if band:
                    pill((cx - band // 2, yy - 26, cx + band // 2, yy + 26), accent, radius=min(24, band // 2))
                label(item["label"], cx - 405, yy, 385, 54, anchor="rm")
                label(f"{item['value']:g}{unit}", cx + 420, yy, 345, 54, anchor="lm")

    elif kind in ("spinner", "skeleton", "separator"):
        title = graphic.get("label")
        if not isinstance(title, str):
            raise ValueError(f"{kind} requires label")
        if kind == "spinner":
            ring = (cx - 72, cy - 152, cx + 72, cy - 8)
            draw.ellipse(ring, outline=tint, width=18)
            draw.arc(ring, -90, 188, fill=accent, width=18)
            label(title, cx, cy + 92, 1200, 64)
        elif kind == "skeleton":
            label(title, cx, cy - 176, 1200, 64)
            left = cx - 500
            for index, length in enumerate((1000, 820, 580)):
                yy = cy - 72 + index * 86
                pill((left, yy, left + length, yy + 42), tint)
        else:
            draw.line((cx - 630, cy, cx - 310, cy), fill=rule, width=6)
            draw.line((cx + 310, cy, cx + 630, cy), fill=rule, width=6)
            label(title, cx, cy, 570, 64, accent)

    elif kind in ("carousel", "gallery"):
        items = texts("items", 2, 4)
        active = selected(len(items))
        cell = min(420, (width - 64) // len(items))
        for index, text in enumerate(items):
            xx = cx + (2 * index - len(items) + 1) * cell // 2
            half = cell // 2 - 20
            color = accent if index == active else rule
            pill((xx - half, cy - 192, xx + half, cy + 48), outline=color, radius=24)
            draw.ellipse((xx - 64, cy - 144, xx - 22, cy - 102), fill=color)
            draw.line((xx - 96, cy - 3, xx - 26, cy - 70, xx + 12, cy - 38, xx + 54, cy - 92, xx + 98, cy - 42),
                      fill=color, width=7, joint="curve")
            label(text, xx, cy + 113, cell - 56, 54)
            if kind == "carousel":
                dot = cx + (2 * index - len(items) + 1) * 26
                draw.ellipse((dot - 10, cy + 188, dot + 10, cy + 208), fill=color)

    else:
        raise ValueError(f"Unknown graphic type: {kind}")
