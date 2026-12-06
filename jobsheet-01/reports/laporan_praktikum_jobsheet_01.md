# Laporan Praktikum Jobsheet 01: Orientasi Laboratorium, Etika, dan Penyiapan Lingkungan

* **Mata Kuliah:** Praktikum Voice and Video Network
* **Nama Mahasiswa:** Bayu Arya
* **Email Akademik:** bayuarya.2024@student.uny.ac.id
* **Repositori GitHub:** [https://github.com/Bayustudent56/voicejob1](https://github.com/Bayustudent56/voicejob1)
* **Sistem Operasi:** Linux Kernel `7.0.0-44-generic` (`x86_64`)

---

## 1. Tujuan Praktikum
1. Memahami alur praktikum, standar bukti teknis, tata tertib, privasi, serta keselamatan kerja di laboratorium *Voice and Video Network*.
2. Memverifikasi kesiapan sistem operasi, antarmuka jaringan, perangkat lunak utama (Python, FFmpeg/FFprobe, Git, Wireshark/TShark), serta ketersediaan codec audio-video.
3. Membangun struktur repositori Git yang terstandar dan menghasilkan media uji sintetis beserta ekstraksi metadata stream-nya.
4. Mendokumentasikan kondisi awal (*baseline*) performa jaringan (RTT, *jitter*, dan *packet loss*) sebelum eksperimen dilakukan.

---

## 2. Langkah Kerja yang Dilakukan
1. **Inisialisasi Repositori & Struktur Folder:** Membuat ruang kerja lokal, menyusun direktori standar (`evidence/`, `configs/`, `captures/`, `reports/`), mengatur berkas `.gitignore` untuk menyaring file media/capture mentah berukuran besar, serta menghubungkan repositori lokal ke GitHub.
2. **Diagnostik Lingkungan (`check_env.py`):** Menjalankan skrip diagnostik untuk memverifikasi versi perangkat lunak inti dan dukungan enkoder multimedia, lalu menyimpan hasilnya pada `jobsheet-01/evidence/env-check.txt`.
3. **Pembuatan Media Uji Sintetis & Metadata:** Menggunakan `ffmpeg` untuk membangkitkan video pola warna (*testsrc* `1280x720`, `30 fps`) dan audio nada sinus `1000 Hz` berdurasi 5 detik (`sample_av.mp4`), kemudian mengekstrak metadata JSON ke `jobsheet-01/evidence/sample_av.json` menggunakan `ffprobe`.
4. **Pengukuran Baseline Jaringan (`test_network_latency.py`):** Mengukur metrik jaringan *real-time* menggunakan 10 paket ICMP terhadap target server DNS publik dan server kampus, lalu menyimpannya pada `jobsheet-01/evidence/network-baseline.txt`.
5. **Pengarsipan Bukti:** Melakukan `git add`, `git commit`, dan `git push` untuk mengunggah seluruh log bukti ke branch `main`.

---

## 3. Lembar Pengamatan (Bagian J)

| Komponen | Versi / Spesifikasi | Status | Catatan |
| :--- | :--- | :--- | :--- |
| **OS dan Kernel** | Linux `7.0.0-44-generic` (`x86_64`) | Siap | Host: `ubuntu-bayu-VivoBook-ASUSLaptop-X415DAP-M415DA` |
| **Python Runtime** | Python `3.14.4` (`/usr/bin/python3`) | Terpasang | Memenuhi syarat minimum Python 3.9+ |
| **FFmpeg / FFprobe** | `8.0.1-3ubuntu2` | Terpasang | Mendukung enkoder `libopus`, `aac`, `libx264`, dan `pcm_mulaw` |
| **Wireshark / TShark** | TShark `4.6.4` (`/usr/bin/wireshark`) | Terpasang | Hak akses *packet capture* berjalan normal |
| **Git Version Control** | `2.53.0` (`/usr/bin/git`) | Terpasang | Terhubung ke `github.com/Bayustudent56/voicejob1.git` |
| **Docker (Opsional)** | Belum terpasang | Opsional | Tidak dibutuhkan pada Jobsheet 01 |
| **Media Uji Sintetis** | H.264 (`1280x720`, 30 fps) + AAC (`44100 Hz`, mono) | Valid | Durasi 5 detik (`120 KiB`, bitrate total `199.4 kbits/s`) |
| **Baseline Jaringan** | `1.1.1.1` (RTT `21.89 ms`, Jitter `9.22 ms`, Loss `0%`)<br>`8.8.8.8` (RTT `20.51 ms`, Jitter `15.96 ms`, Loss `0%`)<br>`besmart.uny.ac.id` (Loss `100%`) | Sangat Baik | Memenuhi standar ITU-T G.114 (RTT < 300 ms, Jitter < 30 ms). Target `besmart.uny.ac.id` memblokir paket ICMP (*firewall*). |

---

## 4. Jawaban Pertanyaan Analisis (Bagian K)

1. **Mengapa versi perangkat lunak dan parameter command harus dicatat?**
   Pencatatan versi perangkat lunak dan parameter perintah secara spesifik menjamin **reproduksibilitas** (*reproducibility*) eksperimen. Perbedaan versi tool (misalnya FFmpeg atau TShark) maupun perubahan kecil pada parameter encoding (seperti *bitrate*, resolusi, atau profil codec) dapat menghasilkan perilaku jaringan, ukuran paket, dan kualitas media yang berbeda. Selain itu, catatan ini mempermudah proses *debugging* apabila terjadi ketidaksesuaian hasil antaranggota kelompok.

2. **Risiko privasi apa yang mungkin muncul pada packet capture, log signaling, dan rekaman?**
   * **Packet Capture (`.pcap`):** Dapat mengekspos alamat IP asli perangkat/jaringan rumah, informasi topologi lokal, hingga muatan (*payload*) media atau data sesi yang tidak terenkripsi.
   * **Log Signaling:** Dapat memuat informasi identitas pengguna (seperti username, SIP URI, alamat email), token autentikasi, serta kandidat alamat jaringan (ICE candidates) yang berisiko disalahgunakan jika diunggah ke repositori publik.
   * **Rekaman Audio/Video:** Berisiko melanggar privasi individu apabila menangkap wajah, suara, atau percakapan tanpa persetujuan eksplisit. Oleh karena itu, praktikum ini menggunakan media sintetis (`testsrc` dan `sine`).

3. **Bagaimana membedakan bukti yang dapat direproduksi dengan screenshot dekoratif?**
   Bukti yang **dapat direproduksi** menyertakan konteks teknis yang utuh dan dapat diverifikasi ulang oleh orang lain—seperti perintah lengkap yang dijalankan, keluaran log teks mentah (`.txt` atau `.json`), versi perangkat lunak, dan kode sumber/skrip yang digunakan. Sebaliknya, **screenshot dekoratif** hanya menampilkan potongan gambar antarmuka tanpa menyertakan perintah pemicu, parameter konfigurasi, maupun log keluaran yang bisa diaudit ulang.

4. **Apa keterbatasan lingkungan perangkat Anda untuk praktikum codec, SFU, atau container?**
   Saat ini mesin *container* (**Docker**) belum terpasang pada lingkungan Linux yang digunakan, sehingga apabila pada pertemuan lanjutan dibutuhkan simulasi *Selective Forwarding Unit* (SFU) atau layanan server terisolasi berbasis kontainer, diperlukan instalasi Docker Engine terlebih dahulu. Selain itu, pengujian jaringan masih bergantung pada koneksi internet luar (`1.1.1.1` / `8.8.8.8`) karena server kampus (`besmart.uny.ac.id`) memblokir permintaan ICMP (*ping*).

---

## 5. Refleksi dan Cleanup (Bagian P)

| Pernyataan | Jawaban Singkat |
| :--- | :--- |
| **Akar masalah / keterbatasan utama yang ditemukan** | Paket ICMP menuju `besmart.uny.ac.id` mengalami 100% *loss* akibat kebijakan *firewall* server yang memblokir *ping*, serta Docker belum terpasang untuk kebutuhan kontainerisasi lanjutan. |
| **Perubahan minimum yang paling berpengaruh** | Penggunaan skrip otomatisasi (`check_env.py` dan `test_network_latency.py`) yang diarahkan dengan `tee` ke folder `evidence/`, serta penerapan `.gitignore` untuk mencegah file `.mp4`/`.pcap` terunggah ke GitHub. |
| **Risiko etika/privasi dan kontrol yang diterapkan** | Risiko kebocoran rekaman wajah/suara dan data jaringan dikendalikan dengan membangkitkan media sintetis via FFmpeg (`lavfi`) dan menonaktifkan pelacakan file media mentah pada Git. |
| **Bukti bahwa layanan/interface telah dipulihkan** | Proses encoding FFmpeg dan pengiriman paket ICMP telah selesai secara bersih tanpa proses latar belakang (*background process*) yang menggantung, dan repositori Git berada dalam kondisi *clean working tree*. |
| **Hal yang perlu dipelajari sebelum pertemuan berikutnya** | Mempelajari dasar struktur paket RTP/RTCP, arsitektur protokol WebRTC (*signaling*, ICE/STUN/TURN), serta filter dasar pembacaan paket pada Wireshark/TShark. |

---

## 6. Kesimpulan
Lingkungan kerja berbasis Linux pada perangkat praktikum telah terverifikasi **siap 100%** untuk mendukung seluruh rangkaian praktikum *Voice and Video Network*. Seluruh perangkat lunak inti beserta dukungan enkoder audio-video (`libopus`, `aac`, `libx264`, `pcm_mulaw`) tersedia dengan baik. Validasi menggunakan media sintetis berhasil dijalankan tanpa risiko pelanggaran privasi, dan kondisi *baseline* jaringan menunjukkan performa yang sangat baik (RTT rata-rata `~20–21 ms`, *jitter* `< 16 ms`, *packet loss* `0%`) sesuai standar kualitas interaktif ITU-T G.114.