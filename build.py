#!/usr/bin/env python3
"""Fill src/theme with each accent from palette.json, and write the kitty themes."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent


def blend(hex_color, page):
    """The color seen when a hex, possibly with transparency, lies over the page."""
    channels = [int(hex_color[i : i + 2], 16) / 255 for i in range(1, len(hex_color), 2)]
    alpha = channels.pop() if len(channels) == 4 else 1
    return [c * alpha + p * (1 - alpha) for c, p in zip(channels, page)]


def contrast(a, b):
    def luminance(rgb):
        r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    low, high = sorted((luminance(a), luminance(b)))
    return (high + 0.05) / (low + 0.05)


def check(name, text, background, least, page="#000000"):
    page = blend(page, [0, 0, 0])
    ratio = contrast(blend(text, page), blend(background, page))
    if ratio < least:
        raise SystemExit(f"{name} is only {ratio:.2f}:1, below {least}")


def variants():
    """Every accent in light and dark: its name, accent, mode and colors."""
    palette = json.loads((ROOT / "palette.json").read_text())
    roles = json.loads((ROOT / "src/roles.json").read_text())
    for accent, modes in palette["accent"].items():
        for mode, shades in modes.items():
            colors = {f"gray-{step}": color["hex"] for step, color in palette["gray"].items()}
            colors |= {name: color["hex"] for name, color in shades.items()}
            colors |= {name: color[mode]["hex"] for name, color in palette["signal"].items()}
            colors["highlight"] = palette["highlight"][mode]["hex"]
            # A role names another color, or is a hex of its own.
            colors |= {role: colors.get(value, value) for role, value in roles[mode].items()}
            yield f"Knurl {accent.title()} {mode.title()}", accent, mode, colors


def fill(template, colors):
    return re.sub(r"\{([a-z0-9-]+)\}", lambda match: colors[match[1]], template)


template = (ROOT / "src/theme.conf").read_text()
(ROOT / "themes").mkdir(exist_ok=True)
for name, accent, mode, colors in variants():
    file = name.replace(" ", "_") + ".conf"
    theme = fill(template, colors | {"name": name, "file": file, "accent": accent.title(), "mode": mode})
    look = dict(re.findall(r"^(\w+)\s+(#\w+)$", theme, re.M))
    page = look["background"]
    for index in range(16):
        # 0 is black, which programs use for backgrounds more than for text.
        check(f"{name}: color {index}", look[f"color{index}"], page, 4.5 if index else 1.5)
    check(f"{name}: text", look["foreground"], page, 7)
    check(f"{name}: selected text", look["selection_foreground"], look["selection_background"], 4.5)
    check(f"{name}: link", look["url_color"], page, 4.5)
    for tab in "active_tab", "inactive_tab":
        check(f"{name}: {tab}", look[f"{tab}_foreground"], look[f"{tab}_background"], 4.5)
    check(f"{name}: active border", look["active_border_color"], page, 3)
    check(f"{name}: bell border", look["bell_border_color"], page, 3)
    (ROOT / "themes" / file).write_text(theme)
    print(name)
