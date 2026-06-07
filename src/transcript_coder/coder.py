from __future__ import annotations

import re
from collections import Counter

from transcript_coder.models import CodedSegment, CodeDefinition, TranscriptSegment

NEGATIVE_TERMS = {"hard", "difficult", "frustrating", "annoying", "confusing", "problem", "issue", "stuck", "slow", "hate", "can't", "cannot", "struggle", "worried", "concern", "wrong", "overwhelmed", "stress", "anxious"}
POSITIVE_TERMS = {"easy", "helpful", "useful", "love", "like", "great", "good", "works", "clear", "fast", "simple", "valuable", "relieved", "happy"}


def code_segments(segments: list[TranscriptSegment], codebook: tuple[CodeDefinition, ...]) -> list[CodedSegment]:
    return [code_segment(segment, codebook) for segment in segments]


def code_segment(segment: TranscriptSegment, codebook: tuple[CodeDefinition, ...]) -> CodedSegment:
    text_lower = segment.text.lower()
    matched: list[CodeDefinition] = []
    matched_terms: dict[str, list[str]] = {}

    for definition in codebook:
        if any(_keyword_present(text_lower, keyword) for keyword in definition.exclude_keywords):
            continue
        hits = [keyword for keyword in definition.include_keywords if _keyword_present(text_lower, keyword)]
        if hits:
            matched.append(definition)
            matched_terms[definition.code] = hits

    if not matched:
        matched = [
            CodeDefinition(
                code="context_note",
                description="General context that may still be useful during synthesis.",
                include_keywords=(),
                theme="Context and background",
                code_type="descriptive",
            )
        ]
        matched_terms["context_note"] = []

    codes = tuple(definition.code for definition in matched)
    code_types = tuple(sorted({definition.code_type for definition in matched}))
    themes = tuple(sorted({definition.theme for definition in matched}))
    sentiment = infer_sentiment(text_lower)
    evidence_strength = infer_evidence_strength(segment.text, len(codes))
    rationale = build_rationale(matched, matched_terms)
    memo = build_memo(segment.text, codes, sentiment)

    return CodedSegment(
        transcript_id=segment.transcript_id,
        source_file=segment.source_file,
        segment_id=segment.segment_id,
        line_number=segment.line_number,
        speaker=segment.speaker,
        text=segment.text,
        codes=codes,
        code_types=code_types,
        themes=themes,
        sentiment=sentiment,
        evidence_strength=evidence_strength,
        rationale=rationale,
        memo=memo,
    )


def summarize_counts(coded_segments: list[CodedSegment]) -> tuple[dict[str, int], dict[str, int], dict[str, int]]:
    code_counter: Counter[str] = Counter()
    theme_counter: Counter[str] = Counter()
    participant_counter: Counter[str] = Counter()

    for segment in coded_segments:
        code_counter.update(segment.codes)
        theme_counter.update(segment.themes)
        participant_counter.update([segment.transcript_id])

    return dict(code_counter.most_common()), dict(theme_counter.most_common()), dict(participant_counter.most_common())


def infer_sentiment(text_lower: str) -> str:
    negative_hits = sum(1 for term in NEGATIVE_TERMS if _keyword_present(text_lower, term))
    positive_hits = sum(1 for term in POSITIVE_TERMS if _keyword_present(text_lower, term))
    if negative_hits > positive_hits:
        return "negative"
    if positive_hits > negative_hits:
        return "positive"
    return "neutral"


def infer_evidence_strength(text: str, code_count: int) -> str:
    word_count = len(text.split())
    if word_count >= 18 and code_count >= 2:
        return "high"
    if word_count >= 8:
        return "medium"
    return "low"


def build_rationale(definitions: list[CodeDefinition], matched_terms: dict[str, list[str]]) -> str:
    parts: list[str] = []
    for definition in definitions:
        terms = matched_terms.get(definition.code, [])
        if terms:
            parts.append(f"{definition.code}: matched {', '.join(terms[:5])}")
        else:
            parts.append(f"{definition.code}: no configured keyword matched; retained as context")
    return " | ".join(parts)


def build_memo(text: str, codes: tuple[str, ...], sentiment: str) -> str:
    if "pain_point" in codes and "opportunity" in codes:
        return "Pain point may imply an actionable product or service opportunity."
    if "need_or_goal" in codes:
        return "Clarify whether this need is isolated or recurring across participants."
    if sentiment == "negative":
        return "Review adjacent transcript context to understand cause and severity."
    if sentiment == "positive":
        return "Potential evidence of value; consider preserving as a readout quote."
    return "Compare with similar coded segments during theme review."


def _keyword_present(text_lower: str, keyword: str) -> bool:
    keyword = keyword.lower().strip()
    if not keyword:
        return False
    if " " in keyword or "'" in keyword:
        return keyword in text_lower
    return re.search(rf"\b{re.escape(keyword)}\b", text_lower) is not None
