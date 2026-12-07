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

## Handoff checklist

- The storyboard contains all eight sections, a slide count by section, an appendix allocation, and 40–50 pages in total.
- Slide headlines alone tell a coherent story from problem to decision. The same workflow and metric connect the problem, proposed design, and acceptance criteria.
- The recommendations reflect the strongest credible comparison. Prior results support the team’s ability to deliver and proposed results are labeled as targets or hypotheses.
- All claims have sources or explicit status. Tables, flows and charts have enough content to render. Asset permissions and any material gaps are recorded.
- Stage 5 receives the reviewed storyboard, source register, asset register, selected preset and render-part plan.
