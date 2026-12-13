# Baroni Icons — Project Continuity Backlog

## Session restart instructions

Read this file and [TODO.md](TODO.md) before starting. Resume from the latest repository state, check completed work, and update both checklists as applicable. Prioritize publishing new icons to the live website in small, verified batches; do not wait for unrelated font or Figma fixes to finish. Run the existing build and publication workflow without changing existing codepoints. If a font regression blocks a batch, fix it before publishing affected font assets.

## 1. Continue Material Icons coverage and publish new batches — P0
- [ ] Resume the icon expansion plan in TODO.md after the last verified batch recorded in TODO.md.
- [ ] Compare the current Baroni catalog with the Material Icons reference and identify missing concepts by category; screen-rotation is already published.
- [ ] Prioritize broadly useful interface concepts and the Animals expansion. Follow TODO.md's exclusions, original Baroni style, naming, construction rules, and duplicate checks.
- [ ] Append new batches without changing existing font codepoints; build and visually inspect Line, Filled, and Duotone.
- [ ] Update catalog metadata, icon counts, fonts, CDN assets, and README as applicable.
- [ ] Commit directly to main according to TODO.md, check deployment and verify that the new icons are searchable and visible on the live website in all three styles.
- [ ] Record each batch, actual icon count, commit, and deployment status in TODO.md; continue with the next batch until remaining eligible concepts are covered.

Acceptance criteria: each completed batch is visible on the live website, not merely committed to source. Report new icon names, counts, and the live catalog link after each batch.

## 2. Improve font outline smoothness — P0
- [x] Investigate the pipeline. Cairo flattens SVG paths before stroke expansion and Boolean operations, and the CFF exporters retain those segments. A four-icon cubic-fitting prototype reduced outline commands, with production fitting and shared variable-master topology still to validate.
- [x] Fit cubic curves to desktop outlines with bounded geometric error.
- [x] Keep all source SVGs unchanged during font outline fitting.
- [x] Share the fitting knots across variable masters and validate 1,190 icons at six weight samples.
- [x] Regenerate the variable and desktop OTFs; check ligatures, metrics, and raster output at 24 / 48 px.
- [ ] Compare the new outlines visually in a Figma editor with the updated OTFs loaded.

Reference: comparison image dated December 12, 2026. Left: font converted to outlines, with excessive points. Right: converted SVG, with clean curves.

Acceptance criteria: smooth curves, substantially fewer redundant points, visual fidelity to the SVG, and interpolation without distortions.

## 3. Expand the Animals category — P1 (include in early icon batches)
- [x] Inventory existing icons and avoid duplicates.
- [x] Publish 12 new animals in batch 38. Rabbit, turtle, and butterfly were already in the catalog.
- [x] Follow existing grid, proportions, naming conventions, and styles.
- [x] Update the catalog, fonts, metadata, and icon count. All 12 verified live.

Acceptance criteria: new icons are consistent with the collection and available in supported formats and styles.

## 4. Fix Duotone in Figma — P1
- [ ] Inspect the internal color font tables and test rendering in the local Figma app.
- [x] Verify the original OTF renders two tones in a COLR-aware renderer; the Figma report was monochrome.
- [x] Use Baroni Line and Baroni Duotone Base with matching ligatures and advances.
- [x] Overlay two glyphs in Baroni / Icon and drive both from the same Icon property and size variables.
- [x] Check the 26% fill, style switching, and 24 / 40 px geometry on the Pix instance. Visual sign-off in a Figma session with the OTFs installed is pending.
- [x] Keep the existing master and catalog instances and update the usage guide.
- [x] Publish the 1.5 px Light preset (weight 287.5), preserving the 1.8 px default and existing range.
- [ ] Connect Stroke presets to the Figma component after Baroni Stroke is available to the Figma session.

Previous blocker: the remote integration did not recognize the Baroni fonts installed on the Mac. The component now uses two monochrome layers. Remote Figma still cannot render the stored OTFs, so local visual testing remains pending.

Acceptance criteria: Duotone renders two tones in Figma without breaking other styles or icon selection by name.

## 5. Make the Figma file available for download on the website — P1
- [x] Use the supplied Baroni Icons.fig file.
- [x] Publish downloads/baroni-icons.fig to the repository.
- [x] Provide a Download Figma File button on the website and a link in the README.
- [x] Keep the maximum site width of 1456 px.
- [x] Remove all public links to the private Figma source; offer only the downloadable .fig copy.
- [x] Publish the updated supplied archive and verify the live download byte-for-byte (`181da515db9507df44a47b13b180825f8dc8861c`).
- [ ] Import the file in the local Figma editor and visually verify it.

The binary is now published. Import and visual verification in the local editor are pending.

## 6. Dedicated AI and HazMat icon batches — P1
- [x] Batch 43: Artificial Intelligence — 24 concepts: ai-assistant, ai-agent, multi-agent, chatbot, brain, neural-network, reasoning, deep-thinking, sparkles, magic-wand, generate-text, generate-image, generate-video, generate-audio, context, ai-memory, knowledge-base, embedding, token, prompt, prompt-template, ai-model, inference, ai-workflow. Check duplicates, append codepoints, build and verify live.
- [x] Batch 44: HazMat Placards — US DOT/PHMSA classes 1.1–1.6, 2.1–2.3, 3, 4.1–4.3, 5.1–5.2, 6.1, 7, 8, 9, plus oxygen, dangerous, combustible, gasoline, fuel oil and poison inhalation hazard. Use hazmat-prefixed names and a dedicated category. Reference: https://www.phmsa.dot.gov/sites/phmsa.dot.gov/files/2022-10/Chart17-10-06-2022-508-REM.pdf. Preserve class numbers, symbols and original colors in separate full-color SVGs; offer Line, Filled and Duotone UI adaptations. Do not present UI adaptations as compliant physical placards. Validate against the official reference, build fonts for monochrome styles, preserve existing codepoints and verify live catalog and downloads. Original Color is a proposed additional style; validate catalog integration without changing unrelated icons.

## 7. Synchronize and validate the Figma catalog
- [ ] Add the newer ligature instances. The Figma Catalog page was inspected with 1,165 icon instances, and the live site now has 1,315 icons.
- [ ] Recheck Duotone, Stroke presets, and outline fidelity in a Figma session that loads the Baroni OTFs.

## Final delivery
- [ ] Validate fonts, SVGs, the Figma component, and downloads.
- [ ] Update documentation and publish a consistent version of all artifacts.

Website: https://www.neybarao.com/baroni-icons/
Previously identified repository: https://github.com/neybarao/baroni-icons

Priorities and technical suggestions are proposals, not implemented decisions. Individual completed items are recorded above and in TODO.md.
