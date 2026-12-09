# kapita-uas-2026

Repositori UAS Kapita Selekta Sains Data Gasal 2026/2027, kelompok 9, topik 1: bahan makalah UAS dan syntax plus data Tugas 2. Eksperimen utama EXP-002 mengadaptasi kerangka SocioMathLLM untuk menghasilkan *collaborative debugging tasks* dari program C mahasiswa. Setiap angka di makalah ditelusur sampai artifact di `experiments/EXP-002/`.

## Ringkasan

Studi ini adaptasi struktural, bukan replikasi SocioMathLLM: urutan tiga modul prompt dan tujuannya dipertahankan, artefak dan cara mengukurnya diganti (rincian di [Hubungan dengan SocioMathLLM](#hubungan-dengan-sociomathllm) dan `docs/SCOPE.md`).

Input EXP-002 adalah pasangan program ITSP: pernyataan soal, kode buggy mahasiswa, kode correct, dan test bawaan. Dari 661 kandidat, 554 pasangan lolos admission (buggy dan correct terkompilasi, correct lulus semua test) dan semuanya dipakai. Output tiap pasangan adalah satu tugas debugging bersama untuk dua programmer: gejala teramati dan test yang gagal, tanpa membocorkan lokasi, penyebab, atau perbaikan defect, ditambah pembagian peran dan empat seksi sosial (collaboration, cooperation, negotiation, ideas sharing).

| Tahap | Isi |
|---|---|
| Contextualization | Membuat kandidat tugas dari pernyataan soal dan kedua program |
| Personalization | Memilih kandidat berdasarkan profil pasangan programmer (selisih pengalaman dan pembagian peran) |
| Socialization | Menulis empat seksi sosial ke tugas terpilih |
| Judge | Rubrik delapan dimensi ber-anchor (1, 3, 5), tiga sampel per tugas |
| Pembanding | Satu arm zero-shot dan tiga arm ablasi leave-one-out (NC, NP, NS) |
| Audit | Kompilasi dan test, audit kebocoran leksikal, jejak audit tiap run |

Hasil run `EXP-002-20261203T210826005771Z-83ef237f` (`experiments/EXP-002/metrics.json`, `ablations.json`, `leakage.json`): skor mean pipeline penuh 4.96-5.00 pada semua dimensi, tetapi nilai yang menumpuk di langit-langit skala itu hanya dibaca sebagai deskripsi run, bukan bukti pipeline lebih baik. Menghapus socialization menurunkan empat dimensi sosial ke sekitar 3.2-4.0, sedangkan menghapus contextualization atau personalization tidak terdeteksi judge. Flag kebocoran leksikal: 5 dari 554 tugas rantai (0.9%) melawan 26 dari 554 zero-shot (4.7%).

Batas klaim: satu model lewat satu gateway, profil pasangan hipotetis, tanpa panel manusia, tanpa uji dengan mahasiswa, dan audit kebocoran leksikal satu peninjau. Cara menjalankan dan memeriksa ulang ada di [Setup dan run](#setup-dan-run); audit perkembangan tanpa panggilan API cukup menjalankan `--audit-only` atau membuka notebook EDA di [Test dan notebook](#test-dan-notebook).

## Hubungan dengan SocioMathLLM

Studi ini mengadaptasi kerangka SocioMathLLM, bukan mereplikasikannya. Paper asli memakai tiga modul berurutan: contextualization menghasilkan lima kandidat soal cerita geometri dari konteks foto dan diagram, personalization memilih satu kandidat berdasarkan profil kelompok, lalu socialization menulis ulang kandidat itu agar memuat collaboration, cooperation, negotiation, dan ideas sharing. Kita mempertahankan urutan dan tujuan itu, tetapi mengganti artefak serta cara mengukurnya.

| Aspek | SocioMathLLM | Studi ini |
|---|---|---|
| Artefak | soal cerita geometri 2D | tugas debugging C dari ITSP |
| Konteks | foto benda dan diagram | pernyataan soal, kode buggy, kode benar |
| Profil | latar belakang siswa matematika | pasangan programmer dengan pengalaman berbeda |
| Model | GPT-4o lewat API resmi | deepseek-v4.1-flash lewat gateway OpenCode |
| Evaluasi | BLEU, METEOR, ROUGE-L, BLEURT, BERT, penilai manusia, LLM judge | kompilasi, test, rubrik judge ber-anchor, audit kebocoran, satu arm zero-shot, dan tiga arm ablasi |

Alasannya: metrik teks paper mengukur kesamaan dengan soal referensi, sedangkan kita tidak punya tugas referensi buatan manusia. Karena itu yang diukur adalah keberhasilan eksekusi kode dan skor rubrik. Dari 661 pasangan ITSP, 554 lolos definisi dataset (buggy kompilasi, correct lulus semua test) dan seluruhnya dipakai. EXP-001 dengan 20 butir tetap tersimpan sebagai pilot. Angka dari run final ada di `experiments/EXP-002/metrics.json`.

Batas klaim: satu arm zero-shot dan tiga arm ablasi deskriptif, tidak ada panel penilai manusia, tidak ada uji dengan mahasiswa, audit kebocoran bersifat leksikal dengan satu peninjau, dan batas tumpang tindih 20% belum dihitung. Makalah hanya boleh menyatakan adaptasi kerangka, bukan replikasi atau peningkatan terhadap paper. Detail di `docs/SCOPE.md` bagian 1, 2, dan 8.

## Requirements

- Python 3.13 atau lebih baru
- [uv](https://docs.astral.sh/uv/) sebagai pengelola dependency
- `gcc` untuk mengompilasi kode C
- Koneksi internet untuk mengunduh ITSP dan memanggil gateway OpenCode
- `OPENCODE_API_KEY` hanya untuk full run

Pasang uv bila belum ada:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Setup dan run

```bash
# 1. Unduh arsip ITSP yang dipakai config.
mkdir -p data/raw
curl -L "https://codeload.github.com/jyi/ITSP/tar.gz/0553f683f99403efb5ef440af826c1d229a52376" \
  -o data/raw/ITSP-0553f683f99403efb5ef440af826c1d229a52376.tar.gz
sha256sum data/raw/ITSP-0553f683f99403efb5ef440af826c1d229a52376.tar.gz
# Hash harus: 7d2329ca5cd1009ee0c7518095a13b18fb82a6931750ece27014a83f5d13dec0

# 2. Pasang dependency.
uv sync --frozen

# 3. Siapkan kunci untuk full run. Berkas .env tidak masuk git.
cp .env.example .env
# Edit .env dan isi OPENCODE_API_KEY=<kunci-anda>

# 4. Jalankan prepare-only dulu, lalu full run pada 554 butir.
uv run python src/exp001.py --config experiments/EXP-002/config.yaml --prepare-only
uv run python src/exp001.py --config experiments/EXP-002/config.yaml

# 5. Bangun plot.
uv run python src/exp001_report.py --experiment EXP-002

# 6. Hitung ulang audit kebocoran dari generasi tersimpan, tanpa API.
uv run python src/exp001.py --config experiments/EXP-002/config.yaml --audit-only

# 7. Jalankan tiga arm ablasi leave-one-out pada 554 butir yang sama.
uv run python src/exp001_ablation.py --config experiments/EXP-002/config.yaml --workers 4
```

`--prepare-only` menimpa `metrics.json` dengan `generation: null`, jadi jalankan sebelum full run. Pool admission di-cache di `experiments/EXP-002/admission.json` dan dipakai ulang selama hash arsip dan versi `gcc` sama, sehingga sampel 554 butir tidak bergeser karena timeout. Karena temperature judge 0,7 dengan tiga sampel, angka judge dapat berubah pada run berikutnya. Selalu sebutkan `run_id` saat memakai angka di makalah.

## Artifact

- Commit: `experiments/EXP-002/{config.yaml,admission.json,metrics.json,leakage.json,ablations.json,usage-summary.json,events.jsonl,provenance.json,data-manifest.json}`, `experiments/EXP-002/eda/`, `docs/figures/exp002/`, `docs/reports/exp002/eda.html`, dan `experiments/LEDGER.md`.
- Lokal, diabaikan git: `data/raw/`, `data/processed/` (termasuk `items.jsonl`, `generations.jsonl`, `zero_shot.jsonl`, `ablation-*.jsonl`), dan `experiments/outputs/EXP-002/` berisi `run.log`, `errors.log`, prompt/response mentah, `ablation/`, serta `figures/`.
- `experiments/EXP-001/` tetap ada sebagai pilot 20 butir.

## Test dan notebook

```bash
uv run python -m unittest discover -s tests

# Bangun bundle EDA dari data lokal. Hasilnya sudah ter-commit.
uv run python src/eda_bundle.py --experiment EXP-002

# Jalankan notebook tanpa API.
uv sync --frozen
uv run --extra notebook jupyter lab notebooks/eda_exp002.ipynb
```

Bundle `experiments/EXP-002/eda/` menyimpan metadata butir, skor judge per butir, dan lima contoh tugas. Notebook `notebooks/eda_exp002.ipynb` membaca bundle itu dan agregat run, jadi Run All tidak memanggil model. HTML siap dibaca ada di `docs/reports/exp002/eda.html`; regenerate dengan:

```bash
uv run --extra notebook jupyter nbconvert --to html --execute notebooks/eda_exp002.ipynb \
  --output-dir docs/reports/exp002 --output eda.html
```

`src/experiment_trace.py` adalah core trace reusable.
