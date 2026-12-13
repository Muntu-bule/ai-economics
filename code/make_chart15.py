"""Post #15 chart — What the Big Five Missed #3: The Security Bill.
Two panels: (top) Anthropic Economic Index observed exposure for seven
occupations, Information Security Analysts highlighted;
(bottom) post-quantum migration deadlines.
Run from the repo root: python3 code/make_chart15.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/cyber_exposure.csv").sort_values("observed_exposure")
print(df.to_string(index=False))

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7.2),
                               gridspec_kw={"height_ratios": [3, 1.15]})

colors = ["#d48806" if t == "Information Security Analysts" else "#0b3d91"
          for t in df["title"]]
bars = ax1.barh(df["title"], df["observed_exposure"], color=colors, height=0.62)
for bar, v in zip(bars, df["observed_exposure"]):
    ax1.annotate(f"{v:.2f}", (v, bar.get_y() + bar.get_height() / 2),
                 textcoords="offset points", xytext=(6, 0), va="center",
                 fontsize=10, fontweight="bold",
                 color="#8a5a00" if v == 0.4859 else "#0b3d91")
ax1.set_xlim(0, 0.85)
ax1.set_xlabel("Anthropic Economic Index — observed exposure (0–1)", fontsize=10)
ax1.set_title("The junior security analyst is already mid-exposure\n"
              "Information Security Analysts 0.49 — below customer service, above accountants",
              fontsize=13.5, fontweight="bold", loc="left", pad=12)
ax1.spines[["top", "right"]].set_visible(False)
ax1.grid(axis="x", linestyle=":", alpha=0.5)
ax1.tick_params(axis="y", labelsize=10.5)

events = [
    (2024.6, "Aug 2024\nNIST PQC\nstandards"),
    (2026.5, "Jun 2026\nWhite House\ndeadline set"),
    (2026.8, "Oct 2026\nGAO: 0 of 24\nfunding identified"),
    (2030.0, "2030\nRSA/ECC\ndeprecated"),
    (2030.99, "31 Dec 2030\nFederal PQC\ndeadline"),
    (2035.0, "2035\nRSA/ECC\ndisallowed"),
]
ax2.set_xlim(2024, 2036)
ax2.set_ylim(0, 1)
ax2.axhline(0.45, color="#0b3d91", linewidth=2)
for i, (x, label) in enumerate(events):
    ax2.plot([x], [0.45], marker="o", color="#d48806", markersize=8, zorder=3)
    y = 0.92 if i % 2 == 0 else 0.08
    va = "top" if i % 2 == 0 else "bottom"
    ax2.annotate(label, (x, 0.45), xytext=(x, y), ha="center", va=va,
                 fontsize=8.5, color="#333333",
                 arrowprops={"arrowstyle": "-", "color": "#999999", "lw": 0.8})
ax2.set_yticks([])
ax2.set_title("The cryptographic migration has dates on it",
              fontsize=12, fontweight="bold", loc="left", pad=8)
ax2.spines[["top", "right", "left"]].set_visible(False)
ax2.grid(axis="x", linestyle=":", alpha=0.5)

fig.text(0.01, -0.01,
         "Sources: Anthropic Economic Index observed exposure by occupation (CC-BY); "
         "NIST post-quantum standards (Aug 2024); White House executive order (Jun 2026); GAO (Oct 2026). "
         "Descriptive, not causal. Chart: What the Big Five Missed #3",
         fontsize=7.5, color="#666666")
plt.tight_layout()
out = "posts/post-15-what-the-big-five-missed-3-cybersecurity/chart.png"
plt.savefig(out, dpi=200, bbox_inches="tight")
print("chart saved:", out)
