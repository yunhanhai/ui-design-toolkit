#!/usr/bin/env python3
"""Export starter color roles after checking their opaque sRGB contrast pairs."""

import argparse
import json
from pathlib import Path
import re

PALETTE_PATH = Path(__file__).resolve().parents[1] / "data" / "palettes.json"
COLOR_PATTERN = re.compile(r"#[0-9a-fA-F]{6}")
PAIRS = (
    ("text", "canvas", 4.5),
    ("text", "surface", 4.5),
    ("muted", "canvas", 4.5),
    ("muted", "surface", 4.5),
    ("on-action", "action", 4.5),
    ("on-danger", "danger", 4.5),
    ("border", "surface", 3.0),
    ("focus", "canvas", 3.0),
    ("focus", "surface", 3.0),
)


def luminance(color):
    if not isinstance(color, str) or not COLOR_PATTERN.fullmatch(color):
        raise ValueError("Expected an opaque six-digit sRGB hex color")
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
              for value in channels]
    return sum(value * weight for value, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(foreground, background):
    lower, upper = sorted((luminance(foreground), luminance(background)))
    return (upper + 0.05) / (lower + 0.05)


def inspect_palette(name, palette):
    colors = palette["colors"]
    for color in colors.values():
        luminance(color)
    checks = []
    for foreground, background, minimum in PAIRS:
        ratio = contrast(colors[foreground], colors[background])
        if ratio < minimum:
            raise ValueError(f"{name} {foreground}/{background} is below {minimum} to 1")
        checks.append({
            "foreground": foreground,
            "background": background,
            "ratio": round(ratio, 3),
            "minimum": minimum,
        })
    return {"name": name, "description": palette["description"], "colors": colors, "checks": checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Bundled palette name, such as neutral, warm, or dark.")
    parser.add_argument("--format", choices=("css", "json"), default="css")
    args = parser.parse_args()
    try:
        palettes = json.loads(PALETTE_PATH.read_text(encoding="utf-8"))
        if args.name not in palettes:
            parser.error("unknown palette, choose " + ", ".join(palettes))
        result = inspect_palette(args.name, palettes[args.name])
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Could not export the palette. {error}\n")
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    print(f"/* {result['name']} | {result['description']} */")
    print("/* Computed opaque sRGB pairs. Verify the rendered component states. */")
    print(":root {")
    for role, color in result["colors"].items():
        print(f"  --ui-{role}: {color};")
    print("}")


if __name__ == "__main__":
    main()
