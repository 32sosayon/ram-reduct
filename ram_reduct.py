#!/usr/bin/env python3
"""Safe cross-platform RAM pressure monitor."""
from __future__ import annotations

import argparse
import os
import time
from datetime import datetime

import psutil


def snapshot() -> tuple[psutil._common.svmem, psutil._common.smemory, list[tuple[int, str, float, int]]]:
    memory = psutil.virtual_memory()
    swap = psutil.swap_memory()
    processes = []
    for process in psutil.process_iter(["pid", "name", "memory_info"]):
        try:
            info = process.info
            rss = info["memory_info"].rss
            processes.append((info["pid"], info["name"] or "?", rss / 1024 / 1024, rss))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    processes.sort(key=lambda item: item[3], reverse=True)
    return memory, swap, processes[:8]


def render(memory, swap, processes) -> str:
    used = memory.percent
    swap_used = swap.percent
    pressure = "OK"
    if used >= 90 or swap_used >= 80:
        pressure = "ALERTA"
    elif used >= 80 or swap_used >= 50:
        pressure = "VIGILAR"
    lines = [
        f"[{datetime.now().isoformat(timespec='seconds')}] {pressure}",
        f"RAM: {used:.1f}% usada | disponible: {memory.available / 1024**3:.2f} GB",
        f"Swap: {swap_used:.1f}% usada | CPU: {psutil.cpu_percent(interval=0.2):.1f}%",
        "Procesos principales:",
    ]
    lines.extend(f"  {pid:>6} {name[:30]:30} {mb:>8.0f} MB" for pid, name, mb, _ in processes)
    if pressure == "ALERTA":
        lines.append("Recomendación: cierra una aplicación pesada o detén un modelo local.")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--once", action="store_true", help="mostrar una medición y salir")
    parser.add_argument("--watch", action="store_true", help="medir continuamente")
    parser.add_argument("--interval", type=int, default=15, help="segundos entre mediciones")
    parser.add_argument("--threshold", type=int, default=90, help="umbral informativo de RAM")
    args = parser.parse_args()
    if not args.once and not args.watch:
        args.once = True
    try:
        while True:
            memory, swap, processes = snapshot()
            print(render(memory, swap, processes), flush=True)
            if args.once:
                return
            time.sleep(max(3, args.interval))
    except KeyboardInterrupt:
        print("\nMonitor detenido.")


if __name__ == "__main__":
    main()
