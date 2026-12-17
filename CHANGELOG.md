# Changelog

## v37 — font documentation for agents and developers

- Added a "Font usage" section to `llms.txt` (and therefore `llms-full.txt`), `ai-ready.html` and `AGENTS.md`: font families and file formats, variable axes (only Baroni Stroke has one: `wght` 100–900), ligature syntax, Private Use Area codepoints, how Duotone (COLR v0 + CPAL) is built and colored, required CSS, accessibility, and stable URLs. Existing SVG documentation is unchanged.
- `icons.json` and `catalog.json`: new per-icon `font` field with `family`, `ligature` and `codepoint` for `line`, `filled` and `duotone`. `icons.json` also has a top-level `font` block and a `release` field; `schemaVersion` is now 2 (additive change, existing fields untouched).
- `llms-full.txt` inventory lines now end with the font codepoint.
- Published pinned font release `cdn/v37/` (same icons and codepoints as the live catalog at this commit; WOFF2 files rebuilt). README CDN link updated from v36.
- No icon, SVG or existing codepoint changed.
