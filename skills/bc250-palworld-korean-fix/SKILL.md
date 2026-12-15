---
name: bc250-palworld-korean-fix
description: Fix Palworld Korean text rendering as white boxes under Proton on BC-250/Linux by raising the Slate font atlas page limit in Engine.ini. Use when only Hangul glyphs in menus (e.g. TECHNOLOGY tab) show as white squares while English UI is fine.
---

# Palworld Korean white-box fix

Symptom: Korean glyphs in some menus render as white squares; English UI is
unaffected. Cause is the Slate glyph atlas running out of pages for the large
Hangul glyph set, not RAM, frame generation, FSR wrappers, texture settings,
resolution, DLSS, Mesa version, or Proton version. Do not re-propose those.

## Fix

In the Proton prefix config
`.../compatdata/1623730/pfx/drive_c/users/steamuser/AppData/Local/Pal/Saved/Config/Windows/Engine.ini`,
under `[SystemSettings]` add:

```ini
Slate.MaxFontAtlasPagesBeforeFlush=16
Slate.Font.AsyncLazyLoad=0
```

Back up Engine.ini before editing. Verified working 2026-12-09.

## Rules

- Never hand-edit the Steam appmanifest language field; Steam overwrites it
  and can trigger a reinstall. Change language only in Steam's UI.
- To revert a forced setting, remove the lines you added. Do not add an
  opposite forced value.
- The font itself lives inside the game pak; there is no system font to swap.
