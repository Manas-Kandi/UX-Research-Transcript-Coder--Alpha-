from __future__ import annotations

import csv
import re
from pathlib import Path

from transcript_coder.models import TranscriptSegment

# A speaker label sits at the very start of a line and is followed by a clear
# separator. We deliberately keep this strict to avoid mis-reading ordinary
# sentences that merely contain a colon or a hyphen (e.g. "well-designed").
#
# Colon form:  "Participant 1: text"  (label may contain spaces, no .?!,;)
# Dash form:   "P1 - text"            (label is a single token, dash padded by spaces)
SPEAKER_COLON_PATTERN = re.compile(
    r"^\s*(?P<speaker>[A-Za-z][\w '#&/]{0,39}?)\s*:\s+(?P<text>\S.*)$"
)
SPEAKER_DASH_PATTERN = re.compile(
    r"^\s*(?P<speaker>[A-Za-z][\w'#&/]{0,29})\s+[-\u2013\u2014]\s+(?P<text>\S.*)$"
)
TIMESTAMP_PATTERN = re.compile(r"\b\d{1,2}:\d{2}(?::\d{2})?\b")
SUPPORTED_EXTENSIONS = {".txt", ".md", ".csv"}

# Columns recognized when a transcript is provided as a structured CSV export.
CSV_TEXT_COLUMNS = (
    "text", "utterance", "content", "dialogue", "quote", "message",
    "transcript", "speech", "comment", "response", "answer", "statement",
)
CSV_SPEAKER_COLUMNS = (
    "speaker", "participant", "name", "role", "who", "author", "interviewee",
)


def discover_transcript_files(input_dir: Path) -> list[Path]:
    if not input_dir.is_dir():
        return []
    return sorted(
        path for path in input_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )


def normalize_text(text: str) -> str:
    text = text.replace("\ufeff", "")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = TIMESTAMP_PATTERN.sub("", text)
    text = re.sub(r"\[[^\]]{0,80}\]", " ", text)
    text = re.sub(r"\([^)]{0,80}\)", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_into_statement_chunks(text: str) -> list[str]:
    if not text:
        return []
    chunks = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9'I\"])", text)
    return [chunk.strip() for chunk in chunks if chunk.strip()]


def detect_speaker(line: str, default_speaker: str) -> tuple[str, str]:
    """Return (speaker, remaining_text) for a raw transcript line."""
    match = SPEAKER_COLON_PATTERN.match(line) or SPEAKER_DASH_PATTERN.match(line)
    if match:
        speaker = match.group("speaker").strip()
        text = match.group("text").strip()
        if speaker and text:
            return speaker, text
    return default_speaker, line.strip()


def load_transcript(path: Path, default_speaker: str = "Unknown", min_segment_words: int = 3) -> list[TranscriptSegment]:
    units = None
    if path.suffix.lower() == ".csv":
        units = _collect_units_csv(path, default_speaker)
    if units is None:
        units = _collect_units_textlike(path, default_speaker)
    return _build_segments(units, path, min_segment_words)


def load_all_transcripts(input_dir: Path, default_speaker: str = "Unknown", min_segment_words: int = 3) -> list[TranscriptSegment]:
    all_segments: list[TranscriptSegment] = []
    for path in discover_transcript_files(input_dir):
        all_segments.extend(load_transcript(path, default_speaker=default_speaker, min_segment_words=min_segment_words))
    return all_segments


def _read_text(path: Path) -> str:
    # utf-8-sig transparently strips a byte-order mark if present.
    return path.read_text(encoding="utf-8-sig", errors="replace")


def _collect_units_textlike(path: Path, default_speaker: str) -> list[tuple[int, str, str]]:
    units: list[tuple[int, str, str]] = []
    for line_number, raw_line in enumerate(_read_text(path).splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        speaker, text = detect_speaker(line, default_speaker)
        units.append((line_number, speaker, text))
    return units


def _collect_units_csv(path: Path, default_speaker: str) -> list[tuple[int, str, str]] | None:
    """Parse a structured CSV transcript. Returns None if it is not structured,
    so the caller can fall back to plain-text parsing."""
    try:
        with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as handle:
            rows = list(csv.reader(handle))
    except (OSError, csv.Error):
        return None

    if not rows:
        return None

    header = [cell.strip().lower() for cell in rows[0]]
    text_idx = next((i for i, name in enumerate(header) if name in CSV_TEXT_COLUMNS), None)
    if text_idx is None:
        return None

    speaker_idx = next((i for i, name in enumerate(header) if name in CSV_SPEAKER_COLUMNS), None)

    units: list[tuple[int, str, str]] = []
    for line_number, row in enumerate(rows[1:], start=2):
        if text_idx >= len(row):
            continue
        text = row[text_idx].strip()
        if not text:
            continue
        speaker = default_speaker
        if speaker_idx is not None and speaker_idx < len(row) and row[speaker_idx].strip():
            speaker = row[speaker_idx].strip()
        units.append((line_number, speaker, text))
    return units


def _build_segments(
    units: list[tuple[int, str, str]],
    path: Path,
    min_segment_words: int,
) -> list[TranscriptSegment]:
    transcript_id = path.stem
    segments: list[TranscriptSegment] = []
    segment_index = 1
    for line_number, speaker, raw_text in units:
        normalized = normalize_text(raw_text)
        for chunk in split_into_statement_chunks(normalized):
            if len(chunk.split()) < min_segment_words:
                continue
            segments.append(
                TranscriptSegment(
                    transcript_id=transcript_id,
                    source_file=str(path),
                    segment_id=f"{transcript_id}-{segment_index:04d}",
                    line_number=line_number,
                    speaker=speaker,
                    text=chunk,
                )
            )
            segment_index += 1
    return segments
