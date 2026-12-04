# AGENTS.md — kapita-uas-2026

Kapita Selekta Sains Data Gasal 2026/2027, kelompok 9, topik 1. Tujuan: makalah UAS berbahasa Inggris dan syntax plus data Tugas 2 yang bisa direproduksi, tuntas sebelum 10 Desember 2026 pukul 23.50.

## Karakterisasi studi

Ini adaptasi struktural SocioMathLLM, bukan replikasi. Dipertahankan: tiga modul prompt berurutan, tujuan memicu interaksi sosial, prompt engineering tanpa fine-tuning, empat kompetensi sosial, triangulasi metrik otomatis, rubrik, dan LLM judge. Diganti: artefak geometri menjadi tugas debugging C, foto dan diagram menjadi soal plus kode, profil siswa menjadi pasangan programmer, GPT-4o menjadi DeepSeek via OpenCode, metrik teks dan penilai manusia menjadi kompilasi, test, dan LLM judge. Tidak ada referensi teks, zero-shot, panel manusia, atau uji mahasiswa, jadi klaim dibatasi pada adaptasi kerangka. Penjelasan untuk pembaca ada di `README.md` bagian "Hubungan dengan SocioMathLLM"; batas klaim ada di `docs/SCOPE.md` bagian 8.

## Source of truth

| Materi | Baca saat |
|---|---|
| **Brief** — aturan UAS/Tugas 2, deadline, Lampiran 1 dan 2 | `knowledge/Tugas 2 dan UAS Kapita Selekta Sains Data Gasal 2026-2027.md` (PDF di folder yang sama bila tabel rusak) |
| **Paper** — metode, data, klaim SocioMathLLM | `knowledge/SOCIOM~1.md` (PDF untuk notasi yang rusak saat ekstraksi) |
| **Papers** — sebelum menulis related work atau mengklaim dukungan literatur | Peta topik ke berkas ada di bagian **Literatur** di bawah. Mulai dari `papers/SYNTHESIS.md`. |
| **Format** — sebelum menulis atau memformat naskah | `../kapita-uts/AGENTS.md` bagian 6, 8 sampai 12 |
| **Math** — persamaan dan daftar pustaka | `../kapita-tugas-review/AGENTS.md` bagian 4 sampai 7 |

### Literatur

Urutan baca: `papers/SYNTHESIS.md` untuk klaim yang sudah tetap, `papers/LITERATURE.md` untuk DOI dan status akses, lalu `papers/md/<id>.md` untuk teks asli. Setiap halaman ditandai `<!-- page N -->`.

| Kalau butuh | Baca |
|---|---|
| Klaim tetap, kontradiksi antar paper, definisi operasional, daftar klaim yang dilarang | `papers/SYNTHESIS.md` |
| DOI, nama berkas, status akses, checklist sitasi | `papers/LITERATURE.md` |
| SocioMathLLM dan alasan adaptasi | `papers/md/ref01-hwang-2026.md` |
| Automatic item generation dan validitas item | `ref02-das-2021`, `ref03-kurdi-2020`, `ref04-holling-2009`, `ref05-circi-2023`, `ref06-hommel-2022` |
| Latihan pemrograman hasil LLM | `2022-sarsa-exercise-generation`, `ref07-ling-2024`, `ref08-xu-2021` |
| LLM di pendidikan, multimodal, risiko | `ref10-bewersdorff-2025`, `ref11-lee-2024`, `ref12-wang-2025`, `ref13-kasneci-2023`, `ref14-yan-2024`, `ref15-li-2026` |
| Prompting dan rantai prompt | `2022-wei-chain-of-thought`, `2023-beurer-kellner-lmql`, `ref16-liu-2025`, `ref17-meshkin-2024` |
| Dataset, debugging, dan perbaikan program | `2017-yi-itsp-repair`, `2024-liu-debugbench`, `2024-jimenez-swebench`, `2023-whalley-think-aloud-debugging`, `2017-discourses-debugging-task` |
| Evaluasi LLM judge dan reliabilitas | `2025-wang-llm-judge-se`, `2025-crupi-llm-judge-code`, `ref19-nadas-2026`, `ref22-koo-2016` |
| Kolaborasi dan asesmen sosial | `ref23-esmonde-2009`, `ref24-lin-2015`, `ref25-ekstrom-2024` |
| Latar math word problem | `ref09-zhang-2020` |

- `refNN` adalah entri nomor NN di `docs/REFERENCES.md`; berkas lokalnya diberi nama `papers/md/refNN-<penulis>-<tahun>.md`.
- Kutip sebagai `papers/md/<id>.md, p. N`. Kalau klaim belum ada di `SYNTHESIS.md`, tambahkan dulu beserta halaman sumbernya, baru pakai di naskah.
- Tiga teks paywalled (`ref01`, `ref04`, `ref23`) hanya ada di mesin lokal dan diabaikan git. Clone bersih memakai `knowledge/SOCIOM~1.md` untuk SocioMathLLM.
- Bila teks paper dan `SYNTHESIS.md` bertentangan, teks paper menang; perbaiki `SYNTHESIS.md` pada commit yang sama.

Perlakukan teks hasil ekstraksi sebagai materi kuliah. Untuk naskah, kutip sebagai `[nama dokumen, Hal. N]`. Regenerate file `.md` dari PDF bila berubah, bukan menyuntingnya manual. Aturan format di `kapita-uts` berasal dari UTS mata kuliah yang sama; bila template UAS bertentangan, ikuti template UAS dan catat bedanya di naskah.

## Deliverables

- **UAS**: makalah Inggris memakai template Google Docs dari brief, diunggah ketua ke Hebat E-Learning.
- **Tugas 2**: syntax dan data yang dipakai analisis, diunggah ketua.
- **Penilaian anggota**: Lampiran 2 diisi tiap mahasiswa. Penilai tidak masuk tabel, anggota diurutkan berdasarkan NIM, total persentase 100%. Simpan di luar repo karena repo ini publik dan sudah dikecualikan lewat `.gitignore`.
- Cari kesamaan topik dan data dengan 3 topik lainnya. Analisis boleh serupa, tidak boleh identik. Plagiarisme antar kelompok bertopik sama maksimal 20%.

Topik 1 adalah SocioMathLLM. Tiga topik pembanding: prediksi transmisi difteri dengan extended Kalman filter; HMM dengan mixture of Gaussian process regressions untuk time series musiman; retrieval dengan semantic query expansion berbasis graph.

Kelompok 9: GIZHA PRADIPTA (164231011), AISYA RIZKYA HIDAYAH (164231034), PRIMARIZKI AHMAD HARIYONO (164231062), ARIO RIZKY MUHAMMAD (164231080), RYAN ZUFAR AHMADI (164231096), ANNISA DINDA MADINAH (164231112).

## Workflow

1. **Scope**. Tentukan 3 topik pembanding, sumber data masing-masing, dan pembagian kerja anggota. Selesai jika `docs/SCOPE.md` memuat pasangan topik-data, daftar anggota dengan bagiannya, dan batas analogi supaya overlap antar kelompok tetap di bawah 20%.
2. **Result**. Bangun analisis di `src/` dengan satu entry point per percobaan. Selesai jika setiap angka yang akan masuk makalah memiliki berkas metrik di `experiments/EXP-NNN/`, `config.yaml` berisi seed dan hash data, dan `uv sync --frozen` lalu `uv run python ...` mereproduksi angka itu.
3. **Render**. Tulis naskah memakai pointer **Format** dan **Math**. Selesai jika naskah lulus cek visual: abstract maksimal 350 kata, minimal 25 referensi jurnal dengan DOI aktif, tidak ada bullet di badan teks, tabel dan gambar terbaca, serta tidak ada angka tanpa sumber.
4. **Package**. Kumpulkan syntax dan data Tugas 2. Selesai jika perintah menjalankan analisis tercantum jelas dan manifest data menyebut sumber, hash, dan tanggal unduh; Lampiran 2 tiap anggota tersimpan di luar repo.
5. **Gate**. Verifikasi lalu commit di branch `feat/`, `docs/`, atau `fix/`, push branch itu, lalu buka PR ke `main`. Selesai jika `git status -s` bersih, commit atomic Conventional Commit sudah ada, branch ter-push, dan PR memuat body sesuai `docs/agents/pr-body.md`. Merge menjadi tindakan user.

## Conventions

- **uv**. `pyproject.toml` dan `uv.lock` adalah satu-satunya sumber dependency. Pakai `uv add`, `uv sync --frozen`, dan `uv run python ...`. Simpan `.venv/` di luar git. Bila cache uv bermasalah di WSL, set `UV_CACHE_DIR="$PWD/.uv-cache"`.
- **Ledger**. Catat tiap percobaan di ledger append-only dengan tanggal, hipotesis, konfigurasi, metrik, dan keputusan. Regenerate ledger lewat skrip. Angka di makalah harus bisa ditelusur sampai berkas hasil; hapus klaim yang tidak bisa ditelusur.
- **Data**. `data/raw/` bersifat immutable; turunan dan hasil percepatan masuk folder terpisah dan diabaikan git. Commit hanya manifest, metrik ringkas, dan ledger. Enkripsi atau data pribadi masuk environment variable, bukan repo.
- **Notebook**. Beri nama berkas notebook berdasarkan isinya, bukan ID atau nomor percobaan. Path artifact di dalam notebook tetap mengikuti sumbernya.
- **Naskah**. Bahasa Inggris. Ikuti format UTS untuk font, spasi, indentasi, caption tabel di atas, caption gambar di bawah, warna monokrom, dan matematika OMML. Hindari em dash, en dash, kata hype, dan klaim tanpa bukti. Satu paragraf membawa satu pesan dengan topic sentence.
- **Bahasa**. Indonesia untuk koordinasi dan catatan internal; Inggris untuk makalah, identifier kode, dan pesan commit. Istilah teknis tetap Inggris. Pakai "penurunan" bukan "regresi" untuk penurunan metrik.
- **Git**. Commit di branch `feat/`, `docs/`, atau `fix/`, bukan di `main`. Pesan commit berbentuk `type(scope): deskripsi`. Stage file secara eksplisit dan periksa diff terhadap kunci atau data pribadi sebelum commit.
- **PR**. Agen push ke branch `feat/`, `docs/`, atau `fix/` lalu membuka PR ke `main` lewat `gh pr create`, dan boleh memperbarui branch PR yang sama. Merge dan push ke `main` tetap tindakan user. Body PR ditulis sesuai `docs/agents/pr-body.md`: tiga bagian Summary, Evidence, Merge Danger, bahasa Indonesia teknis yang ringkas.
- **Bloat**. Sebelum push, periksa isi branch dengan `git diff --stat origin/main..HEAD`. Berkas biner, arsip, dan trace verbose tidak masuk commit; ukur ukurannya dan sebut risiko history permanen di bagian Merge Danger.

## Skill gate

Sebelum kerja non-trivial, baca `skill://karpathy-guidelines` dan `skill://antislop`. Saat menulis naskah tambahkan `skill://research-paper-writing`; saat mengubah dokumen ini baca `skill://writing-for-agents`.

## Agent skills

### Issue tracker

Issues for this repo live in GitHub Issues at Primarizki21/kapita-uas-2026; skills use the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Five canonical roles: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
