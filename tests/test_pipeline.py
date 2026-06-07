from pathlib import Path

from transcript_coder.models import AnalysisConfig
from transcript_coder.pipeline import run_analysis


def test_run_analysis_writes_expected_outputs(tmp_path: Path) -> None:
    input_dir = tmp_path / "transcripts"
    output_dir = tmp_path / "outputs"
    input_dir.mkdir()
    (input_dir / "session.txt").write_text(
        "Participant: I need a clearer workflow because the current process is confusing.\n",
        encoding="utf-8",
    )

    result = run_analysis(AnalysisConfig(input_dir=input_dir, output_dir=output_dir))

    assert len(result.coded_segments) == 1
    assert (output_dir / "line_by_line_coding.csv").exists()
    assert (output_dir / "theme_summary.csv").exists()
    assert (output_dir / "charts" / "theme_counts.png").exists()
