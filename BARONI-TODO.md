# Baroni Icons — Project Continuity Backlog

## 1. Improve font outline smoothness — P0
- [ ] Investigate the SVG → OTF and variable font generation pipeline, particularly stroke expansion, Boolean operations, and conversion of curves into segments.
- [ ] Preserve Bézier curves whenever possible; avoid polygonization and simplification that alters the original geometry.
- [ ] Keep the original SVGs as the visual reference without unnecessarily redesigning them.
- [ ] Ensure compatible topology across variable font masters and test interpolation.
- [ ] Regenerate affected fonts and compare outlines in Figma at different weights.

Reference: comparison image dated December 12, 2026. Left: font converted to outlines, with excessive points. Right: converted SVG, with clean curves.

Acceptance criteria: smooth curves, substantially fewer redundant points, visual fidelity to the SVG, and interpolation without distortions.

## 2. Expand the Animals category — P2
- [ ] Inventory existing icons and avoid duplicates.
- [ ] Create additional animal icons (suggestions: lion, elephant, giraffe, zebra, monkey, bear, rabbit, turtle, crocodile, shark, whale, octopus, owl, butterfly, bee).
- [ ] Follow existing grid, proportions, naming conventions, and styles.
- [ ] Update the catalog, fonts, metadata, and icon count.

Acceptance criteria: new icons are consistent with the collection and available in supported formats and styles.

## 3. Fix Duotone in Figma — P0
- [ ] Inspect the internal color font tables and test rendering in the local Figma app.
- [ ] Determine whether the issue is caused by font generation or COLR/CPAL / SVG OpenType support.
- [ ] If necessary, generate complementary monochrome fonts, Baroni Duotone Primary and Secondary, with identical metrics and ligatures.
- [ ] Overlay two glyphs in the Baroni / Icon component, synchronize the icon name, and control visibility by style.
- [ ] Test secondary opacity (25% as a starting point), colors, sizes, and Line/Filled styles.
- [ ] Preserve existing instances and update instructions.
- [ ] Related task: add Stroke 1.5 px to the weight selector, preserving existing weights and the default; validate the variable font axis locally.

Previous blocker: the remote integration did not recognize the Baroni fonts installed on the Mac. The original component was not modified. The exact cause of the Duotone issue remains unconfirmed.

Acceptance criteria: Duotone renders two tones in Figma without breaking other styles or icon selection by name.

## 4. Make the Figma file available for download on the website — P1
- [ ] Use the Baroni Icons.fig file already provided by the user or export an updated copy after the fixes.
- [ ] Add downloads/baroni-icons.fig to the repository (or a release, if required by file size).
- [ ] Add a Download Figma File button to the website and a link to the README.
- [ ] Keep Open in Figma and the website's maximum width of 1456 px.
- [ ] Publish and test the .fig download and import.

Previous blocker: the available GitHub integration only accepted text files; the binary file was not published.

## Final delivery
- [ ] Validate fonts, SVGs, the Figma component, and downloads.
- [ ] Update documentation and publish a consistent version of all artifacts.

Figma: https://www.figma.com/design/E8GoGQs7RALqyXCCaN24fh/Baroni-Icons
Website: https://www.neybarao.com/baroni-icons/
Previously identified repository: https://github.com/neybarao/baroni-icons

Priorities and technical suggestions are proposals, not implemented decisions. No tasks in this backlog were completed during this session.
