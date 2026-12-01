#!/usr/bin/env python3
"""Convert papers/pdf/*.pdf to papers/md/*.md with page markers.

Requires poppler-utils (`pdftotext`), no Python dependency.
Run: uv run python papers/scripts/pdf_to_md.py [pdf ...]
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "pdf"
MD = ROOT / "md"


def to_text(pdf: Path) -> str:
    return subprocess.run(
        ["pdftotext", "-layout", str(pdf), "-"],
        check=True, capture_output=True, text=True,
    ).stdout


def clean(pages: list[str]) -> list[str]:
    out = []
    for page in pages:
        page = re.sub(r"(\w)-\n(\w)", r"\1\2", page)       # join hyphenated line breaks
        page = re.sub(r"[ \t]+\n", "\n", page)
        page = re.sub(r"\n{3,}", "\n\n", page)
        out.append(page.strip())
    return out


def convert(pdf: Path) -> Path:
    pages = clean(to_text(pdf).split("\f"))
    body = "\n\n".join(f"<!-- page {i} -->\n\n{page}" for i, page in enumerate(pages, 1) if page)
    target = MD / f"{pdf.stem}.md"
    target.write_text(
        f"<!-- source: pdf/{pdf.name}; pages: {len(pages)}; converter: pdftotext -layout -->\n\n"
        f"# {pdf.stem}\n\n{body}\n",
        encoding="utf-8",
    )
    return target


def main() -> None:
    MD.mkdir(exist_ok=True)
    targets = [Path(arg) for arg in sys.argv[1:]] or sorted(PDF.glob("*.pdf"))
    for pdf in targets:
        if pdf.read_bytes()[:4] != b"%PDF":
            print(f"skip (not a PDF): {pdf.name}")
            continue
        out = convert(pdf)
        print(f"{pdf.name} -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
