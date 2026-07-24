# Social Preview Image Generator v1.0.0 User Guide

## Contents

- [1. Purpose](#1-purpose)
- [2. Command syntax](#2-command-syntax)
- [3. Supported input](#3-supported-input)
- [4. Output rules](#4-output-rules)
- [5. Canvas and visual defaults](#5-canvas-and-visual-defaults)
- [6. Scaling, margins, and shadow](#6-scaling-margins-and-shadow)
- [7. Editable constants](#7-editable-constants)
- [8. Common run scenarios](#8-common-run-scenarios)
- [9. Console output](#9-console-output)
- [10. Errors and troubleshooting](#10-errors-and-troubleshooting)
- [11. Limitations](#11-limitations)
- [12. Social-preview metadata basics](#12-social-preview-metadata-basics)

## 1. Purpose

Social Preview Image Generator turns one local screenshot into one clean, broadly compatible preview image. The complete source is proportionally contained on a light-gray 1200 × 630 canvas with a subtle diffuse shadow. The utility does not crop, distort, add text, or alter screenshot content.

Version 1.0.0 is a directly runnable Python script rather than an installed package.

## 2. Command syntax

```powershell
py .\generate-social-preview.py --input <input-path> [--output <output-path>]
```

Arguments:

- `--input PATH` — required PNG, JPG, or JPEG source path.
- `--output PATH` — optional PNG destination; defaults to `preview.png`.
- `-h`, `--help` — display built-in syntax, defaults, format rules, and examples.

Running without `--input` displays `argparse` help and exits with a nonzero status.

## 3. Supported input

### Formats

Version 1.0.0 accepts decoded PNG and JPEG images with these extensions, case-insensitively:

```text
.png
.jpg
.jpeg
```

A different extension is rejected before decoding. A supported extension containing another decoded image format is also rejected. Corrupt or undecodable files produce an actionable error.

### Explicit extension

```powershell
py .\generate-social-preview.py --input ".\screenshots\dashboard.PNG"
```

The script uses the exact supplied path and validates its extension.

### Omitted extension

```powershell
py .\generate-social-preview.py --input ".\screenshots\dashboard"
```

The script checks:

1. `dashboard.png`
2. `dashboard.jpg`
3. `dashboard.jpeg`

The first matching file is selected. If more than one exists, PNG wins. The resolved path is printed. If none exists, every checked path is listed in the error.

### Normalization

The script:

1. Opens and fully decodes the image.
2. Confirms the decoded format is PNG or JPEG.
3. Applies EXIF orientation correction.
4. Converts the working image to RGBA.
5. Preserves source transparency during composition.
6. Converts the final canvas to opaque RGB before saving.

## 4. Output rules

### Default

When `--output` is omitted, the script requests:

```text
preview.png
```

in the current working directory.

### Omitted output extension

```powershell
py .\generate-social-preview.py --input ".\input.png" --output ".\product-card"
```

The script appends `.png` and writes `product-card.png`.

### Unsupported output extension

A non-PNG output extension is rejected:

```powershell
py .\generate-social-preview.py --input ".\input.png" --output ".\preview.jpg"
```

Version 1.0.0 never writes PNG data under a misleading extension.

### Existing output

Existing files are never overwritten automatically. For a requested `preview.png`, the sequence is:

```text
preview.png
preview-2.png
preview-3.png
preview-4.png
```

For `home-preview.png`, the sequence is `home-preview-2.png`, `home-preview-3.png`, and so on. The requested and selected paths are both reported.

### Directory behavior

The output directory must already exist and must be writable. The script does not create output folders silently.

### Post-save validation

Every result is reopened and checked for:

- PNG format
- Exactly 1200 × 630 pixels
- Opaque RGB mode

## 5. Canvas and visual defaults

| Constant | Default |
|---|---:|
| Canvas width | 1200 px |
| Canvas height | 630 px |
| Background | `#f5f7fa` |
| Screenshot alignment | Centered |
| Screenshot corners | Square |
| Fit mode | Contain |
| Shadow | Light, soft, diffuse, blurry |
| Shadow direction | Slightly downward and right |
| Output | Optimized lossless PNG, RGB |

The 1200 × 630 canvas is a common, broadly compatible Open Graph and social-preview convention. It is not a universal formal standard for every crawler or platform.

## 6. Scaling, margins, and shadow

### Contain fitting

The scale is constrained by both usable width and usable height:

```text
scale = min(available_width / source_width,
            available_height / source_height)
```

This corrects the source project's height-only calculation, which could make wide screenshots exceed the canvas.

The script reserves space for:

- Minimum canvas margins
- Gaussian shadow blur
- Horizontal shadow offset
- Vertical shadow offset

The resized screenshot remains centered, nonnegative, fully inside the canvas, and proportional. No cropping occurs.

### Small sources

Small inputs may be enlarged. When the calculated scale reaches the `UPSCALE_WARNING_THRESHOLD`, the script warns that sharpness may be reduced but still creates the preview.

### Extreme aspect ratios

Very wide or very tall images are still contained. The script warns when the aspect ratio is at least 4:1 or at most 1:4 because the visible screenshot may become small. It never switches to cropping automatically.

### Shadow

The shadow is drawn on a full-canvas transparent mask, blurred, then composited beneath the screenshot. This prevents the blur from being truncated by an image-sized temporary layer. The shadow uses one direct opacity value rather than stacked or ineffective alpha calculations.

## 7. Editable constants

The visual settings are grouped near the top of `generate-social-preview.py`:

```python
CANVAS_WIDTH = 1200
CANVAS_HEIGHT = 630
BACKGROUND_COLOR = "#f5f7fa"
CANVAS_MARGIN = 28
SHADOW_BLUR_RADIUS = 24
SHADOW_OPACITY = 36
SHADOW_OFFSET_X = 4
SHADOW_OFFSET_Y = 8
UPSCALE_WARNING_THRESHOLD = 1.25
```

These are implementation constants, not supported v1.0.0 CLI options. Change them carefully and rerun the geometry and visual QA checks before publishing altered outputs.

## 8. Common run scenarios

### Show help

```powershell
py .\generate-social-preview.py --help
```

### PNG input and default output

```powershell
py .\generate-social-preview.py --input ".\input.png"
```

### JPG input

```powershell
py .\generate-social-preview.py --input ".\input.jpg"
```

### JPEG input

```powershell
py .\generate-social-preview.py --input ".\input.jpeg"
```

### Extensionless input

```powershell
py .\generate-social-preview.py --input ".\input"
```

### Custom extensionless output

```powershell
py .\generate-social-preview.py --input ".\input.png" --output ".\home-preview"
```

### Paths containing spaces

```powershell
py .\generate-social-preview.py --input ".\Source Images\home page.jpg" --output ".\Generated Images\home preview.png"
```

Create the output directory first:

```powershell
New-Item -ItemType Directory -Path ".\Generated Images" -Force
```

### Run without activating the virtual environment

```powershell
.\.venv\Scripts\python.exe .\generate-social-preview.py --input ".\input.png"
```

## 9. Console output

A typical successful run reports:

```text
Input file:      C:\project\input.jpg
Input dimensions: 1440 x 900
Requested output: C:\project\preview.png
Actual output:   C:\project\preview.png
Output format:   PNG (opaque RGB)
Output dimensions: 1200 x 630
Created social preview image successfully.
```

When the requested output exists:

```text
Output file already exists: C:\project\preview.png
Using available filename:   C:\project\preview-2.png
```

Warnings are written to the error stream but do not indicate failure.

## 10. Errors and troubleshooting

### Pillow is missing

Message includes this recovery command:

```powershell
py -m pip install -r .\requirements.txt
```

Confirm the active interpreter:

```powershell
py -c "import sys; print(sys.executable)"
py -c "import PIL; print(PIL.__version__)"
```

### Required input is missing

Run with `--input`:

```powershell
py .\generate-social-preview.py --input ".\input.png"
```

### Extensionless input cannot be found

The error lists the `.png`, `.jpg`, and `.jpeg` candidates. Confirm names:

```powershell
Get-ChildItem .\input.*
```

### Unsupported input extension

Convert the source to PNG or JPEG, then pass the converted file. Version 1.0.0 intentionally rejects GIF, WebP, TIFF, BMP, and other Pillow-readable formats.

### Corrupt or invalid image

Try opening the file in an image viewer or inspect it with Pillow:

```powershell
py -c "from PIL import Image; Image.open(r'.\input.png').verify(); print('Image decoded successfully')"
```

### Output directory does not exist

Create it first:

```powershell
New-Item -ItemType Directory -Path .\generated -Force
```

### Output is not writable

Choose a directory where the current user has write access. Also verify that no directory exists with the intended output filename.

### Input and output are the same path

Choose a different output name. The script rejects the request before collision numbering so the input can never be replaced.

### Output filename was incremented

This is expected collision protection. Delete, move, or rename older outputs when a specific base filename is required.

### Preview appears small

The source probably has an extreme aspect ratio. Version 1.0.0 prioritizes complete, uncropped content. Crop modes are deferred.

## 11. Limitations

Version 1.0.0 does not provide:

- Cropping or crop positioning
- Smart content detection
- Batch processing
- Multiple platform presets
- CLI controls for colors, margins, or shadow
- JPEG output
- Automated website capture
- Text, branding, or overlays
- A configuration file
- Package installation
- A GUI or web interface
- Automated publication or cache invalidation

No curated public screenshot examples are included because no user-owned example images were attached during the release build.

## 12. Social-preview metadata basics

Generating the image does not publish it. Upload the PNG to a publicly reachable HTTPS URL, then reference it in the page `<head>`.

Minimal Open Graph and X/Twitter example:

```html
<meta property="og:title" content="Example page title">
<meta property="og:description" content="A concise page description.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://example.com/page">
<meta property="og:image" content="https://example.com/images/preview.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Preview of the example page">

<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Example page title">
<meta name="twitter:description" content="A concise page description.">
<meta name="twitter:image" content="https://example.com/images/preview.png">
<meta name="twitter:image:alt" content="Preview of the example page">
```

Use absolute image URLs. Ensure the crawler can access the page and image without authentication, blocked robots rules, or an unsupported TLS configuration.

Social services cache metadata and images. Replacing a file at the same URL may not update immediately. Use the service's preview/debugging tool when available, or publish a versioned image URL such as `preview-v2.png` and update the metadata. Cache-refresh timing and behavior vary by platform.
