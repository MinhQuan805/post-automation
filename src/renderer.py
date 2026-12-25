# -*- coding: utf-8 -*-
"""
Minh Kwan Signature Post Renderer (@minhkwan)
Automates creation of high-converting Instagram carousel slides with:
- Warm vintage paper cream background (#F4ECE1)
- Comic / rounded bold typography with full Vietnamese UTF-8 support (Mali font)
- Terracotta / rust accent keywords with solid baseline underline
- Centered brand logos (prioritizing D:/Work/Marketing/Icon)
- Multi-format support:
    * Cover Slide: Celebrity Hook (Celeb Trio, Celeb Duo, Single Celeb) with Top Logo & Icon Row
    * Format 1: Visual Proof, Tool Showcase, How-to, Step, Tutorial, Ranking (Screenshots + Mini Mascot)
    * Format 2: Brand Psychology, Contrast Quotes, Energy Bars, and Data Graphics
    * Format 3: Single High-Impact Slide (One-page Cheat Sheet, Tech Stack, Category Tag Pills)
    * Format 4: Two Choices (Two stacked illustrated scenes)
- Grounded 16-pixel mascot illustration resting on divider line
- Minimalist footer (@minhkwan + Lưu lại 🔖)
"""

import os
import json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
from .utils import hex_to_rgb, resolve_path
from .screenshot import capture_screenshot
from .visuals import draw_graphic, resolve_graphic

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
        self.characters_registry_dir = ""
        for reg_cand in [
            "post-automation/assets/characters/characters.json",
            "post-automation/assets/character/characters.json"
        ]:
            if os.path.exists(reg_cand):
                with open(reg_cand, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.characters_registry = data.get("poses", {})
                    self.characters_registry_dir = os.path.dirname(reg_cand)
                break

    def resolve_icon(self, icon_name):
        """Resolve icon path from D:/Work/Marketing/Icon or assets."""
        if not icon_name:
            return None
        name = icon_name.lower().strip()
        candidates = [
            os.path.join(self.ext_icons_dir, f"{name}.png"),
            os.path.join(self.ext_icons_dir, f"{name.capitalize()}.png"),
            os.path.join(self.ext_icons_dir, f"{name.replace('_', '-')}.png"),
            os.path.join(self.ext_icons_dir, f"{name.replace('-', '_')}.png"),
            f"post-automation/assets/icons/{name}.png",
            f"post-automation/assets/brands/{name}.png"
        ]
        for c in candidates:
            if os.path.exists(c):
                return c
        try:
            from .download_brand_logos import fetch_and_save_official_logo
            dl = fetch_and_save_official_logo(name)
            if dl and os.path.exists(dl):
                return dl
        except Exception:
            pass
        return None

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

        if not celeb_file and not celeb_name:
            return None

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

        candidates.append("post-automation/assets/celebrities/jonah_hill_cutout.png")
        candidates.append("D:/Work/Marketing/Celebrity/jonah_hill_cutout.png")

        for c in candidates:
            if c and os.path.exists(c):
                return c
        return None

    def resolve_visual_asset(self, slide_data, post_id=None, out_path=None):
        """Resolve character visual asset."""
        char_file = slide_data.get("character_file", "")
        char_id = slide_data.get("character", "") or slide_data.get("character_id", "")

        # 1. Direct path
        if char_file and os.path.exists(char_file):
            return char_file

        # 2. Check in same folder as out_path (content/YYYY-MM/DD/characters/<char_file>)
        if out_path and char_file:
            cand_day = os.path.join(os.path.dirname(out_path), "characters", os.path.basename(char_file))
            if os.path.exists(cand_day):
                return cand_day

        # 3. Check dedicated post characters directory
        if post_id and char_file:
            p = os.path.join("post-automation/assets/characters/library/posts", post_id, os.path.basename(char_file))
            if os.path.exists(p):
                return p

        # 4. Search in content character folder
        if char_file:
            bn = os.path.basename(char_file)
            for root, dirs, files in os.walk("post-automation/content"):
                if "characters" in root and bn in files:
                    cand = os.path.join(root, bn)
                    if os.path.exists(cand):
                        return cand

        # 5. Search in characters registry
        reg_file = self.characters_registry.get(str(char_id), {}).get("file")
        if reg_file:
            for candidate in (os.path.join(self.characters_registry_dir, reg_file), reg_file):
                if os.path.isfile(candidate):
                    return candidate

        # 6. Direct filename match in assets
        for cdir in [
            "post-automation/assets/characters",
            "post-automation/assets/character",
            "post-automation/assets/characters/library/poses"
        ]:
            if char_file:
                c1 = os.path.join(cdir, os.path.basename(char_file))
                if os.path.exists(c1):
                    return c1
            if char_id:
                c2 = os.path.join(cdir, f"{char_id}.png")
                if os.path.exists(c2):
                    return c2

        # 7. Fallback
        fallbacks = [
            "post-automation/assets/characters/library/poses/01_pointing.png",
            "post-automation/assets/character/01_pointing.png",
            "post-automation/assets/characters/library/poses/standing-with-gray-cat.png",
            "post-automation/assets/characters/library/poses/pointing-up-eureka.png"
        ]
        for fb in fallbacks:
            if os.path.exists(fb):
                return fb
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

    def draw_pixel_bar(self, draw, x, y, width, height, percent, fill_color, border_color=(35, 31, 32), pixel_pad=12):
        """Draws an authentic 16-bit retro pixel progress / energy bar."""
        draw.rectangle([x, y, x + width, y + height], fill=border_color)
        draw.rectangle([x + pixel_pad, y + pixel_pad, x + width - pixel_pad, y + height - pixel_pad], fill=(255, 255, 255))
        fill_w = int((width - 2 * pixel_pad) * (max(0, min(100, percent)) / 100.0))
        if fill_w > 0:
            draw.rectangle([x + pixel_pad, y + pixel_pad, x + pixel_pad + fill_w, y + height - pixel_pad], fill=fill_color)

    def draw_choice_pair(self, im, draw, slide_data, baseline_y, divider_width, max_content_w):
        """Draw the two scenes used by every Format 4 slide, including hook and CTA."""
        scenes = slide_data.get("scenes")
        slide_label = f"Format 4 slide {slide_data.get('slide_number', '?')}"
        if not isinstance(scenes, list) or len(scenes) != 2:
            raise ValueError(f"{slide_label} requires exactly two scenes")

        repo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        panel_height = (baseline_y - divider_width) // 2
        for index, scene in enumerate(scenes):
            scene_label = f"{slide_label}, scene {index + 1}"
            if not isinstance(scene, dict) or not isinstance(scene.get("image"), str) or not scene["image"].strip():
                raise ValueError(f"{scene_label} requires an image path")
            text = scene.get("text")
            if not isinstance(text, str) or not text.strip() or len(text.splitlines()) != 1:
                raise ValueError(f"{scene_label} requires a single line of text")
            text = text.strip()
            top = index * (panel_height + divider_width)
            height = panel_height if index == 0 else baseline_y - top

            image_path = resolve_path(scene["image"], repo_dir)
            with Image.open(image_path) as source:
                panel = ImageOps.fit(ImageOps.exif_transpose(source).convert("RGB"), (self.w, height))
            shade_height = height // 2
            shade = Image.linear_gradient("L").point(lambda value: value * 2 // 3)
            shade = shade.resize((self.w, shade_height))
            panel.paste((0, 0, 0), (0, height - shade_height, self.w, height), shade)
            im.paste(panel, (0, top))

            logo = None
            logo_file = scene.get("logo")
            if logo_file:
                with Image.open(resolve_path(logo_file, repo_dir)) as source:
                    logo = source.convert("RGBA")
                logo.thumbnail((self.size_body, self.size_body), Image.Resampling.LANCZOS)
            logo_space = logo.width + 24 if logo else 0
            text_width = max_content_w - logo_space - 8
            font, _ = self.get_fitted_font(text, self.font_title_path, self.size_body, text_width)
            left, upper, right, lower = draw.textbbox((0, 0), text, font=font)
            if right - left > text_width:
                raise ValueError(f"{scene_label} text is too long to fit on one line")
            x = (self.w - (right - left) - logo_space) // 2
            y = top + height * 4 // 5
            if logo:
                im.paste(logo, (x, y - logo.height // 2), logo)
            draw.text(
                (x + logo_space - left, y - (upper + lower) // 2),
                text, font=font, fill="white", stroke_width=4, stroke_fill=(28, 25, 23),
            )

    def render_slide(self, slide_data, output_path, post_id=None, format_type=None):
        slide_type = slide_data.get("type", "content").lower()
        if slide_data.get("is_cover") or slide_data.get("slide_number") == 1 and ("celebrity" in slide_data or "cover_trio" in slide_data or "cover_duo" in slide_data or slide_data.get("type") == "cover"):
            slide_type = "cover"
        elif slide_data.get("is_cta") or slide_data.get("slug") == "cta_huong_dan" or slide_data.get("slide_number") == 10:
            slide_type = "cta"

        # Detect Format Type:
        # "format_1" -> Visual Proof, Tools, Screenshots, How-to, Steps, Ranking (Sample Post 1 style)
        # "format_2" -> Brand, Psychology, Contrast Quotes, Energy Bars, Comparison (Sample Post 2 style)
        # "format_3" -> 1 Single High-Impact Slide (Cheat sheet, Tech stack, Category tag pills)
        if not format_type:
            raw_fmt = slide_data.get("format")
            if raw_fmt:
                format_type = str(raw_fmt).lower()
            elif "stack_items" in slide_data or "items" in slide_data or "single_slide" in slide_data:
                format_type = "format_3"
            elif "screenshot" in slide_data or "url" in slide_data or "how_to" in slide_data or "step" in slide_data or "ranking" in slide_data:
                format_type = "format_1"
            else:
                format_type = "format_2"
        format_type = str(format_type).lower()

        im = Image.new("RGB", (self.w, self.h), self.bg_color)
        draw = ImageDraw.Draw(im)

        safe_margin_x = 220
        max_content_w = self.w - 2 * safe_margin_x  # 1708 px on 2148 canvas

        f_title = ImageFont.truetype(self.font_title_path, self.size_title)
        f_accent = ImageFont.truetype(self.font_accent_path, self.size_accent)
        f_brand_sub = ImageFont.truetype(self.font_brand_sub_path, self.size_brand_sub)
        f_footer = ImageFont.truetype(self.font_footer_path, self.size_footer)

        baseline_y = self.layout.get("baseline_divider_y", 2440)
        divider_margin = self.layout.get("divider_margin_x", 220)
        div_w = self.layout.get("divider_width", 5)

        # =========================================================================
        # CASE A: COVER SLIDE (HOOK WITH CELEBRITY / CELEB TRIO)
        # =========================================================================
        if format_type in ("format_4", "4"):
            self.draw_choice_pair(im, draw, slide_data, baseline_y, div_w, max_content_w)
        elif slide_type == "cover":
            # 1. Top Logo (e.g. GitHub, Apple, OpenAI, Google)
            top_logo = slide_data.get("top_logo")
            top_logo_y = slide_data.get("top_logo_y", 180)
            logo_path = None
            if top_logo:
                if isinstance(top_logo, dict):
                    logo_path = self.resolve_brand_logo(top_logo)
                elif isinstance(top_logo, str):
                    if os.path.exists(top_logo):
                        logo_path = top_logo
                    else:
                        logo_path = self.resolve_icon(top_logo) or self.resolve_brand_logo({"type": top_logo})
            
            if logo_path and os.path.exists(logo_path):
                l_raw = Image.open(logo_path).convert("RGBA")
                alpha = l_raw.split()[-1].point(lambda x: 255 if x > 10 else 0).getbbox()
                if alpha: l_raw = l_raw.crop(alpha)
                target_lh = slide_data.get("top_logo_h", 240)
                scale_l = target_lh / l_raw.height
                lw = int(l_raw.width * scale_l)
                l_scaled = l_raw.resize((lw, target_lh), Image.Resampling.LANCZOS)
                im.paste(l_scaled, ((self.w - lw) // 2, top_logo_y), l_scaled)
                title_default_y = top_logo_y + target_lh + 160
            else:
                title_default_y = 540

            # 2. Title & Accent / Mixed Highlights
            title_text = slide_data.get("title", "Ý tưởng kinh doanh")
            accent_text = slide_data.get("accent", "")
            title_lines = slide_data.get("title_lines")
            title_y = slide_data.get("title_y", title_default_y)
            highlight_words = slide_data.get("highlight_words", [])

            if title_lines:
                cur_y = title_y
                line_spacing = slide_data.get("title_line_spacing", 200)
                for line_parts in title_lines:
                    total_w = 0
                    parsed_parts = []
                    for item in line_parts:
                        if isinstance(item, (list, tuple)) and len(item) == 2:
                            t = str(item[0])
                            c = hex_to_rgb(item[1]) if isinstance(item[1], str) and item[1].startswith("#") else item[1]
                        else:
                            t = str(item)
                            c = self.accent_color if t.strip() in highlight_words else self.text_dark
                        bbox_p = draw.textbbox((0, 0), t, font=f_title)
                        pw = bbox_p[2] - bbox_p[0]
                        total_w += pw
                        parsed_parts.append((t, c, pw))
                    
                    cur_x = (self.w - total_w) // 2
                    for t, c, pw in parsed_parts:
                        draw.text((cur_x, cur_y), t, font=f_title, fill=c)
                        cur_x += pw
                    cur_y += line_spacing
                last_title_y = cur_y - line_spacing + 170
            elif title_text and accent_text:
                f_cover_title, _ = self.get_fitted_font(title_text, self.font_title_path, self.size_title, max_content_w)
                bbox_t = draw.textbbox((0, 0), title_text, font=f_cover_title)
                tw = bbox_t[2] - bbox_t[0]
                draw.text(((self.w - tw) // 2, title_y), title_text, font=f_cover_title, fill=self.text_dark)

                accent_y = slide_data.get("accent_y", title_y + 210)
                f_cover_accent, _ = self.get_fitted_font(accent_text, self.font_accent_path, 205, max_content_w)
                bbox_a = draw.textbbox((0, 0), accent_text, font=f_cover_accent)
                aw = bbox_a[2] - bbox_a[0]
                ax = (self.w - aw) // 2
                draw.text((ax, accent_y), accent_text, font=f_cover_accent, fill=self.accent_color)

                if slide_data.get("show_underline", True):
                    underline_y = accent_y + (bbox_a[3] - bbox_a[1]) + 30
                    draw.line([(ax - 15, underline_y), (ax + aw + 15, underline_y)], fill=self.accent_color, width=16)
                    last_title_y = underline_y
                else:
                    last_title_y = accent_y + (bbox_a[3] - bbox_a[1])
            else:
                f_cover_title, _ = self.get_fitted_font(title_text, self.font_title_path, self.size_title, max_content_w)
                bbox_t = draw.textbbox((0, 0), title_text, font=f_cover_title)
                tw = bbox_t[2] - bbox_t[0]
                draw.text(((self.w - tw) // 2, title_y), title_text, font=f_cover_title, fill=self.text_dark)
                last_title_y = title_y + 180

            # 3. Icon Row (e.g. OpenAI, Claude, Notion, YouTube, X, Docker)
            icon_row = slide_data.get("icon_row") or slide_data.get("icons")
            icon_row_y = slide_data.get("icon_row_y", last_title_y + 110)
            if icon_row and isinstance(icon_row, list):
                icon_ims = []
                target_ih = slide_data.get("icon_h", 150)
                for item in icon_row:
                    ipath = self.resolve_icon(item) or self.resolve_brand_logo({"type": item})
                    if ipath and os.path.exists(ipath):
                        iraw = Image.open(ipath).convert("RGBA")
                        alpha = iraw.split()[-1].point(lambda x: 255 if x > 10 else 0).getbbox()
                        if alpha: iraw = iraw.crop(alpha)
                        scale_i = target_ih / iraw.height
                        iw = int(iraw.width * scale_i)
                        icon_ims.append(iraw.resize((iw, target_ih), Image.Resampling.LANCZOS))
                if icon_ims:
                    spacing = slide_data.get("icon_spacing", 65)
                    total_w = sum(img.width for img in icon_ims) + spacing * (len(icon_ims) - 1)
                    cur_x = (self.w - total_w) // 2
                    for img in icon_ims:
                        im.paste(img, (cur_x, icon_row_y + (target_ih - img.height) // 2), img)
                        cur_x += img.width + spacing
                    last_title_y = icon_row_y + target_ih

            # 4. Characters: Cover Trio, Cover Duo, or Single Celeb
            cover_trio = slide_data.get("cover_trio")
            cover_duo = slide_data.get("cover_duo")

            if cover_trio:
                has_left = bool(cover_trio.get("left") and os.path.exists(str(cover_trio.get("left"))))
                has_right = bool(cover_trio.get("right") and os.path.exists(str(cover_trio.get("right"))))
                target_l_h = cover_trio.get("left_h", 680)
                target_r_h = cover_trio.get("right_h", 680)
                default_c_h = 530 if (has_left or has_right) else 950
                target_c_h = cover_trio.get("center_h", default_c_h)

                is_grounded = cover_trio.get("grounded", True)
                bottom_offset = cover_trio.get("bottom_offset", 20)

                if is_grounded:
                    ly = baseline_y - target_l_h - bottom_offset
                    ry = baseline_y - target_r_h - bottom_offset
                    cy = baseline_y - target_c_h - bottom_offset
                else:
                    zone_top = last_title_y + 40
                    zone_bottom = baseline_y - 40
                    mid_y = (zone_top + zone_bottom) // 2
                    ly = mid_y - (target_l_h // 2)
                    ry = mid_y - (target_r_h // 2)
                    cy = mid_y - (target_c_h // 2)

                # Left Celeb
                left_path = cover_trio.get("left")
                if left_path and os.path.exists(left_path):
                    left_im = Image.open(left_path).convert("RGBA")
                    alpha_l = left_im.split()[-1].point(lambda x: 255 if x > 15 else 0).getbbox()
                    if alpha_l: left_im = left_im.crop(alpha_l)
                    scale_l = target_l_h / left_im.height
                    lw = int(left_im.width * scale_l)
                    left_scaled = left_im.resize((lw, target_l_h), Image.Resampling.LANCZOS)
                    lx = cover_trio.get("left_x", divider_margin - 80)
                    im.paste(left_scaled, (lx, ly), left_scaled)

                # Right Celeb
                right_path = cover_trio.get("right")
                if right_path and os.path.exists(right_path):
                    right_im = Image.open(right_path).convert("RGBA")
                    alpha_r = right_im.split()[-1].point(lambda x: 255 if x > 15 else 0).getbbox()
                    if alpha_r: right_im = right_im.crop(alpha_r)
                    scale_r = target_r_h / right_im.height
                    rw = int(right_im.width * scale_r)
                    right_scaled = right_im.resize((rw, target_r_h), Image.Resampling.LANCZOS)
                    rx = cover_trio.get("right_x", self.w - divider_margin + 80 - rw)
                    im.paste(right_scaled, (rx, ry), right_scaled)

                # Center Mascot
                center_path = cover_trio.get("center")
                if center_path and os.path.exists(center_path):
                    center_im = Image.open(center_path).convert("RGBA")
                    alpha_c = center_im.split()[-1].point(lambda x: 255 if x > 15 else 0).getbbox()
                    if alpha_c: center_im = center_im.crop(alpha_c)
                    scale_c = target_c_h / center_im.height
                    cw = int(center_im.width * scale_c)
                    center_scaled = center_im.resize((cw, target_c_h), Image.Resampling.LANCZOS)
                    cx = cover_trio.get("center_x", (self.w - cw) // 2)
                    im.paste(center_scaled, (cx, cy), center_scaled)

            elif cover_duo:
                zone_top = last_title_y + 30
                zone_bottom = baseline_y - 30
                mid_y = (zone_top + zone_bottom) // 2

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

            else:
                celeb_path = self.resolve_celebrity_image(slide_data)
                if celeb_path and os.path.exists(celeb_path):
                    c_im = Image.open(celeb_path).convert("RGBA")
                    alpha_c = c_im.split()[-1].point(lambda x: 255 if x > 15 else 0).getbbox()
                    if alpha_c: c_im = c_im.crop(alpha_c)
                    target_celeb_h = 1120
                    scale_c = target_celeb_h / c_im.height
                    cw = int(c_im.width * scale_c)
                    c_scaled = c_im.resize((cw, target_celeb_h), Image.Resampling.LANCZOS)
                    cx = (self.w - cw) // 2
                    cy = baseline_y - target_celeb_h
                    im.paste(c_scaled, (cx, cy), c_scaled)
                else:
                    visual_path = self.resolve_visual_asset(slide_data, post_id, output_path)
                    if visual_path and os.path.exists(visual_path):
                        v_im = Image.open(visual_path).convert("RGBA")
                        alpha_v = v_im.split()[-1].point(lambda x: 255 if x > 10 else 0).getbbox()
                        v_crop = v_im.crop(alpha_v) if alpha_v else v_im
                        target_char_h = slide_data.get("character_h") or slide_data.get("character_height", 950)
                        scale = target_char_h / v_crop.height
                        tw = int(v_crop.width * scale)
                        th = target_char_h
                        v_scaled = v_crop.resize((tw, th), Image.Resampling.LANCZOS)
                        vx = (self.w - tw) // 2
                        vy = baseline_y - th - slide_data.get("bottom_offset", 10)
                        im.paste(v_scaled, (vx, vy), v_scaled)

        # =========================================================================
        # CASE B: FORMAT 1 (TOOL SHOWCASE, SCREENSHOT, HOW-TO, STEP, TUTORIAL, RANKING)
        # =========================================================================
        elif format_type in ["format_1", "1", "product", "tool", "tutorial", "step", "ranking", "how_to"]:
            title_text = slide_data.get("title", "")
            title_y = slide_data.get("title_y", 170)
            f_slide_title, _ = self.get_fitted_font(title_text, self.font_title_path, 150, max_content_w)
            bbox_t = draw.textbbox((0, 0), title_text, font=f_slide_title)
            tw = bbox_t[2] - bbox_t[0]
            draw.text(((self.w - tw) // 2, title_y), title_text, font=f_slide_title, fill=self.text_dark)

            underline_y = title_y + bbox_t[3] + 20
            draw.line([((self.w - tw) // 2 - 20, underline_y), ((self.w + tw) // 2 + 20, underline_y)], fill=self.accent_color, width=14)

            # Screenshot Box
            screenshot_path = slide_data.get("screenshot") or slide_data.get("image")
            url = slide_data.get("url")
            screenshot_mode = slide_data.get("screenshot_mode", "desktop")

            if (not screenshot_path or not os.path.exists(screenshot_path)) and url:
                temp_dir = os.path.join("post-automation", "temp", "screenshots")
                os.makedirs(temp_dir, exist_ok=True)
                slug = slide_data.get("slug", f"slide_{slide_data.get('slide_number', 1)}")
                auto_screen_path = os.path.join(temp_dir, f"{slug}_{screenshot_mode}.png")
                try:
                    capture_screenshot(url, auto_screen_path, mode=screenshot_mode)
                    screenshot_path = auto_screen_path
                except Exception as e:
                    print(f"[Renderer] Screenshot capture failed for {url}: {e}")

            target_sw = 1860
            target_sh = slide_data.get("screenshot_h", 1050)
            sy = slide_data.get("screenshot_y", 490)

            if screenshot_path and os.path.exists(screenshot_path):
                s_raw = Image.open(screenshot_path).convert("RGB")
                scale_w = target_sw / s_raw.width
                s_scaled = s_raw.resize((target_sw, int(s_raw.height * scale_w)), Image.Resampling.LANCZOS)
                if s_scaled.height > target_sh:
                    s_cropped = s_scaled.crop((0, 0, target_sw, target_sh))
                else:
                    s_cropped = s_scaled
                    target_sh = s_cropped.height

                radius = 35
                mask = Image.new("L", (s_cropped.width, s_cropped.height), 0)
                ImageDraw.Draw(mask).rounded_rectangle([(0, 0), (s_cropped.width, s_cropped.height)], radius=radius, fill=255)
                s_cropped_rgba = s_cropped.convert("RGBA")
                s_cropped_rgba.putalpha(mask)

                shadow_pad = 40
                shadow = Image.new("RGBA", (s_cropped.width + shadow_pad * 2, s_cropped.height + shadow_pad * 2), (0, 0, 0, 0))
                ImageDraw.Draw(shadow).rounded_rectangle([(shadow_pad, shadow_pad + 12), (s_cropped.width + shadow_pad, s_cropped.height + shadow_pad + 12)], radius=radius, fill=(0, 0, 0, 65))
                shadow = shadow.filter(ImageFilter.GaussianBlur(20))

                sx = (self.w - s_cropped.width) // 2
                im.paste(shadow, (sx - shadow_pad, sy - shadow_pad), shadow)
                im.paste(s_cropped_rgba, (sx, sy), s_cropped_rgba)

            # Subtitle / Body Copy Lines below screenshot
            raw_body_lines = slide_data.get("body", [])
            if isinstance(raw_body_lines, str):
                raw_body_lines = [raw_body_lines]
            
            body_font = ImageFont.truetype(self.font_body_path, 92)
            widest_line = max(raw_body_lines, key=body_font.getlength, default="")
            f_body, _ = self.get_fitted_font(widest_line, self.font_body_path, 92, max_content_w)
            body_y_start = sy + target_sh + 70
            line_spacing = 120

            for i, line in enumerate(raw_body_lines):
                bbox_b = draw.textbbox((0, 0), line, font=f_body)
                bw = bbox_b[2] - bbox_b[0]
                draw.text(((self.w - bw) // 2, body_y_start + i * line_spacing), line, font=f_body, fill=self.text_dark)

            # Mini Pixel Art Character resting on baseline divider
            visual_path = self.resolve_visual_asset(slide_data, post_id, output_path)
            if visual_path and os.path.exists(visual_path):
                v_im = Image.open(visual_path).convert("RGBA")
                alpha_v = v_im.split()[-1].point(lambda x: 255 if x > 10 else 0).getbbox()
                if alpha_v: v_im = v_im.crop(alpha_v)
                target_char_h = slide_data.get("character_h", 500)
                scale_c = target_char_h / v_im.height
                cw = int(v_im.width * scale_c)
                v_scaled = v_im.resize((cw, target_char_h), Image.Resampling.LANCZOS)
                cx = (self.w - cw) // 2
                cy = baseline_y - target_char_h
                im.paste(v_scaled, (cx, cy), v_scaled)

        # =========================================================================
        # CASE C: FORMAT 3 (ONE-PAGE CHEAT SHEET, TECH STACK, CATEGORY PILLS)
        # =========================================================================
        elif format_type in ["format_3", "3", "stack", "one_page", "single_slide"]:
            title_text = slide_data.get("title", "Full Stack Tech Stack")
            title_y = slide_data.get("title_y", 180)
            f_slide_title, _ = self.get_fitted_font(title_text, self.font_title_path, 150, max_content_w)
            bbox_t = draw.textbbox((0, 0), title_text, font=f_slide_title)
            tw = bbox_t[2] - bbox_t[0]
            draw.text(((self.w - tw) // 2, title_y), title_text, font=f_slide_title, fill=self.text_dark)

            accent_text = slide_data.get("accent", "")
            if accent_text:
                accent_y = title_y + 190
                f_slide_accent, _ = self.get_fitted_font(accent_text, self.font_accent_path, 175, max_content_w)
                bbox_a = draw.textbbox((0, 0), accent_text, font=f_slide_accent)
                aw = bbox_a[2] - bbox_a[0]
                ax = (self.w - aw) // 2
                draw.text((ax, accent_y), accent_text, font=f_slide_accent, fill=self.accent_color)
                underline_y = accent_y + bbox_a[3] + 25
                draw.line([(ax - 15, underline_y), (ax + aw + 15, underline_y)], fill=self.accent_color, width=16)
                stack_y_start = underline_y + 80
            else:
                underline_y = title_y + bbox_t[3] + 20
                draw.line([((self.w - tw) // 2 - 20, underline_y), ((self.w + tw) // 2 + 20, underline_y)], fill=self.accent_color, width=14)
                stack_y_start = underline_y + 100

            stack_items = slide_data.get("stack_items") or slide_data.get("items", [])
            f_cat = ImageFont.truetype(self.font_title_path, 80)
            f_pill = ImageFont.truetype(self.font_body_path, 72)
            row_h = 175
            pill_h = 120

            for i, item in enumerate(stack_items):
                cur_row_y = stack_y_start + i * row_h
                cat_name = item.get("category", "")
                tool_name = item.get("tool", "") or item.get("name", "")
                badge_hex = item.get("badge_color", item.get("color", "#2D5FAF"))
                badge_rgb = hex_to_rgb(badge_hex) if isinstance(badge_hex, str) and badge_hex.startswith("#") else badge_hex

                # Category label on Left
                draw.text((safe_margin_x + 30, cur_row_y + 15), cat_name, font=f_cat, fill=self.text_dark)

                # Pill badge on Right
                bbox_tool = draw.textbbox((0, 0), tool_name, font=f_pill)
                tool_tw = bbox_tool[2] - bbox_tool[0]
                pill_w = tool_tw + 100
                pill_x = self.w - safe_margin_x - 30 - pill_w
                pill_y = cur_row_y + (row_h - pill_h) // 2

                draw.rounded_rectangle([pill_x, pill_y, pill_x + pill_w, pill_y + pill_h], radius=30, fill=badge_rgb)
                draw.text((pill_x + 50, pill_y + (pill_h - (bbox_tool[3] - bbox_tool[1])) // 2 - bbox_tool[1]), tool_name, font=f_pill, fill=(255, 255, 255))

        # =========================================================================
        # CASE D: FORMAT 2 (BRAND INSIGHT, CONTRAST, ENERGY BARS, COMPARISON)
        # =========================================================================
        else:
            title_text = slide_data.get("title", "")
            title_y = self.layout.get("title_y", 240)
            f_slide_title, _ = self.get_fitted_font(title_text, self.font_title_path, self.size_title, max_content_w)
            bbox_t = draw.textbbox((0, 0), title_text, font=f_slide_title)
            tw = bbox_t[2] - bbox_t[0]
            draw.text(((self.w - tw) // 2, title_y), title_text, font=f_slide_title, fill=self.text_dark)

            accent_text = slide_data.get("accent", "")
            accent_y = self.layout.get("accent_y", 440)
            f_slide_accent, _ = self.get_fitted_font(accent_text, self.font_accent_path, self.size_accent, max_content_w)
            bbox_a = draw.textbbox((0, 0), accent_text, font=f_slide_accent)
            aw = bbox_a[2] - bbox_a[0]
            ax = (self.w - aw) // 2
            draw.text((ax, accent_y), accent_text, font=f_slide_accent, fill=self.accent_color)

            underline_y = accent_y + bbox_a[3] + 25
            draw.line([(ax - 15, underline_y), (ax + aw + 15, underline_y)], fill=self.accent_color, width=16)

            graphic = slide_data.get("graphic")
            graphic_bottom = None
            if graphic is not None:
                graphic_y = underline_y + 72
                graphic_height = slide_data.get("graphic_height", 650)
                if not isinstance(graphic_height, int) or not 280 <= graphic_height <= 760:
                    raise ValueError("graphic_height must be an integer between 280 and 760")
                graphic_bottom = graphic_y + graphic_height
                draw_graphic(
                    draw, resolve_graphic(graphic),
                    (safe_margin_x, graphic_y, max_content_w, graphic_height), self, image=im,
                )

                # A concise takeaway turns the space between the checklist and
                # the mascot into a meaningful bridge instead of a dead zone.
                callout = slide_data.get("graphic_callout")
                if callout:
                    if not isinstance(callout, str) or not callout.strip():
                        raise ValueError("graphic_callout must be a non-empty string")
                    f_callout, _ = self.get_fitted_font(callout, self.font_title_path, 66, 1120, min_size=46)
                    bbox_c = draw.textbbox((0, 0), callout, font=f_callout)
                    callout_w = min(1280, bbox_c[2] - bbox_c[0] + 176)
                    callout_h = 126
                    callout_x = (self.w - callout_w) // 2
                    callout_y = graphic_bottom + 34
                    draw.rounded_rectangle(
                        (callout_x, callout_y, callout_x + callout_w, callout_y + callout_h),
                        radius=32, fill="#EBDCD0", outline=self.accent_color, width=5,
                    )
                    icon_x = callout_x + 66
                    icon_y = callout_y + callout_h // 2
                    draw.ellipse((icon_x - 25, icon_y - 25, icon_x + 25, icon_y + 25), fill=self.accent_color)
                    draw.line((icon_x - 12, icon_y + 1, icon_x - 3, icon_y + 11, icon_x + 15, icon_y - 12), fill="white", width=7)
                    draw.text((icon_x + 48, icon_y), callout, font=f_callout, fill=self.text_dark, anchor="lm")
                    graphic_bottom = callout_y + callout_h

            # Sub-variant D1: 16-Pixel Art Energy Bars (e.g. Hype vs Reality)
            energy_bars = None if graphic_bottom is not None else slide_data.get("energy_bars") or slide_data.get("bars")
            if energy_bars and isinstance(energy_bars, list):
                f_bar_label = ImageFont.truetype(self.font_title_path, 82)
                f_bar_val = ImageFont.truetype(self.font_title_path, 82)
                bar_y_start = underline_y + 110
                bar_h = 100
                bar_w = 1100
                spacing_bar = 160

                for i, b in enumerate(energy_bars):
                    by = bar_y_start + i * spacing_bar
                    label = b.get("label", "")
                    val = b.get("value", 50)
                    bcol = b.get("color", "#A53F29")
                    fill_col = hex_to_rgb(bcol) if isinstance(bcol, str) and bcol.startswith("#") else bcol

                    # Label Left
                    draw.text((safe_margin_x + 50, by + 10), label, font=f_bar_label, fill=self.text_dark)
                    
                    # Pixel Bar Center/Right
                    bx = safe_margin_x + 420
                    self.draw_pixel_bar(draw, bx, by, bar_w, bar_h, val, fill_col)

                    # Percentage Value Right
                    val_str = f"{val}%"
                    draw.text((bx + bar_w + 40, by + 10), val_str, font=f_bar_val, fill=self.text_dark)

            # Sub-variant D2: Brand Section
            brand_info = slide_data.get("brand", {})
            brand_y = self.layout.get("brand_y", 820)
            brand_card_bottom = None
            resolved_logo = self.resolve_brand_logo(brand_info) if graphic_bottom is None and not energy_bars else None
            if resolved_logo:
                with Image.open(resolved_logo) as source:
                    logo = source.convert("RGBA")
                alpha_bounds = logo.getchannel("A").getbbox()
                if alpha_bounds:
                    logo = logo.crop(alpha_bounds)
                    card_size = 288
                    card_x = (self.w - card_size) // 2
                    card_y = max(brand_y, underline_y + 40)
                    brand_card_bottom = card_y + card_size
                    draw.rounded_rectangle(
                        (card_x, card_y, card_x + card_size, brand_card_bottom),
                        radius=58, fill="white", outline="#B0A49A", width=4,
                    )
                    logo = ImageOps.contain(logo, (200, 200), Image.Resampling.LANCZOS)
                    logo_x = card_x + (card_size - logo.width) // 2
                    logo_y = card_y + (card_size - logo.height) // 2
                    im.paste(logo, (logo_x, logo_y), logo)

            # Sub-variant D3: Body Copy Lines (Psychological Contrast Quote)
            raw_body_lines = slide_data.get("body", [])
            body_bottom = graphic_bottom
            if raw_body_lines:
                safe_body_margin = 240
                max_body_w = self.w - 2 * safe_body_margin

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
                                if cur: final_body_lines.append(" ".join(cur))
                                cur = [w]
                        if cur: final_body_lines.append(" ".join(cur))

                num_lines = len(final_body_lines)
                if graphic_bottom is not None:
                    spacing = int(chosen_size * 1.35)
                    body_y_start = graphic_bottom + 40
                elif energy_bars:
                    spacing = int(chosen_size * 1.25)
                    body_y_start = underline_y + 110 + len(energy_bars) * 160 + 80
                elif num_lines >= 4:
                    spacing = int(chosen_size * 1.28)
                    body_y_start = 1040
                elif num_lines == 3:
                    spacing = int(chosen_size * 1.32)
                    body_y_start = 1110
                else:
                    spacing = int(chosen_size * 1.35)
                    body_y_start = 1200

                if brand_card_bottom is not None:
                    body_y_start = max(body_y_start, brand_card_bottom + 40)
                for i, line in enumerate(final_body_lines):
                    bbox_l = draw.textbbox((0, 0), line, font=chosen_font)
                    lw = bbox_l[2] - bbox_l[0]
                    line_x = (self.w - lw) // 2
                    line_y = body_y_start + i * spacing
                    if graphic_bottom is not None:
                        body_bottom = line_y + bbox_l[3]
                        if body_bottom > baseline_y - 40 or lw > max_body_w:
                            raise ValueError("Format 2 graphic slide needs shorter body text")
                    elif brand_card_bottom is not None:
                        body_bottom = max(body_bottom or 0, line_y + bbox_l[3])
                    draw.text((line_x, line_y), line, font=chosen_font, fill=self.text_dark)

            # Mascot Illustration: Resting on baseline divider
            visual_path = self.resolve_visual_asset(slide_data, post_id, output_path)
            char_limit = baseline_y - body_bottom - 76 if body_bottom is not None else None
            if visual_path and os.path.exists(visual_path) and (char_limit is None or char_limit >= 180):
                v_im = Image.open(visual_path).convert("RGBA")
                alpha_v = v_im.split()[-1].point(lambda x: 255 if x > 10 else 0).getbbox()
                v_crop = v_im.crop(alpha_v) if alpha_v else v_im

                aspect = v_crop.width / v_crop.height
                max_w = self.w - 2 * divider_margin

                custom_char_h = slide_data.get("character_h") or slide_data.get("character_height")
                if char_limit is not None:
                    default_h = 750 if aspect >= 1.25 else self.layout.get("character_target_height", 780)
                    if graphic_bottom is not None and not custom_char_h:
                        # Checklist slides still need enough visual weight below the list.
                        # The available vertical area remains the hard boundary, while this
                        # cap prevents a tall mascot from crowding the footer.
                        char_limit = min(char_limit, 850)
                    target_h = min(custom_char_h or default_h, char_limit)
                    scale = min(target_h / v_crop.height, max_w / v_crop.width)
                    tw, th = max(1, int(v_crop.width * scale)), max(1, int(v_crop.height * scale))
                    v_scaled = v_crop.resize((tw, th), Image.Resampling.LANCZOS)
                elif aspect >= 1.25:
                    target_h = custom_char_h or 750
                    scale = target_h / v_crop.height
                    if int(v_crop.width * scale) > max_w:
                        scale = max_w / v_crop.width
                    tw = int(v_crop.width * scale)
                    th = int(v_crop.height * scale)
                    v_scaled = v_crop.resize((tw, th), Image.Resampling.LANCZOS)
                else:
                    target_h = custom_char_h or self.layout.get("character_target_height", 780)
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
        draw.line([(divider_margin, baseline_y), (self.w - divider_margin, baseline_y)], fill=self.divider_color, width=div_w)

        handle = self.branding.get("author_handle", "@minhkwan")
        save_text = self.branding.get("footer_save_text", "Lưu lại")
        footer_y = self.layout.get("footer_y", 2542)
        icon_h = self.layout.get("footer_icon_height", 62)

        # Left: "@minhkwan"
        bbox_h = draw.textbbox((0, 0), handle, font=f_footer)
        draw.text((divider_margin, footer_y + (icon_h - (bbox_h[3] - bbox_h[1])) // 2 - bbox_h[1]), handle, font=f_footer, fill=self.text_dark)

        # Right: "Lưu lại" + Bookmark Icon
        bm_path = "post-automation/assets/icons/bookmark.png"
        if os.path.exists(bm_path):
            bm_icon = Image.open(bm_path).convert("RGBA")
            scale_bm = icon_h / bm_icon.height
            bm_scaled = bm_icon.resize((int(bm_icon.width * scale_bm), icon_h), Image.Resampling.LANCZOS)

            bbox_s = draw.textbbox((0, 0), save_text, font=f_footer)
            sw = bbox_s[2] - bbox_s[0]
            right_end = self.w - divider_margin
            bm_x = right_end - bm_scaled.width
            save_x = bm_x - 25 - sw
            draw.text((save_x, footer_y + (icon_h - (bbox_s[3] - bbox_s[1])) // 2 - bbox_s[1]), save_text, font=f_footer, fill=self.text_dark)
            im.paste(bm_scaled, (bm_x, footer_y), bm_scaled)

        output_path = os.path.normpath(output_path)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        im.save(output_path, "PNG", quality=95)
        return output_path
