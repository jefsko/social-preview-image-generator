# Social Preview Image Generator v1.0.0 Cheat Sheet

## Prerequisites

```powershell
py --version
py -m pip --version
```

Python 3.11 or newer is recommended.

## Initial setup — run once

```powershell
Set-Location <project-directory>
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r .\requirements.txt
```

Session-only activation workaround:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Common commands

```powershell
py .\generate-social-preview.py --help
py .\generate-social-preview.py --input ".\input.png"
py .\generate-social-preview.py --input ".\input.jpg"
py .\generate-social-preview.py --input ".\input.jpeg"
py .\generate-social-preview.py --input ".\input"
py .\generate-social-preview.py --input ".\input.png" --output ".\home-preview"
```

Without environment activation:

```powershell
.\.venv\Scripts\python.exe .\generate-social-preview.py --input ".\input.png"
```

## Input lookup order

For `--input ".\input"`:

1. `input.png`
2. `input.jpg`
3. `input.jpeg`

Supported decoded formats: PNG and JPEG only.

## Output rules

- Default: `preview.png`
- Extension omitted: `.png` is appended
- Other output extensions: rejected
- Existing output: `preview-2.png`, `preview-3.png`, and so on
- Output directory: must already exist
- Final image: PNG, 1200 × 630, RGB

## Verify a result

```powershell
py -c "from PIL import Image; im=Image.open(r'.\preview.png'); print(im.format, im.size, im.mode)"
```

Expected:

```text
PNG (1200, 630) RGB
```

## Frequently changed constants

In `generate-social-preview.py`:

```python
CANVAS_WIDTH
CANVAS_HEIGHT
BACKGROUND_COLOR
CANVAS_MARGIN
SHADOW_BLUR_RADIUS
SHADOW_OPACITY
SHADOW_OFFSET_X
SHADOW_OFFSET_Y
UPSCALE_WARNING_THRESHOLD
```

They are not v1.0.0 CLI options.

## Common errors

| Problem | Action |
|---|---|
| Pillow missing | `py -m pip install -r .\requirements.txt` |
| Input not found | Check the path or the `.png`, `.jpg`, `.jpeg` candidates |
| Unsupported input | Convert to PNG or JPEG |
| Invalid output extension | Use `.png` or omit the extension |
| Missing output directory | Create it before running |
| Input equals output | Choose another output path |
| Output incremented | An existing file was protected from overwrite |

## Minimal metadata

```html
<meta property="og:image" content="https://example.com/images/preview.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://example.com/images/preview.png">
```

Use a public absolute HTTPS URL. Preview services may cache old metadata or images.
