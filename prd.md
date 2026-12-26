# PRD: Hukum-Answerer

| | |
|---|---|
| Versi | 0.1 (draf) |
| Tanggal | 26 Desember 2026 |
| Tujuan proyek | Portofolio |
| Status | Perencanaan, belum ada kode final |

## 1. Ringkasan

Hukum-Answerer adalah website untuk menanyakan hukum Indonesia dengan bahasa sehari-hari. AI mencari buktinya sendiri di web dan di database peraturan, mengecek apakah aturannya masih berlaku, lalu menyusun jawaban yang setiap bagiannya punya sumber dan label kekuatan bukti.

## 2. Masalah

- Jawaban atas satu pertanyaan hukum sering tersebar di undang-undang, aturan turunan, perda, dan putusan pengadilan.
- Aturan berubah. Contohnya, JDIH BPK mencatat UU 13/2003 tentang Ketenagakerjaan dicabut oleh UU 27/2026 pada Oktober 2026, sedangkan banyak artikel lama masih bisa merujuknya.
- Chatbot umum bisa menjawab dengan yakin tanpa menunjukkan seberapa kuat buktinya.

## 3. Pengguna

**Utama:** orang awam yang ingin memahami hak atau urusannya, tanpa latar belakang hukum.

**Kedua:** perekrut atau developer yang menilai proyek ini sebagai portofolio.

## 4. Tujuan dan bukan tujuan

**Tujuan**
- Memberi jawaban yang mudah dipahami dan bisa diperiksa.
- Jujur saat bukti belum cukup atau sumber saling bertentangan.
- Menunjukkan kemampuan membangun AI agent yang terkendali dan teruji.

**Bukan tujuan**
- Memberi nasihat hukum atau menggantikan pengacara.
- Memprediksi hasil perkara.
- Membuat surat gugatan atau dokumen hukum.

## 5. Keputusan produk

1. **Alur general.** Semua pertanyaan memakai alur dan format jawaban yang sama, tanpa pemilahan jenis.
2. **Fokus awal: Identitas dan Keluarga** (KTP, akta, ganti nama, kolom agama, perkawinan, perceraian, status anak, warisan). Pertanyaan hukum Indonesia lain tetap dijawab, dengan catatan "topik ini belum diuji".
3. **Pertanyaan di luar hukum Indonesia ditolak** dengan sopan.
4. **Pertanyaan dan jawaban tidak disimpan** di database pada versi pertama.
5. **Tanpa login** pada versi pertama.
6. **Backend memakai Python.**

Poin 2 dan 4 adalah pilihan awal yang masih bisa diubah.

## 6. Contoh penggunaan

**"Gimana posisi transgender di Indonesia secara hukum?"**
Ringkasan, lalu bagian akta dan data kependudukan, pekerjaan, putusan pengadilan, dan aturan daerah, masing-masing dengan label bukti.

**"Gimana cara ganti nama di KTP?"**
Ringkasan, lalu bagian syarat, langkah, dan tempat mengurus.

**"Apa itu penetapan pengadilan?"**
Ringkasan dan satu bagian saja.

**"Resep rendang yang enak?"**
Ditolak dengan sopan karena bukan pertanyaan hukum.

## 7. Alur sistem

```
Pertanyaan
    ↓
Cek cakupan ── bukan hukum Indonesia ──→ tolak dengan sopan
    ↓
Cari bukti ⇄ Nilai hasil        (berulang sampai cukup atau batas tercapai)
    ↓
Cek status semua aturan yang dikutip     (dijalankan kode)
    ↓
Susun jawaban
    ↓
Periksa jawaban: sumber dan kutipan      (dijalankan kode)
    ↓
Tampilkan
```

**Yang diputuskan AI:** kata kunci, alat yang dipakai, isu yang perlu dicari, dan susunan bagian jawaban.

**Yang dipaksakan kode:** batas pencarian, cek status, kewajiban sumber, dan aturan label bukti.

## 8. Kebutuhan fungsional

| Kode | Kebutuhan | Prioritas | Diterima jika |
|---|---|---|---|
| F1 | Pengguna bisa bertanya dengan bahasa sehari-hari | Wajib | Pertanyaan tidak baku tetap dipahami |
| F2 | Sistem menolak pertanyaan di luar hukum Indonesia | Wajib | Pertanyaan non-hukum di data uji ditolak |
| F3 | AI mencari bukti secara dinamis | Wajib | AI bisa mengganti kata kunci setelah membaca hasil |
| F4 | Jumlah pencarian dibatasi | Wajib | Tidak pernah melewati batas (awal: 8 per pertanyaan) |
| F5 | Setiap bagian punya label bukti, dan sumber jika bukan "belum cukup" | Wajib | Jawaban yang melanggar ditolak oleh validasi |
| F6 | Status aturan yang dikutip dicek | Wajib | Tampil: berlaku, diubah, dicabut, atau tidak diketahui, beserta tanggal cek |
| F7 | Jawaban menyebut apa yang belum ditemukan | Wajib | Ada bagian "Belum ditemukan" jika bukti kurang |
| F8 | Kutipan dicocokkan dengan naskah sumber | Wajib | Kutipan yang tidak ada di naskah tidak ditampilkan |
| F9 | Pengguna melihat proses pencarian | Sebaiknya | Langkah tampil selama proses berjalan |
| F10 | Sistem membaca PDF hasil scan | Sebaiknya | Teks Perda Pariaman 10/2018 bisa dibaca lewat OCR |
| F11 | Pengguna bisa bertanya lanjutan | Nanti | Konteks hanya bertahan selama halaman terbuka |

## 9. Format jawaban

```
Jawaban
├── ringkasan
├── bagian (satu atau lebih)
│   ├── judul
│   ├── isi
│   ├── kekuatan: kuat | sedang | belum_cukup
│   └── sumber
│       ├── judul, url, resmi, tanggal_dicek
│       ├── kutipan
│       └── status_aturan (jika berupa peraturan)
├── belum_ditemukan
└── catatan: informasi umum, bukan nasihat hukum
```

**Aturan label bukti**

| Label | Syarat |
|---|---|
| **Kuat** | Isinya dibaca langsung dari naskah resmi, dan kutipannya cocok |
| **Sedang** | Didukung sumber sekunder, seperti jurnal, skripsi, atau berita |
| **Belum cukup** | Sumber tidak ada, saling bertentangan, atau hanya berupa judul |

Aturan yang sudah dicabut tidak boleh dipakai sebagai dasar hukum saat ini, hanya sebagai riwayat.

## 10. Tools AI yang diperlukan

### 10.1 Layanan dan library

Harga dan batas dicek pada 26 Desember 2026 dan bisa berubah.

| Kebutuhan | Pilihan awal | Alasan dan catatan | Dibutuhkan di |
|---|---|---|---|
| **LLM** | Gemini API, `gemini-4-hydrogen` | Punya free tier dan ditujukan untuk alur agent. Batas per menit dan per hari dilihat di Google AI Studio | Tahap 1 |
| **LLM pembanding** | `gemini-helium` | Punya free tier. Dibandingkan memakai data uji | Tahap 4 |
| **Pencarian web** | Tavily | 1.000 kredit gratis per bulan tanpa kartu. Pencarian `basic` memakai 1 kredit | Tahap 2 |
| **Pengatur alur agent** | LangGraph | Mengatur putaran cari dan nilai, serta batas langkah | Tahap 3 |
| **Validasi keluaran LLM** | Pydantic | Memastikan jawaban LLM sesuai format | Tahap 1 |
| **OCR** | Tesseract | Lokal dan gratis. Data bahasa Indonesia (`ind`) belum terpasang di laptop | Tahap 2 |
| **Embedding untuk RAG** | `multilingual-e5-small`, lokal | Ringan untuk laptop tanpa GPU khusus. Pembanding: `gemini-embedding-2` | Tahap 5 |
| **Database vektor** | Postgres + pgvector | Data biasa dan vektor di satu tempat | Tahap 5 |
| **Evals** | pytest + skrip sendiri | Cukup untuk sekitar 30 pertanyaan uji | Tahap 4 |

**Yang perlu didaftarkan di awal:** API key Gemini dan API key Tavily.

**Pilihan yang tidak dipakai**
- **Groq sebagai LLM utama:** free plan mencantumkan 100 permintaan per hari dan 8 ribu token per menit untuk `gpt-oss-120b`. Terlalu kecil untuk agent yang membaca dokumen panjang.
- **Google Custom Search JSON API:** tertutup untuk pelanggan baru dan dihentikan 1 Januari 2027.
- **Mengambil hasil Google langsung dengan Playwright:** rawan CAPTCHA dan melanggar ketentuan layanan.
- **Pencarian Google bawaan Gemini:** tidak tersedia di free tier untuk model di atas.
- **LLM lokal:** laptop memakai grafis terintegrasi, jadi kemungkinan lambat.
- **pasal.id:** tidak dipakai, sesuai keputusan proyek.

### 10.2 Alat yang diberikan ke AI agent

| Alat | Masukan | Hasil | Catatan |
|---|---|---|---|
| `cari_web` | kata kunci | judul, URL, cuplikan | Memakai Tavily. Cuplikan hanya petunjuk, bukan bukti kuat |
| `buka_halaman` | URL | teks halaman atau PDF | HTTP biasa dulu, lalu OCR atau Playwright jika perlu |
| `cari_peraturan` | kata kunci | pasal yang relevan | RAG, mulai Tahap 5 |
| `cek_status` | bentuk, nomor, tahun | status, aturan pengubah atau pencabut, tanggal cek | Bisa dipanggil AI, tetapi selalu dijalankan kode sebelum menjawab |

### 10.3 Perkiraan pemakaian

- Paling banyak 8 pencarian `basic` per pertanyaan, atau 8 kredit Tavily.
- 1.000 kredit cukup untuk sekitar **125 pertanyaan per bulan** pada pemakaian maksimum.
- Satu putaran uji 30 pertanyaan memakai paling banyak 240 kredit, jadi hasil pencarian perlu di-cache saat pengujian.

## 11. Sumber data

| Sumber | Dipakai untuk | Kondisi saat dicek |
|---|---|---|
| [JDIH BPK](https://peraturan.bpk.go.id) | Naskah, status, putusan MK terkait | Terbaca tanpa browser |
| [peraturan.go.id](https://peraturan.go.id) | Naskah cadangan | PDF Perpres 96/2018 bisa diunduh |
| JDIH kementerian dan daerah | Aturan turunan dan perda | Perlu dicek satu per satu |
| Jurnal, skripsi, berita | Petunjuk dan konteks putusan | Hanya bukti sedang |
| Situs MK | – | Menolak akses otomatis (403), tidak dipakai langsung |
| Direktori Putusan MA | – | robots.txt melarang beberapa bot AI, tidak dipakai sebelum ketentuannya jelas |

**Keterbatasan yang sudah ditemukan**
- Perpres 96/2018 tidak muncul dalam pencarian yang dicoba di JDIH BPK, jadi status bisa "tidak diketahui".
- Riwayat status perda bisa kosong walaupun tertulis "Berlaku".

## 12. Arsitektur

```
Frontend (Next.js)
    │  pertanyaan ↓   ↑ proses dan jawaban (JSON)
Backend (Python)
    ├── api.py      pintu masuk (FastAPI)
    ├── alur.py     urutan langkah (LangGraph)
    ├── llm.py      penghubung ke LLM
    ├── alat/       alat pencarian dan cek status
    └── model.py    bentuk data (Pydantic)
    │
Sumber: web, JDIH BPK, Postgres + pgvector
```

API key hanya disimpan di backend, tidak pernah di frontend atau repositori.

## 13. Data yang disimpan

| Tabel | Isi utama |
|---|---|
| `peraturan` | bentuk, nomor, tahun, daerah, judul, status, dicek_pada |
| `pasal` | peraturan_id, nomor, isi, embedding |
| `relasi_peraturan` | asal_id, tujuan_id, jenis (mengubah, mencabut, mencabut sebagian) |
| `sumber` | peraturan_id (boleh kosong), url, judul, resmi, diambil_pada |

Hubungan: satu `peraturan` punya banyak `pasal`, `sumber`, dan `relasi_peraturan`. Pertanyaan dan jawaban hanya ada di memori selama diproses.

Tahap 1 sampai 4 belum memerlukan database. Hasil pencarian cukup di-cache sebagai file lokal.

## 14. Kebutuhan nonfungsional

**Privasi**
- Beri tahu pengguna bahwa pertanyaannya dikirim ke penyedia LLM dan pencarian.
- Pada free tier Gemini, isi permintaan dipakai Google untuk meningkatkan produknya. Minta pengguna tidak menulis nama, NIK, atau data pribadi lain.
- Jangan mencatat isi pertanyaan di log.

**Keamanan**
- Isi halaman web diperlakukan sebagai data, bukan instruksi.
- `buka_halaman` menolak alamat jaringan internal dan membatasi ukuran file.
- Batasi jumlah pertanyaan per pengunjung supaya kuota tidak dihabiskan.

**Etika**
- Topik sensitif dijawab netral. Isi hukum, tafsir, dan opini dipisahkan.
- "Tidak ditemukan" tidak boleh ditulis sebagai "tidak diatur".
- Untuk keadaan darurat atau perkara berjalan, arahkan ke bantuan hukum.

**Akses situs**
- Patuhi robots.txt, beri jeda permintaan, dan simpan salinan supaya tidak mengunduh berulang.
- Jangan mengakali pemblokiran.

**Kecepatan**
- Target awal: jawaban selesai dalam 60 detik, dengan proses terlihat. Perlu diukur setelah Tahap 3.

## 15. Pengujian dan ukuran keberhasilan

**Data uji:** 30 pertanyaan yang jawabannya sudah diperiksa manual, terdiri dari masing-masing 5:
- boleh atau tidak
- cara mengurus
- gambaran aturan
- hak dan akibat
- masalah pribadi
- lainnya, termasuk pertanyaan di luar cakupan

Pembagian ini hanya untuk pengujian, bukan bagian dari sistem.

| Ukuran | Target awal |
|---|---|
| Bagian berlabel "kuat" yang punya sumber resmi | 100% |
| Kutipan yang cocok dengan naskah | 100% |
| Status aturan yang benar | ≥ 90% |
| Isi jawaban didukung sumbernya, dinilai manual | ≥ 90% |
| Isu penting yang tercakup | ≥ 80% |
| Pertanyaan di luar cakupan yang ditolak | 100% |

**Pembanding:** chatbot umum dengan pencarian web, memakai pertanyaan yang sama.

## 16. Tahapan

| Tahap | Hasil | Selesai jika |
|---|---|---|
| **1. Dasar** | `model.py` dan `llm.py` | LLM menghasilkan jawaban sesuai format di terminal |
| **2. Alat** | `cek_status`, `cari_web`, `buka_halaman` | Setiap alat bisa dijalankan dan diuji sendiri |
| **3. Agent** | `alur.py` | Pertanyaan transgender dan ganti nama terjawab dengan sumber |
| **4. Evals** | 30 pertanyaan uji | Skor awal dan pembanding tercatat |
| **5. RAG** | `cari_peraturan` dan database | Skor lebih baik daripada Tahap 4 |
| **6. Website** | FastAPI dan Next.js | Bisa dipakai dari browser |
| **7. Rilis** | Demo dan dokumentasi | Demo publik dengan contoh jawaban tersimpan |

Jika RAG tidak memperbaiki skor, catat hasilnya dan pertimbangkan untuk tidak memakainya.

## 17. Risiko

| Risiko | Dampak | Penanganan |
|---|---|---|
| AI salah menafsirkan pasal | Informasi menyesatkan | Tampilkan kutipan, uji manual, beri catatan |
| Putusan pengadilan sulit diakses | Jawaban tidak lengkap | Pakai sumber sekunder dengan label sedang |
| Kuota gratis habis atau berubah | Demo berhenti | Cache, batas pemakaian, `llm.py` mudah diganti |
| Tampilan situs sumber berubah | Alat gagal | Tes tiap alat, tampilkan "tidak diketahui" |
| Terasa seperti chatbot biasa | Portofolio kurang menonjol | Tonjolkan bukti, status aturan, dan hasil evals |
| Cakupan melebar | Proyek tidak selesai | Selesaikan tahap berurutan |

## 18. Yang belum diputuskan

- [ ] Apakah fokus "Identitas dan Keluarga" sudah final?
- [ ] Batas harian Gemini untuk akunmu, dilihat di AI Studio
- [ ] Ketentuan penggunaan JDIH BPK untuk pengambilan otomatis
- [ ] Tempat hosting backend dan database
- [ ] Batas pertanyaan per pengunjung di demo publik

## 19. Rujukan

- [Harga Gemini API](https://ai.google.dev/gemini-api/docs/pricing)
- [Kredit Tavily](https://docs.tavily.com/documentation/api-credits)
- [Batas pemakaian Groq](https://console.groq.com/docs/rate-limits)
- [Google Custom Search JSON API](https://developers.google.com/custom-search/v1/overview)
- [Hasil uji manual dan ide awal](../ide-peta-posisi-hukum.txt)
