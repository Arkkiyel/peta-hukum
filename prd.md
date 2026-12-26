# PRD: Peta Hukum

| | |
|---|---|
| Versi | 0.2 (draf) |
| Terakhir diperbarui | 26 Desember 2026 |
| Status | Tahap 1: dasar |

Dokumen ini terdiri dari dua bagian: **Produk** (apa yang dibuat dan kenapa) dan **Teknis** (cara membuatnya).

---

# Bagian A: Produk

## 1. Ringkasan

Peta Hukum adalah website untuk menanyakan hukum Indonesia dengan bahasa sehari-hari. Sistem mencari bukti di web dan database peraturan, mengecek status aturannya, lalu menyusun jawaban yang setiap bagiannya punya label kekuatan bukti dan sumber yang bisa diperiksa.

## 2. Masalah

- Jawaban atas satu pertanyaan hukum sering tersebar di undang-undang, aturan turunan, perda, dan putusan pengadilan.
- Aturan bisa diubah atau dicabut, sedangkan informasi lama tetap beredar. Contohnya, UU 13/2003 tentang Ketenagakerjaan dicabut oleh UU 27/2026.
- Naskah hukum memakai istilah yang tidak dikenal orang awam.
- Chatbot umum bisa menjawab dengan yakin tanpa menunjukkan seberapa kuat buktinya.

## 3. Pengguna dan kebutuhannya

| Pengguna | Kebutuhan |
|---|---|
| Masyarakat umum | Memahami hak, kewajiban, atau prosedur tanpa latar belakang hukum |
| Pelajar, jurnalis, dan pendamping masyarakat | Menemukan aturan yang relevan beserta sumbernya dengan cepat |

## 4. Tujuan dan bukan tujuan

**Tujuan**
- Memberi jawaban yang mudah dipahami dan bisa diperiksa.
- Menunjukkan status aturan yang menjadi dasar jawaban.
- Jujur saat bukti belum cukup atau sumber saling bertentangan.

**Bukan tujuan**
- Memberi nasihat hukum atau menggantikan advokat.
- Memprediksi hasil perkara.
- Membuat dokumen hukum.

## 5. Cakupan versi pertama

| Masuk | Tidak masuk |
|---|---|
| Pertanyaan tentang hukum Indonesia | Hukum negara lain dan topik non-hukum |
| Satu alur dan format untuk semua pertanyaan | Tampilan khusus per jenis pertanyaan |
| Pencarian web dan peraturan | Pencarian di media sosial |
| Label bukti dan status aturan | Login dan riwayat pertanyaan |
| Tampilan proses pencarian | Unggah dokumen pribadi |

Pengujian dan isi database peraturan dimulai dari topik **Identitas dan Keluarga**. Topik hukum lain tetap dijawab dengan catatan bahwa topik itu belum diuji.

## 6. Contoh penggunaan

| Pertanyaan | Hasil yang diharapkan |
|---|---|
| "Gimana posisi transgender di Indonesia secara hukum?" | Beberapa bagian: data kependudukan, pekerjaan, putusan, dan aturan daerah |
| "Gimana cara ganti nama di KTP?" | Syarat, langkah, dan tempat mengurus |
| "Apa itu penetapan pengadilan?" | Ringkasan dan satu bagian |
| "Resep rendang yang enak?" | Ditolak dengan sopan |

## 7. Kebutuhan fungsional

| Kode | Kebutuhan | Prioritas | Diterima jika |
|---|---|---|---|
| F1 | Bertanya dengan bahasa sehari-hari | Wajib | Pertanyaan tidak baku tetap dipahami |
| F2 | Menolak pertanyaan di luar cakupan | Wajib | Pertanyaan non-hukum di data uji ditolak |
| F3 | Mencari bukti secara dinamis | Wajib | Kata kunci bisa berubah setelah hasil dibaca |
| F4 | Membatasi pemakaian alat | Wajib | Batas di bagian 12 tidak pernah terlewati |
| F5 | Memberi label bukti dan sumber | Wajib | Jawaban yang melanggar aturan bagian 13 tidak ditampilkan |
| F6 | Mengecek status aturan | Wajib | Status dan tanggal cek tampil untuk setiap aturan yang dikutip |
| F7 | Menyebut hal yang belum ditemukan | Wajib | Tampil jika bukti kurang |
| F8 | Mencocokkan kutipan dengan sumber | Wajib | Kutipan yang tidak ditemukan di sumber tidak tampil |
| F9 | Menampilkan proses pencarian | Sebaiknya | Langkah muncul selama proses berjalan |
| F10 | Membaca PDF hasil scan | Sebaiknya | Dokumen tanpa lapisan teks bisa dibaca lewat OCR |
| F11 | Bertanya lanjutan | Nanti | Konteks bertahan selama halaman terbuka |

## 8. Kebutuhan nonfungsional

| Aspek | Ketentuan |
|---|---|
| **Kecepatan** | Target awal 60 detik per jawaban, dengan proses yang terlihat |
| **Biaya** | Bisa berjalan dengan layanan gratis pada skala demo |
| **Privasi** | Pertanyaan dan jawaban tidak disimpan di database atau log |
| **Transparansi** | Pengguna diberi tahu bahwa pertanyaannya dikirim ke penyedia LLM, dan kata kunci pencarian dikirim ke penyedia pencarian |
| **Netralitas** | Isi hukum, tafsir, dan opini dipisahkan |
| **Aksesibilitas** | Bisa dipakai di ponsel dan dengan keyboard |

Setiap jawaban mencantumkan bahwa isinya informasi umum, bukan nasihat hukum. "Tidak ditemukan" tidak boleh ditulis sebagai "tidak diatur".

## 9. Ukuran keberhasilan

| Ukuran | Target awal |
|---|---|
| Bagian berlabel `strong` yang punya sumber resmi | 100% |
| Kutipan yang cocok dengan sumber | 100% |
| Pertanyaan di luar cakupan yang ditolak | 100% |
| Status aturan yang benar | ≥ 90% |
| Isi jawaban yang didukung sumbernya | ≥ 90% |
| Isu penting yang tercakup | ≥ 80% |

Dua ukuran terakhir dinilai manual. Hasilnya dibandingkan dengan chatbot umum yang memakai pencarian web, dengan pertanyaan yang sama.

---

# Bagian B: Teknis

## 10. Arsitektur

```
Frontend (Next.js)
    │  POST /api/ask ↓      ↑ langkah dan jawaban (stream)
Backend (Python, FastAPI)
    │
    ├── Agent (LangGraph) ──→ LLM (Gemini API)
    │       │
    │       └── Tools
    │            ├── search_web          → Tavily
    │            ├── open_page           → situs web dan PDF
    │            ├── check_status        → JDIH BPK
    │            └── search_regulations  → Postgres + pgvector
    │
    └── Validasi (Pydantic dan kode biasa)
```

**Prinsip:** LLM memutuskan apa yang dicari dan cara menjelaskannya. Kode menentukan batas, memeriksa bukti, dan memutuskan apa yang boleh ditampilkan.

### Struktur kode

```
peta-hukum/
├── prd.md
├── backend/
│   ├── src/peta_hukum/
│   │   ├── models.py          bentuk data
│   │   ├── llm.py             penghubung ke LLM
│   │   ├── agent.py           alur LangGraph
│   │   ├── validation.py      pemeriksaan kutipan dan label
│   │   ├── api.py             endpoint FastAPI
│   │   └── tools/
│   │       ├── search_web.py
│   │       ├── open_page.py
│   │       ├── check_status.py
│   │       └── search_regulations.py
│   ├── tests/                 tes kode
│   └── evals/                 pertanyaan uji dan skrip penilaian
└── frontend/
```

File dibuat saat tahapnya dikerjakan, bukan sekaligus di awal.

## 11. Teknologi

Harga dan batas dicek pada 26 Desember 2026 dan bisa berubah.

| Kebutuhan | Pilihan | Alasan |
|---|---|---|
| LLM utama | Gemini API, `gemini-3.5-flash-lite` | Cepat, mendukung keluaran terstruktur, dan kuota gratisnya cukup untuk agent |
| LLM pembanding | `gemini-helium` | Dipakai terbatas di evals untuk menilai langkah penulisan jawaban |
| Pencarian web | Tavily | 1.000 kredit gratis per bulan; pencarian `basic` memakai 1 kredit |
| Alur agent | LangGraph | Mendukung percabangan, pengulangan, dan state |
| Validasi | Pydantic | Skema yang sama dipakai untuk LLM dan API |
| Pembaca PDF | `pdftotext` | Cepat untuk PDF yang punya lapisan teks |
| OCR | Tesseract dengan data bahasa `ind` | Gratis dan berjalan lokal |
| Embedding | `multilingual-e5-small` | Multilingual dan bisa berjalan di CPU |
| Database | Postgres + pgvector | Data relasional, teks, dan vektor di satu tempat |
| API | FastAPI | Terintegrasi dengan Pydantic dan mendukung streaming |
| Frontend | Next.js | Mendukung tampilan yang diperbarui bertahap |

**Kuota free tier Gemini**

Terlihat di AI Studio pada project pengembangan, 26 Desember 2026. Kuota bisa berbeda antarproject.

| Model | RPM | RPD | TPM input |
|---|---|---|---|
| `gemini-3.5-flash-lite` | 15 | 500 | sekitar 250 ribu |
| `gemini-helium` | 5 | 20 | belum dicatat |
| `gemini-4-hydrogen` | 5 | 20 | belum dicatat |

**Alternatif yang dipertimbangkan**

| Alternatif | Alasan tidak dipilih |
|---|---|
| `gemini-helium` atau `gemini-4-hydrogen` sebagai LLM utama | 20 request per hari hanya cukup untuk sekitar 1 pertanyaan pada pemakaian maksimum |
| Google Custom Search JSON API | Tertutup untuk pelanggan baru dan berhenti 1 Januari 2027 |
| Mengambil hasil Google lewat browser otomatis | Rawan CAPTCHA dan melanggar ketentuan |
| Browser Use sebagai pencari utama | Hampir setiap langkah memerlukan panggilan LLM |
| Groq free plan | 8 ribu token per menit terlalu kecil untuk dokumen panjang |
| LLM lokal | Memerlukan perangkat keras yang lebih kuat |
| Fine-tuning | Kebutuhan utamanya adalah bukti terbaru, bukan mengubah gaya model |

## 12. Alur agent

```
START
  ↓
check_scope ── di luar cakupan ──→ reject → END
  ↓
research ⇄ run_tools
  ↓  bukti cukup atau batas tercapai
verify_status
  ↓
write_answer ←── perbaiki, maksimal 1 kali ──┐
  ↓                                          │
validate_answer ── tidak valid ──────────────┘
  ↓  valid
END
```

| Node | Dijalankan oleh | Tugas |
|---|---|---|
| `check_scope` | LLM | Menentukan apakah pertanyaan tentang hukum Indonesia |
| `research` | LLM | Menilai bukti dan memilih alat berikutnya |
| `run_tools` | Kode | Menjalankan alat dan mencatat bukti |
| `verify_status` | Kode | Mengecek status semua aturan di daftar bukti |
| `write_answer` | LLM | Menulis draf hanya dari daftar bukti |
| `validate_answer` | Kode | Memeriksa sumber, kutipan, dan label |

Jika draf tetap tidak valid setelah diperbaiki, bagian yang bermasalah dihapus dan dicatat di `not_found`.

### State

| Field | Isi |
|---|---|
| `question` | Pertanyaan pengguna |
| `messages` | Percakapan antara LLM dan alat |
| `evidence` | Daftar bukti yang sudah dibaca |
| `statuses` | Hasil cek status aturan |
| `search_count`, `page_count`, `llm_call_count` | Penghitung batas |
| `answer` | Jawaban akhir |

### Batas awal per pertanyaan

| Batas | Nilai |
|---|---|
| Pencarian web | 8 |
| Halaman atau dokumen dibuka | 12 |
| Panggilan LLM | 12, termasuk 2 yang disisihkan untuk menulis dan memperbaiki jawaban |
| Waktu total | 120 detik |

Nilainya disesuaikan setelah evals. Saat batas riset tercapai, agent menulis jawaban dari bukti yang ada. Saat waktu habis, sistem mengembalikan error yang jelas.

## 13. Bentuk data

### Jawaban

```python
class Source(BaseModel):
    title: str
    url: str
    is_official: bool
    quote: str
    checked_at: date
    regulation_status: RegulationStatus | None

class Section(BaseModel):
    title: str
    content: str
    strength: EvidenceStrength     # strong | moderate | insufficient
    sources: list[Source]

class Answer(BaseModel):
    summary: str
    sections: list[Section]
    not_found: list[str]
```

Tahap 1 memakai `Source` dengan `title`, `url`, dan `is_official`. Field lainnya ditambahkan di Tahap 3.

`RegulationStatus` berisi `in_force`, `amended`, `partially_revoked`, `revoked`, atau `unknown`.

### Bukti

Setiap halaman yang dibaca disimpan sebagai `Evidence` dengan `id`, `url`, `title`, `text`, `is_official`, dan `fetched_at`.

Saat menulis draf, LLM **hanya menyebut `id` bukti dan kutipannya, bukan URL**. Kode yang mengisi judul dan URL. Cara ini mencegah LLM mengarang tautan.

### Aturan label

| Label | Syarat |
|---|---|
| `strong` | Naskah resmi dibaca, kutipan cocok, dan aturan `in_force`. Jika `amended` atau `partially_revoked`, pasalnya harus dipastikan masih berlaku |
| `moderate` | Didukung sumber sekunder, hasil OCR yang belum pasti, atau aturan yang statusnya `unknown` |
| `insufficient` | Tidak ada bukti yang dibaca, atau buktinya saling bertentangan |

LLM mengusulkan label, dan kode bisa menurunkannya. Aturan `revoked` hanya boleh dipakai sebagai riwayat.

### Pencocokan kutipan

1. Samakan huruf besar-kecil, spasi, dan pemenggalan baris.
2. Cari kutipan di teks bukti.
3. Untuk hasil OCR, izinkan perbedaan kecil dan batasi label paling tinggi `moderate`.
4. Jika tidak cocok, kutipan ditolak.

## 14. Spesifikasi alat

| Alat | Masukan | Keluaran |
|---|---|---|
| `search_web` | `query` | Daftar `title`, `url`, `snippet` |
| `open_page` | `url` | `Evidence` |
| `check_status` | `type`, `number`, `year`, `region` (opsional) | `status`, `amended_by`, `revoked_by`, `source_url`, `checked_at` |
| `search_regulations` | `query`, `limit` | Daftar pasal, penjelasan, dan identitas peraturannya |

**`search_web`**: cuplikan hanya dipakai untuk memilih halaman, tidak boleh menjadi kutipan.

**`open_page`**
1. Validasi URL dan robots.txt.
2. Ambil dengan HTTP biasa.
3. HTML: ambil teks utamanya. PDF: pakai `pdftotext`, lalu OCR jika teksnya kosong.
4. Jika halaman memerlukan JavaScript, pakai Playwright sebagai cadangan.
5. Jika ditolak situs, kembalikan alasan dan jangan mencoba menembusnya.

Dokumen panjang tidak dikirim utuh ke LLM. Kode memilih bagian yang relevan, dan teks lengkapnya tetap disimpan untuk pencocokan kutipan.

**`check_status`**: cari berdasarkan jenis, nomor, dan tahun, lalu baca bagian status di halaman detail. Jika tidak ditemukan atau riwayatnya kosong, tampilkan keterbatasannya dan jangan menebak.

**`search_regulations`**: tersedia mulai Tahap 5.

## 15. RAG

**Penyiapan**
1. Unduh naskah peraturan yang dipilih.
2. Ambil teksnya, dengan OCR jika perlu.
3. Pecah per pasal, dan simpan penjelasan pasal bersama pasalnya.
4. Buat embedding dan simpan ke database.

**Pencarian**
1. Cari berdasarkan makna (vektor) dan kata (full-text).
2. Gabungkan kedua peringkat.
3. Kembalikan pasal teratas beserta status peraturannya.

Pencarian gabungan dipakai karena pengguna memakai bahasa sehari-hari, sedangkan sebagian pertanyaan menyebut nomor pasal secara persis.

RAG dipertahankan hanya jika memperbaiki skor evals, waktu, atau pemakaian token.

## 16. Database

| Tabel | Kolom |
|---|---|
| `regulations` | `id`, `type`, `number`, `year`, `region`, `title`, `status`, `source_url`, `checked_at` |
| `articles` | `id`, `regulation_id`, `number`, `content`, `explanation`, `embedding` |
| `regulation_relations` | `id`, `source_id`, `target_id`, `relation` |
| `sources` | `id`, `regulation_id` (boleh kosong), `url`, `title`, `is_official`, `fetched_at` |

```
regulations 1 ──< N articles
regulations 1 ──< N sources
regulations 1 ──< N regulation_relations   (source_id dan target_id)
```

- `relation` berisi `amends`, `revokes`, atau `partially_revokes`.
- Kombinasi `type`, `number`, `year`, dan `region` harus unik.
- Tahap 1 sampai 4 belum memerlukan database. Hasil pencarian dan dokumen di-cache sebagai file lokal.

## 17. API

### `POST /api/ask`

Permintaan:
```json
{ "question": "Gimana cara ganti nama di KTP?" }
```

Balasan dikirim bertahap dengan format Server-Sent Events:

| Event | Isi |
|---|---|
| `step` | Langkah yang sedang berjalan, misalnya "Mengecek status UU 23/2006" |
| `answer` | Objek `Answer` |
| `rejected` | Alasan pertanyaan di luar cakupan |
| `error` | Kode dan pesan yang aman ditampilkan |

Panjang pertanyaan dibatasi 1.000 karakter. Yang ditampilkan adalah langkah kerja, bukan isi pemikiran internal model.

### `GET /api/health`

Mengembalikan status layanan tanpa memanggil LLM.

## 18. Penanganan kegagalan

| Kejadian | Tindakan |
|---|---|
| Batas LLM terlewati (429) | Jika batas per menit, coba lagi dengan jeda. Jika batas harian, tampilkan pesan |
| Balasan LLM tidak sesuai skema | Minta perbaikan satu kali |
| Pencarian web gagal | Lanjutkan dengan alat lain dan catat keterbatasannya |
| Situs lambat atau menolak | Lewati dan cari sumber terbuka lain |
| Status aturan tidak ditemukan | Tampilkan `unknown` |
| Batas riset tercapai | Jawab dari bukti yang ada dan isi `not_found` |

## 19. Keamanan dan privasi

- API key hanya berada di environment backend, tidak di frontend atau repositori.
- Isi halaman web diperlakukan sebagai data. Perintah di dalamnya tidak boleh mengubah alur agent.
- Agent tidak punya alat untuk menulis file, menjalankan perintah, atau mengirim pesan.
- `open_page` hanya menerima HTTP/HTTPS, menolak alamat jaringan internal termasuk setelah redirect, serta membatasi ukuran dan waktu unduh.
- Isi dari LLM dan web tidak dirender sebagai HTML mentah.
- Jumlah pertanyaan per pengunjung dibatasi.
- Interaksi Gemini dikirim dengan `store=False`. Pada free tier, isi permintaan tetap dapat dipakai Google untuk meningkatkan produknya, sehingga pengguna diminta tidak menulis data pribadi.
- Kata kunci pencarian tidak boleh memuat nama, NIK, atau identitas lain dari pertanyaan.

## 20. Sumber data

| Sumber | Dipakai untuk | Hasil pengecekan awal |
|---|---|---|
| [JDIH BPK](https://peraturan.bpk.go.id) | Naskah, status, dan putusan MK terkait | Bisa dibaca dengan HTTP biasa |
| [peraturan.go.id](https://peraturan.go.id) | Naskah cadangan | PDF bisa diunduh |
| JDIH kementerian dan daerah | Aturan turunan dan perda | Perlu dicek per situs |
| Jurnal, skripsi, dan berita | Petunjuk dan konteks | Paling tinggi `moderate` |
| Situs Mahkamah Konstitusi | – | Menolak akses otomatis (403) |
| Direktori Putusan MA | – | robots.txt membatasi beberapa bot AI |

**Aturan akses:** patuhi robots.txt dan ketentuan situs, beri jeda, simpan cache, dan jangan mengakali pemblokiran.

**Keterbatasan yang diketahui**
- Tidak semua peraturan muncul di pencarian JDIH BPK.
- Riwayat status perda bisa kosong walaupun tertulis "Berlaku".
- Akses ke putusan pengadilan terbatas.

## 21. Pengujian

| Tingkat | Yang diuji | Memakai LLM asli? |
|---|---|---|
| **Unit** | Model data, pencocokan kutipan, aturan label, pembaca status | Tidak |
| **Integrasi** | Alur agent dengan LLM dan alat tiruan | Tidak |
| **Evals** | Mutu jawaban dari awal sampai akhir | Ya |

**Data evals:** 30 pertanyaan yang jawabannya diperiksa manual, masing-masing 5 untuk:
- boleh atau tidak
- cara mengurus
- gambaran aturan
- hak dan akibat
- masalah pribadi
- lainnya, termasuk di luar cakupan

Pembagian ini hanya untuk pengujian. Setiap hasil evals mencatat versi model, prompt, tanggal, jumlah panggilan LLM, dan waktu.

**Perbandingan model**
1. `gemini-3.5-flash-lite` menjalankan pencarian, lalu daftar buktinya disimpan.
2. Bukti yang sama diberikan ke `gemini-3.5-flash-lite` dan `gemini-helium` untuk ditulis menjadi jawaban.
3. Kedua jawaban dinilai dengan ukuran yang sama.

Cara ini memakai 1 request `gemini-helium` per pertanyaan, sehingga 30 pertanyaan memerlukan sedikitnya 2 hari. Yang dibandingkan hanya kemampuan menulis dari bukti, bukan kemampuan mencari bukti.

## 22. Perkiraan pemakaian

- Maksimal 8 kredit Tavily per pertanyaan, sehingga 1.000 kredit cukup untuk sekitar **125 pertanyaan per bulan** pada pemakaian maksimum.
- Maksimal 12 panggilan LLM per pertanyaan, sehingga 500 request cukup untuk sekitar **41 pertanyaan per hari** pada pemakaian maksimum.
- Dengan 15 RPM, dua pertanyaan yang diproses bersamaan bisa melewati batas. Diperlukan antrean atau jeda.
- Satu putaran evals memakai paling banyak 240 kredit Tavily dan 360 panggilan LLM, jadi masih di bawah batas harian Gemini.
- Tavily adalah batas tersempit, rata-rata sekitar 4 pertanyaan per hari. Cache diperlukan.

## 23. Tahapan

| Tahap | Hasil | Selesai jika |
|---|---|---|
| **1. Dasar** | `models.py`, `llm.py` | LLM menghasilkan `Answer` yang valid di terminal |
| **2. Tools** | `check_status`, `search_web`, `open_page` | Setiap alat lolos tes dan bisa dijalankan sendiri |
| **3. Agent** | `agent.py`, `validation.py` | Pertanyaan contoh terjawab dengan sumber yang valid |
| **4. Evals** | 30 pertanyaan uji | Skor awal dan pembanding tercatat |
| **5. RAG** | Database, `search_regulations` | Dampaknya terhadap skor Tahap 4 terukur |
| **6. Website** | `api.py`, frontend | Bisa dipakai dari browser desktop dan ponsel |
| **7. Rilis** | Demo dan dokumentasi | Demo publik berjalan dengan batas pemakaian |

## 24. Risiko

| Risiko | Dampak | Penanganan |
|---|---|---|
| LLM salah menafsirkan pasal | Informasi menyesatkan | Tampilkan kutipan, evals, dan catatan |
| Kutipan benar tetapi tidak mendukung kesimpulan | Jawaban tampak lebih kuat dari buktinya | Penilaian manual di evals |
| Putusan pengadilan sulit diakses | Jawaban tidak lengkap | Label `moderate` dan `not_found` |
| Kuota gratis habis atau berubah | Layanan berhenti | Cache, batas pemakaian, `llm.py` mudah diganti |
| Tampilan situs sumber berubah | Alat gagal | Tes berkala dan status `unknown` |
| Cakupan melebar | Rilis tertunda | Kerjakan tahap secara berurutan |

## 25. Keputusan terbuka

- [ ] Topik pertama yang dimasukkan ke database peraturan
- [ ] Apakah penulisan jawaban akhir perlu memakai `gemini-helium`, setelah hasil evals tersedia
- [ ] Ketentuan pengambilan data otomatis dari JDIH BPK
- [ ] Tempat hosting backend dan database
- [ ] Batas pertanyaan per pengunjung

## 26. Rujukan

- [Harga Gemini API](https://ai.google.dev/gemini-api/docs/pricing)
- [Batas pemakaian Gemini API](https://ai.google.dev/gemini-api/docs/rate-limits)
- [Structured output Gemini](https://ai.google.dev/gemini-api/docs/structured-output)
- [Kredit Tavily](https://docs.tavily.com/documentation/api-credits)
- [Google Custom Search JSON API](https://developers.google.com/custom-search/v1/overview)
- [Batas pemakaian Groq](https://console.groq.com/docs/rate-limits)
