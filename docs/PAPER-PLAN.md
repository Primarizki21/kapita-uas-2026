# PAPER-PLAN: outline makalah UAS

Status: usulan, 2026-11-27. Naskah akhir berbahasa Inggris memakai template Google Docs dari brief (`knowledge/Tugas 2 dan UAS Kapita Selekta Sains Data Gasal 2026-2027.md` baris 26-29). Berkas ini catatan internal bahasa Indonesia. Turunan dari `docs/SCOPE.md`; batas klaim lengkap ada di bagian 8 dokumen itu dan tidak diulang di sini.

Catatan 2026-12-04: EXP-002 dengan 554 butir adalah angka utama. EXP-001 dengan 20 butir hanya pilot dan tidak dipakai sebagai bukti utama. Notebook, gambar, dan HTML ada di `notebooks/eda_exp002.ipynb`, `docs/figures/exp002/`, dan `docs/reports/exp002/eda.html`. Angka di bagian Results di bawah masih versi pilot dan harus diganti saat naskah ditulis.

## Cerita makalah

SocioMathLLM memakai urutan prompt contextualization, personalization, dan socialization untuk menghasilkan soal cerita geometri yang mengajak siswa berinteraksi. Pertanyaan kami: apakah urutan yang sama tetap berguna bila artefaknya bukan soal cerita, melainkan program C yang salah? Jawabannya: strukturnya dapat dipakai ulang, tetapi cara mengukurnya harus diganti. Dari 661 pasangan ITSP, 554 lolos definisi dataset; 20 dipilih dengan satu seed. Setiap butir melewati lima kandidat, seleksi bertahap, empat prompt sosial terpisah, dan judge delapan dimensi dengan tiga sampel, ditambah satu kondisi zero-shot. Audit leksikal memeriksa kedua arm terhadap baris perbaikan dan istilah diagnosis. Hasilnya pilot dan tidak membuktikan perubahan perilaku mahasiswa.

## Batas klaim untuk Abstract dan Introduction

| Klaim | Status | Dasar |
|---|---|---|
| Kami mengadaptasi struktur prompt tiga modul SocioMathLLM ke tugas debugging C. | Didukung | `docs/SCOPE.md` bagian 1-2; `src/exp001.py` fungsi `generation_for_item` |
| Keluaran memuat empat bagian cue sosial, bukan perilaku sosial yang teramati. | Didukung | `src/exp001.py` `SOCIAL_HINTS`; `experiments/EXP-001/metrics.json` |
| Seluruh 20 butir terpilih memenuhi fail-to-pass tanpa regresi. | Didukung | admission ITSP + `src/exp001.py` `transitions`; `metrics.json` |
| Tugas meningkatkan kolaborasi mahasiswa. | Dilarang | tidak ada uji dengan mahasiswa, `docs/SCOPE.md` bagian 8.1 |
| Rantai tiga modul lebih baik daripada zero-shot secara umum atau kausal. | Dilarang | arm deskriptif tanpa uji signifikansi atau identifikasi kausal, `docs/SCOPE.md` bagian 8.1 |
| Skor judge sama dengan perilaku sosial aktual. | Dilarang | judge menilai teks tugas, `docs/SCOPE.md` bagian 8.1 |
| Evaluasi lengkap tiga sumber seperti paper. | Dilarang | tidak ada panel manusia, `docs/SCOPE.md` bagian 8.1 |

Kalimat aman untuk hasil: "On this run, the chain condition received strictly higher mean rubric scores on all eight dimensions; the largest gap was negotiation (4.92 vs 3.12). Within-item SD is reported in the metrics file, the chain output is longer, and a lexical audit found no copied corrected line or diagnosis term in the chain's openings." Kalimat yang tidak aman: "The tasks improved student collaboration."

## Peta bagian

### Judul sementara

Adapting the SocioMathLLM Prompt Framework to Generate Collaborative Debugging Tasks from Student C Programs

### Abstract, target 250-300 kata

- Pesan utama: struktur kerangka dapat dipindah ke artefak baru, tetapi metrik harus mengikuti artefak itu.
- Claim: adaptasi tiga modul berhasil dijalankan pada 20 butir ITSP yang lolos admission. Evidence: `experiments/EXP-001/metrics.json`, `run_id` `EXP-001-20261128T010730841371Z-543b9501`.
- Claim: 20 dari 20 butir fail-to-pass tanpa regresi; judge terbaca 20 dari 20 untuk rantai dan zero-shot; audit leksikal tidak menemukan baris perbaikan yang disalin pada kedua arm. Evidence: `metrics.json` dan `leakage.json`.
- Batas: sebut pilot, sebut tidak ada uji mahasiswa. Jangan sebut peningkatan; selisih zero-shot hanya deskriptif dan skor rantai mendekati batas atas rubrik.

### 1. Introduction

- Claim: paper asli menghasilkan soal matematika, sedangkan praktik pemrograman pemula memakai tugas debugging; keduanya sama-sama memerlukan interaksi teman sebaya.
- Evidence: `knowledge/SOCIOM~1.md` hal. 274-276 untuk tiga modul; `docs/SCOPE.md` bagian 1 untuk alasan pivot.
- Urutan paragraf: premis paper, celah artefak, apa yang kami lakukan, apa yang tidak kami klaim.

### 2. Related Work

- Claim: tidak ada dataset publik yang menggabungkan kode buggy, dialog debugging sungguhan, dan label sosial pada skala yang dipakai.
- Evidence: `docs/SCOPE.md` bagian 3; `docs/research/collab-debugging-datasets.md`.
- Bedakan dari paper: GPT-4o dan geometri versus DeepSeek dan kode C; paper membandingkan dengan zero-shot lintas metrik, kami memakai satu arm zero-shot dan tiga arm ablasi deskriptif pada rubrik yang sama.
- Hubungkan ke tiga topik lain sesuai brief baris 16-25 dan `docs/SCOPE.md` bagian 5, pada level kerangka saja.

### 3. Method

- Claim: pipeline memakai prompt engineering tanpa fine-tuning, satu model, tiga modul berurutan, empat prompt sosial terpisah, dan judge dengan rubrik ber-anchor.
- Evidence: `src/exp001.py` (`generation_for_item`, `judge_task`); `experiments/EXP-001/config.yaml` (`temperature: 1.0` untuk generasi, judge `temperature: 0.7` dengan `samples: 3`, model `deepseek-v4.1-flash`).
- Claim: 554 dari 661 pasangan lolos definisi ITSP; 20 butir dipilih secara deterministik dari pool itu dengan seed `20261123`, arsip ITSP commit `0553f683...` dan hash terverifikasi.
- Evidence: `experiments/EXP-001/config.yaml`; `experiments/EXP-001/metrics.json` bagian `data.admission`; `experiments/EXP-001/data-manifest.json` (tanggal unduh 2026-11-23).
- Claim: validitas butir diperiksa dengan kompilasi `gcc` dan test tertanam sebelum generasi, lalu transisi per test dicatat untuk aturan partial repair ITSP.
- Evidence: `src/exp001.py` (`admitted_items`, `transitions`); `metrics.json` bagian `execution_per_item`.
- Jelaskan pemetaan tiga modul: soal asli plus kode buggy menjadi lima kandidat; profil per butir memilih satu kandidat dengan empat kriteria paper; empat prompt terpisah menuliskan satu bagian cue per kompetensi; judge menilai delapan dimensi tiga kali. Kandidat yang menyebut lokasi, penyebab, atau perbaikan ditolak pada tahap seleksi; audit leksikal memeriksa keluaran akhir.
- Claim: tiga arm leave-one-out memisahkan kontribusi pernyataan soal, seleksi personalisasi, dan prompt sosial, memakai 20 butir dan rubrik yang sama.
- Evidence: `src/exp001_ablation.py`; `experiments/EXP-001/ablations.json`; `no_context` menahan pernyataan soal, `no_personalization` memakai kandidat 1 tanpa profil pada prompt sosial, `no_socialization` menghapus empat bagian sosial.
- Batas: perbedaan rerata deskriptif dari satu run dan satu model, tanpa uji signifikansi atau klaim kausal.

### 4. Results

- Claim: angka eksekusi dan rubrik dari satu `run_id` tertentu.
- Evidence: `experiments/EXP-001/metrics.json`: 611 kode buggy dan 612 kode correct terkompilasi, 562 correct lulus semua test, 554 pasangan lolos, 20 butir dipilih, 20 dari 20 fail-to-pass tanpa regresi, 10 dari 20 butir gagal lebih dari separuh test. Judge terbaca 20 dari 20 untuk rantai dan zero-shot. Rerata rantai: authenticity 4,97; clarity 4,98; profile_fit 4,97; no_leakage 4,92; collaboration 4,97; cooperation 4,98; negotiation 4,92; ideas sharing 5,00. Rerata zero-shot: 4,88; 4,83; 4,72; 4,85; 4,18; 4,28; 3,12; 4,15. SD dalam butir 0,00 sampai 0,41. `experiments/EXP-001/leakage.json`: rantai 0 dari 20 sinyal, zero-shot 1 dari 20 (`off-by-one` dalam peringatan, bukan diagnosis langsung).
- Sertakan `attempt: 1` dan config hash `543b9501...` agar angka tidak tercampur dengan run lain.
- Nyatakan bahwa angka judge dapat berubah karena temperature 0,7 dan tiga sampel; sebut skor rantai mendekati batas atas dan keluaran rantai lebih panjang, sehingga selisih zero-shot tidak boleh dibaca sebagai kualitas murni.
- Claim: ablasi leave-one-out memisahkan tiga intervensi pada 20 butir yang sama. Evidence: `experiments/EXP-001/ablations.json`: `no_context` (19 dari 20 judge) dan `no_personalization` (20 dari 20) bergerak paling jauh 0,08 poin dari rantai penuh; `no_socialization` menurunkan collaboration 4,97 ke 4,00, cooperation 4,98 ke 3,98, negotiation 4,92 ke 3,28, ideas sharing 5,00 ke 4,00, dan profile_fit 4,97 ke 4,40, dengan SD sampai 0,54.
- Interpretasi: karena dua arm pertama hampir datar, judge tampak bereaksi pada bagian berlabel, bukan pada kecukupan isi. Laporkan ini sebagai batas validitas konstruk, bukan sebagai bukti bahwa contextualization atau personalization tidak berguna.

### 5. Discussion

- Claim: yang berpindah adalah arsitektur prompt dan tujuan pedagogis; yang tidak berpindah adalah ukuran kualitas.
- Evidence: `docs/SCOPE.md` bagian 2 dan 8.1.
- Jelaskan mengapa BLEU, METEOR, ROUGE-L, BLEURT, dan BERT tidak dipakai: tidak ada teks referensi buatan manusia.
- Jangan membandingkan angka kami dengan angka paper secara numerik; keduanya mengukur hal berbeda.

### 6. Limitations

- Satu paragraf per pembatas, masing-masing dengan penunjuk: 20 dari 554 butir yang lolos admission; kesulitan hanya proxy id praktikum; profil pasangan hipotetis; tanpa panel manusia dan ICC; satu model lewat satu gateway; satu arm zero-shot dan tiga arm leave-one-out deskriptif, rawan length bias; audit kebocoran leksikal dengan satu peninjau; batas tumpang tindih 20% belum diukur.
- Evidence: `docs/SCOPE.md` bagian 8.1 sampai 8.4.

### 7. Conclusion

- Claim: kerangka tiga modul dapat dipakai untuk artefak debugging, tetapi klaimnya berhenti pada kualitas teks tugas dan kelayakan eksekusi, bukan hasil belajar.
- Evidence: gabungan bagian Results dan Limitations.

## Tabel dan gambar

| Item | Isi | Sumber dan tindakan |
|---|---|---|
| Tabel 1 | Perbandingan SocioMathLLM dan studi ini | `docs/SCOPE.md` bagian 2. Caption di atas, tiga garis horizontal, tanpa garis vertikal. |
| Tabel 2 | Hasil EXP-001 | `experiments/EXP-001/metrics.json`. Sertakan `run_id` di caption atau narasi. |
| Tabel 3 | Sinyal kebocoran per arm | `experiments/EXP-001/leakage.json` dan kolom `no_leakage` di `metrics.json`. Laporkan hitungan leksikal dan hasil tinjauan manual. |
| Gambar 1 | Diagram alur tiga modul, empat prompt sosial, judge, dan arm zero-shot | Buat baru, monokrom, dari `src/exp001.py` (`generation_for_item`, `judge_task`, `zero_shot_for_item`). Caption di bawah. |
| Gambar 2 | Rata-rata skor judge per dimensi, rantai vs zero-shot | `src/exp001_report.py` menghasilkan `judge_scores.png` di folder yang diabaikan git. Regenerate lalu salin ke path yang ter-commit. |
| Gambar 3 | Tingkat lulus test per butir | Sumber sama, berkas `pass_rate_per_item.png`. Perlakuan sama seperti Gambar 2. |
| Gambar 4 | Rata-rata skor judge per arm ablasi | `src/exp001_report.py` menghasilkan `ablation_scores.png` dari `experiments/EXP-001/ablations.json`. Perlakuan sama seperti Gambar 2. |

Cek warna: plot bawaan matplotlib mungkin berwarna. Sesuaikan ke skala abu-abu sebelum dimasukkan ke naskah, sesuai aturan monokrom di `../kapita-tugas-review/AGENTS.md` bagian 5.

## Referensi

- Minimal 25 artikel jurnal dengan DOI aktif, format APA 6.0, sesuai pointer Format bagian 8.
- Sumber utama: SocioMathLLM DOI `10.1109/TLT.2026.3677266`; ITSP; DebugBench DOI `10.18653/v1/2024.findings-acl.247`.
- Seleksi 25 jurnal ber-DOI aktif sudah tercatat di `docs/REFERENCES.md`, diambil dari `docs/research/reference-pool.md` dengan status DOI dicek 2026-11-23.
- Validasi DOI aktif kembali sebelum submission. Jangan memasukkan entri tanpa DOI hanya untuk mencapai 25.

## Urutan kerja

1. Setujui outline ini, lalu tulis draf Abstract, Introduction, Method, dan Results dalam bahasa Inggris memakai peta klaim di atas.
2. Buat Tabel 1 dan 2, ditambah Gambar 1 sampai 3, lalu cek keterbacaan dan warna.
3. Lengkapi daftar pustaka sampai 25 jurnal ber-DOI aktif.
4. Periksa format akhir: abstract maksimal 350 kata, tanpa bullet di badan teks, caption tabel di atas dan gambar di bawah, setiap angka bisa ditelusur ke artifact.
5. Notebook EDA dan HTML sudah tersedia di `notebooks/eda_exp002.ipynb` dan `docs/reports/exp002/eda.html`. Pakai angka EXP-002, bukan pilot EXP-001.
6. Package syntax dan data Tugas 2, lalu gate commit. Push dan PR tetap menjadi tindakan user.
