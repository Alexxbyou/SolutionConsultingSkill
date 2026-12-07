---
name: solution-consulting
description: Develop a customer-facing solution proposal from discovery, research on comparable solutions, evidence analysis, a slide storyboard, and rendered presentation files.
---

# Solution Consulting

Start at the step the user needs and reuse any completed inputs. Carry source IDs, assumptions, and sharing restrictions through each handoff.

## 1. Capture customer discovery

Use the [voice questionnaire](references/solution-consulting-voice-questionnaire.md) and [interview inputs template](references/solution-consulting-slide-brief-template.md) to document who is affected, what problem they face, and how they work today.

## 2. Research existing solutions

Follow the [existing solutions research guide](references/solution-consulting-existing-solutions-research.md) to capture comparable public approaches and relevant past delivery evidence. After research, use the [proposal comparison interview](references/solution-consulting-proposal-comparison-interview.md) when there is a proposed approach to compare. Pass its handoff to Step 3 with the discovery and research.

## 3. Analyze the evidence

Follow the [evidence analysis guide](references/solution-consulting-evidence-analysis.md) to prepare the evidence brief, exhibits, and asset register. Use the [analytics skills catalog](references/solution-consulting-analytics-skills-catalog.md) to choose tools for the evidence at hand.

## 4. Write the slide storyboard

Use the [slide write-up guide](references/solution-consulting-slide-writeup-guide.md) and [eight-section template](references/solution-consulting-eight-section-slide-template.md) to prepare the customer-facing copy, exhibit intent, source references, speaker notes, and render-part plan.

## 5. Render with the local slide-creator

Resolve `slide-creator/` relative to this `SKILL.md`. Read its local `SKILL.md` and `references/generation-contract.md`. If the checkout is missing, its source is [kaisersong/slide-creator](https://github.com/kaisersong/slide-creator).

Run from the proposal workspace and set `renderer` to the absolute path to the checkout's `main.py`. Use Python 3.10+ with the dependencies listed in `scripts/requirements-runtime.txt` installed. Set `preset` to the customer's requested preset when provided and to **Strategy Consulting** by default.

Query the selected preset before converting the Step 4 storyboard to one schema-valid BRIEF JSON file per planned part. If the user requests the supporting research deck, use its Step 2 storyboard to create and render a separate brief with its own output path. Use the preset selected for the deck being rendered.

```bash
python3 "$renderer" --model-context --preset "$preset"
python3 "$renderer" --validate-brief --brief "$brief_path"
python3 "$renderer" --generate --brief "$brief_path" --output "$html_path"
```

For an explicitly requested preset, save the original choice in a deck-specific request JSON file with `version` set to `1` and `preset` set to that choice before writing the brief. Add `--request-file "$request_path"` to the generate command for each part of that deck. For default presets, omit the request flag and use a workspace free of any unrelated `SLIDE_REQUEST.json`.

Run validation and generation for each part, and verify the rendered slide order, source fidelity, notes, and readability.
