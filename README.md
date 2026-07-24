# Social Preview Image Generator

Turn screenshots into clean, consistent social preview images for Open Graph, rich link previews, and social sharing.

Version 0.1.0 preserves the original prototype project as the repository's historical starting point. It contains the original prompt, conceptual workflow, two early Python scripts, and the original script notes. The seven original project files are preserved substantively; only the two workflow release headings are normalized to v0.1.0.

## Contents

- [Project structure](#project-structure)
- [What v0.1.0 includes](#what-v010-includes)
- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Usage](#usage)
- [Defaults](#defaults)
- [Known limitations](#known-limitations)
- [Version status](#version-status)

## Project structure

```text
social-preview-image-generator/
├── .gitattributes
├── .gitignore
├── README.md
├── Prompt/
│   ├── preview-image-prompt.md
│   └── preview-image-prompt.txt
├── Ready-to-Run Script/
│   ├── ReadMe.txt
│   ├── generate-preview-light-shadow.py
│   └── generate-preview.py
└── Scripted Workflow/
    ├── preview-workflow.md
    └── preview-workflow.txt
```

The original archive's outer `Preview Image/` wrapper is omitted because the repository root now serves that purpose. The folders and files that were inside that wrapper are otherwise preserved, apart from the two normalized workflow release headings.

## What v0.1.0 includes

- A reusable written prompt for creating a 1200 × 630 preview image.
- Markdown and text versions of an early scripted-workflow specification.
- `generate-preview-light-shadow.py`, which applies a lighter, more diffuse shadow.
- `generate-preview.py`, which applies the original soft-shadow settings.
- The original `Ready-to-Run Script/ReadMe.txt` notes and two-command example.
- Git attributes and ignore rules back-applied from v1.0.0 for repository consistency.
- Workflow headings normalized to identify this release as v0.1.0; workflow instructions remain unchanged.

## Prerequisites

- Windows 10 or Windows 11
- Python 3
- `pip`
- PowerShell or Command Prompt
- Pillow
- One source image supported by Pillow

## Setup

From the repository root:

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install Pillow
```

PowerShell may block local activation scripts. The virtual environment is optional; Pillow can also be installed into another Python environment.

## Usage

Run the lighter-shadow prototype directly:

```powershell
py ".\Ready-to-Run Script\generate-preview-light-shadow.py" --input ".\screenshot-demo.png" --output ".\light.png"
```

Run the original soft-shadow prototype directly:

```powershell
py ".\Ready-to-Run Script\generate-preview.py" --input ".\screenshot-demo.png" --output ".\final.png"
```

The original `Ready-to-Run Script/ReadMe.txt` instead demonstrates a two-command sequence in which `light.png` becomes the input to `generate-preview.py`:

```powershell
py ".\Ready-to-Run Script\generate-preview-light-shadow.py" --input ".\screenshot-demo.png" --output ".\light.png"
py ".\Ready-to-Run Script\generate-preview.py" --input ".\light.png" --output ".\final.png"
```

That sequence is preserved as part of the original project history. Each script is also independently runnable.

## Defaults

| Setting | v0.1.0 behavior |
|---|---|
| Input | Required path passed with `--input` |
| Output | Required path passed with `--output` |
| Canvas | 1200 × 630 pixels |
| Output format | PNG |
| Working mode | RGBA |
| Background | `#f5f7fa` |
| Scaling | Proportional, based on available canvas height |
| Vertical margin target | 5% at the top and bottom |
| Corners | Square |
| Shadow | Soft drop shadow; settings vary by script |
| Output directories | Created automatically when needed |
| Existing output | Overwritten if the same path is supplied |

## Known limitations

Version 0.1.0 is an early prototype and historical baseline, not the cleaned-up v1.0.0 utility.

- The scripts calculate scale from height only rather than fitting against both width and height. Very wide inputs can therefore extend beyond the canvas and be clipped.
- Both `--input` and `--output` are required, and no default output filename is supplied.
- Existing output files can be overwritten without warning.
- Input extensions and output extensions are not explicitly validated.
- JPEG EXIF orientation is not corrected.
- Generated output is not reopened and validated after saving.
- Pillow is imported before the scripts enter their error-handling blocks, so a missing Pillow installation may produce Python's standard import error rather than the custom message in the script.
- The original documentation presents a two-script workflow, although either script can generate a preview independently.
- The scripts do not include batch processing, configurable presets, crop modes, branding, a GUI, a web interface, or automated tests.

## Version status

Version 0.1.0 should be treated as the original prototype snapshot and initial repository commit. Version 1.0.0 is the first cleaned-up, directly supported implementation and supersedes this prototype for normal use.
