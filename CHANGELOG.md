# Changelog

## v38 — variable Baroni Stroke on the web

- New `stroke.woff2` (Baroni Stroke, variable): `wght` axis 100 / 400 / 900 (min / default / max), named instances Thin 100, Light 287.5, Regular 400, Black 900, 1152 UPM, same ligature names and PUA codepoints (U+E000 + catalog index) as the other fonts. Converted from the existing `stroke.otf`; outlines unchanged.
- New `duotone-base.woff2` (fill layer of Duotone) so Stroke over Duotone Base gives a variable-weight duotone on the web.
- `baroni.css`: new `@font-face` for Baroni Stroke with `font-weight: 100 900`, plus `.baroni-stroke` (inherits the surrounding font-weight), `.baroni-duotone-base`, `.baroni-stroke-duotone`. Existing `.baroni-line/-filled/-duotone` rules unchanged.
- Published in `/baroni-icons/fonts/` and as pinned release `cdn/v38/` (jsDelivr, commit e52b9de). README example now points to v38.
- Docs updated: `llms.txt`, `llms-full.txt`, `ai-ready.html`, `AGENTS.md`, `fonts/README.txt` and README (Stroke on the web, `font-weight` examples, variable duotone). `icons.json` `release` is now `v38`.
- Browser tests (headless Chrome 158 only): weights 100–900 give a strictly increasing stroke, ligatures resolve, no synthetic bold, Stroke over Duotone Base works at weights 100, 400, 900.
- No icon, SVG or existing codepoint changed.

## v37 — font documentation for agents and developers

- Added a "Font usage" section to `llms.txt` (and therefore `llms-full.txt`), `ai-ready.html` and `AGENTS.md`: font families and file formats, variable axes (only Baroni Stroke has one: `wght` 100–900), ligature syntax, Private Use Area codepoints, how Duotone (COLR v0 + CPAL) is built and colored, required CSS, accessibility, and stable URLs. Existing SVG documentation is unchanged.
- `icons.json` and `catalog.json`: new per-icon `font` field with `family`, `ligature` and `codepoint` for `line`, `filled` and `duotone`. `icons.json` also has a top-level `font` block and a `release` field; `schemaVersion` is now 2 (additive change, existing fields untouched).
- `llms-full.txt` inventory lines now end with the font codepoint.
- Published pinned font release `cdn/v37/` (same icons and codepoints as the live catalog at this commit; WOFF2 files rebuilt). README CDN link updated from v36.
- No icon, SVG or existing codepoint changed.
