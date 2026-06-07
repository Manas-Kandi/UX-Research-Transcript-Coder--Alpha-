---
description: Run end-to-end UX transcript normalization, coding, thematic analysis, and chart generation
---

# Analyze UX Transcripts

Use this workflow when UX research transcripts have been uploaded into the IDE and the researcher says `run`, `run the transcript analysis`, `analyze my transcripts`, or `synthesize these sessions`.

## Steps

1. Confirm transcripts are in `data/transcripts/`.

2. Run the one-file helper:

```bash
python3 RUN_ANALYSIS.py
```

3. If a custom codebook is needed, create it:

```bash
.venv/bin/python -m transcript_coder.cli init-codebook --output config/codebook.csv
```

4. Rerun the helper after editing the custom codebook:

```bash
python3 RUN_ANALYSIS.py
```

5. Review outputs in `outputs/latest/`.

## Deliverables

- Line-by-line coding CSV
- Theme and code summaries
- Transcript coverage summary
- JSON summary
- Matplotlib PNG charts
