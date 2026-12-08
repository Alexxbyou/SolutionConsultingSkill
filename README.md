# Solution Consulting Skill

A structured AI skill for building customer-facing proposal decks — from discovery interview through rendered HTML slides.

![Skill Preview](Screenshot.png)

---

## How It Works

The skill guides you through five steps to produce a polished, evidence-backed proposal deck:

```mermaid
flowchart TD
    A([Start]) --> B

    subgraph S1["Step 1 · Capture Discovery"]
        B[Run voice questionnaire\nwith the customer]
        B --> C[Fill slide brief template\nwho / problem / current state]
    end

    subgraph S2["Step 2 · Research Solutions"]
        D[Search comparable\npublic approaches]
        D --> E[Run proposal comparison\ninterview with research]
    end

    subgraph S3["Step 3 · Analyze Evidence"]
        F[Build evidence brief\nand exhibit register]
        F --> G[Produce funnel, power table,\nbudget sensitivity, scorecard]
    end

    subgraph S4["Step 4 · Write Storyboard"]
        H[Draft eight-section slide copy\nexhibit intent and speaker notes]
        H --> I[Search & download visual assets\nlog all simulated data values]
    end

    subgraph S5["Step 5 · Render & QA"]
        J[Convert storyboard to\nBRIEF JSON for slide-creator]
        J --> K[Run validate-brief\nthen generate HTML deck]
        K --> L[Screenshot every slide\nfix overflow and theme issues]
    end

    C --> D
    E --> F
    G --> H
    I --> J
    L --> M([Deliver deck])

    style S1 fill:#0a2340,stroke:#68D8D5,color:#fff
    style S2 fill:#0a2340,stroke:#E07B39,color:#fff
    style S3 fill:#0a2340,stroke:#3A7BD5,color:#fff
    style S4 fill:#0a2340,stroke:#7B61C4,color:#fff
    style S5 fill:#0a2340,stroke:#3D9970,color:#fff
```

Each step saves artifacts to a project folder so you can pause, resume, or hand off between tools. Discovery and comparison interviews can run inline or be exported to any web chat (ChatGPT, Claude, Gemini, Copilot, Perplexity).

---

## Quick Start

**Invoke the skill from any supported AI tool:**

```
$sol-consulting create a project acme-proposal
$sol-consulting start a discovery interview here
$sol-consulting build the full proposal
```

The skill reads `settings.yaml` for your project root, asset pool, slide renderer path, and default GenAI provider. On first run it initialises `settings.yaml` from the template automatically.

---

## Setup: Install for Your AI Tool

The installer script creates a symlink from your tool's skills directory to this checkout, so updates here apply immediately.

### Claude Code

```bash
python3 install_skill.py --tool claude
```

Installs to `~/.claude/skills/sol-consulting`. Reload the skill list or start a new session.

### OpenAI Codex

```bash
python3 install_skill.py --tool codex
```

Installs to `~/.agents/skills/sol-consulting` (default).

### Google Gemini CLI

```bash
python3 install_skill.py --tool gemini
```

Installs to `~/.gemini/skills/sol-consulting`.

### OpenCode

```bash
python3 install_skill.py --tool opencode
```

Installs to `~/.config/opencode/skills/sol-consulting` (or `$XDG_CONFIG_HOME/opencode/skills/`).

### Custom Path

```bash
python3 install_skill.py --tool custom --skills-dir /path/to/skills
```

### Dry Run (preview destination without writing)

```bash
python3 install_skill.py --tool claude --dry-run
```

---

## Configuration

Edit `settings.yaml` after first run (or ask the skill to update it):

| Key | Default | Description |
|-----|---------|-------------|
| `project_root` | `../SolutionConsultingSkillPresentation` | Parent folder for all presentation projects |
| `asset_pool_path` | `../SolutionConsultingSkillPresentation/Assets` | Shared pool for downloaded logos and icons |
| `slide_creator_path` | `slide-creator` | Local [slide-creator](https://github.com/kaisersong/slide-creator) checkout |
| `default_slide_preset` | `Strategy Consulting` | Slide theme preset |
| `default_genai_provider` | `chatgpt` | Provider key for interview handoff (`chatgpt`, `claude`, `gemini`, `copilot`, `perplexity`) |

```
$sol-consulting set the project folder to ~/Presentations
$sol-consulting set the default GenAI tool to Claude
$sol-consulting show settings
```

---

## Step Reference

| Step | Skill command | Key references |
|------|--------------|----------------|
| 1 · Discovery | `start a discovery interview here` | `references/solution-consulting-voice-questionnaire.md` |
| 2 · Research | `research existing solutions` | `references/solution-consulting-existing-solutions-research.md` |
| 3 · Analyze | `analyze evidence` | `references/solution-consulting-evidence-analysis.md` |
| 4 · Storyboard | `write the storyboard` | `references/solution-consulting-slide-writeup-guide.md` |
| 5 · Render | `render the proposal` | `slide-creator/` + `references/presentation-project.md` |

Run all steps in sequence: `$sol-consulting build the full proposal`

---

## Project Layout

```
SolutionConsultingSkill/
├── SKILL.md                        # Skill entry point (AI reads this)
├── settings.yaml                   # Your local config (git-ignored)
├── settings_template.yaml          # Config template
├── install_skill.py                # Installer for all supported tools
├── references/
│   ├── presentation-project.md     # Project lifecycle and artifact paths
│   ├── solution-consulting-voice-questionnaire.md
│   ├── solution-consulting-slide-brief-template.md
│   ├── solution-consulting-existing-solutions-research.md
│   ├── solution-consulting-proposal-comparison-interview.md
│   ├── solution-consulting-evidence-analysis.md
│   ├── solution-consulting-analytics-skills-catalog.md
│   ├── solution-consulting-slide-writeup-guide.md
│   └── solution-consulting-eight-section-slide-template.md
└── slide-creator/                  # Renderer checkout (see kaisersong/slide-creator)
```

Each presentation project is created under `project_root`:

```
SolutionConsultingSkillPresentation/
├── Assets/                         # Shared asset pool (logos, icons)
└── <project-name>/
    ├── discovery/                  # Interview transcripts and brief
    ├── research/                   # Comparable solutions notes
    ├── analysis/                   # Evidence brief, exhibits, scripts
    └── storyboard/
        ├── storyboard.md           # Slide copy and exhibit intents
        ├── simulated-data-log.md   # Every unconfirmed number labelled
        ├── asset-register.md       # Downloaded assets with licenses
        └── output/proposal/        # Rendered HTML deck(s)
```
