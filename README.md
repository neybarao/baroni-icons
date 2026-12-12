# Baroni Icons

An interface icon library by Ney Barão. [Browse the catalog](https://www.neybarao.com/baroni-icons/).

The collection includes 36 icons in six categories, each available in Line, Filled, and Duotone. Search by name or keyword, then choose a style and size to copy the vector into Figma or download it as an SVG.

The font package includes TTF, WOFF2, a CSS stylesheet, and a character map. With the stylesheet loaded, type an icon name to render it as a ligature.

```html
<span class="baroni-duotone" aria-hidden="true">folder</span>
```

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

Each entry in `src/icons.py` defines the silhouette and detail paths shared by the three styles. To keep font codes stable as the collection grows, preserve the order of existing icons or assign explicit codes before reordering them.

On Debian or Ubuntu, install `python3-gdal python3-fonttools python3-brotli python3-cairo`, run `/usr/bin/python3 src/build.py`, and serve `dist/` over HTTP. The GitHub Pages workflow rebuilds the catalog, fonts, and ZIP files on every push to `main`.
