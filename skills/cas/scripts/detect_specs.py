#!/usr/bin/env python3
"""Detect basic PC specs and print JSON. Cross-platform, standard library only.

Usage: python detect_specs.py [--path PATH]
Fields that cannot be detected are set to "unknown" and listed in "missing"
so the agent can ask the user (manual fallback).
"""
import json
import os
import platform
import shutil
import subprocess
import sys


def run(cmd, timeout=15):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, shell=isinstance(cmd, str))
        return out.stdout.strip() if out.returncode == 0 else ""
    except Exception:
        return ""


def ram_gb():
    system = platform.system()
    try:
        if system == "Linux":
            with open("/proc/meminfo") as f:
                for line in f:
                    if line.startswith("MemTotal"):
                        return round(int(line.split()[1]) / 1024 / 1024, 1)
        elif system == "Darwin":
            v = run(["sysctl", "-n", "hw.memsize"])
            if v:
                return round(int(v) / 1024 ** 3, 1)
        elif system == "Windows":
            v = run(["powershell", "-NoProfile", "-Command",
                     "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"])
            if v:
                return round(int(v) / 1024 ** 3, 1)
    except Exception:
        pass
    return None


def cpu_name():
    system = platform.system()
    name = ""
    if system == "Windows":
        name = run(["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_Processor).Name"])
    elif system == "Darwin":
        name = run(["sysctl", "-n", "machdep.cpu.brand_string"])
    else:
        try:
            with open("/proc/cpuinfo") as f:
                for line in f:
                    if line.lower().startswith("model name"):
                        name = line.split(":", 1)[1].strip()
                        break
        except Exception:
            pass
    return (name.splitlines()[0].strip() if name else None) or platform.processor() or None


def gpu_names():
    system = platform.system()
    names = []
    smi = run(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"])
    if smi:
        names += [n.strip() for n in smi.splitlines() if n.strip()]
    if not names:
        if system == "Windows":
            out = run(["powershell", "-NoProfile", "-Command",
                       "(Get-CimInstance Win32_VideoController).Name"])
            names += [n.strip() for n in out.splitlines() if n.strip()]
        elif system == "Darwin":
            out = run("system_profiler SPDisplaysDataType | grep 'Chipset Model'")
            names += [l.split(":", 1)[1].strip() for l in out.splitlines() if ":" in l]
        else:
            out = run("lspci | grep -i -E 'vga|3d|display'")
            names += [l.split(":", 2)[-1].strip() for l in out.splitlines() if l.strip()]
    return names


def tier(ram, cores, gpus):
    if ram is None or cores is None:
        return "unknown"
    dedicated = any(k in " ".join(gpus).lower() for k in ("nvidia", "rtx", "gtx", "radeon rx", "arc "))
    if ram >= 30 and cores >= 8 and dedicated:
        return "high"
    if ram >= 14 and cores >= 6:
        return "mid"
    return "entry"


def main():
    path = "."
    if "--path" in sys.argv:
        path = sys.argv[sys.argv.index("--path") + 1]
    cores = os.cpu_count()
    ram = ram_gb()
    gpus = gpu_names()
    try:
        free_gb = round(shutil.disk_usage(path).free / 1024 ** 3, 1)
    except Exception:
        free_gb = None
    data = {
        "os": f"{platform.system()} {platform.release()}",
        "machine": platform.machine(),
        "cpu": cpu_name(),
        "cpu_cores": cores,
        "ram_gb": ram,
        "gpu": gpus or None,
        "free_disk_gb_at_path": free_gb,
        "path_checked": os.path.abspath(path),
        "python": platform.python_version(),
    }
    data["tier"] = tier(ram, cores, gpus)
    missing = [k for k in ("cpu", "cpu_cores", "ram_gb", "free_disk_gb_at_path") if not data.get(k)]
    if not gpus:
        missing.append("gpu (none detected or unknown, confirm with user)")
    data["missing"] = missing
    data["complete"] = not [m for m in missing if not m.startswith("gpu")]
    for k, v in list(data.items()):
        if v is None:
            data[k] = "unknown"
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
