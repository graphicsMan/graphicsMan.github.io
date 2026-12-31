#!/usr/bin/env python3
"""Speedup chart for the dispenso 2.0 post: parallel_for over 1M elements (simple_for), Linux.

Data: dispenso's published 1.8 benchmark run (docs/benchmark_results/linux_x64.json in the
dispenso repository, suite simple_for, 1M elements), median time per call in microseconds.
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

THREADS = [1, 2, 4, 8, 32, 56, 112]
SERIAL_US = 501.1
TIMES_US = {  # name: (times, colour, line width)
    "dispenso": ([474.6, 249.2, 128.2, 58.5, 20.0, 21.1, 22.2], "#338ced", 2.8),
    "OpenMP": ([503.9, 277.9, 136.7, 69.7, 43.8, 40.7, 50.9], "#e76624", 2.0),
    "TBB": ([698.0, 419.4, 271.3, 186.5, 87.9, 83.8, 96.7], "#00a888", 2.0),
    "Taskflow": ([502.5, 272.0, 160.0, 126.5, 230.6, 356.9, 1101.0], "#d28e05", 2.0),
}
SURFACE, TEXT, TEXT2, GRID = "#181818", "#e6e6e6", "#9c9c9c", "#2c2c2c"

plt.rcParams.update({"font.family": "Inter", "font.size": 13})
fig, ax = plt.subplots(figsize=(10, 5.8), dpi=200)
fig.patch.set_facecolor(SURFACE)
ax.set_facecolor(SURFACE)

ax.axhline(1, color=TEXT2, lw=1.2, ls=(0, (4, 4)), zorder=1)
ax.text(84, 1.5, "serial (1x)", color=TEXT2, va="bottom", fontsize=12)
for name, (times, color, lw) in TIMES_US.items():
    speedup = [SERIAL_US / t for t in times]
    ax.plot(THREADS, speedup, color=color, lw=lw, marker="o", ms=6.5, zorder=3,
            markeredgecolor=SURFACE, markeredgewidth=1.5)
    end = speedup[-1]
    ax.text(116, end + (0.4 if name == "Taskflow" else 0.0), f"{name}  {end:.1f}x",
            color=TEXT, va="center", fontsize=13, fontweight=600 if name == "dispenso" else 400)

peak = SERIAL_US / 20.0
ax.annotate(f"{peak:.0f}x at 32 threads", xy=(32, peak), xytext=(40, peak + 2.6), color=TEXT,
            fontsize=12, arrowprops=dict(arrowstyle="-", color=TEXT2, lw=1))

ax.set_xlim(0, 112)
ax.set_ylim(0, 30)
ax.set_xticks([1, 8, 16, 32, 56, 84, 112])
ax.set_xlabel("Threads", color=TEXT2)
ax.set_ylabel("Speedup over a serial loop", color=TEXT2)
ax.tick_params(colors=TEXT2, length=0)
ax.grid(axis="y", color=GRID, lw=1)
for s in ax.spines.values():
    s.set_visible(False)
fig.text(0.075, 0.95, "parallel_for over 1M elements", color=TEXT, fontsize=17, fontweight=600)
fig.text(0.075, 0.905, "Higher is better.  Linux, Intel Xeon Platinum 8173M (112 threads), "
         "dispenso 1.8 benchmark run", color=TEXT2, fontsize=12)
fig.subplots_adjust(left=0.075, right=0.83, top=0.85, bottom=0.11)
fig.savefig("assets/images/dispenso-2.0-simple-for.png", facecolor=SURFACE)
