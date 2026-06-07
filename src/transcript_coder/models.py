from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class TranscriptSegment:
    transcript_id: str
    source_file: str
    segment_id: str
    line_number: int
    speaker: str
    text: str


@dataclass(frozen=True)
class CodeDefinition:
    code: str
    description: str
    include_keywords: tuple[str, ...]
    exclude_keywords: tuple[str, ...] = ()
    theme: str = "Uncategorized"
    code_type: str = "descriptive"


@dataclass(frozen=True)
class CodedSegment:
    transcript_id: str
    source_file: str
    segment_id: str
    line_number: int
    speaker: str
    text: str
    codes: tuple[str, ...]
    code_types: tuple[str, ...]
    themes: tuple[str, ...]
    sentiment: str
    evidence_strength: str
    rationale: str
    memo: str


@dataclass(frozen=True)
class AnalysisConfig:
    input_dir: Path
    output_dir: Path
    codebook_path: Path | None = None
    min_segment_words: int = 3
    default_speaker: str = "Unknown"


@dataclass
class AnalysisResult:
    coded_segments: list[CodedSegment] = field(default_factory=list)
    code_counts: dict[str, int] = field(default_factory=dict)
    theme_counts: dict[str, int] = field(default_factory=dict)
    participant_counts: dict[str, int] = field(default_factory=dict)
    output_files: list[Path] = field(default_factory=list)
