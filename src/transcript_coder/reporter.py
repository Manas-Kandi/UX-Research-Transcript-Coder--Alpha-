from __future__ import annotations

import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

from transcript_coder.models import AnalysisResult, CodedSegment


def write_outputs(result: AnalysisResult, output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    files = [
        write_line_by_line_csv(result.coded_segments, output_dir / "line_by_line_coding.csv"),
        write_summary_csv(result.code_counts, output_dir / "code_summary.csv", "code"),
        write_summary_csv(result.theme_counts, output_dir / "theme_summary.csv", "theme"),
        write_summary_csv(result.participant_counts, output_dir / "transcript_summary.csv", "transcript_id"),
        write_json_summary(result, output_dir / "analysis_summary.json"),
    ]
    files.extend(write_charts(result, output_dir / "charts"))
    return files


def write_line_by_line_csv(coded_segments: list[CodedSegment], path: Path) -> Path:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "transcript_id",
                "source_file",
                "segment_id",
                "line_number",
                "speaker",
                "text",
                "codes",
                "code_types",
                "themes",
                "sentiment",
                "evidence_strength",
                "rationale",
                "memo",
            ],
        )
        writer.writeheader()
        for segment in coded_segments:
            writer.writerow(
                {
                    "transcript_id": segment.transcript_id,
                    "source_file": segment.source_file,
                    "segment_id": segment.segment_id,
                    "line_number": segment.line_number,
                    "speaker": segment.speaker,
                    "text": segment.text,
                    "codes": "; ".join(segment.codes),
                    "code_types": "; ".join(segment.code_types),
                    "themes": "; ".join(segment.themes),
                    "sentiment": segment.sentiment,
                    "evidence_strength": segment.evidence_strength,
                    "rationale": segment.rationale,
                    "memo": segment.memo,
                }
            )
    return path


def write_summary_csv(counts: dict[str, int], path: Path, label: str) -> Path:
    total = sum(counts.values()) or 1
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=[label, "count", "percentage"])
        writer.writeheader()
        for key, count in counts.items():
            writer.writerow({label: key, "count": count, "percentage": round((count / total) * 100, 2)})
    return path


def write_json_summary(result: AnalysisResult, path: Path) -> Path:
    payload = {
        "total_segments": len(result.coded_segments),
        "code_counts": result.code_counts,
        "theme_counts": result.theme_counts,
        "participant_counts": result.participant_counts,
    }
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def write_charts(result: AnalysisResult, chart_dir: Path) -> list[Path]:
    chart_dir.mkdir(parents=True, exist_ok=True)
    files: list[Path] = []
    files.append(write_bar_chart(result.theme_counts, chart_dir / "theme_counts.png", "Theme frequency", "Theme", "Segments"))
    files.append(write_bar_chart(result.code_counts, chart_dir / "code_counts.png", "Code frequency", "Code", "Segments"))
    files.append(write_sentiment_chart(result.coded_segments, chart_dir / "sentiment_by_theme.png"))
    return files


def write_bar_chart(counts: dict[str, int], path: Path, title: str, xlabel: str, ylabel: str) -> Path:
    plt.figure(figsize=(12, 7))
    if counts:
        labels = list(counts.keys())[:15]
        values = [counts[label] for label in labels]
        plt.barh(labels[::-1], values[::-1], color="#4f46e5")
        plt.xlabel(ylabel)
        plt.ylabel(xlabel)
    else:
        plt.text(0.5, 0.5, "No data", ha="center", va="center")
    plt.title(title)
    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()
    return path


def write_sentiment_chart(coded_segments: list[CodedSegment], path: Path) -> Path:
    rows: list[dict[str, str]] = []
    for segment in coded_segments:
        for theme in segment.themes:
            rows.append({"theme": theme, "sentiment": segment.sentiment})

    plt.figure(figsize=(12, 7))
    if rows:
        df = pd.DataFrame(rows)
        pivot = df.value_counts(["theme", "sentiment"]).unstack(fill_value=0)
        pivot = pivot.reindex(pivot.sum(axis=1).sort_values(ascending=False).head(12).index)
        pivot.plot(kind="barh", stacked=True, ax=plt.gca(), color={"negative": "#ef4444", "neutral": "#94a3b8", "positive": "#22c55e"})
        plt.xlabel("Segments")
        plt.ylabel("Theme")
        plt.title("Sentiment by theme")
        plt.legend(title="Sentiment")
    else:
        plt.text(0.5, 0.5, "No data", ha="center", va="center")
    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()
    return path
