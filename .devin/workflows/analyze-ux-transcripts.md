---
description: Run end-to-end UX transcript normalization, coding, thematic analysis, and chart generation
---

# Analyze UX Transcripts

Use this workflow when a researcher has uploaded transcripts and says something like `run`, `run the transcript analysis`, `analyze my transcripts`, or `synthesize these UX sessions`.

## Steps

1. Confirm the researcher's raw transcript files are in `data/transcripts/`.

2. Optionally add research questions to `research/research_questions.md`.

3. Run the one-file helper:

```bash
python3 RUN_ANALYSIS.py
```

4. If the researcher asks for a custom codebook, create one:

```bash
.venv/bin/python -m transcript_coder.cli init-codebook --output config/codebook.csv
```

5. If a custom codebook exists, rerun through the helper. It will automatically use `config/codebook.csv`:

```bash
python3 RUN_ANALYSIS.py
```

6. Review primary outputs:

- `outputs/latest/line_by_line_coding.csv`
- `outputs/latest/theme_summary.csv`
- `outputs/latest/code_summary.csv`
- `outputs/latest/charts/theme_counts.png`
- `outputs/latest/charts/code_counts.png`
- `outputs/latest/charts/sentiment_by_theme.png`

7. Refine the codebook if too many rows are `context_note`, then rerun step 3.

8. Synthesize findings by checking whether candidate themes are supported by multiple rows and participants.

## Agent Response After Running

Tell the researcher:

- Where the outputs are.
- How many transcript segments were analyzed.
- The top themes.
- Which CSV to open first.
- Any caveats, such as missing transcripts or many `context_note` rows.

## Expected Result

The workflow produces an auditable CSV with segment-level codes, themes, sentiment, evidence strength, rationale, and memo fields, plus summary CSVs and matplotlib-generated charts.
