---
name: sol-consulting
description: Create and resume customer presentation projects, run discovery and comparison interviews, research comparable solutions, analyze evidence, draft slide storyboards, and render proposal decks.
---

# Solution Consulting

## Choose the action

Read [settings.yaml](settings.yaml) for shared defaults. Interpret the request after the skill mention as a conversational instruction. Use the project named in the request, then the project explicitly selected in this conversation, then the project containing the current working directory. Ask which project to use if none is available or the destination is ambiguous.

| Example request | Action |
|---|---|
| Show settings or set the project folder to /path/to/presentations | Read or update the requested shared settings in `settings.yaml` using the project guide. |
| Use project reinsurance-cross-sale for this session | Open the existing project, confirm its resolved path, and use that path for the rest of this conversation until the user selects another. |
| Create a project reinsurance-cross-sale | Initialize a project or show the existing project's status. |
| Show status or continue reinsurance-cross-sale | Read the project status and artifacts. For continue, resume the first applicable unfinished step. |
| Start a discovery interview | Run Step 1 with the user. |
| Research existing solutions or start a comparison interview | Run the requested part of Step 2. |
| Export or import the discovery or comparison interview | Use the manual chat handoff in the project guide. |
| Analyze evidence, write the storyboard, or render the proposal | Run Step 3, 4, or 5 directly using the saved or supplied inputs. |
| Build the full proposal | Run the applicable steps in order, resuming from usable artifacts. Save partial work and wait when an interview needs the user's answer. |

Read the [presentation project guide](references/presentation-project.md) for project creation, artifact paths, status updates, and the manual interview handoff. Carry source IDs, assumptions, and sharing restrictions through each step.

## 1. Capture customer discovery

Use the [voice questionnaire](references/solution-consulting-voice-questionnaire.md) and [interview inputs template](references/solution-consulting-slide-brief-template.md) to document who is affected, what problem they face, and how they work today.

## 2. Research existing solutions

Follow the [existing solutions research guide](references/solution-consulting-existing-solutions-research.md) to capture comparable public approaches and relevant past delivery evidence. After research, use the [proposal comparison interview](references/solution-consulting-proposal-comparison-interview.md) when there is a proposed approach to compare. Pass its handoff to Step 3 with the discovery and research.

## 3. Analyze the evidence

Follow the [evidence analysis guide](references/solution-consulting-evidence-analysis.md) to prepare the evidence brief, exhibits, and asset register. Use the [analytics skills catalog](references/solution-consulting-analytics-skills-catalog.md) to choose tools for the evidence at hand.

## 4. Write the slide storyboard

Use the [slide write-up guide](references/solution-consulting-slide-writeup-guide.md) and [eight-section template](references/solution-consulting-eight-section-slide-template.md) to prepare the customer-facing copy, exhibit intent, source references, speaker notes, and render-part plan.

## 5. Render with the local slide-creator

Resolve `slide_creator_path` from `settings.yaml`. Read the checkout's local `SKILL.md` and `references/generation-contract.md`. If the checkout is missing, its source is [kaisersong/slide-creator](https://github.com/kaisersong/slide-creator).

Run from the proposal workspace and set `renderer` to the absolute path to the checkout's `main.py`. Use Python 3.10+ with the dependencies listed in `scripts/requirements-runtime.txt` installed. Set `preset` from the current request, then `project.json` under `settings.slide_preset`, then `default_slide_preset` in `settings.yaml`, in that order.

Query the selected preset before converting the Step 4 storyboard to one schema-valid BRIEF JSON file per planned part. If the user requests the supporting research deck, use its Step 2 storyboard to create and render a separate brief with its own output path. Use the preset selected for the deck being rendered.

```bash
python3 "$renderer" --model-context --preset "$preset"
python3 "$renderer" --validate-brief --brief "$brief_path"
python3 "$renderer" --generate --brief "$brief_path" --output "$html_path"
```

For an explicitly requested preset, save the original choice in a deck-specific request JSON file with `version` set to `1` and `preset` set to that choice before writing the brief. Add `--request-file "$request_path"` to the generate command for each part of that deck. For default presets, omit the request flag and use a workspace free of any unrelated `SLIDE_REQUEST.json`.

Run validation and generation for each part, and verify the rendered slide order, source fidelity, notes, and readability.
