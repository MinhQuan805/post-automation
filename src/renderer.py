# -*- coding: utf-8 -*-
"""
Minh Kwan Signature Post Renderer (@minhkwan)
Automates creation of high-converting Instagram carousel slides with:
- Warm vintage paper cream background (#F4ECE1)
- Comic / rounded bold typography with full Vietnamese UTF-8 support (Mali font)
- Terracotta / rust accent keywords with solid baseline underline
- Centered brand logos (prioritizing D:/Work/Marketing/Icon)
- Two-line psychological contrast copy ("Họ không mua X. Họ mua Y.")
- Large prominent subtitle (115pt) with smart word-wrap to prevent edge touching
- Grounded 16-pixel mascot illustration resting on divider line
- Minimalist footer (@minhkwan + lưu lại đọc sau)
- Supports Cover Slide (Celebrity hook), Content Slides (Brand + insight), and CTA Slide.
"""

import os
import json
from PIL import Image, ImageDraw, ImageFont
from .utils import hex_to_rgb

class MinhKwanPostRenderer:
    def __init__(self, config_path="post-automation/configs/settings.json"):
        if os.path.exists(config_path):
            with open(config_path, "r", encoding="utf-8") as f:
                self.config = json.load(f)
        else:
            self.config = {}

        canvas = self.config.get("canvas", {})
        self.w = canvas.get("width", 2148)
        self.h = canvas.get("height", 2700)
        self.bg_color = hex_to_rgb(canvas.get("background_color", "#F4ECE1"))
        self.text_dark = hex_to_rgb(canvas.get("text_dark_color", "#1C1917"))
        self.accent_color = hex_to_rgb(canvas.get("accent_color", "#A53F29"))
        self.divider_color = hex_to_rgb(canvas.get("divider_color", "#231F20"))
        self.brand_sub_color = hex_to_rgb(canvas.get("brand_sub_color", "#736E69"))

        typo = self.config.get("typography", {})
        self.font_title_path = typo.get("font_title", "post-automation/assets/fonts/Mali-Bold.ttf")
        self.font_accent_path = typo.get("font_accent", "post-automation/assets/fonts/Mali-Bold.ttf")
        self.font_body_path = typo.get("font_body", "post-automation/assets/fonts/Mali-SemiBold.ttf")
        self.font_brand_sub_path = typo.get("font_brand_sub", "post-automation/assets/fonts/Mali-Bold.ttf")
        self.font_footer_path = typo.get("font_footer", "post-automation/assets/fonts/Mali-SemiBold.ttf")

        sizes = typo.get("sizes", {})
        self.size_title = sizes.get("title", 150)
        self.size_accent = sizes.get("accent", 225)
        self.size_body = sizes.get("body", 96)
        self.size_brand_sub = sizes.get("brand_sub", 70)
        self.size_footer = sizes.get("footer", 58)

        self.layout = self.config.get("layout", {})
        self.branding = self.config.get("branding", {})
        self.ext_icons_dir = self.config.get("storage", {}).get("external_icons_dir", "D:/Work/Marketing/Icon")

        # Load characters registry
        self.characters_registry = {}
        for reg_cand in [
            "post-automation/assets/characters/characters.json",
            "post-automation/assets/character/characters.json"
        ]:
            if os.path.exists(reg_cand):
                with open(reg_cand, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.characters_registry = data.get("poses", {})
                break

    def resolve_brand_logo(self, brand_info):
        """Resolve logo file path, prioritizing D:/Work/Marketing/Icon, auto-fetching official logo if missing."""
        brand_type = brand_info.get("type", "").lower()
        brand_label = brand_info.get("label", "").lower()
        logo_file = brand_info.get("logo_file", "")

        candidates = []
        if self.ext_icons_dir and os.path.exists(self.ext_icons_dir):
            if brand_type:
                candidates.append(os.path.join(self.ext_icons_dir, f"{brand_type}.png"))
                candidates.append(os.path.join(self.ext_icons_dir, f"{brand_type.replace('_', '-')}.png"))
            if brand_label:
                candidates.append(os.path.join(self.ext_icons_dir, f"{brand_label}.png"))
                candidates.append(os.path.join(self.ext_icons_dir, f"{brand_label.replace('_', '-')}.png"))
            if logo_file:
                candidates.append(os.path.join(self.ext_icons_dir, os.path.basename(logo_file)))

        if logo_file:
            candidates.append(logo_file)
        if brand_type:
            candidates.append(f"post-automation/assets/brands/{brand_type}.png")

        for c in candidates:
            if c and os.path.exists(c):
                return c

        # Auto-fetch official logo from Wikimedia/SimpleIcons (NEVER synthetic SVG)
        target_name = brand_label or brand_type
        if target_name:
            try:
                from .download_brand_logos import fetch_and_save_official_logo
                auto_dl = fetch_and_save_official_logo(target_name)
                if auto_dl and os.path.exists(auto_dl):
                    return auto_dl
            except Exception:
                pass

        return None

    def resolve_celebrity_image(self, slide_data):
        """Resolve celebrity image cutout path."""
        celeb_name = slide_data.get("celebrity", "") or slide_data.get("celebrity_id", "")
        celeb_file = slide_data.get("celebrity_file", "")

        candidates = []
        if celeb_file:
            candidates.append(celeb_file)
            candidates.append(os.path.join("D:/Work/Marketing/Celebrity", os.path.basename(celeb_file)))
            candidates.append(os.path.join("post-automation/assets/celebrities", os.path.basename(celeb_file)))

        if celeb_name:
            candidates.append(f"post-automation/assets/celebrities/{celeb_name}_cutout.png")
            candidates.append(f"D:/Work/Marketing/Celebrity/{celeb_name}_cutout.png")
            candidates.append(f"post-automation/assets/celebrities/{celeb_name}.png")
            candidates.append(f"D:/Work/Marketing/Celebrity/{celeb_name}.png")

        # Fallback to jonah_hill_cutout
        candidates.append("post-automation/assets/celebrities/jonah_hill_cutout.png")
        candidates.append("D:/Work/Marketing/Celebrity/jonah_hill_cutout.png")

        for c in candidates:
            if c and os.path.exists(c):
                return c
        return None

    def resolve_visual_asset(self, slide_data, post_id=None):
        """
        Resolve character or scene visual asset with priority:
        1. Dedicated post character folder: assets/characters/posts/<post_id>/
        2. Direct scene_file
        3. Character registry (sample 1.png to sample 8.png)
        """
        slide_num = slide_data.get("slide_number", 1)
        char_file = slide_data.get("character_file", "")
        scene_file = slide_data.get("scene_file", "")
        char_id = str(slide_data.get("character_id", ""))

        candidates = []

        # 1. Search in dedicated post folder
        if post_id:
            post_folder = os.path.join("post-automation", "assets", "characters", "posts", post_id)
            if os.path.exists(post_folder):
                if char_file:
                    candidates.append(os.path.join(post_folder, os.path.basename(char_file)))
                # Match by slide prefix (e.g. 02_dan_ong.png)
                prefix = f"{slide_num:02d}_"
                for f in os.listdir(post_folder):
                    if f.startswith(prefix):
                        candidates.append(os.path.join(post_folder, f))

        # 2. Direct scene_file
        if scene_file:
            candidates.append(scene_file)
            candidates.append(os.path.join("post-automation/assets/scenes", scene_file))
            candidates.append(os.path.join("post-automation/assets/scenes", os.path.basename(scene_file)))

        # 3. Direct character_file
        if char_file:
            candidates.append(char_file)
            candidates.append(os.path.join("post-automation/assets/characters", char_file))
            candidates.append(os.path.join("post-automation/assets/characters", os.path.basename(char_file)))

        # 4. Registry mapping
        if char_id in self.characters_registry:
            fn = self.characters_registry[char_id]["file"]
            candidates.append(os.path.join("post-automation/assets/characters", fn))
        elif char_id:
            candidates.append(os.path.join("post-automation/assets/characters", f"sample {char_id}.png"))
            candidates.append(os.path.join("post-automation/assets/characters", f"{char_id}.png"))

        for c in candidates:
            if c and os.path.exists(c):
                return c
        return None

    def get_fitted_font(self, text, font_path, target_size, max_width, min_size=55):
        """Scale down font size dynamically if text exceeds max_width to prevent edge touching."""
        font = ImageFont.truetype(font_path, target_size)
        im_temp = Image.new("RGB", (10, 10))
        draw_temp = ImageDraw.Draw(im_temp)
        bbox = draw_temp.textbbox((0, 0), text, font=font)
        w = bbox[2] - bbox[0]
        if w > max_width and w > 0:
            scale = max_width / w
            new_size = max(int(target_size * scale), min_size)
            return ImageFont.truetype(font_path, new_size), new_size
        return font, target_size

    def render_slide(self, slide_data, output_path, post_id=None):
        slide_type = slide_data.get("type", "content").lower()
        if slide_data.get("is_cover") or slide_data.get("slide_number") == 1 and "celebrity" in slide_data:
            slide_type = "cover"
        elif slide_data.get("is_cta") or slide_data.get("slug") == "cta_huong_dan" or slide_data.get("slide_number") == 10:
            slide_type = "cta"

        im = Image.new("RGB", (self.w, self.h), self.bg_color)
        draw = ImageDraw.Draw(im)

        # Safe margins to guarantee text NEVER touches edges
        safe_margin_x = 220
        max_content_w = self.w - 2 * safe_margin_x  # 1708 px on 2148 canvas

        # 1. Base fonts
        f_title = ImageFont.truetype(self.font_title_path, self.size_title)
        f_accent = ImageFont.truetype(self.font_accent_path, self.size_accent)
        f_brand_sub = ImageFont.truetype(self.font_brand_sub_path, self.size_brand_sub)
        f_footer = ImageFont.truetype(self.font_footer_path, self.size_footer)

        baseline_y = self.layout.get("baseline_divider_y", 2485)
        margin_x = self.layout.get("divider_margin_x", 220)
        div_w = self.layout.get("divider_width", 5)

        # =========================================================================
        # CASE A: COVER SLIDE (HOOK WITH CELEBRITY)
        # =========================================================================
        if slide_type == "cover":
            # Title & Accent at prominent upper-middle position
            title_text = slide_data.get("title", "Ý tưởng kinh doanh")
            accent_text = slide_data.get("accent", "luôn luôn hiệu quả")

            title_y = slide_data.get("title_y", 540)
            accent_y = slide_data.get("accent_y", 760)

            # Dynamic fit for Cover Title
            f_cover_title, _ = self.get_fitted_font(title_text, self.font_title_path, self.size_title, max_content_w)
            bbox_t = draw.textbbox((0, 0), title_text, font=f_cover_title)
            tw = bbox_t[2] - bbox_t[0]
            draw.text(((self.w - tw) // 2, title_y), title_text, font=f_cover_title, fill=self.text_dark)

            # Dynamic fit for Cover Accent
            f_cover_accent, _ = self.get_fitted_font(accent_text, self.font_accent_path, 205, max_content_w)
            bbox_a = draw.textbbox((0, 0), accent_text, font=f_cover_accent)
            aw = bbox_a[2] - bbox_a[0]
            ax = (self.w - aw) // 2
            draw.text((ax, accent_y), accent_text, font=f_cover_accent, fill=self.accent_color)

            underline_y = accent_y + (bbox_a[3] - bbox_a[1]) + 30
            draw.line([(ax - 15, underline_y), (ax + aw + 15, underline_y)], fill=self.accent_color, width=16)

            # CASE 1: Cover Duo Layout (e.g. Leonardo on Left, Elon Musk on Right)
            # Centered vertically in the middle zone between Title Underline and Footer Divider
            cover_duo = slide_data.get("cover_duo")
            cover_trio = slide_data.get("cover_trio")

            if cover_duo:
                # Calculate vertical middle zone between Title Underline and Footer Baseline
                zone_top = underline_y + 30
                zone_bottom = baseline_y - 30
                mid_y = (zone_top + zone_bottom) // 2

                # 1. Left Celeb (Leonardo DiCaprio toast)
                left_path = cover_duo.get("left") or cover_duo.get("celeb")
                if left_path and os.path.exists(left_path):
                    left_im = Image.open(left_path).convert("RGBA")
                    alpha_l = left_im.split()[-1].point(lambda x: 255 if x > 15 else 0).getbbox()
                    if alpha_l: left_im = left_im.crop(alpha_l)
                    target_l_h = cover_duo.get("left_h", 780)
                    scale_l = target_l_h / left_im.height
                    lw = int(left_im.width * scale_l)
                    left_scaled = left_im.resize((lw, target_l_h), Image.Resampling.LANCZOS)
                    lx = cover_duo.get("left_x", 120)
                    ly = cover_duo.get("left_y", mid_y - (target_l_h // 2))
                    im.paste(left_scaled, (lx, ly), left_scaled)

                # 2. Right Celeb (Elon Musk)
                right_path = cover_duo.get("right") or cover_duo.get("character")
                if right_path and os.path.exists(right_path):
                    right_im = Image.open(right_path).convert("RGBA")
                    alpha_r = right_im.split()[-1].point(lambda x: 255 if x > 15 else 0).getbbox()
                    if alpha_r: right_im = right_im.crop(alpha_r)
                    target_r_h = cover_duo.get("right_h", 800)
                    scale_r = target_r_h / right_im.height
                    rw = int(right_im.width * scale_r)
                    right_scaled = right_im.resize((rw, target_r_h), Image.Resampling.LANCZOS)
                    rx = cover_duo.get("right_x", self.w - 140 - rw)
                    ry = cover_duo.get("right_y", mid_y - (target_r_h // 2))
                    im.paste(right_scaled, (rx, ry), right_scaled)

            elif cover_trio:
                # CASE 2: Cover Trio (Celeb Left + Celeb Right + Character Center)
                # Vertically centered in the zone between Title Underline and Footer Divider.
                # Scaled moderately to provide ample breathing room and separation.
                zone_top = underline_y + 40
                zone_bottom = baseline_y - 40
                mid_y = (zone_top + zone_bottom) // 2

                # 1. Left character (Celeb Left)
                left_path = cover_trio.get("left")
                if left_path and os.path.exists(left_path):
                    left_im = Image.open(left_path).convert("RGBA")
                    alpha_l = left_im.split()[-1].point(lambda x: 255 if x > 15 else 0).getbbox()
                    if alpha_l: left_im = left_im.crop(alpha_l)
                    target_l_h = cover_trio.get("left_h", 620)
                    scale_l = target_l_h / left_im.height
                    lw = int(left_im.width * scale_l)
                    left_scaled = left_im.resize((lw, target_l_h), Image.Resampling.LANCZOS)
                    lx = cover_trio.get("left_x", 140)
                    ly = cover_trio.get("left_y", mid_y - (target_l_h // 2))
                    
                    # Opacity support (default 1.0)
                    opacity_l = cover_trio.get("left_opacity", 1.0)
                    if opacity_l < 1.0:
                        lr, lg, lb, la = left_scaled.split()
                        la = la.point(lambda p: int(p * opacity_l))
                        left_scaled = Image.merge('RGBA', (lr, lg, lb, la))
                    im.paste(left_scaled, (lx, ly), left_scaled)

                # 2. Right character (Celeb Right)
                right_path = cover_trio.get("right")
                if right_path and os.path.exists(right_path):
                    right_im = Image.open(right_path).convert("RGBA")
                    alpha_r = right_im.split()[-1].point(lambda x: 255 if x > 15 else 0).getbbox()
                    if alpha_r: right_im = right_im.crop(alpha_r)
                    target_r_h = cover_trio.get("right_h", 620)
                    scale_r = target_r_h / right_im.height
                    rw = int(right_im.width * scale_r)
                    right_scaled = right_im.resize((rw, target_r_h), Image.Resampling.LANCZOS)
                    rx = cover_trio.get("right_x", self.w - rw - 140)
                    ry = cover_trio.get("right_y", mid_y - (target_r_h // 2))
                    
                    # Opacity support (default 1.0)
                    opacity_r = cover_trio.get("right_opacity", 1.0)
                    if opacity_r < 1.0:
                        rr, rg, rb, ra = right_scaled.split()
                        ra = ra.point(lambda p: int(p * opacity_r))
                        right_scaled = Image.merge('RGBA', (rr, rg, rb, ra))
                    im.paste(right_scaled, (rx, ry), right_scaled)

                # 3. Center character (Minh Kwan Pixel Art Character - 100% opacity Hero)
                center_path = cover_trio.get("center")
                if center_path and os.path.exists(center_path):
                    center_im = Image.open(center_path).convert("RGBA")
                    alpha_c = center_im.split()[-1].point(lambda x: 255 if x > 15 else 0).getbbox()
                    if alpha_c: center_im = center_im.crop(alpha_c)
                    target_c_h = cover_trio.get("center_h", 520)
                    scale_c = target_c_h / center_im.height
                    cw = int(center_im.width * scale_c)
                    center_scaled = center_im.resize((cw, target_c_h), Image.Resampling.LANCZOS)
                    cx = cover_trio.get("center_x", (self.w - cw) // 2)
                    cy = cover_trio.get("center_y", mid_y - (target_c_h // 2))
                    im.paste(center_scaled, (cx, cy), center_scaled)

            else:
                # Standard Single Celebrity Cutout
                celeb_path = self.resolve_celebrity_image(slide_data)
                if celeb_path and os.path.exists(celeb_path):
                    c_im = Image.open(celeb_path).convert("RGBA")
                    alpha_c = c_im.split()[-1]
                    bbox_c = alpha_c.point(lambda x: 255 if x > 15 else 0).getbbox()
                    if bbox_c:
                        c_im = c_im.crop(bbox_c)

                    # Celebrity target height: ~1120px to rest perfectly on baseline divider
                    target_celeb_h = 1120
                    scale_c = target_celeb_h / c_im.height
                    cw = int(c_im.width * scale_c)
                    c_scaled = c_im.resize((cw, target_celeb_h), Image.Resampling.LANCZOS)

                    cx = (self.w - cw) // 2
                    cy = baseline_y - target_celeb_h
                    im.paste(c_scaled, (cx, cy), c_scaled)

        # =========================================================================
        # CASE B: CONTENT & CTA SLIDES
        # =========================================================================
        else:
            # 2. Title (with edge-touching prevention)
            title_text = slide_data.get("title", "")
            title_y = self.layout.get("title_y", 240)
            f_slide_title, _ = self.get_fitted_font(title_text, self.font_title_path, self.size_title, max_content_w)
            bbox_t = draw.textbbox((0, 0), title_text, font=f_slide_title)
            tw = bbox_t[2] - bbox_t[0]
            draw.text(((self.w - tw) // 2, title_y), title_text, font=f_slide_title, fill=self.text_dark)

            # 3. Accent + Underline (with edge-touching prevention)
            accent_text = slide_data.get("accent", "")
            accent_y = self.layout.get("accent_y", 440)
            f_slide_accent, _ = self.get_fitted_font(accent_text, self.font_accent_path, self.size_accent, max_content_w)
            bbox_a = draw.textbbox((0, 0), accent_text, font=f_slide_accent)
            aw = bbox_a[2] - bbox_a[0]
            ax = (self.w - aw) // 2
            draw.text((ax, accent_y), accent_text, font=f_slide_accent, fill=self.accent_color)

            underline_y = accent_y + bbox_a[3] + 25
            draw.line([(ax - 15, underline_y), (ax + aw + 15, underline_y)], fill=self.accent_color, width=16)

            # 4. Brand Section (Prioritizes D:/Work/Marketing/Icon)
            brand_info = slide_data.get("brand", {})
            brand_type = brand_info.get("type", "").lower()
            brand_label = brand_info.get("label", "")
            brand_y = self.layout.get("brand_y", 820)

            resolved_logo = self.resolve_brand_logo(brand_info)

            if resolved_logo:
                logo_raw = Image.open(resolved_logo)
                if logo_raw.mode != "RGBA":
                    logo_im = logo_raw.convert("RGBA")
                else:
                    logo_im = logo_raw
                
                alpha_b = logo_im.split()[-1]
                bbox_b = alpha_b.point(lambda x: 255 if x > 10 else 0).getbbox()
                if bbox_b:
                    logo_cropped = logo_im.crop(bbox_b)
                else:
                    logo_cropped = logo_im

                # Target dimensions per brand for visual balance
                if brand_type == "gymshark":
                    target_h = 160
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y), logo_r)

                    if brand_label:
                        bbox_bl = draw.textbbox((0, 0), brand_label, font=f_brand_sub)
                        blw = bbox_bl[2] - bbox_bl[0]
                        draw.text(((self.w - blw) // 2, brand_y + 190), brand_label, font=f_brand_sub, fill=self.brand_sub_color)

                elif brand_type == "glossier":
                    target_h = 95
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y + 40), logo_r)

                elif brand_type == "lego":
                    target_h = 210
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y + 10), logo_r)

                elif brand_type == "volvo":
                    target_h = 170
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y + 20), logo_r)

                elif brand_type == "hinge":
                    target_h = 130
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y + 30), logo_r)

                elif brand_type in ["uber_eats", "uber-eats"]:
                    target_h = 140
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y + 25), logo_r)

                elif brand_type == "rolex":
                    target_h = 180
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y + 10), logo_r)

                elif brand_type in ["claude", "claude_ai"]:
                    target_h = 180
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y + 10), logo_r)

                elif brand_type == "skool":
                    target_h = 160
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y + 20), logo_r)

                elif brand_type == "follow":
                    target_h = 175
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y + 10), logo_r)

                else:
                    target_h = 150
                    scale = target_h / logo_cropped.height
                    lw = int(logo_cropped.width * scale)
                    logo_r = logo_cropped.resize((lw, target_h), Image.Resampling.LANCZOS)
                    im.paste(logo_r, ((self.w - lw) // 2, brand_y + 20), logo_r)
            else:
                # Fallback: Clean official Typography brand label (NEVER synthetic/fake SVG icons!)
                display_label = brand_label or brand_type.capitalize()
                if display_label:
                    bbox_bl = draw.textbbox((0, 0), display_label, font=f_brand_sub)
                    blw = bbox_bl[2] - bbox_bl[0]
                    draw.text(((self.w - blw) // 2, brand_y + 80), display_label, font=f_brand_sub, fill=self.brand_sub_color)

            # 5. Body Copy Lines with DYNAMIC FONT FITTING & BALANCED SMART WORD-WRAP
            # Guarantees text NEVER touches or overflows borders, and scales font size if text is long
            raw_body_lines = slide_data.get("body", [])
            safe_body_margin = 240
            max_body_w = self.w - 2 * safe_body_margin  # 1668 px safe width

            chosen_size = 115
            chosen_font = ImageFont.truetype(self.font_body_path, 115)
            final_body_lines = []
            fitted_successfully = False

            for candidate_size in [115, 110, 105, 100, 96, 92, 88, 84, 80]:
                candidate_font = ImageFont.truetype(self.font_body_path, candidate_size)
                candidate_lines = []
                fits_all = True

                for sentence in raw_body_lines:
                    bbox_s = draw.textbbox((0, 0), sentence, font=candidate_font)
                    sw = bbox_s[2] - bbox_s[0]
                    if sw <= max_body_w:
                        candidate_lines.append(sentence)
                        continue

                    # Sentence exceeds max_body_w: attempt balanced 2-line split
                    words = sentence.split()
                    best_pair = None
                    best_diff = float("inf")
                    for split_idx in range(1, len(words)):
                        p1 = " ".join(words[:split_idx])
                        p2 = " ".join(words[split_idx:])
                        w1 = draw.textbbox((0, 0), p1, font=candidate_font)[2] - draw.textbbox((0, 0), p1, font=candidate_font)[0]
                        w2 = draw.textbbox((0, 0), p2, font=candidate_font)[2] - draw.textbbox((0, 0), p2, font=candidate_font)[0]
                        if w1 <= max_body_w and w2 <= max_body_w:
                            diff = abs(w1 - w2)
                            if diff < best_diff:
                                best_diff = diff
                                best_pair = [p1, p2]

                    if best_pair is not None:
                        candidate_lines.extend(best_pair)
                    else:
                        fits_all = False
                        break

                if fits_all:
                    chosen_size = candidate_size
                    chosen_font = candidate_font
                    final_body_lines = candidate_lines
                    fitted_successfully = True
                    break

            if not fitted_successfully:
                chosen_size = 80
                chosen_font = ImageFont.truetype(self.font_body_path, 80)
                final_body_lines = []
                for sentence in raw_body_lines:
                    words = sentence.split()
                    cur = []
                    for w in words:
                        test = " ".join(cur + [w])
                        if draw.textbbox((0, 0), test, font=chosen_font)[2] - draw.textbbox((0, 0), test, font=chosen_font)[0] <= max_body_w:
                            cur.append(w)
                        else:
                            if cur:
                                final_body_lines.append(" ".join(cur))
                            cur = [w]
                    if cur:
                        final_body_lines.append(" ".join(cur))

            num_lines = len(final_body_lines)
            if num_lines >= 4:
                spacing = int(chosen_size * 1.28)
                body_y_start = 1040
            elif num_lines == 3:
                spacing = int(chosen_size * 1.32)
                body_y_start = 1110
            else:
                spacing = int(chosen_size * 1.35)
                body_y_start = 1200

            for i, line in enumerate(final_body_lines):
                bbox_l = draw.textbbox((0, 0), line, font=chosen_font)
                lw = bbox_l[2] - bbox_l[0]
                line_x = (self.w - lw) // 2
                line_y = body_y_start + i * spacing
                draw.text((line_x, line_y), line, font=chosen_font, fill=self.text_dark)

            # 6. Visual Illustration: Resolved from dedicated post folder or registry
            visual_path = self.resolve_visual_asset(slide_data, post_id)
            if visual_path and os.path.exists(visual_path):
                v_im = Image.open(visual_path).convert("RGBA")
                alpha_v = v_im.split()[-1]
                bbox_v = alpha_v.point(lambda x: 255 if x > 10 else 0).getbbox()
                if bbox_v:
                    v_crop = v_im.crop(bbox_v)
                else:
                    v_crop = v_im

                aspect = v_crop.width / v_crop.height
                max_w = self.w - 2 * margin_x

                if aspect >= 1.25:
                    # Landscape scene or wide composition
                    target_h = 750
                    scale = target_h / v_crop.height
                    if int(v_crop.width * scale) > max_w:
                        scale = max_w / v_crop.width
                    tw = int(v_crop.width * scale)
                    th = int(v_crop.height * scale)
                    v_scaled = v_crop.resize((tw, th), Image.Resampling.LANCZOS)
                else:
                    # Character pose (portrait / standing)
                    target_h = self.layout.get("character_target_height", 780)
                    scale = target_h / v_crop.height
                    tw = int(v_crop.width * scale)
                    th = target_h
                    v_scaled = v_crop.resize((tw, th), Image.Resampling.LANCZOS)

                vx = (self.w - tw) // 2
                vy = baseline_y - th
                im.paste(v_scaled, (vx, vy), v_scaled)

        # =========================================================================
        # COMMON: Baseline Divider & Symmetrical Minimal Footer
        # =========================================================================
        divider_margin = self.layout.get("divider_margin_x", 220)
        footer_margin = self.layout.get("footer_margin_x", divider_margin)

        draw.line([(divider_margin, baseline_y), (self.w - divider_margin, baseline_y)], fill=self.divider_color, width=div_w)

        handle = self.branding.get("author_handle", "@minhkwan")
        save_text = self.branding.get("footer_save_text", "Lưu lại")
        footer_y = self.layout.get("footer_y", 2542)
        icon_h = self.layout.get("footer_icon_height", 62)

        # Left: Only handle "@minhkwan" (distance to left edge = footer_margin)
        bbox_h = draw.textbbox((0, 0), handle, font=f_footer)
        draw.text((footer_margin, footer_y + (icon_h - (bbox_h[3] - bbox_h[1])) // 2 - bbox_h[1]), handle, font=f_footer, fill=self.text_dark)

        # Right: "Lưu lại" + Bookmark Icon (distance to right edge = footer_margin for exact balance)
        bm_path = "post-automation/assets/icons/bookmark.png"
        if os.path.exists(bm_path):
            bm_icon = Image.open(bm_path).convert("RGBA")
            scale_bm = icon_h / bm_icon.height
            bm_scaled = bm_icon.resize((int(bm_icon.width * scale_bm), icon_h), Image.Resampling.LANCZOS)

            bbox_s = draw.textbbox((0, 0), save_text, font=f_footer)
            sw = bbox_s[2] - bbox_s[0]
            right_end = self.w - footer_margin
            bm_x = right_end - bm_scaled.width
            save_x = bm_x - 25 - sw
            draw.text((save_x, footer_y + (icon_h - (bbox_s[3] - bbox_s[1])) // 2 - bbox_s[1]), save_text, font=f_footer, fill=self.text_dark)
            im.paste(bm_scaled, (bm_x, footer_y), bm_scaled)

        output_path = os.path.normpath(output_path)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        im.save(output_path, quality=95)
        print(f"[Renderer] Exported: {output_path} ({self.w}x{self.h})")
        return output_path
