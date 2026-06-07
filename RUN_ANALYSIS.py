from __future__ import annotations

import subprocess
import sys
import venv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
TRANSCRIPTS_DIR = PROJECT_ROOT / "data" / "transcripts"
OUTPUT_DIR = PROJECT_ROOT / "outputs" / "latest"
CONFIG_CODEBOOK = PROJECT_ROOT / "config" / "codebook.csv"
VENV_DIR = PROJECT_ROOT / ".venv"
SUPPORTED_EXTENSIONS = {".txt", ".md", ".csv"}


def main() -> None:
    print("Transcript Coder IDE")
    print("=====================")
    ensure_transcript_folder()
    transcript_files = find_transcripts()
    if not transcript_files:
        print("No transcripts found yet.")
        print(f"Put .txt, .md, or .csv transcript files in: {relative(TRANSCRIPTS_DIR)}")
        print("Then ask your IDE agent to run this file again.")
        return

    python = ensure_virtual_environment()
    ensure_project_installed(python)
    run_analysis(python, transcript_files)
    print_next_steps()


def ensure_transcript_folder() -> None:
    TRANSCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def find_transcripts() -> list[Path]:
    return sorted(
        path for path in TRANSCRIPTS_DIR.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )


def ensure_virtual_environment() -> Path:
    python = VENV_DIR / ("Scripts/python.exe" if sys.platform.startswith("win") else "bin/python")
    if python.exists():
        print(f"Using local Python environment: {relative(VENV_DIR)}")
        return python

    print(f"Creating local Python environment: {relative(VENV_DIR)}")
    venv.EnvBuilder(with_pip=True).create(VENV_DIR)
    return python


def ensure_project_installed(python: Path) -> None:
    marker = VENV_DIR / ".transcript_coder_installed"
    if marker.exists():
        return

    print("Installing local analysis dependencies. This can take a minute the first time.")
    subprocess.run(
        [str(python), "-m", "pip", "install", "-e", ".[dev]"],
        cwd=PROJECT_ROOT,
        check=True,
    )
    marker.write_text("installed\n", encoding="utf-8")


def run_analysis(python: Path, transcript_files: list[Path]) -> None:
    print(f"Found {len(transcript_files)} transcript file(s):")
    for transcript_file in transcript_files:
        print(f"- {relative(transcript_file)}")

    command = [
        str(python),
        "-m",
        "transcript_coder.cli",
        "analyze",
        "--input",
        str(TRANSCRIPTS_DIR),
        "--output",
        str(OUTPUT_DIR),
    ]
    if CONFIG_CODEBOOK.exists():
        command.extend(["--codebook", str(CONFIG_CODEBOOK)])
        print(f"Using custom codebook: {relative(CONFIG_CODEBOOK)}")
    else:
        print("Using built-in UX research codebook.")

    print("Running transcript coding and thematic analysis...")
    subprocess.run(command, cwd=PROJECT_ROOT, check=True)


def print_next_steps() -> None:
    print("\nDone. Open these files next:")
    print(f"- {relative(OUTPUT_DIR / 'line_by_line_coding.csv')}")
    print(f"- {relative(OUTPUT_DIR / 'theme_summary.csv')}")
    print(f"- {relative(OUTPUT_DIR / 'code_summary.csv')}")
    print(f"- {relative(OUTPUT_DIR / 'charts' / 'theme_counts.png')}")
    print("\nSuggested prompt for your IDE agent:")
    print('"Review outputs/latest and summarize the strongest themes, supporting quotes, contradictions, and recommended next steps."')


def relative(path: Path) -> str:
    return str(path.relative_to(PROJECT_ROOT))


if __name__ == "__main__":
    main()
