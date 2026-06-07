from pathlib import Path

from transcript_coder.normalizer import detect_speaker, load_transcript, normalize_text


def test_normalize_text_removes_timestamps_and_stage_notes() -> None:
    text = normalize_text("00:01:22 Participant: I am stuck [laughs] on this step.")
    assert "00:01:22" not in text
    assert "[laughs]" not in text
    assert "stuck" in text


def test_load_transcript_preserves_speaker_and_line_number(tmp_path: Path) -> None:
    transcript = tmp_path / "session.txt"
    transcript.write_text("Participant: I need a faster way to code transcripts.\n", encoding="utf-8")

    segments = load_transcript(transcript)

    assert len(segments) == 1
    assert segments[0].speaker == "Participant"
    assert segments[0].line_number == 1
    assert segments[0].transcript_id == "session"


def test_hyphenated_sentence_is_not_treated_as_speaker() -> None:
    speaker, text = detect_speaker("I really like well-designed tools", "Unknown")
    assert speaker == "Unknown"
    assert text == "I really like well-designed tools"


def test_colon_speaker_with_spaces_is_detected() -> None:
    speaker, text = detect_speaker("Participant 1: the dashboard was confusing", "Unknown")
    assert speaker == "Participant 1"
    assert text == "the dashboard was confusing"


def test_padded_dash_speaker_is_detected() -> None:
    speaker, text = detect_speaker("P2 - I got stuck on checkout", "Unknown")
    assert speaker == "P2"
    assert text == "I got stuck on checkout"


def test_midsentence_colon_after_period_is_not_a_speaker() -> None:
    speaker, _ = detect_speaker("I went home. Then: I left again", "Unknown")
    assert speaker == "Unknown"


def test_structured_csv_transcript_uses_columns(tmp_path: Path) -> None:
    transcript = tmp_path / "session.csv"
    transcript.write_text(
        "speaker,text\n"
        "Moderator,What happened next?\n"
        "Participant,I got stuck because the page was confusing\n",
        encoding="utf-8",
    )

    segments = load_transcript(transcript)

    speakers = {segment.speaker for segment in segments}
    assert speakers == {"Moderator", "Participant"}
    assert any("confusing" in segment.text for segment in segments)
    assert all("speaker" not in segment.text for segment in segments)


def test_utf8_bom_transcript_is_read_cleanly(tmp_path: Path) -> None:
    transcript = tmp_path / "session.txt"
    transcript.write_text(
        "Participant: I need a clearer workflow now",
        encoding="utf-8-sig",
    )

    segments = load_transcript(transcript)

    assert len(segments) == 1
    assert segments[0].speaker == "Participant"
    assert not segments[0].text.startswith("\ufeff")
