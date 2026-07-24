# Social Preview Image Generator v1.0.0 Quick Start Guide

This guide provides the fastest reliable Windows PowerShell workflow from download to a generated preview.

## Contents

- [1. Verify Python](#1-verify-python)
- [2. Download or clone the project](#2-download-or-clone-the-project)
- [3. Enter the project directory](#3-enter-the-project-directory)
- [4. Create and activate a virtual environment](#4-create-and-activate-a-virtual-environment)
- [5. Install Pillow](#5-install-pillow)
- [6. Add or identify a screenshot](#6-add-or-identify-a-screenshot)
- [7. Generate previews](#7-generate-previews)
- [8. Locate and verify the result](#8-locate-and-verify-the-result)
- [9. Run again after code changes](#9-run-again-after-code-changes)

## 1. Verify Python

From PowerShell:

```powershell
py --version
```

Python 3.11 or newer is recommended. Verify `pip` through the same interpreter:

```powershell
py -m pip --version
```

## 2. Download or clone the project

After downloading and extracting the release ZIP, note the extracted folder. For a Git clone, use the repository URL supplied by its host:

```powershell
git clone <repository-url>
```

## 3. Enter the project directory

Example for an extracted folder in Downloads:

```powershell
Set-Location "$HOME\Downloads\social-preview-image-generator"
```

Confirm the main script is present:

```powershell
Get-Item .\generate-social-preview.py
```

## 4. Create and activate a virtual environment

Create it once:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, allow it for the current PowerShell process only, then activate:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Activation is convenient but not mandatory. You can call the environment interpreter directly as shown later.

## 5. Install Pillow

With the environment activated:

```powershell
py -m pip install -r .\requirements.txt
```

Without activating it:

```powershell
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
```

Confirm the installed version:

```powershell
py -c "import PIL; print(PIL.__version__)"
```

## 6. Add or identify a screenshot

Copy a PNG or JPEG screenshot into the project directory, or keep it elsewhere and pass its path. A convenient first-run filename is:

```text
input.png
```

The input argument is still required; `input.png` is a convention, not an automatic default.

## 7. Generate previews

### PNG with explicit extension

```powershell
py .\generate-social-preview.py --input ".\input.png"
```

Expected output file:

```text
preview.png
```

### JPEG with explicit extension

```powershell
py .\generate-social-preview.py --input ".\input.jpg"
```

The output remains PNG.

### Input without an extension

```powershell
py .\generate-social-preview.py --input ".\input"
```

The script checks, in order:

```text
input.png
input.jpg
input.jpeg
```

### Custom output name without an extension

```powershell
py .\generate-social-preview.py --input ".\input.png" --output ".\home-preview"
```

Expected output file:

```text
home-preview.png
```

### Custom folders

The output directory must already exist:

```powershell
New-Item -ItemType Directory -Path .\generated -Force
py .\generate-social-preview.py --input ".\screenshots\home-page.jpeg" --output ".\generated\home-preview.png"
```

### Command Prompt difference

From `cmd.exe`, activate with:

```text
.venv\Scripts\activate.bat
```

The Python run commands otherwise use the same paths and arguments.

## 8. Locate and verify the result

List generated previews:

```powershell
Get-ChildItem .\*.png
```

Open the default output:

```powershell
Invoke-Item .\preview.png
```

Verify dimensions and image mode with Pillow:

```powershell
py -c "from PIL import Image; im=Image.open(r'.\preview.png'); print(im.format, im.size, im.mode)"
```

Expected result:

```text
PNG (1200, 630) RGB
```

If `preview.png` already exists, the script leaves it unchanged and creates `preview-2.png`, then `preview-3.png`, and so on.

## 9. Run again after code changes

After the initial setup, reactivate the existing environment when opening a new PowerShell session:

```powershell
Set-Location "$HOME\Downloads\social-preview-image-generator"
.\.venv\Scripts\Activate.ps1
py .\generate-social-preview.py --input ".\input.png"
```

Use [user-guide.md](user-guide.md) for complete behavior and troubleshooting, or [cheat-sheet.md](cheat-sheet.md) for a compact reference.
