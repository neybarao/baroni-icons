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

## Build and deploy

Each entry in `src/icons.py` defines a silhouette and its details on a 24 × 24 grid. Icons occupy roughly 18 units with optical adjustments, a 1.8-unit stroke, and rounded caps. The build shares the same geometry across all three styles. To keep font codes stable as the collection grows, preserve the order of the existing icons or assign explicit codes before reordering them.

On Debian or Ubuntu, install `python3-gdal python3-fonttools python3-brotli python3-cairo`, run `/usr/bin/python3 src/build.py`, and serve `dist/` over HTTP. The GitHub Pages workflow rebuilds the catalog, fonts, and ZIP files on every push to `main`.
