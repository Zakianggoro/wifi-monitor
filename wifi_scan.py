#!/usr/bin/env python3
import os
import subprocess
import re

def run_scan(network="10.170.48.0/24"):
    print(f"🔎 Scanning network {network}...\n")
    result = subprocess.check_output(["nmap", "-sn", network], text=True)
    devices = re.findall(r"Nmap scan report for (.+)", result)
    return devices

def show_menu(devices):
    print("📡 Devices found:")
    for i, dev in enumerate(devices, 1):
        print(f"{i}. {dev}")
    choice = input("\nChoose a device number for more info (or Enter to exit): ")
    if choice.isdigit() and 1 <= int(choice) <= len(devices):
        ip = devices[int(choice) - 1]
        show_device_info(ip)

def show_device_info(ip):
    print(f"\nℹ️ Getting detailed info for {ip}...\n")
    os.system(f"nmap -A {ip}")   # -A gives OS, services, traceroute info

if __name__ == "__main__":
    subnet = input("Enter subnet to scan (default 10.170.48.0/24): ") or "10.170.48.0/24"
    devices = run_scan(subnet)
    if devices:
        show_menu(devices)
    else:
        print("⚠️ No devices found.")
