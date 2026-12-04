# PR body

Isi PR dalam bahasa Indonesia teknis yang ringkas: istilah teknis (hash, blob, seed, ref, working tree) tetap Inggris. Wajib tiga bagian dan urutnya tetap: Summary, Evidence, Merge Danger. Tempel angka dari artefak yang sudah di-commit, bukan dari terminal yang tidak tersimpan.

## Summary

Satu visual terkecil yang membuat maksud PR jelas, lalu dua sampai empat kalimat pemersatu. Pilih satu atau dua bentuk berikut, jangan semuanya:

- **Diff-sketch file tree** bila perubahan mengubah struktur folder atau menambah berkas per tanggung jawab.
- **Mermaid** (`flowchart LR` atau `sequenceDiagram`) bila yang berubah adalah alur data atau urutan panggilan.
- **Pseudocode/diff call-tree** bila yang berubah adalah logika atau kontrol: `on(save)` → cabang baru, fungsi baru sisipan.
- **Diff kode** bila bentuk sekitarnya sudah ada dan yang perlu dibaca hanya sisipannya.

Tulis alasan keputusan yang tidak terbaca dari diff, bukan ringkasan ulang isi diff.

## Evidence

Pasangan **Before** dan **After** yang konkret: perintah persis, output terpotong ke baris yang membuktikan, bukan seluruh log.

- Perubahan logika atau behavior: hasil test sebelum dan sesudah, sebut jumlah test dan hasilnya.
- Perubahan data atau angka: tabel angka dengan kolom sumber (`.field` di berkas mana).
- Perubahan visual: tautan render atau tangkapan layar.
- Perubahan aturan atau dokumen: potongan sebelum dan sesudah, atau hasil perintah yang menunjukkan aturan itu berlaku (misal `git check-ignore -v`).
- Bila ada yang sengaja tidak diuji, sebut di sini dalam satu baris dan alasannya.

## Merge Danger

**Door:** `one-way` bila masuk ke history git, menghapus data, atau menyentuh `main` dan tidak bisa dibatalkan tanpa rewrite. `two-way` bila revert cukup: kode, dokumen, artefak yang bisa diregenerasi.

Jelaskan bagian mana yang permanen. Sebut blob dan ukurannya bila menyangkut ukuran repo.

**Blast Radius:** satu kata untuk cakupan dampak (`layout`, `data`, `repo size`, `dependensi`, `naskah`).

Tambahkan ramifikasi: apa yang rusak atau harus diubah setelah merge, siapa atau berkas mana yang menanggungnya.
