# -*- coding: utf-8 -*-
"""
Process transparent PNG cutouts for all celebrity portraits using u2netp.
"""

import os
import sys
from rembg import remove, new_session
from PIL import Image

# Ensure UTF-8 output
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

celeb_dir = "post-automation/assets/celebrities"
session = new_session("u2netp")

files = [f for f in os.listdir(celeb_dir) if f.lower().endswith(('.jpg', '.png')) and not f.endswith('_cutout.png')]
print(f"Bắt đầu tách nền tự động cho {len(files)} nhân vật nổi tiếng...")

for fn in files:
    in_p = os.path.join(celeb_dir, fn)
    base_name = os.path.splitext(fn)[0]
    out_p = os.path.join(celeb_dir, f"{base_name}_cutout.png")

    try:
        im = Image.open(in_p)
        # Limit max dimension to 1200px for speed and memory efficiency
        if max(im.size) > 1200:
            im.thumbnail((1200, 1200), Image.Resampling.LANCZOS)
        
        cutout = remove(im, session=session)
        # Trim transparent margins
        alpha = cutout.split()[-1]
        bbox = alpha.point(lambda x: 255 if x > 10 else 0).getbbox()
        if bbox:
            cutout = cutout.crop(bbox)
        
        cutout.save(out_p, "PNG")
        print(f"  [Đã tách nền] {base_name} -> {os.path.basename(out_p)} ({cutout.size})")
    except Exception as e:
        print(f"  [Lỗi] {fn}: {e}")

print("\nHoàn tất tách nền toàn bộ nhân vật nổi tiếng!")
