# Social Preview Image Generator v1.0.1 Cheat Sheet

## Prerequisites

```powershell
py --version
py -m pip --version
```

Python 3.11 or newer is recommended.

## Confirm the repository root

```powershell
Get-Location
Get-Item .\generate-social-preview.py
```

Commands beginning with `.\` are relative to the current working directory.

Change location when needed:

```powershell
Set-Location -LiteralPath "$HOME\Downloads\social-preview-image-generator"
```

## Initial setup — run once

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\requirements.txt
```

If activation is blocked for the current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

If activation is “not recognized”:

```powershell
Test-Path .\.venv\Scripts\Activate.ps1
```

`False` usually means the environment was not created here or the current directory is wrong.

## Later sessions

```powershell
Set-Location -LiteralPath "$HOME\Downloads\social-preview-image-generator"
.\.venv\Scripts\Activate.ps1
```

A virtual environment is recommended, not required. Without activation:

```powershell
.\.venv\Scripts\python.exe .\generate-social-preview.py --input ".\input.png"
```

## Common commands

```powershell
python .\generate-social-preview.py --help
python .\generate-social-preview.py --input ".\input.png"
python .\generate-social-preview.py --input ".\input.jpg"
python .\generate-social-preview.py --input ".\input.jpeg"
python .\generate-social-preview.py --input ".\input"
python .\generate-social-preview.py --input ".\input.png" --output ".\home-preview"
```

## Curated example inputs

```text
examples/input-desktop-browser-window.png
examples/input-desktop-snippet.png
examples/input-mobile-viewport.png
examples/input-mobile-full-page.jpg
```

## Curated example outputs

```text
examples/output-desktop-browser-window-preview.png
examples/output-desktop-snippet-preview.png
examples/output-mobile-viewport-preview.png
examples/output-mobile-full-page-preview.png
```

## Regenerate the four curated outputs

First confirm all inputs exist. The complete preflight-safe sequence is in the [User Guide](user-guide.md#10-regenerate-all-curated-example-outputs).

```powershell
Remove-Item ".\examples\output-desktop-browser-window-preview.png" -ErrorAction SilentlyContinue
Remove-Item ".\examples\output-desktop-snippet-preview.png" -ErrorAction SilentlyContinue
Remove-Item ".\examples\output-mobile-viewport-preview.png" -ErrorAction SilentlyContinue
Remove-Item ".\examples\output-mobile-full-page-preview.png" -ErrorAction SilentlyContinue

python .\generate-social-preview.py --input ".\examples\input-desktop-browser-window.png" --output ".\examples\output-desktop-browser-window-preview.png"
python .\generate-social-preview.py --input ".\examples\input-desktop-snippet.png" --output ".\examples\output-desktop-snippet-preview.png"
python .\generate-social-preview.py --input ".\examples\input-mobile-viewport.png" --output ".\examples\output-mobile-viewport-preview.png"
python .\generate-social-preview.py --input ".\examples\input-mobile-full-page.jpg" --output ".\examples\output-mobile-full-page-preview.png"
```

`Remove-Item` is optional for normal use. It is used here to replace the exact base filenames instead of creating `-2` outputs.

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
python -c "from PIL import Image; im=Image.open(r'.\preview.png'); print(im.format, im.size, im.mode)"
```

Expected:

```text
PNG (1200, 630) RGB
```

## Verify repository checksums

One file:

```powershell
Get-FileHash -Algorithm SHA256 .\generate-social-preview.py
```

The complete manifest-verification sequence is in [Checksums and integrity](user-guide.md#12-checksums-and-integrity).

## Common errors

| Problem | Action |
|---|---|
| Wrong current directory | Run `Get-Location` and `Get-Item .\generate-social-preview.py` |
| `Activate.ps1` not recognized | Create `.venv` here or change to the correct repository root |
| Pillow missing | `python -m pip install -r .\requirements.txt` |
| Input not found | Confirm the file exists with `Test-Path -LiteralPath <path>` |
| Unsupported input | Convert to PNG or JPEG |
| Invalid output extension | Use `.png` or omit the extension |
| Missing output directory | Create it before running |
| Output is not writable | Choose a writable directory and confirm the target path is not a directory |
| Input equals output | Choose another output path |
| Output incremented | An existing file was protected from overwrite |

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

They are not v1.0.1 CLI options.

## Minimal metadata

```html
<meta property="og:image" content="https://example.com/images/preview.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://example.com/images/preview.png">
```

Use a public absolute HTTPS URL. Preview services may cache old metadata or images.
