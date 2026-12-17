# Baroni Icons

> MIT-licensed interface icon library with Line, Filled and Duotone variants.

- [Catalog JSON](https://www.neybarao.com/baroni-icons/catalog.json): authoritative generated inventory, including name, category, keys and SVG variant markup.
- [Usage](https://www.neybarao.com/baroni-icons/how-to-use.html): installation and integration.
- [Repository](https://github.com/neybarao/baroni-icons): source and license.

## Agent usage
Fetch catalog.json, match intent against name, category and keys, and select an existing exact name. Never invent icon names. SVG URL: https://www.neybarao.com/baroni-icons/svg/{style}/{name}.svg where style is line, filled or duotone. Use 24x24 viewBox; preserve geometry. Decorative icons should be aria-hidden; meaningful icon-only controls need accessible labels. Third-party logos remain subject to trademark rights. HazMat artwork is for digital reference, not physical signage. Do not assume a pinned CDN release includes the latest catalog.

## Font usage
The icons are also shipped as three icon fonts (facts below were read from the built font files with fontTools). The SVG instructions above are unchanged.

### Families and files
| Style | CSS font-family | Web file | Desktop file |
| --- | --- | --- | --- |
| Line | `Baroni Line` | line.woff2 | line.otf |
| Filled | `Baroni Filled` | filled.woff2 | filled.otf |
| Duotone | `Baroni Duotone` | duotone.woff2 | duotone.otf (COLR/CPAL) |

Extra desktop-only files in baroni-fonts.zip: `stroke.otf` (family `Baroni Stroke`, variable) and `duotone-base.otf` (family `Baroni Duotone Base`, the 26% fill layer). Formats: WOFF2 (TrueType outlines) for the web, OTF (CFF) for desktop apps and Figma. There are no TTF files. All fonts use 1152 units per em, ascent 1152, descent 0, so 1em is the 24-unit icon canvas.

### Variable axes
- Baroni Line, Filled, Duotone and Duotone Base: no variable axes. Do not set `font-variation-settings`; it has no effect, and avoid `font-weight` (browsers would synthesize fake bold).
- Baroni Stroke (stroke.otf, desktop only, not on the CDN): one axis, `wght` min 100, default 400, max 900. Named instances: Thin 100, Light 287.5, Regular 400, Black 900. At 24 px, wght 100, 287.5, 400, 900 equal strokes of 1.0, 1.5, 1.8, 3.0 px.

### Referencing an icon
- Ligature: type the exact catalog name as plain lowercase text, e.g. `<span class="baroni-line" aria-hidden="true">folder-open</span>`. Characters used by names: a-z, 1-7 and hyphen. The same name works in all three fonts. Match the name exactly (see catalog.json or icons.json); an unknown name renders as blank space, not as an error.
- Codepoint: every icon also has a Private Use Area codepoint, identical in all three fonts. Range in the current release: U+E000 to U+E545 (1350 icons). Codepoint = U+E000 + the icon's position in catalog.json (the order never changes; new batches are appended). Example: `home` is U+E000 (`&#xE000;`), `folder` is U+E006. Read the per-icon value from the `font` field of icons.json or catalog.json, or from fonts/README.txt (lines like `folder U+E006`).
- Do not apply `text-transform` (names must stay lowercase) or split the name across elements. Keep `letter-spacing` at normal.

### Duotone
Baroni Duotone is a single color font using COLR version 0 with CPAL (one palette, one entry). Each icon has two layers: a base fill layer painted with palette entry 0 (rgba(26,26,28,0.26), about 26% opacity) and an outline layer painted with the text foreground color (palette index 0xFFFF). So:
- `color` sets the outline layer.
- `@font-palette-values` with `override-colors: 0 <color>` sets the fill layer; apply it with `font-palette`.
```css
@font-palette-values --baroni-brand {
  font-family: 'Baroni Duotone';
  override-colors: 0 rgb(37 99 235 / 0.26);
}
.icon-duo { font-family: 'Baroni Duotone'; color: #dc2626; font-palette: --baroni-brand; }
```
Checked in headless Chrome 158 only: `color` recolors the outline and the override recolors the fill. Verify support in other browsers (caniuse: font-palette). Renderers without COLR support (Figma's text engine was reported monochrome) cannot show the two tones. Fallback for those: overlay two layers with the same ligature, size and position: Baroni Line (or Baroni Stroke) on top, Baroni Duotone Base underneath at 26% opacity, each with its own `color`.

### Required CSS
```css
@font-face {
  font-family: 'Baroni Line';
  src: url('https://cdn.jsdelivr.net/gh/neybarao/baroni-icons@9487f76335cdd48fb42ecb67c45fffa7204443c4/cdn/v37/line.woff2') format('woff2');
  font-display: block;
}
.baroni-line {
  font: normal 24px/1 'Baroni Line';
  font-feature-settings: 'liga';
  font-variant-ligatures: common-ligatures;
  direction: ltr;
  white-space: nowrap;
}
```
Ligatures (OpenType `liga`) are what turns the name into the icon: do not disable them with `font-variant-ligatures: none` or `font-feature-settings: 'liga' 0`. Size with `font-size` (1em = icon canvas), color with `color`. Repeat the @font-face and class for filled and duotone with the matching family and file, or just load the ready-made stylesheet baroni.css, which defines `.baroni-line`, `.baroni-filled` and `.baroni-duotone`. No `font-variation-settings` is needed for these fonts.

### Accessibility
- Decorative icon (next to a visible text label): `<span class="baroni-line" aria-hidden="true">folder</span>`. Without aria-hidden, screen readers read the raw ligature text (e.g. "folder").
- Meaningful icon-only control: hide the glyph and label the control: `<button type="button" aria-label="Open folder"><span class="baroni-line" aria-hidden="true">folder-open</span></button>`, or add visually hidden text.

### Stable URLs
- Pinned, versioned release v37 (immutable commit; may contain fewer icons than the live catalog): `https://cdn.jsdelivr.net/gh/neybarao/baroni-icons@9487f76335cdd48fb42ecb67c45fffa7204443c4/cdn/v37/baroni.css` plus line.woff2, filled.woff2, duotone.woff2 in the same folder.
- Latest (changes with every deploy): `https://www.neybarao.com/baroni-icons/fonts/baroni.css`, `.../fonts/{line,filled,duotone}.woff2`, `.../fonts/{line,filled,duotone,stroke,duotone-base}.otf`.
- Package of all fonts: `https://www.neybarao.com/baroni-icons/baroni-fonts.zip`.
- Per-icon ligature and codepoint: `font` field of icons.json and catalog.json, e.g. `font.line = { family: "Baroni Line", ligature: "folder", codepoint: "U+E006" }`.

## Contributions
Append new batches to preserve font code assignments. Run /usr/bin/python3 src/build.py and validate catalog and SVG outputs. Do not expose private Figma files.
