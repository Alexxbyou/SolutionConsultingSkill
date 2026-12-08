---
name: sol-consulting
description: Create and resume customer presentation projects, run discovery and comparison interviews, research comparable solutions, analyze evidence, draft slide storyboards, and render proposal decks.
---

# Solution Consulting

## Choose the action

Read [settings.yaml](settings.yaml) for shared defaults. If it is missing, initialize it from [settings_template.yaml](settings_template.yaml) before applying any requested settings changes. Interpret the request after the skill mention as a conversational instruction. Use the project named in the request, then the project explicitly selected in this conversation, then the project containing the current working directory. Ask which project to use if none is available or the destination is ambiguous.

| Example request | Action |
|---|---|
| Show settings or set the project folder to /path/to/presentations | Read or update the requested shared settings in `settings.yaml` using the project guide. |
| Set the default GenAI tool to Claude | Set `default_genai_provider` to a provider key listed in `settings.yaml`. |
| Use project reinsurance-cross-sale for this session | Open the existing project, confirm its resolved path, and use that path for the rest of this conversation until the user selects another. |
| Create a project reinsurance-cross-sale | Initialize a project or show the existing project's status. |
| Show status or continue reinsurance-cross-sale | Read the project status and artifacts. For continue, resume the first applicable unfinished step. |
| Start a discovery or comparison interview | [Launch the web interview](references/presentation-project.md#open-or-fill-a-web-chat) and submit the questionnaire Markdown to the requested provider or the configured default. For comparison, use the available research. |
| Start a discovery or comparison interview here | Run the requested interview in this conversation. |
| Research existing solutions | Run the research portion of Step 2. |
| Export or import the discovery or comparison interview | Use the manual chat handoff in the project guide. |
| Open the discovery or comparison interview in ChatGPT | Prepare the interview prompt and open the selected web chat using the [browser handoff instructions](references/presentation-project.md#open-or-fill-a-web-chat). |
| Analyze evidence, write the storyboard, or render the proposal | Run Step 3, 4, or 5 directly using the saved or supplied inputs. |
| Build the full proposal | Run the applicable steps in order, resuming from usable artifacts. Save partial work and wait when an interview needs the user's answer. |

Read the [presentation project guide](references/presentation-project.md) for project creation, artifact paths, status updates, and the manual interview handoff. Carry source IDs, assumptions, and sharing restrictions through each step.

## 1. Capture customer discovery

Use the [voice questionnaire](references/solution-consulting-voice-questionnaire.md) and [interview inputs template](references/solution-consulting-slide-brief-template.md) to document who is affected, what problem they face, and how they work today.

## 2. Research existing solutions

Follow the [existing solutions research guide](references/solution-consulting-existing-solutions-research.md) to capture comparable public approaches and relevant past delivery evidence. After research, use the [proposal comparison interview](references/solution-consulting-proposal-comparison-interview.md) when there is a proposed approach to compare. Pass its handoff to Step 3 with the discovery and research.

## 3. Analyze the evidence

Follow the [evidence analysis guide](references/solution-consulting-evidence-analysis.md) to prepare the evidence brief, exhibits, and asset register. Use the [analytics skills catalog](references/solution-consulting-analytics-skills-catalog.md) to choose tools for the evidence at hand.

For pilot or experiment proposals, the analysis brief must produce at minimum:
- A **funnel or flow exhibit** that maps each operational stage with capacity numbers and gap annotations.
- A **power and feasibility table** showing arm sizes, event rates, baseline and target, minimum detectable effect, and 80 % power thresholds.
- A **budget sensitivity table** connecting delivery spend to the incremental unit that recovers that spend.
- A **decision scorecard** specifying primary endpoints, measurement denominators, and acceptance criteria.

Tag all computed values with their source entry in the simulated data log. Run any reproducible calculation in a checked-in script (e.g., Python) so the exact values can be re-run when assumptions change. Record the script path and key outputs in the analysis brief.

## 4. Write the slide storyboard

Use the [slide write-up guide](references/solution-consulting-slide-writeup-guide.md) and [eight-section template](references/solution-consulting-eight-section-slide-template.md) to prepare the customer-facing copy, exhibit intent, source references, speaker notes, and render-part plan.

At the end of Step 4:

1. **Search for visual assets.** Use the [slide image search skill](other-skills/slide-image-search/SKILL.md) when the storyboard has unresolved visual needs — unknown logo sources, icon concept names without URLs, or thematic background requirements. This skill finds the official or licensed source, verifies the license, and identifies the direct download URL. Run it before the downloader step.

2. **Download and register assets.** Use the [slides assets downloader](evidence-analytic-skills/slides-assets-downloader/SKILL.md) to fetch each sourced asset and register it in the project asset register. For organization logos where brand approval is pending, use styled CSS text chips (see the slide write-up guide for the partner logo chip pattern) and record the brand restriction and fallback in the register.

3. **Write the simulated data log.** Create `storyboard/simulated-data-log.md` recording every numeric value used in charts, KPI cards, or evidence metrics that is not client-confirmed. Use legend: `[DISC]` = from discovery interview, `[ASM]` = illustrative assumption, `[IND]` = industry benchmark, `[SIM]` = simulated, `[CALC]` = derived by calculation. This file is required before any external share.

Save all reusable downloads under `asset_pool_path` from `settings.yaml`. Update the project asset register with local paths, source and usage details, and fallbacks before handing it to Step 5.

## 5. Render with the local slide-creator

Resolve `slide_creator_path` from `settings.yaml`. Read the checkout's local `SKILL.md` and `references/generation-contract.md`. If the checkout is missing, its source is [kaisersong/slide-creator](https://github.com/kaisersong/slide-creator).

Run from the proposal workspace and set `renderer` to the absolute path to the checkout's `main.py`. Use Python 3.10+ with the dependencies listed in `scripts/requirements-runtime.txt` installed. Set `preset` from the current request, then `project.json` under `settings.slide_preset`, then `default_slide_preset` in `settings.yaml`, in that order.

Query the selected preset before converting the Step 4 storyboard to one schema-valid BRIEF JSON file per planned part. Resolve pool-relative paths in the asset register against `asset_pool_path` and use the preset's supported asset fields. If the user requests the supporting research deck, use its Step 2 storyboard to create and render a separate brief with its own output path. Use the preset selected for the deck being rendered.

```bash
python3 "$renderer" --model-context --preset "$preset"
python3 "$renderer" --validate-brief --brief "$brief_path"
python3 "$renderer" --generate --brief "$brief_path" --output "$html_path"
```

For an explicitly requested preset, save the original choice in a deck-specific request JSON file with `version` set to `1` and `preset` set to that choice before writing the brief. Add `--request-file "$request_path"` to the generate command for each part of that deck. For default presets, omit the request flag and use a workspace free of any unrelated `SLIDE_REQUEST.json`.

Run validation and generation for each part, and verify the rendered slide order, source fidelity, notes, and readability.

For the **Tealium Aurora dark theme**, the canonical starter is at:
`/Volumes/ORICO/Projects/RemoteProjectSandbox/SolutionConsulting/SolutionConsultingSkill/slide-creator/themes/tealium-aurora/starter.html`

Before delivering any HTML deck rendered with this theme, run the QA checklist in `## Slide Aesthetics QA Checklist` below.

## Slide Aesthetics QA Checklist

When producing HTML slide decks using the Tealium Aurora dark theme, validate each slide against these criteria before delivery:

### Theme Compliance
- Background: `#051838` with aurora gradient animation
- Accent: `#006D80` / `#68D8D5`
- Titles: white `#ffffff` with `text-shadow: 0 2px 12px rgba(0,0,0,0.8)`
- Body text on dark slides: `rgba(255,255,255,0.85)`
- Body text inside white cards: `rgba(5,24,56,0.85)` (dark readable)

### Content Rules
- Remove all `<p class="sc-source">` footnotes — not suitable for executive slides
- Every SVG flowchart/diagram must have `background:white; border-radius:8px; padding:12px`
- SVG text colors on white background: use `#1b3a6b` (dark navy) not white
- No text should overflow outside its container box
- All slides must pass the "arm's length" test: readable at 60cm from screen

### Cover Slide Requirements
- Professional title cover with Montserrat 800 weight, ≥3rem font size
- Eyebrow label: "STRATEGY CONSULTING · CONFIDENTIAL"
- Metadata row: Prepared date + slide count
- Partner logos anchored bottom-right on white/glass chips
- Geometric accent element on right half for visual balance

### Layout Health
- Evidence cards: `background: rgba(255,255,255,0.06)` glass or white per design
- No source footnotes at bottom of slides
- Agenda slide: all items same weight/color (not dimmed)
- Flowcharts: white card background, text inside boxes, `max-height: 50vh`
- Key-point reco-box: teal left border, semi-transparent teal background

### Common Rendering Pitfalls
- **`audience-copy` font override**: The `body .slide .audience-copy { font-size:22px !important; }` rule in generated decks overrides the Strategy Consulting `--sc-table-size` for table cells and evidence card bodies. Add a specificity fix: `body[data-preset="Strategy Consulting"] .slide .sc-fact-table .audience-copy { font-size: var(--sc-table-size) !important; }` and `body[data-preset="Strategy Consulting"] .slide .sc-evidence-card p.audience-copy { font-size: clamp(13px,1.4vw,17px) !important; }`.
- **SVG text on white backgrounds**: Row labels and annotations inside SVG elements that use `fill="#ffffff"` will be invisible when the SVG has `background:white`. Always use `#1b3a6b` or `#6b7a90` for SVG text inside white-background diagrams.
- **Table alternating rows**: Even-row `background: var(--bg-card)` creates a near-white slab effect on dark themes. Add `color: rgba(255,255,255,0.85) !important` to those cells to ensure text remains visible.
- **Before/after panels**: Body text in `.sc-before-panel` and `.sc-after-panel` can inherit dark navy color from the evidence-card rule. Apply `color: rgba(255,255,255,0.88) !important` to panel list items.
- **SVG text overflow in boxes**: SVG text with `text-anchor="middle"` centered at a box's midpoint will overflow if the string width exceeds the box width. At 9px font, allow ~6px per character. For multi-word labels, split into two `<text>` lines or reduce to 8px. Always increase box height when adding a third text line.
- **SVG inter-zone arrow labels**: Labels on 10–20px gap arrows between zones must have a white background rect (`fill="white" fill-opacity="0.92"`) to be legible. Use `font-size="9" font-weight="600"`.
- **List bullet markers clipped**: `overflow:hidden` on `ul`/`ol` containers clips `::before` bullet markers. Add `padding-left: 0.5rem !important; overflow: visible !important` to list containers.
- **Dense slides (4+ long bullets)**: Slides with 4 long bullet items need per-slide font reduction: `#slide-N .sc-close-facts li { font-size: clamp(11px,1.0vw,13px) !important; line-height:1.4 !important; }`.
- **Waterfall/bridge chart label clipping**: Bottom-row axis labels at y≥148 may clip if `viewBox` height is 170. Set viewBox height to 190 and shift label y positions by +4 to +6.
- **Brand mark text**: The generated HTML has `<span id="brand-mark">slide-creator</span>`. Always replace with the user's name or brand before delivery.
- **Empty lower half on stat slides**: If a slide has 2–3 KPI cards and no content below, fill with a "How to read" or "Key interpretations" section using a 3-column `rgba(255,255,255,0.06)` glass panel with 0.78rem body text.

### Required Structural Slides
Every professional deck must include:
1. **Cover slide** (`#slide-cover-title`): Montserrat 800 title ≥3rem, eyebrow label, date + slide count chips, partner logos bottom-right, geometric accent right half.
2. **Navigation / Overview slide** (`#slide-nav`): Title is simply "Overview" (not "Contents" or "Eight sections · N slides"). Layout: flex column, `overflow-y:auto`. Each section row has a colored left-border label (115px wide) + a flex row of mini slide cards (max 5 per row, wrapping to a second row for sections with 6-7 slides). Mini card spec: `width:155px; height:88px; background:linear-gradient(145deg,#071e42,#0c2a50); border-top:3px solid SECTION_COLOR; border-radius:5px`. Slide number badge top-right (0.55rem teal). Short title bottom-left (0.6rem white, 3-line clamp). Section colors: teal `#68D8D5`, orange `#E07B39`, blue `#3A7BD5`, dark-teal `#006D80`, purple `#7B61C4`, gold `#C9A227`, green `#3D9970`, red `#C0392B`.
3. **Thank You slide** (`#slide-thank-you`): Gradient heading (teal→light-teal), attribution panel (Prepared by / Date / Next Step), partner footer bar.

### Validation Process
1. Generate per-slide headless Chrome screenshots at 1280×720
2. Review all slides in a grid contact sheet
3. Flag: overflow, invisible text, broken charts, empty halves, misaligned elements
4. Fix and re-screenshot flagged slides until clean

**Chrome headless command:**
```bash
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --headless=new --screenshot=OUT.png --window-size=1280,720 \
  --hide-scrollbars --virtual-time-budget=2000 file://HTML_FILE
```

**Standalone preview page template** (for per-slide validation):
```python
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{shared_css}
.reveal{{opacity:1!important;transform:none!important;transition:none!important;}}
.slide{{height:100vh;display:flex;flex-direction:column;justify-content:flex-start;padding:clamp(1.5rem,3vw,3rem);overflow:hidden;}}
</style></head>
<body data-preset="Strategy Consulting" data-renderer-strategy="unified_profile" data-profile-spec="consulting_structured">
{slide_html}
</body></html>"""
```
