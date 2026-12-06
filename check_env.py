#!/usr/bin/env python3
"""
check_env.py - Verifikasi Kesiapan Lingkungan Laboratorium VVN 2026
Praktikum Voice and Video Network - PTI & TI UNY
Jobsheet 01: Orientasi Laboratorium, Etika, dan Penyiapan Lingkungan
"""

import sys
import os
import shutil
import subprocess
import platform

REQUIRED_COMMANDS = {
    "python3": ("Python 3.9+", ["python3", "--version"]),
    "ffmpeg": ("FFmpeg Multimedia Framework", ["ffmpeg", "-version"]),
    "ffprobe": ("FFprobe Multimedia Stream Analyzer", ["ffprobe", "-version"]),
    "git": ("Git Version Control", ["git", "--version"]),
    "docker": ("Docker Container Engine (Opsional/Sistem Lanjut)", ["docker", "--version"]),
    "wireshark": ("Wireshark / TShark Packet Analyzer", ["tshark", "--version"])
}

def check_command(cmd, desc, run_args):
    path = shutil.which(cmd)
    if not path and cmd == "wireshark":
        path = shutil.which("tshark")
        
    if path:
        try:
            res = subprocess.run(run_args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            ver = res.stdout.splitlines()[0] if res.stdout else "Terpasang"
            print(f"  [V] {desc:<45} : TERPASANG ({path})")
            print(f"      Versi: {ver[:60]}")
            return True
        except Exception as e:
            print(f"  [?] {desc:<45} : DITEMUKAN tapi error eksekusi: {e}")
            return True
    else:
        print(f"  [X] {desc:<45} : BELUM TERPASANG / TIDAK ADA DI PATH")
        return False

def main():
    print("=" * 70)
    print("  DIAGNOSTIK KESIAPAN LINGKUNGAN LAB VOICE & VIDEO NETWORK 2026")
    print("=" * 70)
    print(f"Sistem Operasi : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Node / Host    : {platform.node()}")
    print(f"Python Runtime : {platform.python_version()} ({sys.executable})\n")
    
    print("[1] Memeriksa Perangkat Lunak Inti:")
    results = {}
    for cmd, (desc, args) in REQUIRED_COMMANDS.items():
        results[cmd] = check_command(cmd, desc, args)
        
    print("\n[2] Memeriksa Enkoder FFmpeg Penting:")
    if results.get("ffmpeg"):
        enc_res = subprocess.run(["ffmpeg", "-encoders"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        encoders = enc_res.stdout
        for enc, enc_name in [("libopus", "Opus Audio Encoder"), ("aac", "AAC Audio Encoder"), ("libx264", "H.264/AVC Video Encoder"), ("pcm_mulaw", "G.711u PCM Encoder")]:
            if enc in encoders:
                print(f"  [V] {enc_name:<30} ({enc}) : TERSEDIA")
            else:
                print(f"  [!] {enc_name:<30} ({enc}) : TIDAK DIDUKUNG PADA BUILD INI")
                
    print("\n" + "=" * 70)
    all_core = results["python3"] and results["ffmpeg"] and results["ffprobe"] and results["git"]
    if all_core:
        print("  STATUS KESIAPAN: LINGKUNGAN LABORATORIUM SIAP UNTUK PRAKTIKUM!")
    else:
        print("  STATUS KESIAPAN: PERHATIAN! Beberapa toolchain wajib belum terpasang.")
        print("  Silakan pasang FFmpeg, Python, dan Git sesuai panduan di README.md.")
    print("=" * 70)

if __name__ == "__main__":
    main()
