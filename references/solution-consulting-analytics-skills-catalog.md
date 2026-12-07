# Solution Consulting — Analytics Skills Catalog

Use this catalog with **solution-consulting-evidence-analysis.md**. Choose tools based on the customer question, available evidence, and what the session can execute. Combine compatible skills when one produces an input another needs. For example, profile campaign logs, calculate delay by workflow step, validate the totals, then generate a chart.

## Starter catalog

The Anthropic entries refer to the public [Data plugin for Cowork and Claude Code](https://github.com/anthropics/knowledge-work-plugins/tree/main/data). Check whether the named capability is installed before using it. The other entries describe methods that can run in the host environment with equivalent tools.

| Capability | When to use it | Required inputs | Invocation or fallback | Expected output |
|---|---|---|---|---|
| Data profiling | Determine whether the data can support the analysis | Data or authorized sample, plus field descriptions where available | Anthropic `data-exploration` or host Python, SQL, or spreadsheet tools | Coverage, row grain, field types, missingness, duplicates, and usable fields |
| Quantitative analysis | Size the problem, find concentrations, compare periods or segments | Dataset or comparable aggregates, metric definition, units and grouping keys | Anthropic `statistical-analysis`, `sql-queries` where useful, or host Python, SQL, or spreadsheet tools | Baseline, breakdown, reproducible calculation, and limitations |
| Validation | Check a result before it becomes a slide claim | Input data, derivation and proposed result | Anthropic `data-validation` or independent reconciliation against source totals and metric definitions | Verified results, unresolved discrepancies, and caveats |
| Charts and visualizations | Show a trend, distribution, or comparison from verified results | Chart-ready data with labels, units and measurement period | Anthropic `/create-viz` if available, or host chart tooling | Presentation-ready chart and underlying values or editable source |
| Workflow analysis | Explain current or proposed steps, handoffs, bottlenecks, and dependencies | Interview notes, workflow records, or design description | Apply the workflow method in the Evidence Analysis guide. Use Mermaid or an available diagram tool. | Editable flowchart, assumptions, and validation points |
| Solution and cost comparison | Compare options on customer criteria or test a cost assumption | Options, customer criteria, scoped cost inputs or stated assumptions | Use the comparison handoff and host spreadsheet or Python tooling where useful | Options matrix, cost drivers, comparable figures or sensitivity table |

## Add a skill

Add a short record per skill so the AI can evaluate it before loading its detailed instructions.

| Field | What to record |
|---|---|
| Name and source | Skill name, repo or local reference, and version when known |
| Question it answers | What it helps analyze and situations where it fits |
| Inputs and prerequisites | Minimum fields, formats, data quality, dependencies, and access required |
| How to run it | Invocation or instruction path, host requirements, and a practical fallback |
| Outputs | Findings, files, editable source, format, and checks needed before use |
| Limitations | Assumptions, evidence gaps it cannot resolve, and restrictions on input or output |

Use relative references for instructions shipped with this skill. Keep platform-specific invocation details in catalog entries. If a tool is unavailable, switch to a supported equivalent and record the method used. If the evidence cannot support a quantitative result, use a sourced qualitative exhibit or record what must be collected.
