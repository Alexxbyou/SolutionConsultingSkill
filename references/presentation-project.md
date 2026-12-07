# Presentation projects

## Configure the skill

The [shared settings file](../settings.yaml) applies to every conversation using this copy of the skill. It sets `project_root` (the parent of all presentation project folders), `slide_creator_path` (the renderer checkout), `default_slide_preset`, `default_genai_provider`, and `genai_providers` (provider keys and web chat URLs). Resolve relative paths from the YAML file's directory. Absolute paths are also supported.

When the user asks to change a shared setting, edit its YAML value, preserve the other values, and report the effective value and resolved path where applicable. Store an absolute path when the user gives a path relative to their current directory. For a one-off folder override, use that folder for the requested action. A change to `project_root` affects future project lookup and creation. Existing projects stay at their current paths.

`asset_pool_path` is the shared location for reusable slide downloads. Store project-specific asset references and usage notes in `evidence/asset-register.md` and resolve pool-relative paths against this setting.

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

## Open or fill a web chat

For a browser handoff, use the provider named in the request or the YAML's `default_genai_provider`. Resolve its URL from `genai_providers` and pass both values to the script. Prepare a background file only if there is context the user has cleared for that provider. For comparison, include the cleared research summary and alternatives. The script uses only the named questionnaire and the explicitly supplied background file.

A request to **start** either interview authorizes sending the questionnaire Markdown to the selected provider. Use `--fill --submit` for ChatGPT or Claude. Confirm submission only if the script reports `submitted`. If submission cannot be verified, report the result and link the saved prompt so the user can check the chat or paste it manually. For providers with manual paste only, use `--open` and report that the user still needs to paste and send. Conduct the interview in this conversation only if the user asks for that.

Set `interview_script` to the absolute path of the skill's `scripts/interview_prompt.py`. Set `interview_type` to `discovery` or `comparison`.

```bash
python3 "$interview_script" "$project_path" "$interview_type" \
  --provider "$provider" --url "$chat_url" --background-file "$background_path" --fill
```

Omit `--background-file` if there is no cleared background. Omit delivery flags to save the prompt only. On macOS, `--open` opens the provider's chat page and copies the prompt for manual paste. For an **open** request on ChatGPT or Claude, use `--fill` alone to leave the Markdown in the composer for review. For a **start** or explicit **send** request, append `--submit`.

Chrome autofill requires a logged-in browser when the provider requires sign-in, macOS permission to control Chrome, and Chrome's **View → Developer → Allow JavaScript from Apple Events** setting. If the browser is unavailable, sign-in is needed, or the composer changes, the saved `interviews/<type>/prompt.md` remains available to paste. Gemini, Copilot, and Perplexity use `--open`.
