---
name: thematic-analysis
description: Synthesize qualitative UX research codes into themes, summaries, and charts.
---

# Thematic Analysis Skill

Use this skill after transcript segments have been coded.

## Definition

A theme is a recurring pattern across participants or data sources that describes a belief, practice, need, pain point, behavior, or opportunity.

## Procedure

1. Review `outputs/latest/theme_summary.csv` and `outputs/latest/code_summary.csv`.
2. Open `outputs/latest/charts/theme_counts.png` and `outputs/latest/charts/sentiment_by_theme.png`.
3. Inspect the highest-frequency themes for supporting quotes.
4. Inspect low-frequency but high-severity evidence; do not ignore edge cases.
5. Check whether each theme is supported by multiple participants or only one source.
6. Identify contradictions, outliers, and potential negative cases.
7. Convert themes into research insights only when evidence is sufficient.

## Good Theme Criteria

- Supported by multiple transcript segments or a high-impact single segment.
- Traceable to direct quotes in `line_by_line_coding.csv`.
- Relevant to the research question or product decision.
- Specific enough to guide action.
- Not merely a topic label; it should explain what is happening and why it matters.

## Reporting Template

For each theme, produce:

- Theme name
- Evidence count
- Participants represented
- Representative quotes
- Interpretation
- Product or research implication
- Confidence level
- Contradictions or caveats
