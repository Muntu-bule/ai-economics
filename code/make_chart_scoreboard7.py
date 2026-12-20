"""Scoreboard #7 chart — Canada vs US AI adoption by sector.
Canada: StatCan Q2 2026 (12 months, produce goods/deliver services).
US: Census BTOS cycle 202625, Nov 30-Dec 13 2026 (2 weeks, any function).
Definitions differ; chart labels say so.
Run from the repo root: python3 code/make_chart_scoreboard7.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sectors = ["All businesses", "Information", "Finance &\ninsurance",
           "Professional\nservices"]
canada = [19.2, 42.3, 40.4, 32.4]
us = [24.7, 48.7, 36.5, 43.2]

x = np.arange(len(sectors))
fig, ax = plt.subplots(figsize=(10, 5.2))
b1 = ax.bar(x - 0.19, canada, width=0.38, color="#c0392b", label="Canada")
b2 = ax.bar(x + 0.19, us, width=0.38, color="#1d428a", label="United States")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1,
                f"{b.get_height():.1f}%", ha="center", fontsize=11,
                fontweight="bold")
ax.set_xticks(x)
ax.set_xticklabels(sectors, fontsize=11)
ax.set_ylim(0, 55)
ax.set_ylabel("Businesses using AI (%)", fontsize=10.5)
ax.set_title("Two speeds. One exception: finance is at parity.",
             fontsize=14, fontweight="bold", loc="left")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", alpha=0.15)
ax.legend(frameon=False, fontsize=11)
fig.text(0.01, 0.01,
         "Canada: StatCan Q2 2026, 12 months, produce goods/deliver "
         "services. US: Census BTOS Nov 2026, 2 weeks, any function. "
         "Definitions differ.", fontsize=8.5, color="#555555")
fig.tight_layout(rect=[0, 0.05, 1, 1])
fig.savefig("posts/scoreboard-07-canada-us-two-speed/chart.png", dpi=200)
print("wrote posts/scoreboard-07-canada-us-two-speed/chart.png")
