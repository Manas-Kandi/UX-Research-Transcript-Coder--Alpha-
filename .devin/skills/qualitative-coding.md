---
name: qualitative-coding
description: Perform systematic descriptive and interpretive coding for UX research evidence.
---

# Qualitative Coding Skill

Use this skill to label transcript segments with descriptive and interpretive UX research codes.

## Coding Principles

- Code what the participant said or did before interpreting why it matters.
- Allow multiple codes per segment when the evidence supports them.
- Distinguish descriptive codes from interpretive codes.
- Preserve rationale so another researcher can audit the decision.
- Keep low-confidence context segments rather than forcing a theme.

## Default Code Families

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

## Procedure

1. Review the research objective if supplied by the user.
2. Initialize an editable codebook with `.venv/bin/python -m transcript_coder.cli init-codebook --output config/codebook.csv` when the built-in codes are not specific enough.
3. Add domain-specific terms to `include_keywords` and `exclude_keywords`.
4. Run analysis with `python3 RUN_ANALYSIS.py`; it automatically uses `config/codebook.csv` when present.
5. Review rows where `codes` is `context_note`; either keep as context or expand the codebook.
6. Look for saturation, contradictions, and repeated patterns across participants.

## Output Expectations

The primary artifact is `line_by_line_coding.csv`, with one row per segment and columns for codes, themes, sentiment, evidence strength, rationale, and memo.
