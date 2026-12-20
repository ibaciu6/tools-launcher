# tools-launcher

`tools` — one Catppuccin menu for Ionut's terminal tools in `~/tools`:

ai-launcher · spotify-youtube-downloader · process-video · jd2-1fichier-pkg-fix ·
facebook-downloader · capcut-exporter · whatsapp-media-scraper · muse-cli

## Install
```bash
./install.sh   # symlinks ~/.local/bin/tools -> ./tools
tools
```

## Use
```bash
tools              # keyboard menu: arrows/jk, 1-9, / filter, ? help, esc/q quit
tools --list       # status + detected command per tool
tools muse         # launch directly (ai|spotify|video|jd2|facebook|capcut|whatsapp|muse)
tools --plain      # numbered menu (SSH/screen reader)
tools --dry-run ai # print command instead of launching
```
Missing repos/entries are marked ✗/! in the menu, never hidden.
`NO_COLOR`/`TERM=dumb`/non-TTY disable colour and raw keys.

## Config
`~/.config/tools-launcher/config.json` overrides a launch command:
```json
{"commands": {"jd2": ["menu.cmd"]}}
```
`TOOLS_ROOT` overrides `~/tools`. Entry detection tries each tool's known
menu/entry files in order; jd2 needs `pwsh` on Linux (its menu is PowerShell).

Stdlib-only Python 3. Apache-2.0.
