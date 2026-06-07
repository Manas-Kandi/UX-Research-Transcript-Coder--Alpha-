# Getting Started for UX Researchers

You do not need to know Python to use this project with an agentic IDE.

## The 3-Step Version

1. Open this folder in your IDE.
2. Put your transcript files in `data/transcripts/`.
3. Tell the IDE agent: `run the transcript analysis`.

The agent should run:

```bash
python3 RUN_ANALYSIS.py
```

## What Happens Next

The project will automatically:

- Check that transcript files exist.
- Create a local Python environment if needed.
- Install the analysis dependencies if needed.
- Normalize your transcripts.
- Create line-by-line codes.
- Generate theme summaries.
- Create charts.
- Put everything in `outputs/latest/`.

## Where To Put Transcripts

Put files here:

```text
data/transcripts/
```

Supported file types:

- `.txt`
- `.md`
- `.csv`

Best format:

```text
Moderator: What happened next?
Participant: I got stuck because the page was confusing.
```

One participant or session per file is best.

## What To Open After It Runs

Start with:

```text
outputs/latest/line_by_line_coding.csv
```

Then review:

```text
outputs/latest/theme_summary.csv
outputs/latest/code_summary.csv
outputs/latest/charts/theme_counts.png
outputs/latest/charts/sentiment_by_theme.png
```

## What To Ask The IDE Agent After It Runs

Try this prompt:

```text
Review outputs/latest and summarize the strongest themes, supporting quotes, contradictions, and recommended next steps.
```

## Important Privacy Note

Transcripts can include sensitive participant or customer information. Do not upload or commit private transcripts to a public repository unless you have permission.
