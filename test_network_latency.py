#!/usr/bin/env python3
"""
test_network_latency.py - Pengujian RTT, Jitter & Packet Loss Sederhana
Praktikum Voice and Video Network - PTI & TI UNY
Jobsheet 01: Orientasi Laboratorium, Etika, dan Penyiapan Lingkungan
"""

import subprocess
import platform
import re
import sys
import statistics

TARGETS = [
    ("Gateway / Local DNS", "1.1.1.1"),
    ("Public DNS (Google)", "8.8.8.8"),
    ("LMS BeSmart UNY", "besmart.uny.ac.id")
]

def ping_target(host, count=10):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    cmd = ["ping", param, str(count), host]
    try:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=25)
        lines = res.stdout.splitlines()
        
        times = []
        for line in lines:
            # Match time=... ms or waktu=... ms
            match = re.search(r"time[=<]([0-9.]+)\s*ms", line, re.IGNORECASE)
            if match:
                times.append(float(match.group(1)))
                
        # Match packet loss
        loss_match = re.search(r"(\d+)% packet loss", res.stdout, re.IGNORECASE)
        loss_pct = float(loss_match.group(1)) if loss_match else 0.0
        
        return {
            "transmitted": count,
            "received": len(times),
            "loss_pct": loss_pct,
            "times": times,
            "min": min(times) if times else 0,
            "avg": statistics.mean(times) if times else 0,
            "max": max(times) if times else 0,
            "jitter": statistics.stdev(times) if len(times) > 1 else 0
        }
    except Exception as e:
        return {"error": str(e)}

def main():
    print("=" * 70)
    print("  UJI METRIK JARINGAN REAL-TIME (RTT, PACKET LOSS, JITTER ESTIMATION)")
    print("  Jobsheet 01 - Praktikum Voice and Video Network 2026")
    print("=" * 70)
    print("Standar Ambang Batas ITU-T G.114 untuk Voice/Video Interaktif:")
    print("  - One-way Latency : < 150 ms (RTT < 300 ms)")
    print("  - Jitter          : < 30 ms")
    print("  - Packet Loss     : < 1%\n")
    
    for name, host in TARGETS:
        print(f"[*] Menguji {name} ({host}) - 10 paket ICMP...")
        res = ping_target(host, count=10)
        if "error" in res:
            print(f"    [X] Gagal menguji {host}: {res['error']}\n")
            continue
            
        print(f"    Paket Diterima : {res['received']}/{res['transmitted']} (Loss: {res['loss_pct']}%)")
        print(f"    RTT Min/Avg/Max: {res['min']:.2f} / {res['avg']:.2f} / {res['max']:.2f} ms")
        print(f"    Jitter (Stdev) : {res['jitter']:.2f} ms")
        
        # Penilaian SLA RTC
        if res['avg'] < 100 and res['loss_pct'] < 1.0 and res['jitter'] < 20:
            status = "SANGAT BAIK (Ideal untuk VoIP & WebRTC)"
        elif res['avg'] < 250 and res['loss_pct'] < 3.0:
            status = "CUKUP (Dapat digunakan dengan adaptasi jitter buffer)"
        else:
            status = "BURUK (Akan terjadi lag atau audio pecah)"
            
        print(f"    Evaluasi Kualitas RTC: {status}\n")

if __name__ == "__main__":
    main()
