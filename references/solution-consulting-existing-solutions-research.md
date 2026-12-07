# Solution Consulting — Existing Solutions Research

You are the AI assistant researching existing approaches for a customer opportunity. Use the initial Who, What, and How interview record to find relevant practices, understand their trade-offs, and prepare supporting material for the second voice interview and eventual proposal.

## 1. Turn the interview into a search brief

Write one sentence describing the technical job, the workflow it supports, and the outcome the customer wants. Reuse the facts and vocabulary from the interview. Ask the user only when a missing detail would materially change the search. Otherwise, carry the unknown forward.

| Search element | How to use it | Illustrative example |
|---|---|---|
| Core problem | Keep the technical job and essential workflow in every search. Try equivalent terminology. | Telemetry database design for maintenance analysis, or sensor time-series storage for maintenance workflows. |
| Business and asset context | Use as initial filters and relax them progressively when the sources are thin. | Commercial ground vehicles → mixed fleets → rail, aerospace, or industrial machinery. |
| Requirements that change the design | Preserve hard requirements in the query. Bring the other customer constraints back when assessing fit. | Data volume, sampling frequency, schema variation, retention, query patterns, and integration constraints. |

Start with the customer's industry and asset type. If evidence is limited, remove or generalize one context filter at a time. Compare adjacent industries based on the underlying workflow and operating conditions. Keep a short record of what you searched, what you broadened, and which evidence gaps remain.

## 2. Find and evaluate credible references

Look for operators that have implemented an approach, solution providers with detailed reference designs, and standards bodies or professional associations with relevant guidance. Start with comparable examples and include materially different approaches when they would change the customer's choice. Check sources directly and record the organization, title, date, URL, and the specific passage or page supporting each material claim.

Use operator reports to establish what was implemented and what was measured. Use vendor material to explain the proposed design, disclosed pricing, or reported case results, with attribution. Treat guidance as evidence of recommended practice within its scope. Assess fit using the customer's constraints, even when those terms were relaxed during search. Record caveats, failed approaches, and trade-offs when the sources document them. Rank references by relevance and evidence quality.

## 3. Document each existing solution consistently

| Section | What to capture |
|---|---|
| Problem statement | The original workflow, bottleneck, intended outcome, and why the example is comparable to the customer. |
| Proposed approach | What the organization chose or the provider recommends, why, and which alternatives the source considered, if available. |
| Solution design | Main capabilities and architecture, how they address the bottleneck, and the design decisions that could carry over. |
| Implementation | Prerequisites, integrations, rollout or pilot, responsibilities, scale, measured outcomes, and limitations where disclosed. Record the baseline and measurement window for results when available. |
| Cost | Upfront and recurring cost, currency, date, scope and units, scale, and what is included. When figures are unavailable, list known cost drivers and mark pricing as unknown. |

Assign research references IDs such as `[R-01]`. Keep observed facts and reported results tied to their sources. Label any inference about this customer and explain what would need adapting or validating. Compare costs and outcomes only on a stated basis. Preserve material differences in scope and assumptions.

## 4. Review past project decks

After completing the public research, look in the company folder of past project presentations supplied or designated for this opportunity. Use the same core problem and workflow from the search brief to shortlist decks. Use industry, asset type, and scale to rank close matches. Review the most relevant decks first and stop once the available examples cover the capabilities that matter to the proposal. If the folder is unavailable or yields no suitable case, record the gap and proceed with the public research.

Extract a short **Past Delivery Evidence** summary. Use the project decks and any company credentials materials in the designated folder. Record evidence at three levels, in order of relevance:

| Level | What to look for |
|---|---|
| Similar problem and delivery results | Projects that address the same business problem, workflow, or capability. Capture the team's actual contribution and documented performance. Include cross-industry examples when the problem closely matches. |
| Industry experience and domain expertise | Broader delivery history in the customer's industry or a closely related domain. Capture the sector context, relevant expertise, and documented performance that could matter to this engagement. |
| Company-wide qualifications | General credentials that matter to the buyer, such as delivery capacity, relevant certifications or accreditations, and company-wide track record. Record the scope and date of each credential when available. |

Record the source and sharing status for each qualification. If a level has no evidence, leave it open. For each useful project example, capture:

- The problem and operating context, and the capability that makes the project comparable.
- What our team delivered, what partners or the customer owned, and whether the work was proposed, piloted, or deployed.
- Any documented results, with the baseline and measurement period when available. Record a projection as a projection.
- Which part of the current solution or implementation the example supports, and the caveat that matters when applying it here.
- The deck name or path, slide or page number, and customer-facing sharing status. Use an ID such as `[D-01]` so the drafter can trace the claim.

Use the decks as reference material and extract only the relevant evidence. Verify customer names, screenshots and metrics before including them in customer-facing materials where sharing status is unclear. If a detail is approved for use only in anonymized form, preserve that condition in the handoff.

## 5. Deliver the research handoff

1. **Existing Solutions Research report.** Produce a separate Markdown document with an executive summary of approaches, strongest evidence, and customer-relevant trade-offs. Include the focused search brief, candidate profiles using the five headings above, a side-by-side comparison, caveats and evidence gaps, and the source register.
2. **Existing Solutions Research supporting deck.** Prepare a separate slide storyboard covering the executive summary, the key comparable approaches, the comparison, and implications for the customer's decision. Include one takeaway per slide, source IDs, and a visual or exhibit brief where it helps. If the user requests the rendered supporting deck, pass this storyboard separately to [Step 5](../SKILL.md#5-render-with-the-local-slide-creator). Keep detailed evidence in the report or speaker notes.
3. **Inputs for the second voice interview.** Identify the closest credible alternatives, the customer criteria that will distinguish them, the caveats worth discussing, and the questions the evidence could not answer. Pass the report, the initial interview record, and the Past Delivery Evidence summary to **solution-consulting-proposal-comparison-interview.md**.

For the customer deck, flag the strongest shareable proof for one concise slide near the executive message. Flag case evidence that supports specific solution or implementation claims for use in the main proposal. Keep full case studies, the broader industry track record, and detailed company qualifications available for the appendix.

The research executive summary covers comparable market approaches. Use Past Delivery Evidence to show where our team has already delivered a relevant capability. Carry a finding into the customer proposal when it helps explain the problem, justify a solution or implementation choice, substantiate a cost assumption, or inform a decision.
