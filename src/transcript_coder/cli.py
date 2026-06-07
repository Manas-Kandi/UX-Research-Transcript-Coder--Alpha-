from __future__ import annotations

import argparse
from pathlib import Path

from transcript_coder.codebook import write_codebook_template
from transcript_coder.models import AnalysisConfig
from transcript_coder.pipeline import run_analysis


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="transcript-coder",
        description="Normalize UX research transcripts, perform line-by-line coding, synthesize themes, and generate CSV/chart outputs.",
    )
    subparsers = parser.add_subparsers(dest="command")

    analyze = subparsers.add_parser("analyze", help="Run transcript coding and thematic analysis.")
    analyze.add_argument("--input", required=True, type=Path, help="Directory containing .txt, .md, or .csv transcripts.")
    analyze.add_argument("--output", required=True, type=Path, help="Directory where analysis outputs will be written.")
    analyze.add_argument("--codebook", type=Path, help="Optional CSV codebook path. Uses built-in UX codebook if omitted.")
    analyze.add_argument("--min-segment-words", type=int, default=3, help="Minimum words required to keep a transcript segment.")
    analyze.add_argument("--default-speaker", default="Unknown", help="Speaker label used when no speaker prefix is found.")

    template = subparsers.add_parser("init-codebook", help="Write an editable starter codebook CSV.")
    template.add_argument("--output", required=True, type=Path, help="Path for the generated codebook CSV.")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "init-codebook":
        write_codebook_template(args.output)
        print(f"Wrote codebook template: {args.output}")
        return

    if args.command == "analyze":
        if not args.input.exists():
            raise SystemExit(f"Input path does not exist: {args.input}")
        if not args.input.is_dir():
            raise SystemExit(f"Input path must be a directory of transcripts: {args.input}")
        if args.min_segment_words < 1:
            raise SystemExit("--min-segment-words must be at least 1.")
        config = AnalysisConfig(
            input_dir=args.input,
            output_dir=args.output,
            codebook_path=args.codebook,
            min_segment_words=args.min_segment_words,
            default_speaker=args.default_speaker,
        )
        result = run_analysis(config)
        if not result.coded_segments:
            print(f"No transcript segments found in: {args.input}")
            print("Add .txt, .md, or .csv transcript files and run again.")
            return
        print(f"Analyzed {len(result.coded_segments)} transcript segments.")
        print(f"Themes found: {len(result.theme_counts)}")
        print("Output files:")
        for output_file in result.output_files:
            print(f"- {output_file}")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
