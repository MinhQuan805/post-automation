# -*- coding: utf-8 -*-
"""
Celebrity Portrait Downloader
Fetches high-resolution official portraits from Wikipedia / Wikimedia Commons
and saves them to post-automation/assets/celebrities/
"""

import os
import sys
import json
import urllib.request

# Ensure UTF-8 console output
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

CELEBRITY_REGISTRY = {
    "sam_altman": {
        "name": "Sam Altman",
        "wiki_title": "Sam_Altman",
        "niche": "Tech, AI, OpenAI, ChatGPT",
        "hook_role": "Vị thế công nghệ, làn sóng AI"
    },
    "elon_musk": {
        "name": "Elon Musk",
        "wiki_title": "Elon_Musk",
        "niche": "Đột phá, Tốc độ, Tesla, SpaceX, xAI",
        "hook_role": "Tư duy điên rồ, làm việc cường độ cao"
    },
    "steve_jobs": {
        "name": "Steve Jobs",
        "wiki_title": "Steve_Jobs",
        "niche": "Sản phẩm, Thẩm mỹ, Apple, Tối giản",
        "hook_role": "Bán tầm nhìn, thiết kế đỉnh cao"
    },
    "jensen_huang": {
        "name": "Jensen Huang",
        "wiki_title": "Jensen_Huang",
        "niche": "NVIDIA, Chip AI, Doanh thu tỷ đô",
        "hook_role": "Bậc thầy thời cơ, hạ tầng AI"
    },
    "mark_zuckerberg": {
        "name": "Mark Zuckerberg",
        "wiki_title": "Mark_Zuckerberg",
        "niche": "Meta, Thuật toán, Phân phối, Mạng xã hội",
        "hook_role": "Chiếm lĩnh thị trường, tối ưu giữ chân"
    },
    "jonah_hill": {
        "name": "Jonah Hill (Wolf of Wall Street)",
        "wiki_title": "Jonah_Hill",
        "niche": "Kiếm tiền, Bán hàng, Sói Già Phố Wall",
        "hook_role": "Business ideas that always work (Minh Kwan signature style)"
    },
    "leonardo_dicaprio": {
        "name": "Leonardo DiCaprio",
        "wiki_title": "Leonardo_DiCaprio",
        "niche": "Nghệ thuật chốt Sale, Đẳng cấp, Quyền lực",
        "hook_role": "Sự tự tin, thôi miên khách hàng"
    },
    "warren_buffett": {
        "name": "Warren Buffett",
        "wiki_title": "Warren_Buffett",
        "niche": "Đầu tư, Tích sản, Lãi kép, Bền vững",
        "hook_role": "Tư duy dài hạn, sự kiên nhẫn"
    },
    "cillian_murphy": {
        "name": "Cillian Murphy (Thomas Shelby)",
        "wiki_title": "Cillian_Murphy",
        "niche": "Kỷ luật, Lạnh lùng, Chiến lược, Peaky Blinders",
        "hook_role": "Tập trung thầm lặng, tâm lý học hành vi"
    },
    "keanu_reeves": {
        "name": "Keanu Reeves (John Wick)",
        "wiki_title": "Keanu_Reeves",
        "niche": "Chuyên nghiệp, Kiên định, Bất khả chiến bại",
        "hook_role": "Nói ít làm nhiều, hành động thực tế"
    },
    "mrbeast": {
        "name": "MrBeast (Jimmy Donaldson)",
        "wiki_title": "MrBeast",
        "niche": "Viral, Giữ chân người xem, Content Creator",
        "hook_role": "Bí quyết thuật toán, ý tưởng triệu view"
    }
}

def get_wiki_image_url(title):
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(title)}"
    req = urllib.request.Request(url, headers={"User-Agent": "MinhKwanBot/1.0 (contact@minhkwan.com)"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            orig = data.get("originalimage", {})
            thumb = data.get("thumbnail", {})
            return orig.get("source") or thumb.get("source")
    except Exception as e:
        print(f"  [Lỗi API] {title}: {e}")
        return None

def download_all_celebrities(output_dir="post-automation/assets/celebrities"):
    os.makedirs(output_dir, exist_ok=True)
    print(f"\n=======================================================")
    print(f"Bắt đầu tự động tải ảnh chân dung nhân vật nổi tiếng")
    print(f"Thư mục lưu trữ: {output_dir}")
    print(f"Tổng số nhân vật: {len(CELEBRITY_REGISTRY)}")
    print(f"=======================================================\n")

    catalog = {}
    success_count = 0

    for key, info in CELEBRITY_REGISTRY.items():
        name = info["name"]
        wiki_title = info["wiki_title"]
        print(f"-> Đang tải: {name}...")

        img_url = get_wiki_image_url(wiki_title)
        if not img_url:
            continue

        ext = ".jpg"
        if ".png" in img_url.lower():
            ext = ".png"

        fn = f"{key}{ext}"
        out_path = os.path.join(output_dir, fn)

        try:
            req = urllib.request.Request(img_url, headers={"User-Agent": "MinhKwanBot/1.0 (contact@minhkwan.com)"})
            with urllib.request.urlopen(req, timeout=15) as resp, open(out_path, "wb") as f:
                f.write(resp.read())

            file_size_kb = os.path.getsize(out_path) / 1024
            print(f"   [Thành công] Đã lưu: {fn} ({file_size_kb:.1f} KB)")
            success_count += 1

            catalog[key] = {
                "name": name,
                "file": fn,
                "path": out_path.replace("\\", "/"),
                "niche": info["niche"],
                "hook_role": info["hook_role"]
            }
        except Exception as e:
            print(f"   [Thất bại] Không thể tải {name}: {e}")

    # Save catalog
    catalog_path = os.path.join(output_dir, "celebrities.json")
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)

    print(f"\n[Hoàn tất] Đã tải thành công {success_count}/{len(CELEBRITY_REGISTRY)} nhân vật!")
    print(f"File danh mục đã lưu tại: {catalog_path}\n")
    return catalog

if __name__ == "__main__":
    download_all_celebrities()
