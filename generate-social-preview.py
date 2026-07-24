#!/usr/bin/env python3
"""Generate a clean 1200 x 630 social preview image from one screenshot.

The utility accepts PNG and JPEG screenshots, preserves the complete source
image with contain fitting, places it on a light-gray canvas, adds a subtle
soft shadow, and writes an opaque PNG without overwriting existing output.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageOps, UnidentifiedImageError
except ModuleNotFoundError:
    print(
        "Error: Pillow is not installed.\n"
        "Install the required dependency with:\n"
        "  py -m pip install -r .\\requirements.txt",
        file=sys.stderr,
    )
    raise SystemExit(3)


# 1200 x 630 is a broadly compatible Open Graph and social-preview default.
CANVAS_WIDTH = 1200
CANVAS_HEIGHT = 630
BACKGROUND_COLOR = "#f5f7fa"
CANVAS_MARGIN = 28
SHADOW_BLUR_RADIUS = 24
SHADOW_OPACITY = 36
SHADOW_OFFSET_X = 4
SHADOW_OFFSET_Y = 8
UPSCALE_WARNING_THRESHOLD = 1.25

SUPPORTED_INPUT_EXTENSIONS = (".png", ".jpg", ".jpeg")
OUTPUT_EXTENSION = ".png"
RESAMPLING_FILTER = Image.Resampling.LANCZOS


class PreviewError(Exception):
    """Expected user-facing error with a concise actionable message."""


def build_argument_parser() -> argparse.ArgumentParser:
    """Create the command-line parser and its built-in examples."""
    description = (
        "Turn one PNG or JPEG screenshot into a clean 1200 x 630 PNG "
        "social preview image."
    )
    epilog = """Supported input formats: PNG, JPG, JPEG
Default output: preview.png
Extensionless input search order: .png, .jpg, .jpeg

Examples:
  py .\\generate-social-preview.py --input ".\\input.png"
  py .\\generate-social-preview.py --input ".\\input"
  py .\\generate-social-preview.py --input ".\\screenshots\\home-page.jpg" --output ".\\home-preview"

Use -h or --help to display this help.
"""
    parser = argparse.ArgumentParser(
        description=description,
        epilog=epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--input",
        required=True,
        metavar="PATH",
        help=(
            "Source PNG, JPG, or JPEG path. If the extension is omitted, "
            "the script checks .png, .jpg, then .jpeg."
        ),
    )
    parser.add_argument(
        "--output",
        default="preview.png",
        metavar="PATH",
        help="Output PNG path. Defaults to preview.png; .png is added if omitted.",
    )
    return parser


def absolute_path(path: Path) -> Path:
    """Return a normalized absolute path without requiring it to exist."""
    return path.expanduser().resolve(strict=False)


def resolve_input_path(raw_input: str) -> Path:
    """Resolve an explicit or extensionless input path.

    Extensionless input checks PNG before JPG and JPEG so behavior remains
    deterministic when more than one matching file exists.
    """
    supplied = Path(raw_input).expanduser()
    suffix = supplied.suffix.lower()

    if suffix:
        if suffix not in SUPPORTED_INPUT_EXTENSIONS:
            supported = ", ".join(SUPPORTED_INPUT_EXTENSIONS)
            raise PreviewError(
                f"Unsupported input extension '{supplied.suffix}'. "
                f"Supported extensions: {supported}."
            )
        resolved = absolute_path(supplied)
        if not resolved.exists():
            raise PreviewError(f"Input file not found: {resolved}")
        if not resolved.is_file():
            raise PreviewError(f"Input path is not a file: {resolved}")
        return resolved

    checked = [absolute_path(Path(f"{supplied}{extension}")) for extension in SUPPORTED_INPUT_EXTENSIONS]
    matches = [candidate for candidate in checked if candidate.is_file()]
    if not matches:
        checked_text = "\n".join(f"  - {candidate}" for candidate in checked)
        raise PreviewError(
            "No supported input file was found. Checked:\n" + checked_text
        )
    return matches[0]


def resolve_output_path(raw_output: str) -> Path:
    """Validate the output extension and require an existing directory."""
    supplied = Path(raw_output).expanduser()
    if not supplied.suffix:
        supplied = supplied.with_suffix(OUTPUT_EXTENSION)
    elif supplied.suffix.lower() != OUTPUT_EXTENSION:
        raise PreviewError(
            f"Unsupported output extension '{supplied.suffix}'. "
            "Version 1.0.1 writes PNG files only."
        )

    resolved = absolute_path(supplied)
    parent = resolved.parent
    if not parent.exists():
        raise PreviewError(f"Output directory does not exist: {parent}")
    if not parent.is_dir():
        raise PreviewError(f"Output parent is not a directory: {parent}")
    if not os.access(parent, os.W_OK):
        raise PreviewError(f"Output directory is not writable: {parent}")
    return resolved


def choose_available_output_path(requested: Path) -> tuple[Path, bool]:
    """Choose -2, -3, and later suffixes instead of overwriting a file."""
    if not requested.exists():
        return requested, False

    number = 2
    while True:
        candidate = requested.with_name(f"{requested.stem}-{number}{requested.suffix}")
        if not candidate.exists():
            return candidate, True
        number += 1


def open_and_normalize_image(input_path: Path) -> Image.Image:
    """Open, orient, fully decode, and normalize the source as RGBA."""
    try:
        with Image.open(input_path) as opened:
            if opened.format not in {"PNG", "JPEG"}:
                raise PreviewError(
                    f"Unsupported decoded image format {opened.format!r}. "
                    "Version 1.0.1 accepts PNG and JPEG images only."
                )
            # EXIF orientation is common in JPEGs from phones and cameras.
            oriented = ImageOps.exif_transpose(opened)
            oriented.load()
            if oriented.width <= 0 or oriented.height <= 0:
                raise PreviewError(f"Input image has invalid dimensions: {oriented.size}")
            return oriented.convert("RGBA")
    except PreviewError:
        raise
    except UnidentifiedImageError as exc:
        raise PreviewError(
            f"Input is not a valid or decodable image: {input_path}\n"
            f"Pillow error: {exc}"
        ) from exc
    except (OSError, ValueError) as exc:
        raise PreviewError(
            f"Input image could not be opened: {input_path}\n"
            f"Underlying error: {exc}"
        ) from exc


def calculate_contain_geometry(source_width: int, source_height: int) -> tuple[float, int, int, int, int]:
    """Calculate contain scaling and centered placement.

    Both width and height constrain the scale. The usable area reserves the
    minimum canvas margin plus enough room for blur and shadow offsets so the
    screenshot and visible shadow remain within the canvas.
    """
    horizontal_reserve = CANVAS_MARGIN + (2 * SHADOW_BLUR_RADIUS) + abs(SHADOW_OFFSET_X)
    vertical_reserve = CANVAS_MARGIN + (2 * SHADOW_BLUR_RADIUS) + abs(SHADOW_OFFSET_Y)
    available_width = CANVAS_WIDTH - (2 * horizontal_reserve)
    available_height = CANVAS_HEIGHT - (2 * vertical_reserve)

    if available_width <= 0 or available_height <= 0:
        raise PreviewError("Visual constants leave no usable canvas area.")

    scale = min(available_width / source_width, available_height / source_height)
    resized_width = max(1, round(source_width * scale))
    resized_height = max(1, round(source_height * scale))
    x = (CANVAS_WIDTH - resized_width) // 2
    y = (CANVAS_HEIGHT - resized_height) // 2

    if x < 0 or y < 0:
        raise PreviewError("Calculated image placement would be outside the canvas.")

    return scale, resized_width, resized_height, x, y


def compose_preview(source: Image.Image) -> tuple[Image.Image, float, tuple[int, int, int, int]]:
    """Resize the source, render a full-canvas shadow, and compose the preview."""
    scale, width, height, x, y = calculate_contain_geometry(source.width, source.height)
    resized = source.resize((width, height), RESAMPLING_FILTER)

    canvas = Image.new("RGBA", (CANVAS_WIDTH, CANVAS_HEIGHT), BACKGROUND_COLOR)

    # A full-canvas mask allows the blur to dissipate without being clipped by
    # an image-sized temporary layer.
    shadow_mask = Image.new("L", (CANVAS_WIDTH, CANVAS_HEIGHT), 0)
    shadow_draw = ImageDraw.Draw(shadow_mask)
    shadow_left = x + SHADOW_OFFSET_X
    shadow_top = y + SHADOW_OFFSET_Y
    shadow_draw.rectangle(
        (shadow_left, shadow_top, shadow_left + width - 1, shadow_top + height - 1),
        fill=SHADOW_OPACITY,
    )
    shadow_mask = shadow_mask.filter(ImageFilter.GaussianBlur(SHADOW_BLUR_RADIUS))
    shadow_layer = Image.new("RGBA", (CANVAS_WIDTH, CANVAS_HEIGHT), (0, 0, 0, 0))
    shadow_layer.putalpha(shadow_mask)
    canvas = Image.alpha_composite(canvas, shadow_layer)
    canvas.alpha_composite(resized, (x, y))

    # RGB removes transparency from the final file for broad crawler support.
    final_image = canvas.convert("RGB")
    return final_image, scale, (x, y, width, height)


def save_and_validate_output(image: Image.Image, output_path: Path) -> None:
    """Save losslessly, then reopen and verify format, size, and opacity mode."""
    try:
        image.save(output_path, format="PNG", optimize=True)
    except (OSError, ValueError) as exc:
        raise PreviewError(
            f"Output file could not be saved: {output_path}\n"
            f"Underlying error: {exc}"
        ) from exc

    try:
        with Image.open(output_path) as generated:
            generated.load()
            if generated.format != "PNG":
                raise PreviewError(
                    f"Generated output validation failed: expected PNG, got {generated.format!r}."
                )
            if generated.size != (CANVAS_WIDTH, CANVAS_HEIGHT):
                raise PreviewError(
                    "Generated output validation failed: expected "
                    f"{CANVAS_WIDTH} x {CANVAS_HEIGHT}, got {generated.width} x {generated.height}."
                )
            if generated.mode != "RGB":
                raise PreviewError(
                    f"Generated output validation failed: expected RGB, got {generated.mode}."
                )
    except PreviewError:
        raise
    except (OSError, ValueError, UnidentifiedImageError) as exc:
        raise PreviewError(
            f"Generated output could not be reopened or validated: {output_path}\n"
            f"Underlying error: {exc}"
        ) from exc


def print_warnings(source: Image.Image, scale: float) -> None:
    """Report quality or presentation caveats without blocking generation."""
    if scale >= UPSCALE_WARNING_THRESHOLD:
        print(
            f"Warning: source image is being enlarged to {scale:.2f}x; "
            "sharpness may be reduced.",
            file=sys.stderr,
        )

    aspect_ratio = source.width / source.height
    if aspect_ratio >= 4.0 or aspect_ratio <= 0.25:
        print(
            "Warning: the source has an extreme aspect ratio; contain fitting "
            "may make it appear small on the preview canvas.",
            file=sys.stderr,
        )


def run(args: argparse.Namespace) -> int:
    """Resolve paths, build the preview, validate it, and report completion."""
    try:
        input_path = resolve_input_path(args.input)
        requested_output = resolve_output_path(args.output)

        if os.path.normcase(str(input_path)) == os.path.normcase(str(requested_output)):
            raise PreviewError(
                "Input and requested output resolve to the same file: "
                f"{input_path}"
            )

        actual_output, incremented = choose_available_output_path(requested_output)
        source = open_and_normalize_image(input_path)
        final_image, scale, _geometry = compose_preview(source)
        print_warnings(source, scale)
        save_and_validate_output(final_image, actual_output)

        print(f"Input file:      {input_path}")
        print(f"Input dimensions: {source.width} x {source.height}")
        print(f"Requested output: {requested_output}")
        if incremented:
            print(f"Output file already exists: {requested_output}")
            print(f"Using available filename:   {actual_output}")
        print(f"Actual output:   {actual_output}")
        print("Output format:   PNG (opaque RGB)")
        print(f"Output dimensions: {CANVAS_WIDTH} x {CANVAS_HEIGHT}")
        print("Created social preview image successfully.")
        return 0
    except PreviewError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


def main() -> int:
    parser = build_argument_parser()
    help_requested = any(token in {"-h", "--help"} for token in sys.argv[1:])
    input_present = any(
        token == "--input" or token.startswith("--input=") for token in sys.argv[1:]
    )
    if not help_requested and not input_present:
        parser.print_help(sys.stderr)
        print("Error: the --input argument is required.", file=sys.stderr)
        return 2
    args = parser.parse_args()
    return run(args)


if __name__ == "__main__":
    raise SystemExit(main())
