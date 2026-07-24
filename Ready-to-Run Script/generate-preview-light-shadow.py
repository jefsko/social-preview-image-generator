#!/usr/bin/env python3
"""
generate-preview-prev-shadow.py

Create a social preview image from a source screenshot.

This version is tuned to produce the softer "prev" style shadow:
- more diffused
- lighter opacity
- less directional / less defined

Example:
    python generate-preview-prev-shadow.py --input page.png --output preview.png
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter


CANVAS_WIDTH = 1200
CANVAS_HEIGHT = 630
BACKGROUND_COLOR = (245, 247, 250, 255)  # #f5f7fa
VERTICAL_MARGIN_RATIO = 0.05

# Softer "prev" shadow style
SHADOW_RECT_INSET = 14
SHADOW_RECT_ALPHA = 42
SHADOW_BLUR_RADIUS = 48
SHADOW_COLOR_ALPHA = 88
SHADOW_OFFSET_X = 6
SHADOW_OFFSET_Y = 8


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a 1200x630 preview image from a screenshot."
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to the source screenshot image.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Path to the output PNG file.",
    )
    return parser.parse_args()


def build_preview(input_path: Path, output_path: Path) -> None:
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    src = Image.open(input_path).convert("RGBA")

    canvas = Image.new("RGBA", (CANVAS_WIDTH, CANVAS_HEIGHT), BACKGROUND_COLOR)

    vertical_margin = int(CANVAS_HEIGHT * VERTICAL_MARGIN_RATIO)
    max_image_height = CANVAS_HEIGHT - (2 * vertical_margin)

    scale = max_image_height / src.height
    new_width = int(src.width * scale)
    new_height = int(src.height * scale)

    resized = src.resize((new_width, new_height), Image.LANCZOS)

    x = (CANVAS_WIDTH - new_width) // 2
    y = (CANVAS_HEIGHT - new_height) // 2

    shadow = Image.new("RGBA", (new_width, new_height), (0, 0, 0, 0))
    alpha = Image.new("L", (new_width, new_height), 0)

    draw = ImageDraw.Draw(alpha)
    draw.rectangle(
        [
            SHADOW_RECT_INSET,
            SHADOW_RECT_INSET,
            new_width - SHADOW_RECT_INSET,
            new_height - SHADOW_RECT_INSET,
        ],
        fill=SHADOW_RECT_ALPHA,
    )

    alpha = alpha.filter(ImageFilter.GaussianBlur(SHADOW_BLUR_RADIUS))

    shadow_color = Image.new(
        "RGBA",
        (new_width, new_height),
        (0, 0, 0, SHADOW_COLOR_ALPHA),
    )
    shadow = Image.composite(
        shadow_color,
        Image.new("RGBA", (new_width, new_height), (0, 0, 0, 0)),
        alpha,
    )

    canvas.paste(
        shadow,
        (x + SHADOW_OFFSET_X, y + SHADOW_OFFSET_Y),
        shadow,
    )
    canvas.paste(resized, (x, y), resized)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output_path, format="PNG", optimize=True)


def main() -> int:
    args = parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    try:
        build_preview(input_path, output_path)
        print(f"Preview image saved to: {output_path.resolve()}")
        return 0
    except ModuleNotFoundError:
        print(
            "Missing dependency: Pillow. Install it with:\n"
            "pip install pillow",
            file=sys.stderr,
        )
        return 1
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
