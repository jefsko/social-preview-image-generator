# Changelog

All notable changes to Social Preview Image Generator are documented here.

## [1.0.1] - 2026-07-24

### Release classification

**Documentation and Curated Examples Update**

Version 1.0.1 adds curated examples, expanded operational documentation, checksum guidance, and consistent three-part release identifiers. It remains behaviorally compatible with v1.0.0.

### Added

- Four curated user-owned source screenshots covering a desktop browser window, desktop snippet, mobile viewport, and mobile full-page capture.
- Four corresponding 1200 × 630 RGB PNG outputs generated with the v1.0.0 image-processing behavior.
- Exact PowerShell sequences for first-time setup and complete regeneration of all curated example outputs.
- Preflight checks that confirm example inputs exist before any prior outputs are removed.
- Expanded explanations of `Set-Location`, the current working directory, `.\` relative paths, `Remove-Item`, virtual environments, and `Activate.ps1`.
- Screenshot terminology covering browser-window, snippet, viewport, full-screen, and full-page captures.
- Apple iPhone and Safari full-page screenshot guidance with official Apple Support references and iOS preview-behavior notes.
- Repository checksum generation and complete PowerShell verification guidance.
- Example dimensions, aspect characteristics, rendered sizes, and output metadata.
- Restored release-status, upgrade, version-history, path-with-spaces, output-writability, and input/output-collision guidance retained from v1.0.0.

### Changed

- Updated README, Quick Start Guide, User Guide, and Cheat Sheet to reference the bundled examples and v1.0.1 workflow.
- Normalized prior two-part historical references to v1.0.0 and v0.1.0.
- Updated two user-facing Python error messages to identify the current release as v1.0.1.
- Regenerated `checksums/SHA256SUMS.txt` to cover the final public repository files, including all eight examples.

### Unchanged

- Generator CLI behavior, image-processing logic, visual constants, output geometry, and dependency range remain unchanged from v1.0.0.
- The two Python source changes are release-version messages only; they do not affect generated pixels.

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
- Added `README.md`, `.gitattributes`, and `.gitignore` for repository use.
- Normalized the two workflow release headings to v0.1.0 without changing the workflow instructions.

### Status

- Classified as **v0.1.0 — Initial Prototype**.
- Retained as the original prototype snapshot and initial repository commit.
- Superseded by v1.0.0 for normal use.
