# Social Preview Image Generator v1.0.1 User Guide

## Contents

- [1. Purpose](#1-purpose)
- [2. Screenshot terminology](#2-screenshot-terminology)
- [3. Repository layout and curated examples](#3-repository-layout-and-curated-examples)
- [4. PowerShell location and relative paths](#4-powershell-location-and-relative-paths)
- [5. Virtual environments and Activate.ps1](#5-virtual-environments-and-activateps1)
- [6. Command syntax](#6-command-syntax)
- [7. Supported input](#7-supported-input)
- [8. Output rules](#8-output-rules)
- [9. Canvas, scaling, margins, and shadow](#9-canvas-scaling-margins-and-shadow)
- [10. Regenerate all curated example outputs](#10-regenerate-all-curated-example-outputs)
- [11. Console output, errors, and troubleshooting](#11-console-output-errors-and-troubleshooting)
- [12. Checksums and integrity](#12-checksums-and-integrity)
- [13. Capturing a full page on iPhone and Safari](#13-capturing-a-full-page-on-iphone-and-safari)
- [14. Social-preview metadata basics](#14-social-preview-metadata-basics)
- [15. Limitations](#15-limitations)

## 1. Purpose

Social Preview Image Generator turns one local screenshot into one clean, broadly compatible preview image. The complete source is proportionally contained on a light-gray 1200 × 630 canvas with a subtle diffuse shadow. The utility does not crop, distort, add text, or alter screenshot content.

Version 1.0.1 is a directly runnable Python script rather than an installed package. The v1.0.1 update adds curated examples and expanded documentation; generator behavior remains unchanged from v1.0.0. The script differs only in two user-facing release-version messages.

## 2. Screenshot terminology

These terms describe different aspects of a capture and are not always opposites.

| Term | Meaning |
|---|---|
| Screenshot | Generic term for an image captured from a screen. |
| Desktop screenshot | Captured in a desktop or laptop environment; does not define whether the image includes a whole window, viewport, or selected region. |
| Mobile screenshot | Captured on a phone or mobile device; does not define whether it is a visible viewport or a scrolling full-page capture. |
| Browser-window screenshot | Captures the visible browser window and may include tabs, address bar, toolbars, and browser controls. |
| Snippet | A deliberately selected portion of a screen or webpage. This project prefers “snippet” for the tighter desktop example. |
| Viewport screenshot | Captures the page area currently visible inside the browser viewport. A normal phone screenshot often represents the mobile viewport plus visible browser or device controls. |
| Full-page screenshot | Captures scrolling content beyond the visible viewport, such as an entire webpage in Safari. |
| Full-screen screenshot | Captures the entire visible device display. It does not necessarily include content below the fold. |
| Full | Ambiguous when used alone. Prefer browser-window, viewport, full-screen, or full-page. |

The repository filenames use the specific terms `browser-window`, `snippet`, `viewport`, and `full-page` so the role of each example is clear.

## 3. Repository layout and curated examples

```text
social-preview-image-generator/
├── README.md
├── LICENSE
├── .gitignore
├── .gitattributes
├── requirements.txt
├── CHANGELOG.md
├── generate-social-preview.py
├── quick-start-guide.md
├── user-guide.md
├── cheat-sheet.md
├── examples/
│   ├── input-desktop-browser-window.png
│   ├── output-desktop-browser-window-preview.png
│   ├── input-desktop-snippet.png
│   ├── output-desktop-snippet-preview.png
│   ├── input-mobile-viewport.png
│   ├── output-mobile-viewport-preview.png
│   ├── input-mobile-full-page.jpg
│   └── output-mobile-full-page-preview.png
└── checksums/
    └── SHA256SUMS.txt
```

The root remains intentionally simple because the project has one executable script and a small documentation set. `examples/` separates curated source/output pairs, and `checksums/` separates the repository-file integrity manifest.

### Example metadata

| Example | Input format | Source dimensions | Source aspect | Rendered screenshot inside canvas | Final output |
|---|---:|---:|---:|---:|---|
| Desktop browser window | PNG | 1920 × 1032 | 1.86:1 | 860 × 462 | 1200 × 630 RGB PNG |
| Desktop snippet | PNG | 602 × 814 | 0.74:1 | 342 × 462 | 1200 × 630 RGB PNG |
| Mobile viewport | PNG | 1170 × 2532 | 0.46:1 | 213 × 462 | 1200 × 630 RGB PNG |
| Mobile full page | JPEG | 780 × 1776 | 0.44:1 | 203 × 462 | 1200 × 630 RGB PNG |

The source pixel dimensions and aspect ratios matter to fitting. Embedded DPI values do not change the 1200 × 630 pixel output.

The two tall mobile images occupy less horizontal space because contain fitting preserves the entire source. That behavior is expected and demonstrates the no-cropping design.

## 4. PowerShell location and relative paths

### `Set-Location`

`Set-Location` changes PowerShell's current working directory. It is equivalent to the `cd` alias.

```powershell
Set-Location -LiteralPath "$HOME\Downloads\social-preview-image-generator"
```

Use the real extracted or cloned path. A placeholder such as `C:\path\to\social-preview-image-generator` is explanatory text, not a directory that normally exists.

Confirm the current location and main script:

```powershell
Get-Location
Get-Item .\generate-social-preview.py
```

If `Set-Location` fails, PowerShell stays in the previous directory. The failure does not partially change the path.

### Why the current directory matters

Commands beginning with `.\` use paths relative to the current working directory.

```powershell
python .\generate-social-preview.py --input ".\examples\input-mobile-viewport.png"
```

From the repository root, this means:

- find `generate-social-preview.py` in the current directory;
- find `input-mobile-viewport.png` inside the current directory's `examples` folder.

From another directory, the same command may fail because those relative paths point somewhere else.

### Shorter alternative

When PowerShell is already at the repository root, do not run `Set-Location` again. Verify the script and continue:

```powershell
Get-Item .\generate-social-preview.py
```

## 5. Virtual environments and `Activate.ps1`

### What a virtual environment is

A virtual environment is a project-local Python environment. It keeps the project's Pillow installation separate from unrelated global Python packages.

| Using `.venv` | Using global Python |
|---|---|
| Better dependency isolation | Less initial setup |
| Easier repeatability | Uses packages shared with other projects |
| Reduces version conflicts | Greater chance of package conflicts |
| Must be activated in each new terminal, or called directly | No activation step |

The generator does not require a virtual environment. It only requires compatible Python and Pillow. If a run already completed successfully without `.venv`, there is no need to create one retroactively for those existing outputs.

### Create the environment

Run once from the repository root:

```powershell
py -m venv .venv
```

This creates the local `.venv` directory and files including:

```text
.venv\Scripts\Activate.ps1
.venv\Scripts\python.exe
```

### Activate it

```powershell
.\.venv\Scripts\Activate.ps1
```

Activation modifies only the current PowerShell session so `python` and `pip` point to the environment. It does not install Pillow and does not change the current working directory. A green or otherwise visible `(.venv)` prefix commonly appears in the prompt.

Install requirements after activation:

```powershell
python -m pip install -r .\requirements.txt
```

### Usual complete first-time sequence

```powershell
Set-Location -LiteralPath "$HOME\Downloads\social-preview-image-generator"
Get-Item .\generate-social-preview.py
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\requirements.txt
```

### Common activation errors

Check whether the script exists:

```powershell
Test-Path .\.venv\Scripts\Activate.ps1
```

- `False`: `.venv` was not created in the current directory, or PowerShell is in the wrong directory.
- `True`, but execution is blocked: PowerShell's execution policy may be preventing local scripts.

Session-only workaround:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Run without activation

Activation is a convenience, not a requirement. Use the environment interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
.\.venv\Scripts\python.exe .\generate-social-preview.py --input ".\input.png"
```

### Return in a later terminal

Do not recreate the environment. Return to the repository and activate the existing one:

```powershell
Set-Location -LiteralPath "$HOME\Downloads\social-preview-image-generator"
.\.venv\Scripts\Activate.ps1
```

## 6. Command syntax

```powershell
python .\generate-social-preview.py --input <input-path> [--output <output-path>]
```

Arguments:

- `--input PATH` — required PNG, JPG, or JPEG source path.
- `--output PATH` — optional PNG destination; defaults to `preview.png`.
- `-h`, `--help` — display built-in syntax, defaults, format rules, and examples.

Running without `--input` displays the complete custom help text and exits with a nonzero status.

Outside an activated environment, `py` may also be used when Pillow is installed for the interpreter selected by the Windows Python launcher:

```powershell
py .\generate-social-preview.py --input ".\input.png"
```

### Paths containing spaces

Quote paths that contain spaces:

```powershell
python .\generate-social-preview.py --input ".\Source Images\home page.jpg" --output ".\Generated Images\home preview.png"
```

Create the output directory first:

```powershell
New-Item -ItemType Directory -Path ".\Generated Images" -Force
```

## 7. Supported input

### Formats

Version 1.0.1 accepts decoded PNG and JPEG images with these extensions, case-insensitively:

```text
.png
.jpg
.jpeg
```

A different extension is rejected before decoding. A supported extension containing another decoded image format is also rejected. Corrupt or undecodable files produce an actionable error.

### Explicit extension

```powershell
python .\generate-social-preview.py --input ".\screenshots\dashboard.PNG"
```

The script uses the exact supplied path and validates its extension.

### Omitted extension

```powershell
python .\generate-social-preview.py --input ".\screenshots\dashboard"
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

## 8. Output rules

### Default

When `--output` is omitted, the script requests `preview.png` in the current working directory.

### Omitted output extension

```powershell
python .\generate-social-preview.py --input ".\input.png" --output ".\product-card"
```

The script appends `.png` and writes `product-card.png`.

### Unsupported output extension

A non-PNG output extension is rejected:

```powershell
python .\generate-social-preview.py --input ".\input.png" --output ".\preview.jpg"
```

Version 1.0.1 never writes PNG data under a misleading extension.

### Existing output

Existing files are never overwritten automatically. For a requested `preview.png`, the sequence is:

```text
preview.png
preview-2.png
preview-3.png
preview-4.png
```

The requested and selected paths are both reported.

### Directory behavior

The output directory must already exist and must be writable. The script does not create output folders silently.

### Post-save validation

Every result is reopened and checked for:

- PNG format
- Exactly 1200 × 630 pixels
- Opaque RGB mode

## 9. Canvas, scaling, margins, and shadow

### Visual defaults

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

### Contain fitting

The scale is constrained by both usable width and usable height:

```text
scale = min(available_width / source_width,
            available_height / source_height)
```

This corrects the prototype's height-only calculation, which could make wide screenshots exceed the canvas.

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

### Editable constants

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

These are implementation constants, not supported v1.0.1 CLI options. Change them carefully and rerun the geometry and visual QA checks before publishing altered outputs.

## 10. Regenerate all curated example outputs

This section provides the complete exact PowerShell workflow. Run it from the repository root.

### Before running

1. Confirm the four input files exist.
2. Confirm `generate-social-preview.py` exists.
3. Create `.venv` only if it does not already exist.
4. Remove existing curated outputs only when the exact base filenames must be recreated.

### First-time setup and regeneration

This sequence assumes the repository was extracted to `$HOME\Downloads\social-preview-image-generator`. Change only that location when necessary.

```powershell
Set-Location -LiteralPath "$HOME\Downloads\social-preview-image-generator"
Get-Location
Get-Item .\generate-social-preview.py

py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\requirements.txt

$InputFiles = @(
    ".\examples\input-desktop-browser-window.png",
    ".\examples\input-desktop-snippet.png",
    ".\examples\input-mobile-viewport.png",
    ".\examples\input-mobile-full-page.jpg"
)

$MissingInputs = $InputFiles | Where-Object { -not (Test-Path -LiteralPath $_ -PathType Leaf) }
if ($MissingInputs) {
    $MissingInputs | ForEach-Object { Write-Error "Missing required example input: $_" }
    throw "Example regeneration stopped before any output was removed."
}

Remove-Item ".\examples\output-desktop-browser-window-preview.png" -ErrorAction SilentlyContinue
Remove-Item ".\examples\output-desktop-snippet-preview.png" -ErrorAction SilentlyContinue
Remove-Item ".\examples\output-mobile-viewport-preview.png" -ErrorAction SilentlyContinue
Remove-Item ".\examples\output-mobile-full-page-preview.png" -ErrorAction SilentlyContinue

python .\generate-social-preview.py --input ".\examples\input-desktop-browser-window.png" --output ".\examples\output-desktop-browser-window-preview.png"
python .\generate-social-preview.py --input ".\examples\input-desktop-snippet.png" --output ".\examples\output-desktop-snippet-preview.png"
python .\generate-social-preview.py --input ".\examples\input-mobile-viewport.png" --output ".\examples\output-mobile-viewport-preview.png"
python .\generate-social-preview.py --input ".\examples\input-mobile-full-page.jpg" --output ".\examples\output-mobile-full-page-preview.png"
```

### Later regeneration

When `.venv` already exists and dependencies are installed:

```powershell
Set-Location -LiteralPath "$HOME\Downloads\social-preview-image-generator"
.\.venv\Scripts\Activate.ps1

$InputFiles = @(
    ".\examples\input-desktop-browser-window.png",
    ".\examples\input-desktop-snippet.png",
    ".\examples\input-mobile-viewport.png",
    ".\examples\input-mobile-full-page.jpg"
)

$MissingInputs = $InputFiles | Where-Object { -not (Test-Path -LiteralPath $_ -PathType Leaf) }
if ($MissingInputs) {
    $MissingInputs | ForEach-Object { Write-Error "Missing required example input: $_" }
    throw "Example regeneration stopped before any output was removed."
}

Remove-Item ".\examples\output-desktop-browser-window-preview.png" -ErrorAction SilentlyContinue
Remove-Item ".\examples\output-desktop-snippet-preview.png" -ErrorAction SilentlyContinue
Remove-Item ".\examples\output-mobile-viewport-preview.png" -ErrorAction SilentlyContinue
Remove-Item ".\examples\output-mobile-full-page-preview.png" -ErrorAction SilentlyContinue

python .\generate-social-preview.py --input ".\examples\input-desktop-browser-window.png" --output ".\examples\output-desktop-browser-window-preview.png"
python .\generate-social-preview.py --input ".\examples\input-desktop-snippet.png" --output ".\examples\output-desktop-snippet-preview.png"
python .\generate-social-preview.py --input ".\examples\input-mobile-viewport.png" --output ".\examples\output-mobile-viewport-preview.png"
python .\generate-social-preview.py --input ".\examples\input-mobile-full-page.jpg" --output ".\examples\output-mobile-full-page-preview.png"
```

### What `Remove-Item` does

`Remove-Item` deletes only the explicitly named output file. It is used here because the generator intentionally protects existing files by creating `-2`, `-3`, and later names. Removing the old curated outputs allows the exact base filenames to be regenerated.

`-ErrorAction SilentlyContinue` suppresses the “file not found” error when an output does not yet exist.

The removal commands are not required for ordinary use. They are required only when replacing the four curated outputs with the exact same names. The preflight check occurs first so missing input files stop the process before any existing output is deleted.

### Verify all regenerated outputs

```powershell
$OutputFiles = @(
    ".\examples\output-desktop-browser-window-preview.png",
    ".\examples\output-desktop-snippet-preview.png",
    ".\examples\output-mobile-viewport-preview.png",
    ".\examples\output-mobile-full-page-preview.png"
)

$OutputFiles | ForEach-Object {
    python -c "from PIL import Image; p=r'$_'; im=Image.open(p); print(p, im.format, im.size, im.mode)"
}
```

Each line should report `PNG (1200, 630) RGB`.

## 11. Console output, errors, and troubleshooting

### Typical success

```text
Input file:      C:\project\input.jpg
Input dimensions: 1440 x 900
Requested output: C:\project\preview.png
Actual output:   C:\project\preview.png
Output format:   PNG (opaque RGB)
Output dimensions: 1200 x 630
Created social preview image successfully.
```

Warnings are written to the error stream but do not indicate failure.

### Required input is missing

Run with `--input`:

```powershell
python .\generate-social-preview.py --input ".\input.png"
```

### Input file not found

Check the current directory and the exact path:

```powershell
Get-Location
Test-Path -LiteralPath ".\examples\input-desktop-browser-window.png" -PathType Leaf
Get-ChildItem .\examples -File | Sort-Object Name
```

Virtual-environment activation does not move, delete, or extract input files. An “Input file not found” error is a path or file-presence problem, not a `.venv` problem.

### Pillow is missing

With an active virtual environment:

```powershell
python -m pip install -r .\requirements.txt
```

Confirm:

```powershell
python -c "import PIL; print(PIL.__version__)"
```

### Extensionless input cannot be found

The error lists the `.png`, `.jpg`, and `.jpeg` candidates. Confirm names:

```powershell
Get-ChildItem .\input.*
```

### Unsupported or corrupt input

Version 1.0.1 intentionally accepts PNG and JPEG only and rejects GIF, WebP, TIFF, BMP, and other Pillow-readable formats. Inspect a supported file with Pillow:

```powershell
python -c "from PIL import Image; Image.open(r'.\input.png').verify(); print('Image decoded successfully')"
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

The source probably has a tall or otherwise extreme aspect ratio. Version 1.0.1 prioritizes complete, uncropped content.

## 12. Checksums and integrity

### Two different checksum scopes

1. `checksums/SHA256SUMS.txt` verifies the individual public files inside the repository.
2. The separately reported SHA-256 for `social-preview-image-generator-v1.0.1.zip` verifies one particular ZIP artifact.

Re-zipping the same folder can change the ZIP checksum because timestamps, compression settings, entry order, or archive-tool metadata can differ. The internal file manifest remains valid when the extracted files are byte-for-byte unchanged.

The manifest excludes itself to avoid a circular self-hash. Entries are sorted by relative path and contain a lowercase SHA-256 hash, two spaces, and the path relative to the repository root.

### Verify one file

```powershell
Get-FileHash -Algorithm SHA256 .\generate-social-preview.py
```

Compare the displayed hash with the matching line in `checksums\SHA256SUMS.txt`.

### Verify the complete manifest

Run from the repository root:

```powershell
$AllPassed = $true

Get-Content .\checksums\SHA256SUMS.txt | ForEach-Object {
    if ($_ -notmatch '^(?<Expected>[0-9a-fA-F]{64})  (?<Path>.+)$') {
        Write-Error "Invalid manifest line: $_"
        $AllPassed = $false
    }
    else {
        $Expected = $Matches.Expected.ToLowerInvariant()
        $RelativePath = $Matches.Path.Replace('/', '\')

        if (-not (Test-Path -LiteralPath $RelativePath -PathType Leaf)) {
            Write-Host "MISSING  $RelativePath"
            $AllPassed = $false
        }
        else {
            $Actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $RelativePath).Hash.ToLowerInvariant()
            if ($Actual -eq $Expected) {
                Write-Host "OK       $RelativePath"
            }
            else {
                Write-Host "FAILED   $RelativePath"
                $AllPassed = $false
            }
        }
    }
}

if (-not $AllPassed) {
    throw "One or more checksum verifications failed."
}

Write-Host "All repository file checksums passed."
```

### How the manifest is generated

For a clean release tree, the maintainer hashes every intended public file except the manifest itself, `.git`, and `.venv`, sorts by relative path, and writes the results as ASCII text.

Windows PowerShell-compatible generation sequence:

```powershell
$Root = (Get-Location).Path.TrimEnd('\') + '\'
$Manifest = Join-Path $Root 'checksums\SHA256SUMS.txt'

Get-ChildItem -File -Recurse -Force |
    ForEach-Object {
        [PSCustomObject]@{
            FullName = $_.FullName
            Relative = $_.FullName.Substring($Root.Length).Replace('\', '/')
        }
    } |
    Where-Object {
        $_.Relative -ne 'checksums/SHA256SUMS.txt' -and
        $_.Relative -notlike '.git/*' -and
        $_.Relative -notlike '.venv/*'
    } |
    Sort-Object Relative |
    ForEach-Object {
        $Hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLowerInvariant()
        "$Hash  $($_.Relative)"
    } |
    Set-Content -LiteralPath $Manifest -Encoding ASCII
```

Run this only from a clean repository root; unrelated untracked files would otherwise be included.

### PNG encoding note

Two supported Pillow versions can produce PNG files with identical pixels but different compressed bytes. Repository checksums intentionally verify the exact release files, not merely their visual appearance.

## 13. Capturing a full page on iPhone and Safari

Apple uses **full-page screenshot** for content longer than the iPhone screen, such as an entire webpage in Safari.

General process:

1. Open the webpage in Safari.
2. Take a normal screenshot: on an iPhone with Face ID, quickly press and release the Side button and Volume Up button together; on models with a Home button, use the applicable Side/Top and Home-button combination.
3. Open the screenshot editing view if necessary.
4. Tap **Full Page**.
5. Use the scrolling preview to review the full page or crop it.
6. Save it as an image to Photos or as a PDF to Files.

Screenshot-preview behavior can differ by iOS version and settings:

- Apple's June 2026 support article says iOS 26 automatically displays the screenshot with quick tools.
- In iOS 18 and earlier, a temporary thumbnail appears in the lower-left corner.
- Current iPhone screen-capture settings can use full-screen previews or temporary thumbnails.

Use Apple's current instructions as the authoritative source because interface details may change:

- [Apple iPhone User Guide — Take a screenshot on iPhone](https://support.apple.com/guide/iphone/take-a-screenshot-iphc872c0115/ios)
- [Apple Support — Take a screenshot on your iPhone](https://support.apple.com/en-us/102616)
- [Apple iPhone User Guide — Change the screen capture settings on iPhone](https://support.apple.com/guide/iphone/change-the-screen-capture-settings-iph2d2500abc/ios)

Apple, iPhone, Safari, and iOS are trademarks of Apple Inc. This project is not affiliated with or endorsed by Apple.

## 14. Social-preview metadata basics

Generating the image does not publish it. Upload the PNG to a publicly reachable HTTPS URL, then reference it in the page `<head>`.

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

Use absolute image URLs. Ensure the crawler can access the page and image without authentication or blocked robots rules.

Social services may cache metadata and images. Replacing a file at the same URL may not update immediately. Use a platform preview/debugging tool when available or publish a versioned image URL.

## 15. Limitations

Version 1.0.1 does not provide:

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
