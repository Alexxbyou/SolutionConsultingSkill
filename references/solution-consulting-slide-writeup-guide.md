# Solution Consulting — Stage 4 Slide Write-up Instructions

You are the AI assistant drafting a customer-facing solution proposal. Turn the discovery, research, and evidence analysis into a persuasive storyboard that Stage 5 can render. Use **solution-consulting-eight-section-slide-template.md** to plan the narrative and the slide count.

## 1. Assemble the inputs

Read the Who, What, and How interview record, the Existing Solutions Research report, the Past Delivery Evidence summary, and the Proposal Comparison and Evidence handoff when available. Include the Step 3 Evidence Analysis Brief, asset register, and exhibit files. Use the proposal sections already tagged in those inputs as your starting point. Carry the existing finding, source, and exhibit IDs into the storyboard. Preserve customer context, measured baselines, qualifications, and sharing restrictions. Keep customer facts, external findings, prior results, and proposed targets clear in the wording. Record material gaps or conflicting inputs for review. A claim can move to a later section if that improves the argument and its evidence travels with it.

## 2. Plan one proposal of 40–50 slides

Use the eight sections in the companion template as the top-level structure. Within each section, identify the distinct logic points needed to convince the buyer. Give each logic point one slide and one takeaway. Keep the default split of **36 core slides and 9 appendix slides** as a planning baseline. Rebalance around audience needs and available evidence while counting every cover, divider, and appendix page in the 40–50 total. Spend extra pages on decision-relevant depth such as workflow, architecture, delivery, risks, validation, or evidence. Use those pages to advance the argument.

Write the executive summary after the argument is complete and place it first. It should make the buyer confident that the team understands the problem and intended solution, has a reasoned design improvement, can deliver it, and will agree with the customer on how to validate success. Place one short credibility slide near the executive summary. Use the closest cases to support specific design or delivery claims in the body. Put detailed case studies and qualifications in the appendix.

## 3. Write every slide as a content record

Use the record below for each slide under its section. Keep the internal intent and evidence metadata available to the drafter and reviewer. Mark clearly which copy is audience-facing.

```markdown
### 04.03 — [Takeaway headline the customer will see]
- Logic point / role — [The step this slide advances in the argument]
- Intended buyer takeaway (internal) — [What the buyer should believe or be able to decide after seeing the slide]
- Slide body — [Final customer-facing copy and labels, usually in a few short points]
- Exhibit and layout intent — [Visual type, what it should prove, and the data or structure it needs]
- Asset IDs — [Existing approved files or IDs for visuals to build]
- Evidence — [Claim-level source IDs, precise locators, units, time period, and qualifiers as needed]
- Speaker notes — [Context, transition, and any qualification required to explain the slide accurately]
- Open item (internal, when applicable) — [What still needs confirmation and how it affects the slide]
```

Make each content headline a concrete conclusion. Put the most important claim and any qualification necessary to interpret it on the slide. Use speaker notes for detail and handoffs. If the body needs a long paragraph and a list, split distinct ideas into separate slides or move extra explanation to notes. Keep lists to five items or fewer. Preserve meaningful qualifiers when shortening copy. Add the commercial decision, decision-maker, and timing where known.

## 4. Specify visuals with enough detail to render

Choose the exhibit that makes the reasoning easiest to see. Use a flowchart for workflow or system handoffs, a before-and-after view for user changes, a matrix for alternatives, a timeline or swimlane for ownership, a table for cost assumptions, and a scorecard for measurable acceptance criteria. Use charts for comparisons supported by data. Use approved screenshots, demos, photos, and case exhibits selectively.

Maintain an **asset register** alongside the storyboard. For each asset, record an ID, the slide IDs it serves, its purpose, the approved path or URL, its source locator, sharing or usage status, and any fallback. For an exhibit to build, give the exact content: nodes, edges and labels for flows, rows and columns for tables, and data values, units and period for charts. Identify schematic or illustrative content as such. Verify that asset files are readable and that confidential or customer-restricted material is cleared for the intended use. When permission or data is missing, use a sourced schematic or table that preserves the claim, or flag the gap for review.

## 5. Prepare the slide-creator handoff

The storyboard is the reviewable master. For rendering, follow [Step 5 in the main skill](../SKILL.md#5-render-with-the-local-slide-creator) and use the local checkout's generation contract and preset capabilities.

| Storyboard content | How to hand it off |
|---|---|
| Section order, slide role, headline, and copy | Preserve slide order and map to the page role, title, claim or explanation supported by the installed contract. |
| Evidence and numbers | Populate supported facts and bind quantitative values to the right entity and unit. Keep the source register linked to slide IDs and expose citations or qualifiers where the audience needs them. |
| Exhibit and asset | Give visual intent plus the actual data or asset. Choose a layout supported by the preset. If a layout cannot express a relationship clearly, use a supported table or an approved diagram asset with equivalent information. |
| Speaker notes and closing ask | Use the supported speaker-note and decision fields. Preserve decision scope and timing. |
| Intended buyer takeaway and open items | Use for story and factual review. Keep them outside the audience-facing copy. |

Stage 5 produces schema-valid `BRIEF.json` inputs from the storyboard. The repository documents **5–40 pages per brief**. Plan two compatible parts for the default 45-slide proposal, one for the 36 core slides and one for the 9 appendix slides. Keep one master page order and consistent visual identity across them. Adjust counts for any renderer-required opening or closing pages before approval. If one combined file is required, use a supported export or assembly workflow and check the resulting page order, notes, and visible content.

## 6. Visual standards — required exhibit types and sourcing

Consulting proposals of this quality include at least one visual exhibit per two slides. Use inline SVG for all diagrams, charts, and flowcharts — no external image dependencies, no Mermaid runtime, no JavaScript charting libraries. All visuals must render in a single HTML file.

### Required visual types by section

| Section | Required exhibit type | Build approach |
|---|---|---|
| Cover | Partner logo chips (branded text pills with hex background) | CSS div with brand hex colors — no SVG needed |
| Current state (§2) | Process flow SVG: steps as boxes with arrows and capacity annotations | Inline SVG, 4–6 boxes, orthogonal arrows, volume labels above each box |
| Priority use case (§3) | Before/after diagram or annotated journey SVG | Before/after panels with icon-prefixed bullets; or SVG with annotated flow |
| Proposed solution (§4) | Architecture zone diagram SVG (3 zones + labeled data-flow arrows) | Inline SVG: coloured zone rectangles, header bands, item rows, dashed/solid directional arrows |
| Implementation (§5) | Gantt timeline SVG: phase bars with gate diamonds | Inline SVG: horizontal phase bars, Y-axis = phases, X-axis = months, diamond markers at gates |
| Success measures (§6) | KPI scorecard cards with baseline/target progress bars | CSS grid of 3 cards, each with a filled progress bar (baseline fill, target marker) |
| Business case (§6) | Waterfall / value bridge SVG | Inline SVG: stepping bars showing each value driver (engagement × uplift × premium − cost = net) |
| Proof (§7) | Logo chips + summary comparison table | CSS logo chips for each reference; sc-fact-table for head-to-head |

### Partner logo chips (CSS pattern)
When company logos cannot be embedded as SVG (file too large, not available), create styled text chips:
```html
<div style="background:#003781;padding:0.35rem 1rem;border-radius:3px;">
  <span style="color:white;font-weight:700;font-size:0.78rem;letter-spacing:0.06em;">MUNICH RE</span>
</div>
```
Key brand colors: Munich Re `#003781` · Prudential `#ED1C2E` · TTB `#081B38` (navy) / `#E8A42A` (orange)

### Inline SVG diagram rules (from diagram-design skill, v2.6)
- `viewBox` only — no fixed `width`/`height` on the SVG element itself; set `style="width:100%;max-height:NNpx;"`
- `font-family="Inter,system-ui,sans-serif"` on all `<text>` elements (matches slide font)
- Use `stroke="#c8d1dc"` for grid lines, `fill="#eef2f7"` for zone backgrounds (matches slide palette)
- Orthogonal arrows only — no diagonal lines; use `<path d="M x1 y1 L x2 y1 L x2 y2">` for elbows
- Arrow markers defined in `<defs>` with prefix IDs to avoid collisions between slides
- Maximum 6 boxes per process flow (4 is ideal for a slide)
- Label all data values directly — no legend references to values not shown
- Each SVG must include `role="img"` and `aria-label="description"` for accessibility

### Bar chart callout annotation pattern (BCG standard)
Bar charts with a key insight highlighted should use a callout box with an arrow or line connecting to the annotated bar(s):
```svg
<!-- Callout box for highlighted group -->
<rect x="400" y="30" width="180" height="32" rx="3" fill="#f5f5f5" stroke="#c8d1dc" stroke-width="1"/>
<text x="490" y="50" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="11" fill="#1a2b4a">Key grouping label: >40% share</text>
<!-- Arrow from callout to bar -->
<line x1="400" y1="46" x2="310" y2="90" stroke="#6b7a90" stroke-width="1" marker-end="url(#arrow-sm)"/>
```
Place the percentage label **above** each bar; align text center. Add a bottom insight box in the accent or muted color to state the main takeaway from the chart.

### Agenda slide HTML pattern
Build agenda slides using a simple list layout. Use CSS classes to highlight the current section:
```html
<!-- Agenda slide structure -->
<div class="sc-agenda-layout">
  <div class="sc-agenda-item sc-agenda-past">§1 — Executive summary</div>
  <div class="sc-agenda-item sc-agenda-active sc-agenda-current">
    §2 — Current state and business impact
    <ul class="sc-agenda-sub">
      <li class="sc-agenda-sub-active">2.01 — The bank–insurer channel</li>
      <li>2.02 — Current workflow</li>
    </ul>
  </div>
  <div class="sc-agenda-item sc-agenda-future">§3 — Priority use case</div>
</div>
```
Use `color: var(--accent)` + `font-weight: 700` for `.sc-agenda-current`. Use `color: var(--text-muted)` for `.sc-agenda-future` and `.sc-agenda-past`.

### Data analysis before charts
Run the pilot-sensitivity.py script (or equivalent) before building any chart to get actual numbers:
```
python3 evidence/exhibits/pilot-sensitivity.py
```
Real numbers from this run: 435/arm (conversion, 80% power), 10,795/arm (high-risk), 45 incremental policies, THB 66k–111k cost per incremental policy. Use these instead of rounded estimates.

### Simulated data tracking
Any value used in a chart or KPI card that is not client-confirmed must appear in `simulated-data-log.md`. Add a row for every new assumed value used in a visual exhibit.

## 7. Quality standards — anti-patterns to prevent

Apply these rules when writing storyboard content and when reviewing rendered output. Each rule names a failure mode observed in prior deliverables.

### Evidence cards and metrics
- **Use real data values, not ordinal labels.** Evidence card metrics must be numbers with units — percentages, counts, durations, multipliers (e.g., `2×`, `9 months`, `THB 4M`, `5%→10%`). Never use ordinal labels such as `01`, `02`, `03` as the metric value; those render at display scale and communicate nothing.
- **State the source qualifier on every metric.** Label assumed or illustrative figures as `[Assumed]` or `[Illustrative]`; label confirmed figures with the data owner or period. Do not leave metrics without a source label.
- **Document all simulated or assumed data.** Whenever a numeric value is not client-confirmed, record it in a `simulated-data-log.md` file alongside the storyboard. Use the legend: `[DISC]` = from discovery interview, `[ASM]` = illustrative assumption, `[IND]` = industry benchmark, `[SIM]` = simulated for proposal clarity. This file must be updated before any external share.

### Slide structure and density
- **Minimum substantive content per slide.** Each content slide must carry at least three distinct evidence points, data rows, or logic steps. A single headline and two bullets is not a finished slide; it is an outline entry.
- **Before/after slides require both panels.** Any before-and-after exhibit must have a populated `sc-before-panel` and a populated `sc-after-panel`, each with at least three items. An unpopulated panel means the argument is incomplete; fill it or choose a different layout.
- **Tables require a header row and at least three data rows.** Use `<thead>` with `<th>` labels. A table with one row of data is not a table; it is a labelled fact. Use an evidence card instead, or find the remaining rows.
- **Charts must carry actual data values inline.** Every bar, line, or scatter point must have a labelled numeric value. Do not insert a chart placeholder with a note to "confirm later"; either use real or illustrative numbers with status labels, or omit the chart until data is available.

### Navigation and structure
- **Agenda slides are required.** The proposal must include one global agenda slide immediately after the cover, and one section-divider agenda slide at the start of each major section transition. The current section heading must be visually distinguished (bold, accent colour) from future sections (muted). Omitting agenda slides removes orientation for the buyer.
  - Use the **same layout** for every agenda slide (global + all section dividers). Only the highlighted section changes.
  - **Global agenda**: appears at position 2 (after cover). All sections are shown; none are highlighted yet or the first section is active.
  - **Section-divider agenda**: appears immediately before the first content slide of that section. The current section heading is bold and in accent colour. Prior sections are muted. Future sections are muted. Sub-slides of the current section can be listed as indented items below the heading.
  - This creates a navigation rhythm the audience can follow across a 30+ slide deck — matching the standard set by BCG and McKinsey proposals.
- **Slide headlines must be action conclusions, not topic labels.** Write the takeaway the buyer should retain, not the category name. `"AI scoring adds 22 incremental sales per month at current engagement volume"` is a headline. `"Proposed solution"` is a label.

### Proposal-level consistency
- **One workflow and one metric must connect sections 2, 3, and 6.** The bottleneck described in section 2, the scenario described in section 3, and the success measure in section 6 must reference the same process step and the same measurement. If they differ, the argument breaks.
- **Distinguish baseline, target, and pilot acceptance criterion.** Label each separately and confirm that the pilot design measures the gap between them. A target that cannot be measured by the pilot design must either be revised or moved to a longer-horizon hypothesis.
- **Capability claims in section 7 must cite a specific delivery.** Avoid generic capability lists. Each claim (e.g., "AI-enabled underwriting scoring") must name who delivered it, what outcome was measured, and whether the reference is shareable with this audience.

## Handoff checklist

- The storyboard contains all eight sections, a slide count by section, an appendix allocation, and 40–50 pages in total.
- Slide headlines alone tell a coherent story from problem to decision. The same workflow and metric connect the problem, proposed design, and acceptance criteria.
- The recommendations reflect the strongest credible comparison. Prior results support the team’s ability to deliver and proposed results are labeled as targets or hypotheses.
- All claims have sources or explicit status. Tables, flows and charts have enough content to render. Asset permissions and any material gaps are recorded.
- Every evidence card metric is a real value with units and a source label — no ordinal numbers.
- All before/after exhibits have both panels populated with at least three items each.
- A global agenda slide appears after the cover, and section-divider agenda slides appear at each major section transition.
- All simulated or assumed data is recorded in a `simulated-data-log.md` file alongside the storyboard.
- Stage 5 receives the reviewed storyboard, source register, asset register, selected preset and render-part plan.
