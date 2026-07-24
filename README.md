# Social Preview Image Generator

Turn screenshots into clean, consistent social preview images for Open Graph, rich link previews, and social sharing.

Version 1.0.1 takes one PNG or JPEG screenshot, contains the complete image on a 1200 × 630 light-gray canvas, adds a subtle soft shadow, and writes an opaque PNG. It remains deliberately small: one Python script, one image per run, and no package installation or configuration file.

## Release status

**v1.0.1 — Documentation and Curated Examples Update**

Version 1.0.1 adds curated examples, expanded operational guidance, checksum documentation, and normalized three-part release references. Generator behavior remains compatible with v1.0.0; the Python script differs only in two user-facing messages that identify the current release as v1.0.1.

Version 1.0.0 remains the First Supported Release. Version 0.1.0 remains the Initial Prototype and historical repository baseline.

## Contents

- [Release status](#release-status)
- [Curated examples](#curated-examples)
- [Screenshot terminology](#screenshot-terminology)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Quick setup](#quick-setup)
- [Usage](#usage)
- [Defaults and supported formats](#defaults-and-supported-formats)
- [Documentation](#documentation)
- [Checksums](#checksums)
- [Upgrading from v0.1.0](#upgrading-from-v010)
- [Limitations](#limitations)
- [Version history](#version-history)
- [Future direction](#future-direction)
- [License](#license)

## Curated examples

Version 1.0.1 includes four user-owned source screenshots and the four previews generated from them with the v1.0.0 image-processing behavior.

| Example type | Source input | Source dimensions | Generated preview |
|---|---|---:|---|
| Desktop browser window | [`input-desktop-browser-window.png`](examples/input-desktop-browser-window.png) | 1920 × 1032 | [`output-desktop-browser-window-preview.png`](examples/output-desktop-browser-window-preview.png) |
| Desktop snippet | [`input-desktop-snippet.png`](examples/input-desktop-snippet.png) | 602 × 814 | [`output-desktop-snippet-preview.png`](examples/output-desktop-snippet-preview.png) |
| Mobile viewport | [`input-mobile-viewport.png`](examples/input-mobile-viewport.png) | 1170 × 2532 | [`output-mobile-viewport-preview.png`](examples/output-mobile-viewport-preview.png) |
| Mobile full page | [`input-mobile-full-page.jpg`](examples/input-mobile-full-page.jpg) | 780 × 1776 | [`output-mobile-full-page-preview.png`](examples/output-mobile-full-page-preview.png) |

Representative generated output:

[![Desktop browser-window preview](examples/output-desktop-browser-window-preview.png)](examples/output-desktop-browser-window-preview.png)

All four outputs are opaque RGB PNG files measuring exactly 1200 × 630 pixels. The tall mobile sources appear narrower on the landscape canvas because v1.0.1 preserves the entire source instead of cropping it.

The [User Guide](user-guide.md#10-regenerate-all-curated-example-outputs) contains the complete PowerShell sequence for regenerating every curated output with the exact expected filename.

## Screenshot terminology

The repository uses specific names to avoid ambiguity:

- **Screenshot** is the generic term for an image captured from a screen.
- **Desktop** and **mobile** describe the device or presentation category, not the capture boundary.
- **Browser-window screenshot** captures the visible browser window and may include tabs, the address bar, and browser controls.
- **Snippet** is a deliberately selected portion of a screen or webpage.
- **Viewport screenshot** captures the webpage area currently visible in the browser viewport.
- **Full-page screenshot** captures scrolling content beyond the visible viewport, such as an entire webpage in Safari.
- **Full-screen screenshot** captures the entire visible device display; it does not necessarily capture the entire scrolling page.
- **Full** by itself is ambiguous, so a more precise term is preferred.

See [Screenshot terminology](user-guide.md#2-screenshot-terminology) and [Capturing a full page on iPhone and Safari](user-guide.md#13-capturing-a-full-page-on-iphone-and-safari) for details.

## Features

- Produces an exact 1200 × 630 PNG social preview.
- Accepts `.png`, `.jpg`, and `.jpeg` input paths.
- Resolves extensionless input in `.png`, `.jpg`, `.jpeg` order.
- Preserves the complete source with proportional contain fitting.
- Corrects JPEG EXIF orientation.
- Handles transparent PNG sources against the final background.
- Uses a light-gray `#f5f7fa` canvas and subtle diffuse shadow.
- Never overwrites an existing output automatically.
- Reopens and validates each generated image after saving.
- Reports input dimensions, output path, format, dimensions, and completion.

## Prerequisites

- Windows 10 or Windows 11
- Python 3.11 or newer recommended
- `pip`
- PowerShell recommended; Command Prompt supported where noted
- Write access to the selected output directory
- One PNG or JPEG screenshot

## Quick setup

From the repository root in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\requirements.txt
```

A virtual environment is recommended for dependency isolation but is not required by the generator. The [Quick Start Guide](quick-start-guide.md) explains `Set-Location`, the current directory, `.\` relative paths, virtual-environment activation, common activation errors, and a no-activation alternative.

## Usage

```powershell
python .\generate-social-preview.py --input <input-path> [--output <output-path>]
```

Use the default output:

```powershell
python .\generate-social-preview.py --input ".\input.png"
```

Resolve an omitted input extension:

```powershell
python .\generate-social-preview.py --input ".\input"
```

Use a JPEG and custom output name:

```powershell
python .\generate-social-preview.py --input ".\screenshots\home-page.jpg" --output ".\home-preview"
```

`home-preview.png` is created. If it already exists, the script selects `home-preview-2.png`, then `home-preview-3.png`, and so on.

Display help:

```powershell
python .\generate-social-preview.py --help
```

## Defaults and supported formats

| Setting | v1.0.1 behavior |
|---|---|
| Input | Required PNG, JPG, or JPEG |
| Extensionless lookup | `.png`, then `.jpg`, then `.jpeg` |
| Output | Optional; defaults to `preview.png` |
| Output format | PNG only |
| Canvas | 1200 × 630 pixels |
| Final mode | Opaque RGB |
| Background | `#f5f7fa` |
| Fit | Contain; no cropping or distortion |
| Corners | Square |
| Shadow | Light, soft, diffuse, slightly downward |
| Collision behavior | Add `-2`, `-3`, and later numbers |

1200 × 630 is a broadly compatible Open Graph and social-preview convention, not a universal requirement for every service.

## Documentation

- [Quick Start Guide](quick-start-guide.md) — first-run setup, current-directory guidance, and basic commands.
- [User Guide](user-guide.md) — complete behavior, terminology, exact example regeneration, troubleshooting, checksums, iPhone capture guidance, and metadata basics.
- [Cheat Sheet](cheat-sheet.md) — compact command reference.
- [Changelog](CHANGELOG.md) — complete v1.0.1, v1.0.0, and v0.1.0 history.
- `checksums/SHA256SUMS.txt` — SHA-256 hashes for every public repository file except the manifest itself.

## Checksums

The repository manifest verifies individual files, including all eight curated examples. It is separate from the checksum of a particular release ZIP.

Verify one file from the repository root:

```powershell
Get-FileHash -Algorithm SHA256 .\generate-social-preview.py
```

The [User Guide](user-guide.md#12-checksums-and-integrity) includes a complete PowerShell manifest-verification sequence and explains why re-zipping can change the ZIP checksum without changing the extracted files.

## Upgrading from v0.1.0

Version 0.1.0 used two separate prototype scripts, required explicit input and output paths, and preserved an early two-command workflow. Version 1.0.0 replaced that approach with the consolidated `generate-social-preview.py` utility and the validated command-line behavior retained in v1.0.1.

New users should use v1.0.1. Version 1.0.0 remains the first supported baseline, and version 0.1.0 remains available as the historical prototype.

## Limitations

Version 1.0.1 processes one local image at a time. It does not include cropping, smart cropping, batch processing, platform presets, background or shadow CLI options, JPEG output, website capture, branding overlays, a GUI, a web interface, or automatic metadata publishing. Extreme aspect ratios remain fully contained and may therefore appear small.

## Version history

- **v0.1.0 — Initial Prototype:** Preserves the original prompt, workflow documentation, and prototype scripts as the historical baseline, with only the workflow release headings normalized to v0.1.0.
- **v1.0.0 — First Supported Release:** Major refactor introducing the consolidated, documented, validated, and supported command-line utility.
- **v1.0.1 — Documentation and Curated Examples Update:** Adds four curated source/output pairs, expanded guidance, checksum procedures, and consistent three-part release references without changing image-processing behavior.

## Future direction

Potential 1.x enhancements include more CLI controls, additional examples, optional JPEG output, and automated tests. Later major versions may add presets, batch workflows, crop modes, configuration, website capture, branding, or an interface. These are roadmap possibilities, not commitments.

## License

Licensed under the [MIT License](LICENSE). Copyright (c) 2026 Jeff Skone.
