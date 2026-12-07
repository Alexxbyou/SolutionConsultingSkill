# Presentation projects

## Configure the skill

The [shared settings file](../settings.yaml) applies to every conversation using this copy of the skill. It sets `project_root` (the parent of all presentation project folders), `slide_creator_path` (the renderer checkout), and `default_slide_preset`. Resolve relative paths from the YAML file's directory. Absolute paths are also supported.

When the user asks to change a shared setting, edit its YAML value, preserve the other values, and report the effective value and resolved path where applicable. Store an absolute path when the user gives a path relative to their current directory. For a one-off folder override, use that folder for the requested action. A change to `project_root` affects future project lookup and creation. Existing projects stay at their current paths.

## Select a project for the conversation

`$sol-consulting use project reinsurance-cross-sale for this session` selects an existing project. Resolve it under the configured root or open an explicit project path, check its `project.json`, and confirm the resolved folder. Keep that path in the conversation. In a new conversation, the user can select the project again or name it in the request. Save durable project-specific preferences and progress in `project.json`. Keep the active conversation's selection out of the shared YAML.

## Create or open a project

The ID is a lowercase slug such as `reinsurance-cross-sale`. Resolve `project_root` from the shared settings or use an explicit folder override. From the workspace root, run:

```bash
python3 SolutionConsultingSkill/scripts/project.py --root "$project_root" create reinsurance-cross-sale
python3 SolutionConsultingSkill/scripts/project.py --root "$project_root" status reinsurance-cross-sale
```

When running outside the workspace, call the script by its absolute path. Creation preserves an existing project and returns its manifest.

## Save artifacts and resume

Paths are relative to the project folder. Create files as their contents become available. Use `project.json` to record the project title, optional settings, and step statuses. Allowed statuses are `pending`, `in_progress`, `complete`, and `skipped`. Mark a step complete after checking its output. Record any open input and the reason for skipping an applicable-looking step in its `note`. Store artifact paths relative to the project.

| Step | Start when | Save to |
|---|---|---|
| Discovery | The user starts the interview or supplies answers. | `interviews/discovery/record.md` |
| Research and comparison | The discovery record or equivalent brief is available. Run comparison after research when there is a proposed approach to compare. | `research/existing-solutions.md`, `research/past-delivery-evidence.md` when available, `research/supporting-storyboard.md`, and `interviews/comparison/handoff.md` when applicable |
| Evidence analysis | Discovery and any available research, comparison, and source material are ready to analyze. | `evidence/analysis.md`, `evidence/asset-register.md`, and `evidence/exhibits/` |
| Storyboard | The evidence and source records are available for drafting. | `storyboard/proposal.md` |
| Render | The storyboard for the requested deck is available. | Deck-specific briefs and preset requests in `render/briefs/`. Save HTML and speaker notes in `output/proposal/` or `output/supporting-research/`. |

Keep original documents and data in `inputs/` when the user wants local copies. Use descriptive filenames for each brief and rendered part. When continuing, check the saved artifacts against the manifest, reuse usable work, and resume the first applicable unfinished step. Save interview progress after each completed section or when pausing. When starting a later step directly, use equivalent inputs supplied by the user and ask for anything essential that is missing.

## Run an interview in another chat

For discovery, use the [voice questionnaire](solution-consulting-voice-questionnaire.md). For comparison, use the [comparison interview guide](solution-consulting-proposal-comparison-interview.md) after research. The user can paste the guide directly into their open chat. For an export request, save a ready-to-paste copy as `prompt.md` in the corresponding interview directory. Add only the background the user has cleared for that chat. For comparison, include a short summary of the researched alternatives and relevant source IDs.

Add an instruction like this above the questionnaire:

> Interview me using the guide below. Ask one question at a time, skip anything I've already answered, and wait for my reply before continuing. At the end, return a Markdown handoff with the answers, who supplied them, any existing source IDs, and open questions. Distinguish what I told you from assumptions and suggestions.

To import, read the pasted handoff or transcript, preserve attribution and existing source IDs, and use the appropriate guide to save the discovery record or comparison handoff. Keep missing or unverified details open. Update the manifest based on what the import actually covers.
