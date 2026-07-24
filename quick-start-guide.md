# Social Preview Image Generator v1.0.1 Quick Start Guide

This guide provides the fastest reliable Windows workflow from download to a generated preview. PowerShell is the primary shell; Command Prompt differences are included only where syntax materially differs.

## Contents

- [1. Verify Python](#1-verify-python)
- [2. Download or clone the project](#2-download-or-clone-the-project)
- [3. Enter and verify the project directory](#3-enter-and-verify-the-project-directory)
- [4. Create and activate a virtual environment](#4-create-and-activate-a-virtual-environment)
- [5. Install Pillow](#5-install-pillow)
- [6. Generate a bundled example](#6-generate-a-bundled-example)
- [7. Generate a preview from your own screenshot](#7-generate-a-preview-from-your-own-screenshot)
- [8. Locate and verify the result](#8-locate-and-verify-the-result)
- [9. Return in a later PowerShell session](#9-return-in-a-later-powershell-session)
- [10. Command Prompt differences](#10-command-prompt-differences)

## 1. Verify Python

From PowerShell:

```powershell
py --version
py -m pip --version
```

Python 3.11 or newer is recommended.

## 2. Download or clone the project

After downloading the release ZIP, extract it. For a Git clone, use the repository URL supplied by its host:

```powershell
git clone <repository-url>
```

The repository root is the directory that directly contains `generate-social-preview.py`, `README.md`, and the `examples` folder.

## 3. Enter and verify the project directory

`Set-Location` changes PowerShell's current working directory. It is equivalent to `cd`.

A common extracted location is:

```powershell
Set-Location -LiteralPath "$HOME\Downloads\social-preview-image-generator"
```

Change the path to match the actual extracted or cloned directory. Do not copy a placeholder path such as `C:\path\to\...` unchanged.

Confirm the location and main script:

```powershell
Get-Location
Get-Item .\generate-social-preview.py
```

Why this matters: commands beginning with `.\` use paths relative to the current working directory. For example, `.\examples\input-desktop-browser-window.png` means “the named file inside the `examples` folder under the current directory.”

If `Set-Location` fails, PowerShell reports an error and leaves you in the previous directory. If the prompt is already at the repository root, omit `Set-Location` and simply verify:

```powershell
Get-Item .\generate-social-preview.py
```

## 4. Create and activate a virtual environment

A virtual environment is a project-local Python environment. It isolates Pillow from globally installed packages and improves repeatability.

Create it once:

```powershell
py -m venv .venv
```

This creates `.venv\Scripts\Activate.ps1`. Activate it in the current PowerShell session:

```powershell
.\.venv\Scripts\Activate.ps1
```

When active, the prompt normally begins with `(.venv)`, and `python` and `pip` refer to the project environment.

### Is a virtual environment required?

No. The generator can run with any compatible Python installation that already has Pillow. A virtual environment is recommended because it provides dependency isolation. If the generator already ran successfully without one, there is no need to create a virtual environment retroactively for the files already produced.

### If activation says the command is not recognized

Check whether the activation script exists:

```powershell
Test-Path .\.venv\Scripts\Activate.ps1
```

- `False` usually means `.venv` was not created in the current directory, or PowerShell is in the wrong directory.
- `True` means the file exists; a different activation error may be involved.

### If PowerShell blocks script execution

Allow activation only for the current PowerShell process, then activate:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

This does not permanently change the machine-wide execution policy.

## 5. Install Pillow

With the environment activated:

```powershell
python -m pip install -r .\requirements.txt
```

Confirm the interpreter and installed Pillow version:

```powershell
python -c "import sys; print(sys.executable)"
python -c "import PIL; print(PIL.__version__)"
```

Without activation, call the environment interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
```

## 6. Generate a bundled example

The repository includes four curated source/output pairs. Generate a new preview from the desktop browser-window source:

```powershell
python .\generate-social-preview.py --input ".\examples\input-desktop-browser-window.png" --output ".\preview.png"
```

The complete exact sequence for replacing all four curated outputs is in [Regenerate all curated example outputs](user-guide.md#10-regenerate-all-curated-example-outputs).

## 7. Generate a preview from your own screenshot

Copy a PNG or JPEG screenshot into the project directory, or pass its full path.

### PNG with explicit extension

```powershell
python .\generate-social-preview.py --input ".\input.png"
```

Expected output:

```text
preview.png
```

### JPEG with explicit extension

```powershell
python .\generate-social-preview.py --input ".\input.jpg"
```

The generated output remains PNG.

### Input without an extension

```powershell
python .\generate-social-preview.py --input ".\input"
```

The script checks, in order:

```text
input.png
input.jpg
input.jpeg
```

### Custom output name without an extension

```powershell
python .\generate-social-preview.py --input ".\input.png" --output ".\home-preview"
```

Expected output:

```text
home-preview.png
```

### Custom output folder

The output directory must already exist:

```powershell
New-Item -ItemType Directory -Path .\generated -Force
python .\generate-social-preview.py --input ".\input.png" --output ".\generated\home-preview.png"
```

## 8. Locate and verify the result

List root-level previews:

```powershell
Get-ChildItem .\*.png
```

Open the default output:

```powershell
Invoke-Item .\preview.png
```

Verify format, dimensions, and mode with Pillow:

```powershell
python -c "from PIL import Image; im=Image.open(r'.\preview.png'); print(im.format, im.size, im.mode)"
```

Expected result:

```text
PNG (1200, 630) RGB
```

If `preview.png` already exists, the script leaves it unchanged and creates `preview-2.png`, then `preview-3.png`, and so on.

## 9. Return in a later PowerShell session

Do not recreate `.venv`. Return to the repository, activate the existing environment, and run the generator:

```powershell
Set-Location -LiteralPath "$HOME\Downloads\social-preview-image-generator"
.\.venv\Scripts\Activate.ps1
python .\generate-social-preview.py --input ".\input.png"
```

If PowerShell is already at the repository root, the shorter sequence is:

```powershell
.\.venv\Scripts\Activate.ps1
python .\generate-social-preview.py --input ".\input.png"
```

## 10. Command Prompt differences

From `cmd.exe`, activate with:

```bat
.venv\Scripts\activate.bat
```

After activation, the Python generator commands use the same arguments and relative paths. PowerShell-specific commands such as `Set-Location`, `Get-Item`, `Remove-Item`, and `Get-FileHash` have different CMD equivalents; PowerShell remains the primary documented workflow.

Use [user-guide.md](user-guide.md) for complete behavior and troubleshooting, or [cheat-sheet.md](cheat-sheet.md) for a compact reference.
