#!/usr/bin/env python3
"""Build notebooks/walkthrough.ipynb from real snippets and artifacts.

Snippets are extracted verbatim from src/ at build time. Code cells are executed
here once so stdout and plots are embedded; no Jupyter dependency is needed.
"""
from __future__ import annotations

import base64
import contextlib
import io
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks" / "walkthrough.ipynb"
EXP = ROOT / "experiments" / "EXP-001"


def source_block(path: Path, name: str, *, method: str | None = None) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    needle = f"{'    ' if method else ''}def {name}("
    start = next(i for i, line in enumerate(lines) if line.startswith(needle))
    while start > 0 and lines[start - 1].lstrip().startswith("@"):
        start -= 1
    indent = len(lines[start]) - len(lines[start].lstrip())
    end = len(lines)
    for i in range(start + 1, len(lines)):
        line = lines[i]
        if not line.strip():
            continue
        current = len(line) - len(line.lstrip())
        if current <= indent and not line.lstrip().startswith("#"):
            end = i
            break
    return "\n".join(lines[start:end]).rstrip()


EXP001 = ROOT / "src" / "exp001.py"
TRACE = ROOT / "src" / "experiment_trace.py"
REPORT = ROOT / "src" / "exp001_report.py"

SNIPPETS = {
    "config": source_block(EXP001, "load_config"),
    "items": source_block(EXP001, "load_items"),
    "compile": source_block(EXP001, "execution_metrics"),
    "prompt": source_block(EXP001, "call_llm_traced"),
    "trace": "\n\n".join(
        source_block(TRACE, name, method=True)
        for name in ("_next_attempt", "_write", "start")
    ),
    "provenance": source_block(TRACE, "write_provenance", method=True),
    "report": source_block(REPORT, "main"),
}

INTRO = """Notebook ini menelusuri satu pertanyaan: apakah struktur prompt tiga modul SocioMathLLM dapat dipakai untuk menghasilkan tugas debugging C, dan apakah tugas itu bisa diperiksa dengan kompilasi, test, dan rubrik. Bagian 2 menjelaskan data mentah dan data turunan, bagian 3 memperlihatkan satu butir secara utuh, bagian 4 menjelaskan arti fail-to-pass, dan bagian 5 memperlihatkan tugas akhir beserta skor judge. Semua angka dibaca dari artifact run `EXP-001`, bukan dihitung ulang dari data mentah."""

PAIRS = [
    (
        "1. Konteks dan pertanyaan",
        "Studi ini menguji satu hal: apakah tiga modul prompt SocioMathLLM, yang semula menghasilkan soal cerita matematika, dapat menghasilkan tugas debugging C yang bisa diperiksa. Yang diukur ada tiga: program bisa dikompilasi dan diuji, tugas akhir memuat empat cue sosial, dan setiap langkah punya jejak. Konfigurasi di bawah mengikat data, seed, dan model; angka dari run lain tidak boleh dicampur.",
        "config",
        """import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import yaml

ROOT = Path.cwd()
if not (ROOT / "pyproject.toml").is_file():
    ROOT = ROOT.parent
D = ROOT / "experiments" / "EXP-001"
FIG = ROOT / "experiments" / "outputs" / "EXP-001" / "figures"
PROCESSED = ROOT / "data" / "processed" / "EXP-001"

cfg = yaml.safe_load((D / "config.yaml").read_text(encoding="utf-8"))
manifest = json.loads((D / "data-manifest.json").read_text(encoding="utf-8"))
metrics = json.loads((D / "metrics.json").read_text(encoding="utf-8"))


def show_figure(name: str) -> None:
    plt.figure(figsize=(10, 4))
    plt.imshow(plt.imread(FIG / name))
    plt.axis("off")
    plt.show()


summary = pd.DataFrame(
    [
        ("seed", cfg["seed"]),
        ("dataset", cfg["data"]["name"]),
        ("n_available", manifest["n_items_available"]),
        ("n_selected", cfg["data"]["n_items"]),
        ("model", cfg["model"]["name"]),
        ("temperature", cfg["model"]["temperature"]),
        ("run_id", metrics["run_id"]),
    ],
    columns=["field", "value"],
)
print(summary.to_string(index=False))""",
    ),
    (
        "2. Data mentah dan data turunan",
        "Data mentah adalah arsip ITSP (MIT, commit 0553f68). Isinya 661 program C dari kursus pengantar pemrograman: tiap butir punya pernyataan soal di `Main.c`, satu program `*_buggy.c`, satu program `*_correct.c` dari mahasiswa yang sama, dan pasangan test `in.<id>.<n>.txt` / `out.<id>.<n>.txt`. Pipeline membaca arsip tanpa mengubahnya, memilih 20 butir dengan seed `20261123`, lalu menulis data turunan dan hasil metode.\n\n| Artefak | Isi | Masuk git |\n|---|---|---|\n| `data/raw/ITSP-*.tar.gz` | arsip sumber, tidak diubah | tidak |\n| `data/processed/EXP-001/items.jsonl` | 20 butir: statement, buggy, correct, tests | tidak |\n| `data/processed/EXP-001/generations.jsonl` | 5 kandidat, pilihan, final_task, judge per butir | tidak |\n| `experiments/EXP-001/metrics.json` | ringkasan eksekusi dan judge | ya |\n| `experiments/EXP-001/events.jsonl` | jejak tiap panggilan dan butir | ya |\n| `experiments/outputs/EXP-001/` | prompt/response mentah, stderr gcc, figure | tidak |\n\nYang dihitung di bawah adalah ukuran berkas dan jumlah baris, supaya pembaca tahu isi apa yang sedang dibaca sebelum melihat angkanya.",
        "",
        """def read_jsonl(path):
    return pd.DataFrame(
        [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    )


items = read_jsonl(PROCESSED / "items.jsonl")
generations = read_jsonl(PROCESSED / "generations.jsonl")
archive = next((ROOT / "data" / "raw").glob("ITSP-*.tar.gz"))

files = [
    ("arsip ITSP", archive),
    ("items.jsonl", PROCESSED / "items.jsonl"),
    ("generations.jsonl", PROCESSED / "generations.jsonl"),
    ("metrics.json", D / "metrics.json"),
    ("events.jsonl", D / "events.jsonl"),
]
print(pd.DataFrame(
    [(name, path.relative_to(ROOT).as_posix(), f"{path.stat().st_size / 1024:.0f} KiB")
     for name, path in files],
    columns=["artifact", "path", "size"],
).to_string(index=False))
print(f"butir: {len(items)} | test per butir: {items['tests'].str.len().min()}-{items['tests'].str.len().max()} | generasi: {len(generations)}")""",
    ),
    (
        "3. Satu butir secara utuh",
        "Agar bentuk datanya jelas, satu butir ditampilkan penuh: pernyataan soal, perbedaan kode buggy ke kode benar, dan satu pasang test. Butir diambil dari yang lolos fail-to-pass dan dipilih yang perbedaannya paling kecil supaya mudah dibaca, bukan yang paling mewakili. Pernyataan soal memuat aturan penilaian kursus karena teks itu diambil apa adanya dari `Main.c`.",
        "items",
        """import difflib


def changed_lines(row):
    diff = difflib.unified_diff(
        row["buggy_code"].splitlines(), row["correct_code"].splitlines(), lineterm=""
    )
    return sum(1 for line in diff if line[:1] in "+-")


valid = {
    result["item_id"] for result in metrics["execution_per_item"]
    if result["buggy"]["compiled"] and result["correct"]["compiled"]
    and result["buggy"]["passed"] < result["correct"]["passed"]
}
candidates = items[items["item_id"].isin(valid)]
row = candidates.loc[candidates.apply(changed_lines, axis=1).idxmin()]
print(f"item_id: {row['item_id']} | lab: {row['lab']} | test: {len(row['tests'])}")
print("Pernyataan soal:")
print(row["statement"].strip())
print("Perbedaan buggy ke correct:")
print("\\n".join(difflib.unified_diff(
    row["buggy_code"].splitlines(), row["correct_code"].splitlines(),
    fromfile="buggy", tofile="correct", lineterm="",
)))
stdin, expected = row["tests"][0]
print("Test 1, input:")
print(stdin)
print("Test 1, output yang diharapkan:")
print(expected)""",
    ),
    (
        "4. Kompilasi dan fail-to-pass",
        "Fail-to-pass adalah syarat validitas butir, bukan skor. Sebuah butir dihitung fail-to-pass bila program buggy dan program benar sama-sama terkompilasi, dan program buggy lulus lebih sedikit test daripada program benar. Namanya berarti ada test yang gagal di versi buggy lalu lulus di versi benar. Tanpa perbedaan itu, butir tidak membuktikan apa pun tentang perbaikan.\n\n| buggy kompilasi | correct kompilasi | buggy lulus lebih sedikit | status |\n|---|---|---|---|\n| ya | ya | ya | fail-to-pass |\n| ya | ya | tidak | tidak dipakai |\n| tidak | ya atau tidak | tidak berlaku | tidak dipakai |\n| ya | tidak | tidak berlaku | tidak dipakai |\n\nDi run ini 14 dari 20 butir fail-to-pass (0,70). Enam sisanya dibagi tiga: tiga butir tidak terkompilasi di kedua versi, satu butir hanya versi benar yang gagal kompilasi, dua butir terkompilasi tetapi jumlah test yang lulus sama. Kegagalan kompilasi berasal dari header yang hilang (`stdlib.h` untuk `malloc`, `math.h` untuk `fabs`), yaitu kesalahan program mahasiswa, bukan kesalahan pipeline.",
        "compile",
        """rows = []
for result in metrics["execution_per_item"]:
    buggy, correct = result["buggy"], result["correct"]
    if buggy["compiled"] and correct["compiled"] and buggy["passed"] < correct["passed"]:
        reason = "fail-to-pass"
    elif not buggy["compiled"] and not correct["compiled"]:
        reason = "dua versi tidak kompilasi"
    elif not correct["compiled"]:
        reason = "versi benar tidak kompilasi"
    elif not buggy["compiled"]:
        reason = "versi buggy tidak kompilasi"
    else:
        reason = "jumlah lulus sama"
    rows.append((
        result["item_id"],
        f'{buggy["passed"]}/{buggy["total"]}',
        f'{correct["passed"]}/{correct["total"]}',
        reason,
    ))
print(pd.DataFrame(rows, columns=["item", "buggy lulus", "correct lulus", "status"]).to_string(index=False))
print()
execution = pd.DataFrame(list(metrics["execution"].items()), columns=["metric", "value"])
print(execution.to_string(index=False))
show_figure("pass_rate_per_item.png")""",
    ),
    (
        "5. Prompt dan judge",
        "Tiga modul prompt berjalan berurutan untuk setiap butir. Contextualization menghasilkan lima kandidat tugas dari pernyataan soal dan kode buggy. Personalization memilih satu kandidat dengan alasan untuk profil pasangan. Socialization menulis ulang kandidat itu menjadi tugas akhir dengan empat bagian berlabel. Tidak ada fine-tuning; seluruh perilaku berasal dari teks prompt.\n\nJudge hanya membaca tugas akhir, bukan percakapan, lalu memberi skor 1 sampai 5 pada empat dimensi: collaboration (menemukan cacat bersama), cooperation (pembagian peran driver dan navigator), negotiation (berbeda pendapat soal penyebab lalu sepakat), ideas_sharing (menjelaskan dan membela hipotesis). Skala 1-5 tidak punya anchor tertulis, jadi perlakukan sebagai ordinal dan terikat model. Rerata di bawah adalah rerata 20 tugas dari satu run, bukan penilaian mahasiswa.",
        "prompt",
        """judge = pd.DataFrame(
    list(metrics["generation"]["mean_by_dimension"].items()),
    columns=["dimension", "mean_score"],
)
print(judge.to_string(index=False))
print(f"judge_parseable: {metrics['generation']['judge_parseable']}/{metrics['generation']['n_items']}")
print("Contoh tugas akhir, utuh:")
print(generations["final_task"].iloc[0])
show_figure("judge_scores.png")""",
    ),
    (
        "6. Trace core",
        "Setiap panggilan tercatat supaya angka bisa dikaitkan dengan satu run. RunLog menolak config yang berubah dan menghitung attempt saat judge gagal dibaca.",
        "trace",
        """events = [
    json.loads(line)
    for line in (D / "events.jsonl").read_text(encoding="utf-8").splitlines()
    if line.strip()
]
event_counts = pd.Series([event["event"] for event in events]).value_counts()
print(event_counts.rename_axis("event").rename("count").to_string())
show_figure("stage_timeline.png")""",
    ),
    (
        "7. Provenance dan artifact lokal",
        "Provenance mengunci versi dan hash supaya run lain tidak tercampur.",
        "provenance",
        """provenance = json.loads((D / "provenance.json").read_text(encoding="utf-8"))
rows = [(key, value) for key, value in provenance.items() if not isinstance(value, (dict, list))]
print(pd.DataFrame(rows, columns=["field", "value"]).to_string(index=False))
show_figure("failure_breakdown.png")""",
    ),
    (
        "8. Dari kode ke plot",
        "Plot dibangun ulang dari artifact yang sama, bukan dari angka yang ditulis manual.",
        "report",
        """figures = sorted(path.name for path in FIG.glob("*.png"))
print("artifact plot:")
print("\\n".join(f"- {name}" for name in figures))""",
    ),
]

CLOSING = """## 9. Cara membaca angka ini

Angka di notebook menjawab pertanyaan sempit: apakah pipeline berjalan, apakah butir bisa diperiksa lewat eksekusi, dan apakah tugas akhir mendapat skor rubrik. Angka ini tidak menjawab apakah tugas meningkatkan belajar, apakah judge setara penilai manusia, atau apakah hasil berlaku di luar 20 butir. Tiga batas yang harus disebut saat mengutip angka: hanya 14 dari 20 butir valid, 20 butir dipilih dengan satu seed, dan skor judge berasal dari satu model pada temperature 0,7. Rincian batas ada di `docs/SCOPE.md` bagian 8, dan dukungan literatur untuk tiap klaim ada di `papers/LITERATURE.md`."""



def main() -> None:
    cells: list[dict] = []

    def add_markdown(text: str) -> None:
        cells.append({
            "cell_type": "markdown",
            "id": f"cell-{len(cells):02d}",
            "metadata": {},
            "source": text.splitlines(True),
        })

    def add_code(source: str, outputs: list[dict]) -> None:
        cells.append({
            "cell_type": "code",
            "execution_count": sum(c["cell_type"] == "code" for c in cells) + 1,
            "id": f"cell-{len(cells):02d}",
            "metadata": {},
            "outputs": outputs,
            "source": source.splitlines(True),
        })

    add_markdown(INTRO)
    namespace: dict = {}
    images: list[str] = []
    original_show = plt.show

    def capture_show(*args, **kwargs) -> None:
        buffer = io.BytesIO()
        plt.gcf().savefig(buffer, format="png", dpi=120)
        images.append(base64.b64encode(buffer.getvalue()).decode("ascii"))
        plt.close("all")

    plt.show = capture_show
    try:
        for heading, sentence, snippet_key, source in PAIRS:
            body = f"## {heading}\n\n{sentence}"
            if snippet_key:
                body += f"\n\n```python\n{SNIPPETS[snippet_key]}\n```"
            add_markdown(body)
            images.clear()
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                exec(compile(source, heading, "exec"), namespace)
            outputs: list[dict] = []
            if stdout.getvalue():
                outputs.append({
                    "output_type": "stream",
                    "name": "stdout",
                    "text": stdout.getvalue().splitlines(True),
                })
            for image in images:
                outputs.append({
                    "output_type": "display_data",
                    "data": {"image/png": image},
                    "metadata": {},
                })
            add_code(source, outputs)
    finally:
        plt.show = original_show

    add_markdown(CLOSING)

    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3 (kapita-uas)",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "version": "3.13"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(notebook, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(cells)} cells)")


if __name__ == "__main__":
    main()
