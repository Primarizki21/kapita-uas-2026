# SCOPE — UAS dan Tugas 2 Kelompok 9

Status: disetujui 2026-11-23. Deadline: 10 Desember 2026 pukul 23.50.

## 1. Keputusan final

Makalah berbahasa Inggris dengan topik **LLM framework untuk menghasilkan tugas debugging pemrograman yang mendorong kolaborasi**. Ini adalah perluasan dari Topik 1 (SocioMathLLM), bukan salinan.

Kesamaan dinilai pada level kerangka besar, sesuai interpretasi user: komponen kecil boleh diganti selama komponen besar tetap mirip. Komponen besar yang dipertahankan:

1. pipeline prompt tiga modul;
2. tujuan pedagogis mendorong interaksi sosial saat menyelesaikan masalah;
3. pendekatan prompt engineering tanpa fine-tuning;
4. evaluasi triangulasi: metrik otomatis, penilaian berbasis rubrik, dan LLM-as-judge;
5. komponen sosial empat kompetensi yang diimplementasikan ulang sebagai perilaku debugging bersama.

Risiko yang sudah disampaikan dan diterima: mengganti artefak dari *math word problem* menjadi kode dapat dibaca sebagai topik berbeda. Mitigasinya adalah menuliskan secara eksplisit di makalah bahwa struktur kerangka, bukan artefak, yang menjadi dasar kesamaan.

## 2. Sumber dan batas analogi

| Aspek | SocioMathLLM (Hwang & Utami, 2026) | Studi kita | Alasan pembeda |
|---|---|---|---|
| Artefak | mathematical word problem 2-D geometry | tugas debugging program C dari ITSP | menghindari replikasi langsung |
| Konteks | foto benda nyata + diagram | pernyataan soal asli + kode buggy + jawaban benar | kontekstualisasi tetap berbasis artifact autentik |
| Personalisasi | profil siswa matematika | profil pasangan pemrograman | konsep "profil grup" dipertahankan, isinya diganti |
| Sosialisasi | collaboration, cooperation, negotiation, ideas-sharing | versi debugging: lokalisasi bersama, peran driver/navigator, negosiasi root cause, justifikasi perbaikan | empat kompetensi dipertahankan sebagai kerangka |
| Model | GPT-4o via API | DeepSeek V4.1 Flash via gateway OpenCode | validasi lintas-model yang belum ada di paper asli |
| Metrik utama | BLEU, METEOR, ROUGE-L, BLEURT, BERT | kompilasi, perilaku test, dan rubrik LLM | metrik teks tidak mengukur kebenaran kode |

Sumber: `knowledge/SOCIOM~1.md`; brief `knowledge/Tugas 2 dan UAS Kapita Selekta Sains Data Gasal 2026-2027.md` baris 16-32; hasil riset di `docs/research/`.

## 3. Pasangan topik dan data

- TopikUtama: SocioMathLLM, DOI `10.1109/TLT.2026.3677266`.
- DataUtama: ITSP, repo `https://github.com/jyi/ITSP`, commit `0553f683f99403efb5ef440af826c1d229a52376`, lisensi MIT. Berisi 661 program mahasiswa: pernyataan soal lengkap, pasangan kode buggy dan benar, serta file test.
- DataPembanding: DebugBench, DOI `10.18653/v1/2024.findings-acl.247`, lisensi Apache-2.0, 4.253 kasus. Dipakai hanya sebagai pembanding deskriptif, bukan campuran data.
- Fallback (disimpan, tidak dipakai default): MathVista `testmini`, sumber `ChartQA` (50) + `TabMWP` (62) = 112 item, untuk opsi kontekstualisasi bergambar.

Tidak ada dataset publik yang menggabungkan kode buggy, dialog debugging antar orang, dan label sosial pada skala terpakai. Aspek sosial karena itu diwujudkan sebagai cue generatif pada prompt, bukan sebagai data dialog yang diamati. Fakta ini dicatat sebagai limitasi.

## 4. Struktur analisis

1. **Contextualization**: ekstrak pernyataan soal dari `Main.c`, kode buggy, kode benar, dan id praktikum sebagai proxy kesulitan. Lima kandidat tugas dibangkitkan hanya dari gejala yang teramati (input gagal, output harapan dan aktual, pesan kompilasi), tanpa menyebut lokasi, penyebab, atau perbaikan.
2. **Personalization**: profil pasangan dibangun dari properti butir (indeks lab, jumlah test, panjang kode) dan memuat perbedaan pengalaman C serta kesabaran membaca trace. Model menolak kandidat yang membocorkan lokasi, penyebab, atau perbaikan, lalu menilai sisanya langkah demi langkah atas answerability, structure and clarity, dukungan beberapa strategi solusi, dan kesesuaian dengan profil, lalu memilih satu.
3. **Socialization**: empat prompt terpisah, satu per kompetensi, masing-masing dengan definisi dari rubrik dan dua contoh hint. Keluarannya empat bagian berlabel pada satu tugas akhir yang meminta pasangan mendiskusikan dan memperbaiki bug.
4. **Evaluation**: admission ITSP (buggy kompilasi, correct lulus semua test), pencatatan transisi per test untuk fail-to-pass, judge delapan dimensi dengan anchor 1/3/5 dan tiga sampel, audit kebocoran leksikal terhadap baris perbaikan dan istilah diagnosis, serta satu kondisi zero-shot dan tiga arm leave-one-out (pernyataan soal ditahan, personalisasi dihapus, sosialisasi dihapus).

Eksekusi: `gcc` tersedia; kode buggy dan benar dikompilasi dan dijalankan sebagai pemeriksaan validitas. Keputusan admission di-cache di `experiments/EXP-001/admission.json` agar pool tidak berubah karena timeout. Angka metrik ditulis ke `experiments/EXP-001/` beserta salinan config dan hash data.

## 5. Pembagian kerja

| NIM | Nama | Bagian |
|---|---|---|
| 164231011 | GIZHA PRADIPTA | Literature review dan referensi ber-DOI |
| 164231034 | AISYA RIZKYA HIDAYAH | Manifest data, hash, dan preprocessing ITSP |
| 164231062 | PRIMARIZKI AHMAD HARIYONO | Pipeline prompt dan entry point percobaan |
| 164231080 | ARIO RIZKY MUHAMMAD | Metrik evaluasi dan rubrik LLM-as-judge |
| 164231096 | RYAN ZUFAR AHMADI | Naskah metode dan hasil |
| 164231112 | ANNISA DINDA MADINAH | Naskah pendahuluan dan related work, cek format |

## 6. Aturan operasional

- Bahasa Indonesia untuk koordinasi, Inggris untuk makalah, identifier kode, dan pesan commit.
- `data/raw/` tidak diubah. Turunan dan hasil Generasi masuk folder yang diabaikan git.
- Kunci API dibaca dari environment variabel `OPENCODE_API_KEY`; tidak pernah ditulis di repo atau chat.
- Commit hanya manifest, metrik ringkas, ledger, naskah, dan syntax. Push dan PR menjadi tindakan user.
- Penilaian anggota Lampiran 2 disimpan di luar repo.

## 7. Reproduksi untuk Tugas 2

```bash
uv sync --frozen
uv run python src/exp001.py --prepare-only
cp .env.example .env   # isi OPENCODE_API_KEY di .env
uv run python src/exp001.py
```

Skrip memuat `.env` dari root repo otomatis tanpa menimpa variabel yang sudah ada di environment. Alternatif tanpa berkas: `OPENCODE_API_KEY=<kunci-anda> uv run python src/exp001.py`.

Mode `--prepare-only` memverifikasi hash arsip, menerapkan definisi dataset ITSP (kode buggy harus kompilasi dan kode correct harus lulus semua test), memilih 20 butir dari pool yang lolos dengan seed `20261123`, mengompilasi kode, dan menulis metrik eksekusi tanpa jaringan. Mode `--audit-only` menghitung ulang audit kebocoran dari `generations.jsonl` dan `zero_shot.jsonl` tanpa jaringan, lalu memperbarui `leakage.json` dan ringkasan di `metrics.json`. Mode penuh menambah tiga modul prompt dengan empat panggilan sosial terpisah, tiga sampel judge, dan satu kondisi zero-shot melalui gateway OpenCode; kunci tidak boleh ditulis di repo.

Status verifikasi 2026-11-28: full run berhasil dengan run_id `EXP-001-20261128T010730841371Z-543b9501`, attempt 1, config hash `543b9501...`, model `deepseek-v4.1-flash` melalui endpoint Go OpenCode, thinking dinonaktifkan. Generasi memakai temperature 1,0; judge memakai temperature 0,7 dengan tiga sampel. Admission: 611 kode buggy dan 612 kode correct terkompilasi, 562 correct lulus semua test, 554 pasangan lolos; 20 butir dipilih dan semuanya fail-to-pass tanpa regresi. Judge terbaca untuk 20 dari 20 tugas pada rantai dan 20 dari 20 pada zero-shot. Rerata rantai: authenticity 4,97; clarity 4,98; profile_fit 4,97; no_leakage 4,92; collaboration 4,97; cooperation 4,98; negotiation 4,92; ideas sharing 5,00, dengan SD dalam butir 0,00 sampai 0,09. Rerata zero-shot: 4,88; 4,83; 4,72; 4,85; 4,18; 4,28; 3,12; 4,15, dengan SD 0,00 sampai 0,41. Audit leksikal: rantai 0 dari 20 tugas menyalin baris perbaikan, menempel program correct, atau memuat istilah diagnosis pada pembuka; zero-shot 1 dari 20 memuat istilah `off-by-one` dalam peringatan tentang jenis kesalahan, bukan diagnosis langsung. Tinjauan manual 20 pembuka rantai tidak menemukan lokasi, penyebab, atau perbaikan yang disebut. Skor rantai mendekati batas atas karena keluarannya memuat empat bagian berlabel yang cocok dengan rubrik; angka ini bukan ukuran kualitas mutlak dan tidak lepas dari length bias. Angka ada di `experiments/EXP-001/metrics.json`, audit kebocoran di `experiments/EXP-001/leakage.json`, hasil ablasi di `experiments/EXP-001/ablations.json`, cache admission di `experiments/EXP-001/admission.json`, provenance di `experiments/EXP-001/provenance.json`, dan jejak generasi lokal di `experiments/outputs/EXP-001/`. Versi makalah harus memakai angka dari run_id ini.

Ablasi leave-one-out memakai 20 butir yang sama dan rubrik yang sama. `no_context` (pernyataan soal ditahan) dan `no_personalization` (kandidat 1 tanpa profil) bergerak paling jauh 0,08 poin dari rantai penuh: `no_context` gagal satu generasi sehingga judge terbaca 19 dari 20, `no_personalization` terbaca 20 dari 20. `no_socialization` menjatuhkan collaboration 4,97 menjadi 4,00, cooperation 4,98 menjadi 3,98, negotiation 4,92 menjadi 3,28, ideas sharing 5,00 menjadi 4,00, dan profile_fit 4,97 menjadi 4,40; SD dalam butir naik sampai 0,54. Karena `no_context` dan `no_personalization` hampir tidak berubah, pola ini menunjukkan judge bereaksi terutama pada bagian berlabel, bukan pada kecukupan isi. Skor ablasi bersifat deskriptif dan tidak boleh dibaca sebagai kontribusi kausal tiap modul.

## 8. Batasan yang disetujui

Bagian ini menjaga klaim makalah tetap berada dalam ruang yang bisa dibuktikan. Setiap butir menunjuk ke artifact atau dokumen yang menjadi dasarnya.

### 8.1 Referensi dan metrik

- Tidak ada reference task berupa tugas debugging kolaboratif buatan manusia. Yang tersedia adalah pasangan kode buggy dan benar beserta test di `data/processed/EXP-001/items.jsonl`, bukan teks tujuan generasi. Metrik BLEU, METEOR, ROUGE-L, BLEURT, dan BERT tidak dipakai karena tidak ada pasangan teks referensi untuk dibandingkan. Metrik otomatis paper mengukur kesamaan soal hasil dengan soal referensi, sedangkan metrik kita hanya mengukur keberhasilan eksekusi dan skor rubrik.
- Ada satu kondisi zero-shot dan tiga arm leave-one-out: pernyataan soal ditahan, personalisasi dihapus, dan sosialisasi dihapus. Perbandingan bersifat deskriptif untuk run ini; tidak ada uji signifikansi, sehingga tidak boleh diklaim sebagai generalisasi atau sebagai efek kausal tiap modul. Paper membandingkan metodenya dengan zero-shot (`knowledge/SOCIOM~1.md`, Hal. 276-278).
- Tidak ada panel penilai manusia, tidak ada validasi rubrik oleh instruktur, dan tidak ada ICC. Rubrik delapan dimensi diadaptasi dari paper tanpa kalibrasi serupa: authenticity, clarity, profile_fit, no_leakage, dan empat kompetensi sosial, masing-masing dengan anchor 1/3/5. Skor judge adalah rerata tiga sampel pada temperature 0,7 dan dilaporkan bersama simpangan baku dalam butir, sehingga angka terikat pada `run_id` dan dapat berubah pada run berikutnya (`experiments/EXP-001/metrics.json`, `experiments/EXP-001/provenance.json`).
- Judge menilai teks tugas, bukan perilaku pasangan saat debugging dan bukan hasil belajar. Tidak ada uji dengan mahasiswa atau quasi-experiment.
- Perbandingan zero-shot tidak bersih dari bias panjang: keluaran rantai memuat empat bagian berlabel sehingga lebih panjang, dan judge dilaporkan punya length bias [ref19, pp. 3, 13-14]. Arm `no_socialization` juga lebih pendek karena tidak memuat empat bagian, sehingga selisihnya tidak boleh dibaca sebagai nilai cue sosial saja.

### 8.2 Data dan konstruk

- Hanya 20 dari 554 butir yang lolos definisi ITSP yang dipakai, dipilih dengan seed `20261123`. Ini skala pilot, bukan dasar generalisasi statistik (`experiments/EXP-001/config.yaml`).
- Artefaknya adalah program C, bukan mathematical word problem. Kontekstualisasi memakai pernyataan teks, bukan gambar dan diagram seperti modul multimodal paper.
- Profil pasangan dibangun dari properti butir (indeks lab, jumlah test, panjang kode) tetapi tetap hipotetis. Tidak ada dialog debugging sungguhan maupun label sosial pada data; empat kompetensi diwujudkan sebagai cue pada prompt dan dinyatakan sebagai limitasi sejak ADR 0001.
- Kesulitan hanya proxy berupa id praktikum. Kode rujukan hanya diverifikasi dengan test contoh yang tertanam di butir, tanpa hidden test, sehingga lulus test belum membuktikan kebenaran semantik.
- Dari 661 pasangan, 611 kode buggy dan 612 kode correct terkompilasi, 562 correct lulus semua test, dan 554 pasangan lolos admission. Dua puluh butir terpilih semuanya fail-to-pass tanpa regresi (`experiments/EXP-001/metrics.json`).

### 8.3 Pipeline dan reproduksi

- Satu model, `deepseek-v4.1-flash`, lewat satu gateway. Tidak ada validasi lintas model dan tidak ada fine-tuning. Paper juga hanya memakai GPT-4o, jadi studi ini tidak menambah bukti generalisasi model. Percobaan menyiapkan judge model kedua pada 2026-11-28 gagal: gateway mengembalikan 403 `permission_error` untuk `glm-5.3-flash`, `claude-haiku-5-5`, `gpt-5.6-luna`, `qwen3.8-flash`, dan `minimax-m3`, sedangkan `deepseek-v4.1` tidak termasuk katalog Go akun ini. Batas ini karena akses akun, bukan karena kode.
- Audit kebocoran bersifat leksikal: skrip mendeteksi baris perbaikan yang disalin, program correct yang ditempel utuh, dan istilah diagnosis seperti `off-by-one` atau `uninitialized`. Sinyal ini bukan putusan semantik; peninjauan manual tetap dilakukan dan jumlahnya dilaporkan di `experiments/EXP-001/leakage.json`. Satu peninjau, tanpa kappa.
- Reproduksi penuh membutuhkan `OPENCODE_API_KEY`, jaringan, dan `gcc` 15.2.0. Prompt dan response mentah serta figure berada di folder yang diabaikan git; yang ter-commit hanya ringkasan metrik, audit kebocoran, hasil ablasi, events, provenance, dan manifest (`README.md`, `docs/adr/0002-deepseek-opencode-gateway.md`).
- Notebook EDA membaca bundle ter-commit (`experiments/EXP-002/eda/`) dan agregat run, jadi tidak perlu menjalankan pipeline atau memanggil model. Data per butir mentah tetap lokal dan diabaikan git.
- Ledger memuat baris ganda dari beberapa `prepare` run dan belum dikurasi. Angka makalah memakai baris run penuh terakhir, bukan seluruh isi ledger.

### 8.4 Risiko penilaian dan kelengkapan

- Penggantian artefak dari mathematical word problem ke kode berisiko dibaca sebagai topik berbeda. Mitigasi ditulis di pendahuluan dan related work, tetapi batas tumpang tindih 20 persen dengan kelompok bertopik sama belum diukur dengan alat (`docs/adr/0001-coding-debugging-pivot.md`, `knowledge/Tugas 2 dan UAS Kapita Selekta Sains Data Gasal 2026-2027.md` baris 30-32).
- Target minimal 25 referensi jurnal ber-DOI belum terpenuhi dari tema sempit saja. Dari 30 karya terverifikasi di `docs/research/coding-framework-fit.md`, 13 di antaranya adalah jurnal atau review. Referensi tambahan harus diambil dari strand riset lain.
