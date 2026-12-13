# Baroni Icons

> MIT-licensed interface icon library with Line, Filled and Duotone variants.

- [Catalog JSON](https://www.neybarao.com/baroni-icons/catalog.json): authoritative generated inventory, including name, category, keys and SVG variant markup.
- [Usage](https://www.neybarao.com/baroni-icons/how-to-use.html): installation and integration.
- [Repository](https://github.com/neybarao/baroni-icons): source and license.

## Agent usage
Fetch catalog.json, match intent against name, category and keys, and select an existing exact name. Never invent icon names. SVG URL: https://www.neybarao.com/baroni-icons/svg/{style}/{name}.svg where style is line, filled or duotone. Use 24x24 viewBox; preserve geometry. Decorative icons should be aria-hidden; meaningful icon-only controls need accessible labels. Third-party logos remain subject to trademark rights. HazMat artwork is for digital reference, not physical signage. Do not assume a pinned CDN release includes the latest catalog.

## Contributions
Append new batches to preserve font code assignments. Run /usr/bin/python3 src/build.py and validate catalog and SVG outputs. Do not expose private Figma files.
