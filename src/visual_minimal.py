# -*- coding: utf-8 -*-
"""
Apple & shadcn-inspired Minimalist Visual Design System for Minh Kwan (@minhkwan).
30 Graphic-First Components: Clean, neat, whitespace-rich, subtle elevation, crisp 2px borders.
Retains exact brand palette: Warm cream #F4ECE1, Terracotta #A53F29, Charcoal #1C1917.
"""

import math
from PIL import ImageFont

# Design tokens inspired by shadcn/ui & Apple Human Interface Guidelines:
SURFACE = "#FFFFFF"         # Pure clean white surface for cards
SURFACE_MUTED = "#F6EFE7"   # shadcn-like muted background (bg-muted)
SURFACE_CARD = "#FFFCFA"    # Soft off-white card face
SHADOW_SOFT = "#E2D4C7"     # Subtle Apple-style elevation shadow
BORDER_SUBTLE = "#D8CAB9"   # Crisp shadcn 2px border
BORDER_ACTIVE = "#A53F29"   # 3px accent border for active / highlight
TINT_ACCENT = "#F7ECE3"     # Soft accent tint for badges (bg-accent/15)
TINT_MUTED = "#EFE4D8"      # Soft neutral tint for secondary badges
DARK_SURFACE = (30, 27, 26) # macOS dark window surface (#1E1B1A)
GREEN_ACCENT = "#2E7D32"    # Subtle success indicator
RED_ACCENT = "#C0392B"      # Subtle error indicator

def fit_font(draw, text, font_path, target_size, max_w, min_size=28):
    text = str(text)
    for s in range(target_size, min_size - 1, -2):
        f = ImageFont.truetype(font_path, s)
        bbox = draw.textbbox((0, 0), text, font=f)
        if (bbox[2] - bbox[0]) <= max_w:
            return f, s
    return ImageFont.truetype(font_path, min_size), min_size

def draw_apple_card(draw, bounds, is_active=False, radius=28, fill=SURFACE, with_shadow=True):
    """Renders a shadcn/Apple styled elevated card with subtle diffused shadow."""
    x1, y1, x2, y2 = bounds
    if with_shadow:
        draw.rounded_rectangle((x1 + 1, y1 + 5, x2 + 1, y2 + 5), radius=radius, fill=SHADOW_SOFT)
        draw.rounded_rectangle((x1, y1 + 2, x2, y2 + 2), radius=radius, fill="#DDD0C2")
    draw.rounded_rectangle((x1, y1, x2, y2), radius=radius, fill=fill, outline=BORDER_ACTIVE if is_active else BORDER_SUBTLE, width=3 if is_active else 2)

def draw_apple_badge(draw, text, cx, cy, is_active=False, font_path=None, accent_color=None, text_color=None):
    """Renders a shadcn pill badge with refined padding."""
    f, _ = fit_font(draw, text, font_path, 42, 280, min_size=30)
    bbox = draw.textbbox((0, 0), text, font=f)
    pw = bbox[2] - bbox[0] + 42
    ph = bbox[3] - bbox[1] + 20
    b_fill = accent_color if is_active else TINT_ACCENT
    draw.rounded_rectangle((cx - pw // 2, cy - ph // 2, cx + pw // 2, cy + ph // 2), radius=ph // 2, fill=b_fill)
    draw.text((cx, cy), text, font=f, fill="white" if is_active else (accent_color or "#A53F29"), anchor="mm")
    return pw, ph

def draw_minimal_component(draw, graphic, box, renderer):
    x, y, width, height = box
    cx, cy = x + width // 2, y + height // 2
    accent = renderer.accent_color
    ink = renderer.text_dark
    font_title = renderer.font_title_path
    font_body = renderer.font_body_path
    kind = graphic.get("type")

    # =========================================================================
    # GROUP 1: FLOW & TIMELINES (Apple / shadcn Card Steps & Sleek Tracks)
    # =========================================================================

    # 1. TIMELINE CARDS: Elevated bento step cards with neat chevrons
    if kind == "timeline_cards":
        items = graphic.get("items", [{"when": "Ngày 1", "label": "Hỏi giá"}, {"when": "Ngày 2", "label": "Chờ đợi"}, {"when": "Ngày 3", "label": "Mất khách", "highlight": True}])
        n = len(items)
        gap = 40
        cw = (width - 48 - (n - 1) * gap) // n
        ch = min(400, height - 100)
        top = cy - ch // 2
        for i, item in enumerate(items):
            bx1 = x + 24 + i * (cw + gap)
            bx2 = bx1 + cw
            mid_x = (bx1 + bx2) // 2
            is_hi = item.get("highlight", i == n - 1)
            draw_apple_card(draw, (bx1, top, bx2, top + ch), is_active=is_hi, radius=26, fill=SURFACE)
            when = str(item.get("when", f"Mốc {i+1}"))
            draw_apple_badge(draw, when, mid_x, top + 52, is_active=is_hi, font_path=font_title, accent_color=accent)
            lbl = str(item.get("label", ""))
            f_l, _ = fit_font(draw, lbl, font_title, 64, cw - 48, min_size=36)
            draw.text((mid_x, top + ch // 2 + 35), lbl, font=f_l, fill=accent if is_hi else ink, anchor="mm")
            if i < n - 1:
                arr_x = bx2 + gap // 2
                draw.line((arr_x - 10, cy - 10, arr_x + 8, cy, arr_x - 10, cy + 10), fill=accent, width=5, joint="curve")

    # 2. TIMELINE DOTS: Minimalist Apple stepper with double-ring nodes
    elif kind == "timeline_dots":
        items = graphic.get("items", [{"when": "T1", "label": "Khởi đầu"}, {"when": "T2", "label": "Tăng tốc"}, {"when": "T3", "label": "Tự động"}])
        n = len(items)
        cell = (width - 120) // n
        centers = [x + 60 + cell * i + cell // 2 for i in range(n)]
        draw.rounded_rectangle((centers[0], cy - 4, centers[-1], cy + 4), radius=4, fill=SURFACE_MUTED)
        draw.line((centers[0], cy, centers[-1], cy), fill=BORDER_SUBTLE, width=4)
        for i, (dx, item) in enumerate(zip(centers, items)):
            when = str(item.get("when", ""))
            lbl = str(item.get("label", ""))
            draw_apple_badge(draw, when, dx, cy - 85, is_active=False, font_path=font_title, accent_color=accent)
            draw.ellipse((dx - 28, cy - 28, dx + 28, cy + 28), fill=SHADOW_SOFT)
            draw.ellipse((dx - 24, cy - 24, dx + 24, cy + 24), fill=SURFACE, outline=accent, width=4)
            draw.ellipse((dx - 11, cy - 11, dx + 11, cy + 11), fill=accent)
            f_l, _ = fit_font(draw, lbl, font_title, 56, cell - 30, min_size=34)
            draw.text((dx, cy + 78), lbl, font=f_l, fill=ink, anchor="mm")

    # 3. STEP FLOW: Geometric circle badges connected by delicate dashes
    elif kind == "step_flow":
        steps = graphic.get("steps", ["Thu thập", "Phân loại", "Chốt đơn"])
        n = len(steps)
        gap = 48
        sw = (width - 80 - (n - 1) * gap) // n
        top = cy - 125
        for i, step in enumerate(steps):
            sx1 = x + 40 + i * (sw + gap)
            sx2 = sx1 + sw
            smid = (sx1 + sx2) // 2
            is_last = (i == n - 1)
            draw.ellipse((smid - 48, top + 2, smid + 48, top + 98), fill=SHADOW_SOFT)
            draw.ellipse((smid - 46, top, smid + 46, top + 92), fill=accent if is_last else SURFACE, outline=accent if is_last else BORDER_SUBTLE, width=3)
            f_num = ImageFont.truetype(font_title, 44)
            draw.text((smid, top + 46), f"0{i+1}", font=f_num, fill="white" if is_last else ink, anchor="mm")
            f_s, _ = fit_font(draw, str(step), font_title, 56, sw - 20, min_size=34)
            draw.text((smid, top + 155), str(step), font=f_s, fill=accent if is_last else ink, anchor="mm")
            if i < n - 1:
                ax = sx2 + gap // 2
                draw.line((ax - 16, top + 46, ax + 12, top + 46), fill=BORDER_SUBTLE, width=4)
                draw.line((ax + 2, top + 36, ax + 14, top + 46, ax + 2, top + 56), fill=accent, width=5, joint="curve")

    # 4. FLYWHEEL: Apple-clean circular loop with satellite cards on ellipse track
    elif kind in ("flywheel", "cycle"):
        steps = graphic.get("steps", ["Nội dung", "Khách hàng", "Hệ thống", "Doanh thu"])
        hub_lbl = str(graphic.get("center", "Bánh đà"))
        Rx, Ry = 350, 195
        draw.ellipse((cx - Rx, cy - Ry, cx + Rx, cy + Ry), outline=SURFACE_MUTED, width=12)
        draw.arc((cx - Rx, cy - Ry, cx + Rx, cy + Ry), 0, 360, fill=BORDER_SUBTLE, width=3)
        for mid_ang in [-45, 45, 135, 225]:
            rad = math.radians(mid_ang)
            ax = cx + int(Rx * math.cos(rad))
            ay = cy + int(Ry * math.sin(rad))
            tang_rad = math.radians(mid_ang + 90)
            dx = math.cos(tang_rad) * 12
            dy = math.sin(tang_rad) * 12
            nx = -math.sin(tang_rad) * 8
            ny = math.cos(tang_rad) * 8
            draw.polygon([(ax + dx, ay + dy), (ax - dx + nx, ay - dy + ny), (ax - dx - nx, ay - dy - ny)], fill=accent)
        draw.ellipse((cx - 72, cy - 69, cx + 72, cy + 75), fill=SHADOW_SOFT)
        draw.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=accent, outline=SURFACE, width=5)
        f_hub, _ = fit_font(draw, hub_lbl, font_title, 42, 120)
        draw.text((cx, cy), hub_lbl, font=f_hub, fill="white", anchor="mm")
        angles = [-90, 0, 90, 180]
        for st, ang in zip(steps[:4], angles):
            rad = math.radians(ang)
            px = cx + int(Rx * math.cos(rad))
            py = cy + int(Ry * math.sin(rad))
            f_st, _ = fit_font(draw, str(st), font_title, 48, 250, min_size=32)
            bw = draw.textbbox((0, 0), str(st), font=f_st)
            pw = bw[2] - bw[0] + 54
            ph = bw[3] - bw[1] + 28
            is_start = (ang == -90)
            draw_apple_card(draw, (px - pw // 2, py - ph // 2, px + pw // 2, py + ph // 2), is_active=is_start, radius=ph // 2, fill=SURFACE)
            draw.text((px, py), str(st), font=f_st, fill=accent if is_start else ink, anchor="mm")

    # 5. BRANCH SPLIT: 1 input splitting into 2 clean outcome cards
    elif kind == "branch_split":
        root = str(graphic.get("root", "100 Lead mới"))
        path_a = str(graphic.get("path_a", "Thủ công (Mất 80%)"))
        path_b = str(graphic.get("path_b", "Tự động (Chốt 3x)"))
        rx1, rw, rh = x + 50, 360, 110
        ry1 = cy - rh // 2
        draw_apple_card(draw, (rx1, ry1, rx1 + rw, ry1 + rh), is_active=False, radius=24, fill=ink)
        f_r, _ = fit_font(draw, root, font_title, 46, rw - 40)
        draw.text((rx1 + rw // 2, cy), root, font=f_r, fill="white", anchor="mm")
        fork_x = rx1 + rw + 70
        draw.line((rx1 + rw, cy, fork_x, cy), fill=BORDER_SUBTLE, width=4)
        draw.line((fork_x, cy, fork_x + 80, cy - 130), fill=BORDER_SUBTLE, width=4)
        draw.line((fork_x, cy, fork_x + 80, cy + 130), fill=accent, width=5)
        bx = fork_x + 90
        bw = width - (bx - x) - 50
        draw_apple_card(draw, (bx, cy - 185, bx + bw, cy - 75), is_active=False, radius=24, fill=SURFACE_MUTED)
        f_a, _ = fit_font(draw, path_a, font_title, 48, bw - 40)
        draw.text((bx + bw // 2, cy - 130), path_a, font=f_a, fill="#736E69", anchor="mm")
        draw_apple_card(draw, (bx, cy + 75, bx + bw, cy + 185), is_active=True, radius=24, fill=SURFACE)
        f_b, _ = fit_font(draw, path_b, font_title, 50, bw - 40)
        draw.text((bx + bw // 2, cy + 130), path_b, font=f_b, fill=accent, anchor="mm")

    # =========================================================================
    # GROUP 2: CONTRAST & BALANCE (Apple Bento Comparison & Minimalist Geometry)
    # =========================================================================

    # 6. VERSUS MINIMAL: 2 clean Bento cards with delicate icon badge and 1 keyword
    elif kind == "versus_minimal":
        left_lbl = str(graphic.get("left", "Làm tay"))
        right_lbl = str(graphic.get("right", "Hệ thống"))
        cw = (width - 120) // 2
        ch = min(440, height - 80)
        top = cy - ch // 2
        lx1 = x + 30
        draw_apple_card(draw, (lx1, top, lx1 + cw, top + ch), is_active=False, radius=30, fill=SURFACE)
        licx = lx1 + cw // 2
        draw.ellipse((licx - 44, top + 105, licx + 44, top + 193), fill="#FDF3F2")
        draw.line((licx - 18, top + 131, licx + 18, top + 167), fill="#C0392B", width=6)
        draw.line((licx + 18, top + 131, licx - 18, top + 167), fill="#C0392B", width=6)
        f_l, _ = fit_font(draw, left_lbl, font_title, 72, cw - 60)
        draw.text((licx, top + 295), left_lbl, font=f_l, fill=ink, anchor="mm")
        rx1 = x + width - 30 - cw
        draw_apple_card(draw, (rx1, top, rx1 + cw, top + ch), is_active=True, radius=30, fill=SURFACE)
        ricx = rx1 + cw // 2
        draw.ellipse((ricx - 44, top + 105, ricx + 44, top + 193), fill=accent)
        draw.line((ricx - 18, top + 148, ricx - 4, top + 162, ricx + 18, top + 134), fill="white", width=6, joint="curve")
        f_r, _ = fit_font(draw, right_lbl, font_title, 72, cw - 60)
        draw.text((ricx, top + 295), right_lbl, font=f_r, fill=accent, anchor="mm")
        draw.ellipse((cx - 44, cy - 42, cx + 44, cy + 46), fill=SHADOW_SOFT)
        draw.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), fill=ink, outline=SURFACE, width=5)
        draw.text((cx, cy), "VS", font=ImageFont.truetype(font_title, 38), fill="white", anchor="mm")

    # 7. BALANCE SCALE: Refined balance with sleek geometric fulcrum & pans
    elif kind == "balance_scale":
        left_lbl = str(graphic.get("left", "Chi phí"))
        right_lbl = str(graphic.get("right", "Giá trị"))
        fx, fy = cx, cy + 110
        draw.polygon([(fx, fy - 50), (fx - 46, fy + 45), (fx + 46, fy + 45)], fill=ink)
        draw.ellipse((fx - 12, fy - 62, fx + 12, fy - 38), fill=BORDER_SUBTLE)
        draw.line((cx - 450, cy - 35, cx + 450, cy + 35), fill=ink, width=8)
        lx, ly = cx - 410, cy - 32
        draw.line((lx, ly, lx - 60, ly + 95), fill=BORDER_SUBTLE, width=3)
        draw.line((lx, ly, lx + 60, ly + 95), fill=BORDER_SUBTLE, width=3)
        draw_apple_card(draw, (lx - 120, ly + 95, lx + 120, ly + 165), is_active=False, radius=18, fill=SURFACE)
        f_lp, _ = fit_font(draw, left_lbl, font_title, 46, 200)
        draw.text((lx, ly + 130), left_lbl, font=f_lp, fill=ink, anchor="mm")
        rx, ry = cx + 410, cy + 38
        draw.line((rx, ry, rx - 75, ry + 95), fill=accent, width=3)
        draw.line((rx, ry, rx + 75, ry + 95), fill=accent, width=3)
        draw_apple_card(draw, (rx - 135, ry + 95, rx + 135, ry + 175), is_active=True, radius=18, fill=SURFACE)
        f_rp, _ = fit_font(draw, right_lbl, font_title, 52, 230)
        draw.text((rx, ry + 135), right_lbl, font=f_rp, fill=accent, anchor="mm")

    # 8. PILL COMPARE: Apple Segmented Pill Comparison (Before vs After)
    elif kind == "pill_compare":
        before = str(graphic.get("before", "Làm tay tốn 3h"))
        after = str(graphic.get("after", "Tự động chạy 24/7"))
        pw, ph = min(1160, width - 80), 120
        px1 = cx - pw // 2
        px2 = cx + pw // 2
        draw_apple_card(draw, (px1, cy - 135, px2, cy - 15), is_active=False, radius=ph // 2, fill=SURFACE_MUTED)
        draw.ellipse((px1 + 30, cy - 105, px1 + 90, cy - 45), fill="#EFE3D8")
        draw.line((px1 + 46, cy - 89, px1 + 74, cy - 61), fill="#A89E96", width=5)
        draw.line((px1 + 74, cy - 89, px1 + 46, cy - 61), fill="#A89E96", width=5)
        f_bf, _ = fit_font(draw, before, font_title, 54, pw - 160)
        draw.text((px1 + 115, cy - 75), before, font=f_bf, fill=ink, anchor="lm")
        draw_apple_card(draw, (px1, cy + 25, px2, cy + 145), is_active=True, radius=ph // 2, fill=SURFACE)
        draw.ellipse((px1 + 30, cy + 55, px1 + 90, cy + 115), fill=accent)
        draw.line((px1 + 45, cy + 85, px1 + 56, cy + 96, px1 + 75, cy + 74), fill="white", width=5, joint="curve")
        f_af, _ = fit_font(draw, after, font_title, 56, pw - 160)
        draw.text((px1 + 115, cy + 85), after, font=f_af, fill=accent, anchor="lm")

    # 9. PRIORITY PYRAMID: 3 tiered rounded bento layers
    elif kind == "priority_pyramid":
        tiers = graphic.get("tiers", ["Hệ thống", "Đòn bẩy", "Thao tác"])
        th, gap = 120, 16
        widths = [560, 940, 1320]
        y_start = cy - 200
        for i, (tw, t_lbl) in enumerate(zip(widths, tiers[:3])):
            ty1 = y_start + i * (th + gap)
            tx1 = cx - tw // 2
            is_top = (i == 0)
            draw_apple_card(draw, (tx1, ty1, tx1 + tw, ty1 + th), is_active=is_top, radius=24, fill=accent if is_top else SURFACE)
            f_tier, _ = fit_font(draw, str(t_lbl), font_title, 56, tw - 60)
            draw.text((cx, ty1 + th // 2), str(t_lbl), font=f_tier, fill="white" if is_top else ink, anchor="mm")

    # 10. ICEBERG MINIMAL: Delicate waterline with clear 10% vs 90% distinction
    elif kind == "iceberg_minimal":
        top_lbl = str(graphic.get("top", "10% Kết quả thấy được"))
        deep_lbl = str(graphic.get("deep", "90% Hệ thống vận hành ngầm"))
        draw_apple_card(draw, (x + 35, y + 25, x + width - 35, y + height - 25), is_active=False, radius=30, fill=SURFACE)
        wy = cy - 25
        for wx in range(x + 55, x + width - 55, 36):
            draw.line((wx, wy, wx + 20, wy), fill="#5A889E", width=4)
        f_top, _ = fit_font(draw, top_lbl, font_title, 54, width - 150)
        draw.text((cx, cy - 110), top_lbl, font=f_top, fill=ink, anchor="mm")
        draw.rounded_rectangle((x + 40, wy + 15, x + width - 40, y + height - 30), radius=24, fill=SURFACE_MUTED)
        f_dp, _ = fit_font(draw, deep_lbl, font_title, 64, width - 150)
        draw.text((cx, wy + (y + height - 30 - wy) // 2), deep_lbl, font=f_dp, fill=accent, anchor="mm")

    # =========================================================================
    # GROUP 3: METRICS & GAUGES (Apple Watch / Dashboard Minimal Data)
    # =========================================================================

    # 11. STAT HIGHLIGHT: Apple Keynote giant metric hero
    elif kind == "stat_highlight":
        num = str(graphic.get("value", "3.5x"))
        lbl = str(graphic.get("label", "Tăng tỷ lệ chốt demo"))
        badge = str(graphic.get("badge", "TỰ ĐỘNG"))
        draw_apple_card(draw, (x + 45, y + 30, x + width - 45, y + height - 30), is_active=True, radius=32, fill=SURFACE)
        draw_apple_badge(draw, badge, cx, cy - 160, is_active=False, font_path=font_title, accent_color=accent)
        f_num, _ = fit_font(draw, num, font_title, 195, width - 160, min_size=90)
        draw.text((cx, cy + 12), num, font=f_num, fill=accent, anchor="mm")
        f_lbl, _ = fit_font(draw, lbl, font_title, 62, width - 160)
        draw.text((cx, cy + 152), lbl, font=f_lbl, fill=ink, anchor="mm")

    # 12. BENTO STAT DUO: 2 Apple-style Bento statistic tiles
    elif kind == "bento_stat_duo":
        left = graphic.get("left", {"value": "15h", "label": "Tiết kiệm/tuần"})
        right = graphic.get("right", {"value": "0đ", "label": "Phí nhân sự"})
        cw = (width - 80) // 2
        ch = min(440, height - 80)
        top = cy - ch // 2
        for bx1, data, is_hi in [(x + 25, left, True), (x + width - 25 - cw, right, False)]:
            draw_apple_card(draw, (bx1, top, bx1 + cw, top + ch), is_active=is_hi, radius=30, fill=SURFACE)
            mcx = bx1 + cw // 2
            val = str(data.get("value", ""))
            lbl = str(data.get("label", ""))
            f_v, _ = fit_font(draw, val, font_title, 140, cw - 60)
            draw.text((mcx, cy - 30), val, font=f_v, fill=accent if is_hi else ink, anchor="mm")
            f_l, _ = fit_font(draw, lbl, font_title, 54, cw - 50)
            draw.text((mcx, cy + 100), lbl, font=f_l, fill=ink, anchor="mm")

    # 13. SPEEDOMETER GAUGE: Apple Activity-style sleek circular gauge
    elif kind == "speedometer_gauge":
        score = int(graphic.get("score", 85))
        lbl = str(graphic.get("label", "Hiệu suất hệ thống"))
        gr = 210
        draw.arc((cx - gr, cy - gr + 40, cx + gr, cy + gr + 40), 180, 0, fill=SURFACE_MUTED, width=24)
        end_angle = 180 + int(180 * (min(100, max(0, score)) / 100))
        if end_angle > 180:
            draw.arc((cx - gr, cy - gr + 40, cx + gr, cy + gr + 40), 180, end_angle, fill=accent, width=24)
        rad = math.radians(end_angle)
        nx = cx + int((gr - 36) * math.cos(rad))
        ny = cy + 40 + int((gr - 36) * math.sin(rad))
        draw.line((cx, cy + 40, nx, ny), fill=ink, width=7)
        draw.ellipse((cx - 20, cy + 20, cx + 20, cy + 60), fill=ink)
        f_sc, _ = fit_font(draw, f"{score}%", font_title, 82, 300)
        draw.text((cx, cy + 115), f"{score}%", font=f_sc, fill=accent, anchor="mm")
        f_lb, _ = fit_font(draw, lbl, font_title, 54, width - 100)
        draw.text((cx, cy + 180), lbl, font=f_lb, fill=ink, anchor="mm")

    # 14. PROGRESS BAR: Clean iOS-style horizontal bar
    elif kind == "progress_bar":
        pct = int(graphic.get("value", 75))
        lbl = str(graphic.get("label", "Độ phủ tự động hóa"))
        pw, ph = min(1200, width - 80), 38
        px1 = cx - pw // 2
        px2 = cx + pw // 2
        f_lbl, _ = fit_font(draw, lbl, font_title, 56, pw - 200)
        draw.text((px1, cy - 65), lbl, font=f_lbl, fill=ink, anchor="lm")
        f_pct, _ = fit_font(draw, f"{pct}%", font_title, 68, 180)
        draw.text((px2, cy - 65), f"{pct}%", font=f_pct, fill=accent, anchor="rm")
        draw.rounded_rectangle((px1, cy + 10, px2, cy + 10 + ph), radius=ph // 2, fill=SURFACE_MUTED)
        fw = int(pw * (min(100, max(0, pct)) / 100))
        if fw > 0:
            draw.rounded_rectangle((px1, cy + 10, px1 + fw, cy + 10 + ph), radius=ph // 2, fill=accent)

    # 15. BAR COMPARISON: 2 clean comparison bars
    elif kind == "bar_comparison":
        bars = graphic.get("bars", [{"label": "Thủ công", "value": 25}, {"label": "Tự động", "value": 90, "highlight": True}])
        bh, spacing = 64, 150
        y_top = cy - (len(bars) * spacing) // 2 + 25
        max_bw = width - 480
        for i, b in enumerate(bars[:2]):
            by = y_top + i * spacing
            lbl = str(b.get("label", ""))
            val = int(b.get("value", 50))
            is_hi = b.get("highlight", i == 1)
            f_bl, _ = fit_font(draw, lbl, font_title, 54, 260)
            draw.text((x + 50, by + bh // 2), lbl, font=f_bl, fill=accent if is_hi else ink, anchor="lm")
            bx1 = x + 340
            bx2 = bx1 + max_bw
            draw.rounded_rectangle((bx1, by, bx2, by + bh), radius=bh // 2, fill=SURFACE_MUTED)
            fw = int(max_bw * (min(100, max(0, val)) / 100))
            if fw > 0:
                draw.rounded_rectangle((bx1, by, bx1 + fw, by + bh), radius=bh // 2, fill=accent if is_hi else ink)
            f_v, _ = fit_font(draw, f"{val}%", font_title, 56, 120)
            draw.text((bx2 + 30, by + bh // 2), f"{val}%", font=f_v, fill=accent if is_hi else ink, anchor="lm")

    # =========================================================================
    # GROUP 4: STRUCTURE & ARCHITECTURE (Sleek Network & Layers)
    # =========================================================================

    # 16. HUB SPOKE: Minimalist central hub with clean connector lines
    elif kind == "hub_spoke":
        hub = str(graphic.get("hub", "Notion CRM"))
        nodes = graphic.get("nodes", ["Typeform", "Stripe", "Gmail", "Slack"])
        coords = [(cx, cy - 175), (cx + 360, cy), (cx, cy + 175), (cx - 360, cy)]
        for nx, ny in coords:
            draw.line((cx, cy, nx, ny), fill=BORDER_SUBTLE, width=4)
        draw.ellipse((cx - 92, cy - 88, cx + 92, cy + 96), fill=SHADOW_SOFT)
        draw.ellipse((cx - 90, cy - 90, cx + 90, cy + 90), fill=accent, outline=SURFACE, width=5)
        f_h, _ = fit_font(draw, hub, font_title, 44, 150)
        draw.text((cx, cy), hub, font=f_h, fill="white", anchor="mm")
        for nd, (nx, ny) in zip(nodes[:4], coords):
            f_nd, _ = fit_font(draw, str(nd), font_title, 46, 220)
            bw = draw.textbbox((0, 0), str(nd), font=f_nd)
            pw = bw[2] - bw[0] + 52
            ph = bw[3] - bw[1] + 26
            draw_apple_card(draw, (nx - pw // 2, ny - ph // 2, nx + pw // 2, ny + ph // 2), is_active=False, radius=ph // 2, fill=SURFACE)
            draw.text((nx, ny), str(nd), font=f_nd, fill=ink, anchor="mm")

    # 17. STACK LAYERS: 3 Architecture layer cards
    elif kind == "stack_layers":
        layers = graphic.get("layers", ["3. Tự động hóa (Make / n8n)", "2. Cơ sở dữ liệu (Notion / Airtable)", "1. Kênh thu hút (Social / Ads)"])
        lh, gap = 110, 24
        lw = min(1260, width - 100)
        lx1 = cx - lw // 2
        y_top = cy - (len(layers) * (lh + gap)) // 2
        for i, l_text in enumerate(layers[:3]):
            ly1 = y_top + i * (lh + gap)
            is_top = (i == 0)
            draw_apple_card(draw, (lx1, ly1, lx1 + lw, ly1 + lh), is_active=is_top, radius=24, fill=SURFACE)
            f_l, _ = fit_font(draw, str(l_text), font_title, 54, lw - 60)
            draw.text((cx, ly1 + lh // 2), str(l_text), font=f_l, fill=accent if is_top else ink, anchor="mm")

    # 18. FUNNEL MINIMAL: Clean 3-tier funnel bars
    elif kind == "funnel_minimal":
        stages = graphic.get("stages", [{"label": "1,000 Ghé thăm"}, {"label": "150 Quan tâm"}, {"label": "30 Chốt đơn"}])
        widths = [1280, 860, 500]
        fh, gap = 112, 18
        y_top = cy - 190
        for i, (fw, st) in enumerate(zip(widths, stages[:3])):
            fy1 = y_top + i * (fh + gap)
            fx1 = cx - fw // 2
            is_bot = (i == 2)
            draw_apple_card(draw, (fx1, fy1, fx1 + fw, fy1 + fh), is_active=is_bot, radius=24, fill=accent if is_bot else SURFACE)
            lbl = str(st.get("label", ""))
            f_st, _ = fit_font(draw, lbl, font_title, 54, fw - 40)
            draw.text((cx, fy1 + fh // 2), lbl, font=f_st, fill="white" if is_bot else ink, anchor="mm")

    # 19. MATRIX 2X2: Clean 4-quadrant grid
    elif kind == "matrix_2x2":
        q = graphic.get("quadrants", ["Bỏ qua", "Tự động", "Ủy quyền", "Tự làm"])
        mw = min(1080, width - 100)
        mh = min(440, height - 80)
        mx1, my1 = cx - mw // 2, cy - mh // 2
        mx2, my2 = mx1 + mw, my1 + mh
        draw_apple_card(draw, (mx1, my1, mx2, my2), is_active=False, radius=28, fill=SURFACE)
        draw.line((mx1 + 20, cy, mx2 - 20, cy), fill=BORDER_SUBTLE, width=3)
        draw.line((cx, my1 + 20, cx, my2 - 20), fill=BORDER_SUBTLE, width=3)
        coords = [((mx1 + cx) // 2, (my1 + cy) // 2), ((cx + mx2) // 2, (my1 + cy) // 2),
                  ((mx1 + cx) // 2, (cy + my2) // 2), ((cx + mx2) // 2, (cy + my2) // 2)]
        for i, (lbl, (qx, qy)) in enumerate(zip(q[:4], coords)):
            is_target = (i == 1)
            f_q, _ = fit_font(draw, str(lbl), font_title, 56, mw // 2 - 40)
            draw.text((qx, qy), str(lbl), font=f_q, fill=accent if is_target else ink, anchor="mm")

    # 20. RADAR TARGET: Target concentric rings
    elif kind == "radar_target":
        core = str(graphic.get("target", "Khách hàng lý tưởng"))
        r3, r2, r1 = 220, 155, 88
        draw.ellipse((cx - r3, cy - r3, cx + r3, cy + r3), fill=SURFACE_MUTED, outline=BORDER_SUBTLE, width=2)
        draw.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), fill=TINT_MUTED, outline=BORDER_SUBTLE, width=2)
        draw.ellipse((cx - r1, cy - r1 + 3, cx + r1, cy + r1 + 5), fill=SHADOW_SOFT)
        draw.ellipse((cx - r1, cy - r1, cx + r1, cy + r1), fill=accent, outline=SURFACE, width=5)
        f_c, _ = fit_font(draw, core, font_title, 42, 140)
        draw.text((cx, cy), core, font=f_c, fill="white", anchor="mm")

    # =========================================================================
    # GROUP 5: MINIMAL UI & TECH MOCKUPS (Apple / shadcn UI Micro-interactions)
    # =========================================================================

    # 21. TERMINAL MINIMAL: macOS dark terminal
    elif kind == "terminal_minimal":
        lines = graphic.get("lines", ["> n8n start --workflow crm_sync", "> [SUCCESS] 42 leads synced."])
        tw = min(1340, width - 80)
        th = min(390, height - 100)
        tx1, ty1 = cx - tw // 2, cy - th // 2
        tx2, ty2 = tx1 + tw, ty1 + th
        draw_apple_card(draw, (tx1, ty1, tx2, ty2), is_active=False, radius=28, fill=DARK_SURFACE)
        btn_y = ty1 + 38
        draw.ellipse((tx1 + 35, btn_y - 9, tx1 + 53, btn_y + 9), fill="#FF5F56")
        draw.ellipse((tx1 + 68, btn_y - 9, tx1 + 86, btn_y + 9), fill="#FFBD2E")
        draw.ellipse((tx1 + 101, btn_y - 9, tx1 + 119, btn_y + 9), fill="#27C93F")
        draw.line((tx1, ty1 + 72, tx2, ty1 + 72), fill="#353130", width=2)
        for i, ln in enumerate(lines[:3]):
            ly = ty1 + 125 + i * 85
            f_ln, _ = fit_font(draw, str(ln), font_body, 48, tw - 90)
            col = "#E07A5F" if i == 0 else "#81B29A"
            draw.text((tx1 + 45, ly), str(ln), font=f_ln, fill=col, anchor="lm")

    # 22. CHAT BUBBLE DUO: iMessage / iOS chat style
    elif kind == "chat_bubble_duo":
        q = str(graphic.get("question", "Tự động hóa có phức tạp không?"))
        a = str(graphic.get("answer", "Chỉ mất 1 buổi để thiết lập."))
        bw, bh = min(1080, width - 160), 110
        lx = x + 70
        draw_apple_card(draw, (lx, cy - 135, lx + bw, cy - 25), is_active=False, radius=24, fill=SURFACE)
        f_q, _ = fit_font(draw, q, font_body, 52, bw - 60)
        draw.text((lx + 40, cy - 80), q, font=f_q, fill=ink, anchor="lm")
        rx = x + width - 70 - bw
        draw_apple_card(draw, (rx, cy + 25, rx + bw, cy + 135), is_active=True, radius=24, fill=accent)
        f_a, _ = fit_font(draw, a, font_body, 52, bw - 60)
        draw.text((rx + 40, cy + 80), a, font=f_a, fill="white", anchor="lm")

    # 23. KANBAN MINIMAL: 3 Kanban columns with clean abstract task pills
    elif kind == "kanban_minimal":
        cols = graphic.get("columns", ["Chờ xử lý", "Đang chạy", "Đã chốt"])
        cw = (width - 80) // 3
        ch = min(410, height - 100)
        top = cy - ch // 2
        for i, cl in enumerate(cols[:3]):
            cx1 = x + 20 + i * (cw + 20)
            cx2 = cx1 + cw
            is_last = (i == 2)
            draw_apple_card(draw, (cx1, top, cx2, top + ch), is_active=is_last, radius=24, fill=SURFACE_MUTED, with_shadow=False)
            f_cl, _ = fit_font(draw, str(cl), font_title, 46, cw - 40)
            draw.text(((cx1 + cx2) // 2, top + 42), str(cl), font=f_cl, fill=accent if is_last else ink, anchor="mm")
            for j in range(2):
                card_y = top + 90 + j * 90
                draw_apple_card(draw, (cx1 + 16, card_y, cx2 - 16, card_y + 68), is_active=False, radius=16, fill=SURFACE)
                draw.rounded_rectangle((cx1 + 35, card_y + 26, cx2 - 35, card_y + 42), radius=8, fill=accent if is_last and j == 0 else TINT_MUTED)

    # 24. TOGGLE SWITCH: Apple-precise iOS toggle switch
    elif kind == "toggle_switch":
        state = graphic.get("active", True)
        label_on = str(graphic.get("label_on", "Hệ thống tự động: BẬT"))
        tw, th = 310, 155
        tx1, ty1 = cx - tw // 2, cy - 60
        draw.rounded_rectangle((tx1, ty1 + 4, tx1 + tw, ty1 + th + 4), radius=th // 2, fill=SHADOW_SOFT)
        draw.rounded_rectangle((tx1, ty1, tx1 + tw, ty1 + th), radius=th // 2, fill=accent if state else "#D1C7BD")
        kx = tx1 + tw - th // 2 if state else tx1 + th // 2
        draw.ellipse((kx - 65, ty1 + 16, kx + 65, ty1 + th - 8), fill=SHADOW_SOFT)
        draw.ellipse((kx - 65, ty1 + 12, kx + 65, ty1 + th - 12), fill="white")
        f_tg, _ = fit_font(draw, label_on, font_title, 56, width - 100)
        draw.text((cx, ty1 + th + 70), label_on, font=f_tg, fill=accent if state else ink, anchor="mm")

    # 25. SLIDER CONTROL: Apple slider
    elif kind == "slider_control":
        val = int(graphic.get("value", 80))
        lbl = str(graphic.get("label", "Mức độ tự động hóa"))
        sw, sh = min(1160, width - 100), 22
        sx1, sx2 = cx - sw // 2, cx + sw // 2
        f_s, _ = fit_font(draw, lbl, font_title, 54, sw - 100)
        draw.text((cx, cy - 75), lbl, font=f_s, fill=ink, anchor="mm")
        draw.rounded_rectangle((sx1, cy - sh // 2, sx2, cy + sh // 2), radius=sh // 2, fill=SURFACE_MUTED)
        fill_w = int(sw * (min(100, max(0, val)) / 100))
        draw.rounded_rectangle((sx1, cy - sh // 2, sx1 + fill_w, cy + sh // 2), radius=sh // 2, fill=accent)
        kx = sx1 + fill_w
        draw.ellipse((kx - 34, cy - 31, kx + 34, cy + 37), fill=SHADOW_SOFT)
        draw.ellipse((kx - 32, cy - 32, kx + 32, cy + 32), fill="white", outline=accent, width=7)
        f_v, _ = fit_font(draw, f"{val}%", font_title, 64, 160)
        draw.text((cx, cy + 85), f"{val}%", font=f_v, fill=accent, anchor="mm")

    # =========================================================================
    # GROUP 6: SIGNALS & INDICATORS (shadcn Badges & Status Indicators)
    # =========================================================================

    # 26. STATUS SIGNAL: 3-lamp status indicator
    elif kind == "status_signal":
        active_idx = int(graphic.get("active", 2))
        labels = graphic.get("labels", ["Nguy hiểm", "Cảnh báo", "Tối ưu"])
        sw, sh = 175, 430
        sx1 = cx - 260
        draw_apple_card(draw, (sx1, cy - sh // 2, sx1 + sw, cy + sh // 2), is_active=False, radius=32, fill=DARK_SURFACE)
        colors = ["#FF5F56", "#FFBD2E", "#27C93F"]
        for i, col in enumerate(colors):
            ly = cy - sh // 2 + 75 + i * 140
            is_lit = (i == active_idx)
            draw.ellipse((sx1 + sw // 2 - 44, ly - 44, sx1 + sw // 2 + 44, ly + 44), fill=col if is_lit else "#3E3835")
        cur_lbl = str(labels[active_idx] if active_idx < len(labels) else "Tối ưu")
        f_sig, _ = fit_font(draw, cur_lbl, font_title, 76, 600)
        draw.text((cx + 120, cy), cur_lbl, font=f_sig, fill=accent if active_idx == 2 else ink, anchor="lm")

    # 27. BADGE GROUP: shadcn Pill Badges row
    elif kind == "badge_group":
        badges = graphic.get("badges", ["Notion", "Make", "Claude AI", "Stripe"])
        n = len(badges)
        cell = min(360, (width - 40) // n)
        start_x = cx - (n * cell) // 2
        for i, bg_txt in enumerate(badges[:4]):
            bx = start_x + i * cell + cell // 2
            is_hi = (i == 0)
            f_b, _ = fit_font(draw, str(bg_txt), font_title, 48, cell - 40)
            bw = draw.textbbox((0, 0), str(bg_txt), font=f_b)
            pw = bw[2] - bw[0] + 52
            ph = bw[3] - bw[1] + 28
            draw_apple_card(draw, (bx - pw // 2, cy - ph // 2, bx + pw // 2, cy + ph // 2), is_active=is_hi, radius=ph // 2, fill=accent if is_hi else SURFACE)
            draw.text((bx, cy), str(bg_txt), font=f_b, fill="white" if is_hi else ink, anchor="mm")

    # 28. CHECKLIST MINIMAL: Apple Reminders checklist
    elif kind == "checklist_minimal":
        items = graphic.get("items", ["Thu thập thông tin", "Đồng bộ cơ sở dữ liệu", "Gửi phản hồi tự động"])
        row_h = 110
        y_top = cy - (len(items) * row_h) // 2 + 18
        for i, it in enumerate(items[:3]):
            iy = y_top + i * row_h
            ix = x + 110
            draw.ellipse((ix - 26, iy - 23, ix + 26, iy + 29), fill=SHADOW_SOFT)
            draw.ellipse((ix - 25, iy - 25, ix + 25, iy + 25), fill=accent)
            draw.line((ix - 11, iy, ix - 2, iy + 9, ix + 13, iy - 8), fill="white", width=5, joint="curve")
            f_it, _ = fit_font(draw, str(it), font_title, 56, width - 260)
            draw.text((ix + 55, iy), str(it), font=f_it, fill=ink, anchor="lm")

    # 29. NOTIFICATION PILL: Apple Dynamic Island / iOS floating banner
    elif kind == "notification_pill":
        app = str(graphic.get("app", "Stripe"))
        msg = str(graphic.get("message", "Thanh toán mới: +$490"))
        time_tag = str(graphic.get("time", "Vừa xong"))
        pw, ph = min(1180, width - 80), 135
        px1, py1 = cx - pw // 2, cy - ph // 2
        px2, py2 = px1 + pw, py1 + ph
        draw_apple_card(draw, (px1, py1, px2, py2), is_active=False, radius=32, fill=SURFACE)
        ix = px1 + 72
        draw.ellipse((ix - 30, cy - 30, ix + 30, cy + 30), fill=accent)
        draw.text((ix, cy), app[:1].upper(), font=ImageFont.truetype(font_title, 34), fill="white", anchor="mm")
        f_msg, _ = fit_font(draw, msg, font_title, 52, pw - 340)
        draw.text((ix + 52, cy), msg, font=f_msg, fill=ink, anchor="lm")
        f_tm, _ = fit_font(draw, time_tag, font_body, 38, 160)
        draw.text((px2 - 50, cy), time_tag, font=f_tm, fill="#736E69", anchor="rm")

    # 30. LOCK UNLOCK: Apple Security status cards
    elif kind == "lock_unlock":
        left_lbl = str(graphic.get("locked", "Bế tắc thủ công"))
        right_lbl = str(graphic.get("unlocked", "Giải phóng thời gian"))
        cw = (width - 120) // 2
        ch = min(430, height - 80)
        top = cy - ch // 2
        lx = x + 30
        draw_apple_card(draw, (lx, top, lx + cw, top + ch), is_active=False, radius=28, fill=SURFACE)
        lcx = lx + cw // 2
        draw.rounded_rectangle((lcx - 42, top + 130, lcx + 42, top + 205), radius=14, fill=BORDER_SUBTLE)
        draw.arc((lcx - 28, top + 75, lcx + 28, top + 135), 180, 0, fill=BORDER_SUBTLE, width=10)
        f_ll, _ = fit_font(draw, left_lbl, font_title, 54, cw - 40)
        draw.text((lcx, top + 285), left_lbl, font=f_ll, fill=ink, anchor="mm")
        rx = x + width - 30 - cw
        draw_apple_card(draw, (rx, top, rx + cw, top + ch), is_active=True, radius=28, fill=SURFACE)
        rcx = rx + cw // 2
        draw.rounded_rectangle((rcx - 42, top + 130, rcx + 42, top + 205), radius=14, fill=accent)
        draw.arc((rcx - 14, top + 62, rcx + 42, top + 120), 180, 0, fill=accent, width=10)
        draw.line((rcx + 42, top + 90, rcx + 42, top + 130), fill=accent, width=10)
        f_rl, _ = fit_font(draw, right_lbl, font_title, 54, cw - 40)
        draw.text((rcx, top + 285), right_lbl, font=f_rl, fill=accent, anchor="mm")

    else:
        return False

    return True
