# Changelog

All notable changes to Social Preview Image Generator are documented here.

## [1.0.0] - 2026-07-24

### Release classification

**First Supported Release**

Version 1.0.0 is a major refactor of the v0.1.0 Initial Prototype. It consolidates the original scripts and workflows into one supported command-line utility with improved input handling, output handling, validation, documentation, and error reporting. Version 1.0.0 supersedes v0.1.0 for normal use.

### Added

- One directly runnable `generate-social-preview.py` command-line utility.
- Required `--input` and optional `--output` arguments through `argparse`.
- PNG, JPG, and JPEG input support with deterministic extensionless lookup.
- Automatic `-2`, `-3`, and later output numbering instead of overwriting.
- EXIF orientation correction, transparent PNG handling, and RGB PNG output.
- Clear validation, errors, warnings, and success reporting.
- README, quick-start guide, user guide, cheat sheet, license, and repository support files.
- SHA-256 checksum manifest and verified v1.0.0 release archive.

### Changed

- Consolidated the two v0.1.0 prototype scripts into one directly supported utility.
- Replaced the prototype's manually coordinated two-script workflow with one command per generated preview.
- Replaced required explicit output paths with an optional output argument that defaults to `preview.png`.
- Expanded the prototype into a structured repository with setup, usage, troubleshooting, and reference documentation.

### Fixed

- Replaced height-only scaling with true width-and-height contain fitting.
- Reserved canvas space for margins, shadow blur, and shadow offsets.
- Rendered the shadow on a full-canvas layer to prevent internal blur clipping.
- Corrected the missing-Pillow error path by guarding the Pillow import.
- Replaced the incorrect two-script workflow with one script executed once.
- Rejected unsupported input and output extensions instead of silently accepting them.
- Reopened and validated every generated output after saving.

## [0.1.0] - 2026-07-24

### Added

- Preserved the seven original project files substantively as the repository's historical baseline.
- Included the original prompt in Markdown and plain-text formats.
- Included the original scripted-workflow documentation in Markdown and plain-text formats.
- Included the original `generate-preview.py` and `generate-preview-light-shadow.py` prototype scripts and their notes.
- Added `README.md`, `.gitattributes`, and `.gitignore` for repository use; only the two workflow release headings were normalized to v0.1.0.

### Status

- Classified as **v0.1.0 — Initial Prototype**.
- Retained as the original prototype snapshot and initial repository commit.
- Superseded by v1.0.0 for normal use.
