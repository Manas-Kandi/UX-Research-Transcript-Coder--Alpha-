from transcript_coder.coder import code_segment
from transcript_coder.default_codebook import DEFAULT_CODEBOOK
from transcript_coder.models import TranscriptSegment


def test_code_segment_assigns_multiple_relevant_codes() -> None:
    segment = TranscriptSegment(
        transcript_id="s1",
        source_file="s1.txt",
        segment_id="s1-0001",
        line_number=1,
        speaker="Participant",
        text="I need a helpful template because the current process is slow and confusing.",
    )

    coded = code_segment(segment, DEFAULT_CODEBOOK)

    assert "need_or_goal" in coded.codes
    assert "pain_point" in coded.codes
    assert coded.sentiment == "negative"
    assert coded.rationale


def test_code_segment_uses_context_note_when_no_code_matches() -> None:
    segment = TranscriptSegment(
        transcript_id="s1",
        source_file="s1.txt",
        segment_id="s1-0002",
        line_number=2,
        speaker="Participant",
        text="The table is beside the window.",
    )

    coded = code_segment(segment, DEFAULT_CODEBOOK)

    assert coded.codes == ("context_note",)
    assert coded.themes == ("Context and background",)
