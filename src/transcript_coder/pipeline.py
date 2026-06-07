from __future__ import annotations

from transcript_coder.codebook import load_codebook
from transcript_coder.coder import code_segments, summarize_counts
from transcript_coder.models import AnalysisConfig, AnalysisResult
from transcript_coder.normalizer import load_all_transcripts
from transcript_coder.reporter import write_outputs


def run_analysis(config: AnalysisConfig) -> AnalysisResult:
    segments = load_all_transcripts(
        config.input_dir,
        default_speaker=config.default_speaker,
        min_segment_words=config.min_segment_words,
    )
    codebook = load_codebook(config.codebook_path)
    coded_segments = code_segments(segments, codebook)
    code_counts, theme_counts, participant_counts = summarize_counts(coded_segments)
    result = AnalysisResult(
        coded_segments=coded_segments,
        code_counts=code_counts,
        theme_counts=theme_counts,
        participant_counts=participant_counts,
    )
    result.output_files = write_outputs(result, config.output_dir)
    return result
