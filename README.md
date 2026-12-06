# Starter Kit Praktikum 01: Orientasi Laboratorium, Etika, dan Penyiapan Lingkungan
Mata Kuliah: **Praktikum Voice and Video Network (INF60265)**  
Program Studi: **S1 Teknologi Informasi & S1 Pendidikan Teknik Informatika - FT UNY 2026**

---

## 🎯 Tujuan Praktikum
1. Memastikan perangkat kerja mahasiswa telah terpasang toolchain inti multimedia dan jaringan:
   - **FFmpeg & FFprobe**: Enkoder dan inspeksi container/stream audio-video.
   - **Wireshark / TShark**: Analisis dan diseksi paket protokol RTP/RTCP/SIP.
   - **Python 3.9+**: Runtime komputasi, otomasi ekstraksi data, dan observabilitas.
   - **Git**: Manajemen versi dan pelaporan artefak praktikum.
   - **Docker**: Containerization untuk server multimedia (Asterisk, Coturn, Janus).
2. Memahami etika laboratorium jaringan, privasi rekaman media, dan batas otorisasi capture paket data.
3. Mengukur metrik baseline jaringan (*RTT, Jitter, Packet Loss*) terhadap standar ITU-T G.114.

---

## 🚀 Panduan Eksekusi

### 1. Diagnostik Lingkungan Lab
Jalankan skrip diagnostik untuk memverifikasi apakah semua perangkat lunak telah terpasang:
```bash
python3 check_env.py
```

### 2. Pengujian Metrik Jaringan Real-Time
Uji latensi bolak-balik (RTT), fluktuasi kedatangan paket (jitter), dan packet loss:
```bash
python3 test_network_latency.py
```

---

## 📦 Panduan Instalasi Toolchain Tambahan (Bagi yang Belum Lengkap)

* **macOS (Homebrew):**
  ```bash
  brew install ffmpeg wireshark git python
  ```
* **Ubuntu / Debian / WSL2:**
  ```bash
  sudo apt update
  sudo apt install -y ffmpeg tshark git python3 python3-pip
  ```
* **Windows (Chocolatey / Winget):**
  ```powershell
  winget install Gyan.FFmpeg
  winget install WiresharkFoundation.Wireshark
  winget install Git.Git
  ```
