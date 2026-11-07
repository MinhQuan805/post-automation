# -*- coding: utf-8 -*-
"""
Helper utilities for post automation system.
"""

import os
from datetime import datetime

def hex_to_rgb(hex_str):
    """Convert hex color string (e.g. #F4ECE1) to RGB tuple."""
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def parse_date_folder(date_str, format_pattern="%Y/%m/%d"):
    """
    Parse a date string (YYYY-MM-DD) into folder subpath.
    Falls back to current date if invalid or missing.
    """
    if not date_str:
        dt = datetime.now()
    else:
        try:
            dt = datetime.strptime(date_str, "%Y-%m-%d")
        except Exception:
            dt = datetime.now()
    return dt.strftime(format_pattern)

def resolve_path(relative_or_absolute_path, base_dir=None):
    """Ensure path is resolved relative to base_dir or workspace root."""
    if os.path.isabs(relative_or_absolute_path):
        return relative_or_absolute_path
    if base_dir and not os.path.exists(relative_or_absolute_path):
        joined = os.path.join(base_dir, relative_or_absolute_path)
        if os.path.exists(joined):
            return joined
    return relative_or_absolute_path
