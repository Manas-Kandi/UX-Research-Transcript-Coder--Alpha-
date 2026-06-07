---
name: ux-transcript-normalization
description: Normalize raw UX research transcripts before qualitative coding.
---

# UX Transcript Normalization Skill

Use this skill when a user uploads or references interview transcripts, field notes, focus group notes, diary study entries, usability-test notes, or other qualitative UX research text.

## Goals

- Preserve participant meaning and original phrasing.
- Split transcripts into auditable line-level or sentence-level segments.
- Retain speaker, source file, line number, and segment ID metadata.
- Remove low-value transcript artifacts such as timestamps, bracketed stage notes, and repeated whitespace.
- Avoid summarizing before coding; coding must stay traceable to raw evidence.

## Procedure

1. Place raw transcripts in `data/transcripts/`.
2. Accept `.txt`, `.md`, and simple text-like `.csv` files.
3. Keep one participant/session per file when possible.
4. Use speaker prefixes such as `Moderator:` and `Participant:` when available.
5. Run `python3 RUN_ANALYSIS.py`.
6. Inspect `outputs/latest/line_by_line_coding.csv` for segmentation quality.

## Quality Checks

- Each coded row must include `transcript_id`, `source_file`, `segment_id`, `line_number`, `speaker`, and `text`.
- Segments should be short enough to code precisely but long enough to preserve meaning.
- Do not discard contradictions or negative cases.
- Do not remove personally identifying information unless the user asks for anonymization.

## Escalation

If transcripts contain sensitive personal data, remind the user to confirm they have permission to process the data and to avoid committing raw transcripts to public repositories.
