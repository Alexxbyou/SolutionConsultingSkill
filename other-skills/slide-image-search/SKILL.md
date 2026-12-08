---
name: slide-image-search
description: Search for and download open-license images, icons, company logos, and visual assets for business presentation slides. Covers stock photos, icon families, official brand assets, and diagram backgrounds.
---

# Slide Image Search

Run after the storyboard specifies its visual intent but before the asset register is finalized. This skill bridges the gap between "what the slide needs" and "which file to download." Use it when the asset register has gaps, when logo or icon source URLs are unknown, or when the storyboard calls for a thematic background image.

## 1. Determine what to search

Read the storyboard's asset IDs, visual intent descriptions, and the current asset register gaps. For each unresolved visual need, classify it:

| Need | Search approach |
|---|---|
| Company or organization logo | Search the official brand or media portal first. Use the company name + "brand guidelines" or "media kit" or "logo download". Accept SVG or transparent PNG only. |
| Flowchart or process icon | Search the target icon family's official site (Lucide, Material Symbols, Phosphor). Use the concept name as the search term. Verify that the license covers commercial presentation use. |
| Thematic background | Search a public-domain or CC0 stock source (Unsplash, Pexels, Pixabay). Use abstract descriptors matching the slide's mood — avoid images with faces, text, watermarks, or strong brand associations. |
| Diagram element or badge | Use an inline SVG or CSS shape approach documented in the slide-writeup guide before searching externally. Only download an external asset if a crafted element would not meet the visual standard. |

## 2. Run the search

For each unresolved asset:

1. **Formulate a precise query.** For logos: `"<company name>" site:<official-domain> logo SVG`. For icons: `site:lucide.dev <concept-name>` or `site:fonts.google.com/icons <concept-name>`. For stock: descriptive terms on Pexels or Unsplash.
2. **Open the result page** and inspect the license, file type, and resolution. Reject assets with watermarks, restrictive licenses (editorial-only, rights-managed), or unclear provenance. 
3. **Retrieve the direct file URL.** For Lucide icons the CDN URL follows: `https://raw.githubusercontent.com/lucide-icons/lucide/<version>/icons/<name>.svg`. For Material Symbols use the Google Fonts download API. For stock photos use the highest available resolution without an account wall.
4. **Download the file** to the pool path using an HTTP tool. Verify the downloaded file opens as the expected type. Reject SVGs with embedded scripts or external resource references.

## 3. Register and hand off

After each successful download, record:
- Asset ID (from the storyboard or a new ID if unassigned)
- Slide IDs that use it
- Pool-relative path (e.g., `icons/lucide/shield-check.svg`)
- Original source page URL and direct file URL
- License name and any attribution or notice requirements
- Sharing restriction (internal draft, cleared for client delivery, etc.)
- Fallback if the asset is unavailable (text label, CSS shape, etc.)

Save a `<filename>.source.md` file alongside each downloaded file recording the same provenance for future projects.

For images not downloadable due to rights restrictions, record the gap and the reason, then specify a text or CSS alternative that preserves the visual intent of the slide.

## 4. Quality checks before handoff

- SVG files: open the file text and confirm no `<script>`, no `xlink:href` to external domains, and no embedded raster data larger than 50 KB.
- Raster files: check dimensions ≥ 1920 × 1080 for backgrounds; ≥ 256 × 256 for icons.
- Color: confirm the asset's dominant colors are compatible with the slide palette. For dark-background presets, prefer assets that work on dark or use a CSS filter.
- Attribution: if any license requires a credit line on the slide, add it to the storyboard speaker notes and the asset register entry.

At handoff, every selected asset resolves to either a local file with documented provenance or an explicit fallback with the reason recorded. Pass resolved paths to the slides-assets-downloader register and then to the renderer step.
