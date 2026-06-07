from __future__ import annotations

import csv
from pathlib import Path

from transcript_coder.default_codebook import DEFAULT_CODEBOOK
from transcript_coder.models import CodeDefinition


def load_codebook(path: Path | None = None) -> tuple[CodeDefinition, ...]:
    if path is None:
        return DEFAULT_CODEBOOK
    if not path.exists():
        raise FileNotFoundError(f"Codebook file does not exist: {path}")

    definitions: list[CodeDefinition] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"code", "description", "include_keywords", "theme", "code_type"}
        missing = required.difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Codebook is missing required columns: {', '.join(sorted(missing))}")

        for row in reader:
            include_keywords = tuple(_split_keywords(row.get("include_keywords", "")))
            exclude_keywords = tuple(_split_keywords(row.get("exclude_keywords", "")))
            if not row.get("code") or not include_keywords:
                continue
            definitions.append(
                CodeDefinition(
                    code=row["code"].strip(),
                    description=row.get("description", "").strip(),
                    include_keywords=include_keywords,
                    exclude_keywords=exclude_keywords,
                    theme=row.get("theme", "Uncategorized").strip() or "Uncategorized",
                    code_type=row.get("code_type", "descriptive").strip() or "descriptive",
                )
            )

    if not definitions:
        raise ValueError(f"Codebook contains no usable code definitions: {path}")
    return tuple(definitions)


def write_codebook_template(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["code", "description", "include_keywords", "exclude_keywords", "theme", "code_type"],
        )
        writer.writeheader()
        for definition in DEFAULT_CODEBOOK:
            writer.writerow(
                {
                    "code": definition.code,
                    "description": definition.description,
                    "include_keywords": "; ".join(definition.include_keywords),
                    "exclude_keywords": "; ".join(definition.exclude_keywords),
                    "theme": definition.theme,
                    "code_type": definition.code_type,
                }
            )


def _split_keywords(value: str) -> list[str]:
    return [part.strip().lower() for part in value.replace("|", ";").split(";") if part.strip()]
