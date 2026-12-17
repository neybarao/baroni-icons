# Baroni Icons

An interface icon library by Ney Barão. [Browse the catalog](https://www.neybarao.com/baroni-icons/) or [see how to use the icons](https://www.neybarao.com/baroni-icons/how-to-use.html).

The collection includes 1350 icons in 25 categories, each available in Line, Filled, and Duotone. Search by name or keyword, then choose a style, size, and color. Line and Duotone also let you adjust the stroke width. Copy the configured vector into Figma or download it as an SVG.

### File Formats

The catalog includes 111 file extensions across images, design, documents, spreadsheets, presentations, audio, video, code, configuration, archives, fonts, 3D models, subtitles, calendars, email, and installers. Search by extension, such as `.pdf`, or use its ligature name, such as `file-pdf`.

The **HazMat Placards** category also offers Original Color SVGs based on [U.S. DOT PHMSA Chart 17](https://www.phmsa.dot.gov/sites/phmsa.dot.gov/files/2022-10/Chart17-10-06-2022-508-REM.pdf). The artwork is for digital reference. Consult U.S. DOT requirements when selecting physical placards. The monochrome styles use pictograms where available, and the full class numbers remain searchable. These styles are included in the icon fonts.

## Desktop and Figma fonts

Download and unzip the [font package](https://www.neybarao.com/baroni-icons/baroni-fonts.zip?v=51). Install the **OpenType (.otf)** files for desktop use. If you already have older Baroni fonts installed, remove those copies before installing the OTF files, then restart Figma. If you edit in a browser, use Figma Font Helper or upload the OTF files under **Settings → Account → Your uploaded fonts**.

Select **Baroni Line** or **Baroni Filled** in a text layer and type the icon name, such as `folder` or `image-search`. Enable standard ligatures if the name displays as text.

For Duotone in Figma, use the exported SVG or overlay **Baroni Line** over **Baroni Duotone Base** at 26% opacity. Give both text layers the same icon name, size, and alignment. The single-layer **Baroni Duotone** OTF requires an app that supports COLR/CPAL colors.

### Variable stroke

Install [Baroni Stroke](https://www.neybarao.com/baroni-icons/fonts/stroke.otf) to adjust the stroke of outline icons. The new monochrome platform marks use fixed silhouettes. Type the ligature in a text layer and use the font's **Weight** axis. At 24 px, weights **100**, **287.5**, **400**, and **900** correspond to strokes of **1.0**, **1.5**, **1.8**, and **3.0 px**. For Duotone, use Baroni Stroke as the top layer over Baroni Duotone Base. See [Figma's variable font controls](https://help.figma.com/hc/en-us/articles/5579502031511-Use-variable-fonts).

## Web font via CDN

For the current live catalog, use `https://www.neybarao.com/baroni-icons/fonts/baroni.css` (updated on each successful Pages deployment). For reproducible builds, use the pinned release below; it may contain fewer icons.

Load the versioned stylesheet from jsDelivr and use the icon name as a font ligature. Choose `baroni-line`, `baroni-filled`, or `baroni-duotone`.

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/neybarao/baroni-icons@e52b9de866c8fc658594382edb5cbbc3a8dc5609/cdn/v38/baroni.css">
<span class="baroni-line" aria-hidden="true">folder</span>
```

Variable stroke on the web: add `<span class="baroni-stroke" aria-hidden="true">folder</span>` and set CSS `font-weight` from 100 to 900 (the icon follows the surrounding text weight; 400 is the 1.8 px default). For a variable duotone, stack Stroke over Duotone Base: `<span class="baroni-stroke-duotone" aria-hidden="true"><span class="baroni-duotone-base">folder</span><span class="baroni-stroke">folder</span></span>`. Details in [Font usage](web/llms.txt).

Use CSS `font-size` to resize the glyph and `color` to change its foreground. To use a custom stroke width or recolor both layers of a duotone icon, configure it in the catalog and export the SVG.

The CDN stylesheet is pinned to the commit that contains the WOFF2 files in `cdn/v38/`. To publish another version, build the project and package the stylesheet and WOFF2 files in a new version directory, then update the example URL.

## AI integration

- [Font usage for agents and developers](web/llms.txt): families, ligatures, codepoints, Duotone colors, CSS, accessibility and stable URLs. Per-icon ligature and codepoint are in the `font` field of `icons.json` and `catalog.json`.
- [Agent instructions](AGENTS.md)
- [LLM documentation](web/llms.txt)
- [MCP server preview](mcp/README.md)
- [Machine-readable catalog](https://www.neybarao.com/baroni-icons/catalog.json)

The MCP server supports discovery and SVG retrieval using the current catalog. The pinned CDN release is independent of the live catalog.

## About me

I'm Ney Barão, a Brazilian product designer specializing in UX/UI and design systems. I design digital products from research and prototyping through to the details people interact with every day. I created Baroni Icons to have a consistent set of interface icons I could use across Figma and the web.

[Portfolio](https://www.neybarao.com/) · [LinkedIn](https://www.linkedin.com/in/neybarao/)

## Icon construction

[View the construction grid](https://www.neybarao.com/baroni-icons/#about).

| Property | Specification |
| --- | --- |
| Canvas | 24 × 24 units with a 1-unit grid and a consistent `viewBox="0 0 24 24"`. |
| Drawing guide | A centered 18 × 18 area from (3, 3) to (21, 21). Treat it as a guide for the path geometry. Curves and narrow shapes can extend past it for optical balance. |
| Stroke | 1.8 units with rounded caps and joins. The stroke extends 0.9 units on either side of the path. |
| Variants | Line uses strokes, Filled uses a solid silhouette with cutout details, and Duotone adds a secondary fill at 26% opacity. |
| Export sizes | 16, 20, 24, 32, 40, and 48 px. All sizes use the same SVG geometry. |

## Build and deploy

Each entry in `src/icons.py` defines the silhouette and detail paths shared by the three styles. To keep font codes stable as the collection grows, append each batch after the existing batches. Never insert entries into a published batch unless explicit codes are assigned first. Reuse established categories and check both the catalog names and designs to avoid duplicates.

On Debian or Ubuntu, install `python3-gdal python3-fonttools python3-brotli python3-cairo`, run `/usr/bin/python3 src/build.py`, and serve `dist/` over HTTP. The GitHub Pages workflow rebuilds the catalog, fonts, and ZIP files on every push to `main`.

## License

The original Baroni icon designs, fonts, and site code are available under the [MIT License](LICENSE). Original Color placards incorporate U.S. DOT artwork credited to PHMSA. You can use them for personal and commercial projects. Keep the copyright and license notices when copying or redistributing the library or substantial portions of it.

The Logos category contains third-party trademarks. The new monochrome silhouettes use [Simple Icons](https://github.com/simple-icons/simple-icons) and the [LobeHub OpenAI mark](https://github.com/lobehub/lobe-icons). The [LobeHub MIT notice](web/LOBEHUB-LICENSE.txt) ships with the downloads. The library license does not grant rights to the trademarks.
