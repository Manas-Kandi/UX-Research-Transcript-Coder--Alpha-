# Transcript Coder IDE

A local-first UX research transcript analysis kit for IDEs such as Devin, Windsurf, Cursor, VS Code, or any agentic coding environment.

The goal is simple: a UX researcher opens this folder, drops transcripts into one folder, and tells the IDE agent to run the analysis.

## For UX Researchers: The Simple Version

1. Open this folder in an agentic IDE.
2. Put your transcript files in `data/transcripts/`.
3. Tell the IDE agent: `run the transcript analysis`.

The agent should run:

```bash
python3 RUN_ANALYSIS.py
```

That one file creates a local Python environment, installs dependencies if needed, runs the analysis, and writes results to `outputs/latest/`.

After it finishes, open:

```text
outputs/latest/line_by_line_coding.csv
```

Then ask the IDE agent:

```text
Review outputs/latest and summarize the strongest themes, supporting quotes, contradictions, and recommended next steps.
```

For a more step-by-step researcher guide, see `GETTING_STARTED_FOR_RESEARCHERS.md`.

## What It Creates

The analyzer reads transcript files from `data/transcripts/` and writes:

- `outputs/latest/line_by_line_coding.csv` — primary line-by-line coding file
- `outputs/latest/code_summary.csv` — frequency table by code
- `outputs/latest/theme_summary.csv` — frequency table by theme
- `outputs/latest/transcript_summary.csv` — segment counts by transcript/session
- `outputs/latest/analysis_summary.json` — machine-readable summary
- `outputs/latest/charts/theme_counts.png` — theme frequency chart
- `outputs/latest/charts/code_counts.png` — code frequency chart
- `outputs/latest/charts/sentiment_by_theme.png` — stacked sentiment-by-theme chart

## Project Structure

```text
.
├── RUN_ANALYSIS.py              # Non-technical one-file runner for IDE agents
├── GETTING_STARTED_FOR_RESEARCHERS.md
├── .devin/
│   ├── agents/                  # Agent personas for orchestration, coding, and synthesis
│   ├── skills/                  # Reusable IDE skills for UX transcript analysis
│   └── workflows/               # Devin workflow command docs
├── .windsurf/workflows/         # Windsurf-compatible workflow docs
├── config/                      # Optional editable codebook location
├── data/example_transcripts/     # Demo transcripts only
├── data/transcripts/            # Put raw transcript files here
├── outputs/                     # Analysis outputs are written here
├── research/                    # Research questions and synthesis notes
├── src/transcript_coder/        # Python CLI and analysis pipeline
└── tests/                       # Pytest validation suite
```

## Analyze Your Own Transcripts

1. Add transcript files to `data/transcripts/`.
2. Use one file per participant/session when possible.
3. Prefer speaker-prefixed lines such as:

```text
Moderator: What happened next?
Participant: I got stuck because the dashboard was confusing.
```

4. Ask the IDE agent to `run the transcript analysis`, or run:

```bash
python3 RUN_ANALYSIS.py
```

Supported input extensions are `.txt`, `.md`, and simple text-like `.csv` files.

## Try the Demo Transcripts

Demo files live in `data/example_transcripts/`. To test the project without your own transcripts, copy those files into `data/transcripts/`, then run:

```bash
python3 RUN_ANALYSIS.py
```

## Optional Custom Codebook

Create an editable starter codebook:

```bash
.venv/bin/python -m transcript_coder.cli init-codebook --output config/codebook.csv
```

Then edit `config/codebook.csv` and rerun:

```bash
python3 RUN_ANALYSIS.py
```

The runner automatically uses `config/codebook.csv` if it exists.

The codebook columns are:

- `code`
- `description`
- `include_keywords`
- `exclude_keywords`
- `theme`
- `code_type`

Use semicolons to separate keywords.

## Built-In Code Families

The default codebook includes descriptive and interpretive UX research codes for:

- Pain points and barriers
- Needs and goals
- Current workflows and behaviors
- Positive value signals
- Trust, risk, and confidence
- Collaboration and handoff
- Decision criteria and tradeoffs
- Opportunities and recommendations
- Emotional experience
- Evidence and quotes
- Context and background

## IDE Agent Assets

This repository includes reusable instructions for agentic IDEs:

- `.devin/skills/ux-transcript-normalization.md`
- `.devin/skills/qualitative-coding.md`
- `.devin/skills/thematic-analysis.md`
- `.devin/agents/research-ops-orchestrator.md`
- `.devin/agents/transcript-normalizer.md`
- `.devin/agents/qualitative-coder.md`
- `.devin/agents/theme-synthesizer.md`
- `.devin/workflows/analyze-ux-transcripts.md`
- `.windsurf/workflows/analyze-ux-transcripts.md`

In an IDE assistant, ask it to run `/analyze-ux-transcripts`, point it at the workflow file, or simply say `run the transcript analysis`.

## Developer Commands

Run tests:

```bash
.venv/bin/python -m pytest
```

Run the CLI directly:

```bash
.venv/bin/python -m transcript_coder.cli analyze --input data/transcripts --output outputs/latest
```

## Analysis Philosophy

This toolkit follows a transparent version of thematic analysis:

1. Gather transcripts.
2. Normalize and read the data.
3. Code text segments based on what they are about.
4. Group codes into candidate themes.
5. Review patterns, contradictions, and outliers.
6. Evaluate whether themes are well supported by evidence.

The current analyzer is deterministic and codebook-driven. That makes it auditable and safe to run locally, but it should be treated as a first-pass coding assistant rather than a replacement for researcher judgment.

## Privacy

See `PRIVACY_AND_RESEARCH_ETHICS.md`. Raw transcripts may contain participant or customer data. Do not commit sensitive transcripts to a public repository.
