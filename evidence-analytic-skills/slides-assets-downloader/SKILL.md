---
name: slides-assets-downloader
description: Source and download organization logos, flowchart icons, and business presentation backgrounds for a slide storyboard, then record their provenance and usage terms.
---

# Download slide assets

Run after the storyboard specifies its visuals. Read the slide IDs, asset IDs, visual intent, and any usage or branding constraints. Source only assets the slides call for. Reuse suitable local exhibits or existing pool assets with documented provenance.

## Choose the source

| Asset | Sources and selection |
|---|---|
| Company or organization logo | Prefer the organization's official brand or media kit. Verify the entity, brand version, and whether the planned display follows its brand guidance. Preserve the supplied colors and proportions. Prefer a static SVG or transparent PNG. If the official asset or its usage terms are unclear, flag the gap and use a text label in the draft. |
| Flowchart icon | Use a consistent icon family from its original publisher, such as Lucide or Material Symbols. Verify that the license covers the intended use and record any attribution or notice requirements. Match the icon to the node's meaning and keep its label readable. |
| Business presentation background | Use an original stock or public-domain source with documented usage terms. Match the slide's aspect ratio, crop, and text contrast. Inspect the actual image for watermarks, clutter, and branding that could imply an affiliation. |

## Download and register

1. Resolve `asset_pool_path` from the main skill's `settings.yaml`. Create `logos/`, `icons/`, or `backgrounds/` in the pool as needed. Use descriptive filenames such as `logos/example-company/wordmark.svg` and `icons/lucide/workflow.svg`. Check existing files and source records before downloading. Preserve existing variants and use distinct filenames for new variants.
2. Open the original source page to verify provenance and usage terms. Download the actual asset file using an available browser or HTTP tool. Verify that the saved file opens as the expected image type and meets the slide's size and transparency needs. Use static SVGs, and reject SVGs with scripts or external resource references. Reuse an existing file if its contents match.
3. Add the file to the project's asset register using its existing asset ID. Record the slide IDs, purpose, pool-relative path, original source page and direct file URL, license or brand usage terms, required attribution, and any sharing restriction. Save the same provenance beside a new pooled file as `<filename>.source.md` so later projects can verify it. Keep project-specific notes in the project register.
4. If download or usage verification fails, record the reason and fallback in the register. For reusable visuals, use a sourced equivalent or a text or shape treatment that preserves the slide's meaning. Keep customer-restricted assets in their authorized project location.

At the handoff, ensure the project register resolves every selected asset to a readable local file or an explicit fallback. Carry these paths into rendering using the selected renderer preset's supported asset fields.
