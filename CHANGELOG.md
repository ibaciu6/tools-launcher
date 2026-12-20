# Changelog

## 0.1.2 — 2026-12-20
- Remove Muse CLI entry (muse-cli deleted); launcher now lists 7 tools.

## 0.1.1 — 2026-12-20
- Fix entry detection: process-video (`run_video_tool.sh`/`video_tool.py`),
  capcut-exporter (`capcut-export`); jd2 shows `! needs pwsh` when its menu
  script exists but PowerShell is not installed.

## 0.1.0 — 2026-12-20
- Initial `tools` launcher: Catppuccin keyboard menu (arrows/jk, numbers,
  `/` filter, `?` help, esc/q), `--list`/`--plain`/`--dry-run`, direct launch
  by name, missing repo/entry detection, config command overrides,
  NO_COLOR/TERM=dumb/non-TTY fallbacks, install symlink script.
