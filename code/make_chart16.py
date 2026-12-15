"""Post #16 chart — The Junior Analyst, Read Against the Indicators.
Two panels: (top) US Financial and Investment Analysts wage growth
2021-2025 by percentile (BLS OEWS, nominal USD);
(bottom) employment 2021-2025.
Run from the repo root: python3 code/make_chart16.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/bls_oews_financial_analysts_2021_2025.csv")
a = df[df["soc_code"] == "13-2051"].set_index("release_year")
print(a[["employment", "median_annual_wage", "pct25"]].to_string())

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7.2),
                               gridspec_kw={"height_ratios": [1.6, 1.4]})

labels = ["10th", "25th\n(entry-level proxy)", "Median", "75th", "90th"]
cols = ["pct10", "pct25", "median_annual_wage", "pct75", "pct90"]
growth = [(a.loc[2025, c] / a.loc[2021, c] - 1) * 100 for c in cols]
colors = ["#d48806" if c == "pct25" else "#0b3d91" for c in cols]
bars = ax1.bar(labels, growth, color=colors, width=0.58)
for bar, v in zip(bars, growth):
    ax1.annotate(f"+{v:.1f}%", (bar.get_x() + bar.get_width() / 2, v),
                 textcoords="offset points", xytext=(0, 5), ha="center",
                 fontsize=11, fontweight="bold",
                 color="#8a5a00" if v == max(growth) else "#0b3d91")
ax1.set_ylim(0, max(growth) * 1.22)
ax1.set_ylabel("Wage growth 2021–2025 (%, nominal USD)", fontsize=10)
ax1.set_title("The 25th percentile jumped first, then matched the median\n"
              "US Financial and Investment Analysts, wage growth by percentile",
              fontsize=13.5, fontweight="bold", loc="left", pad=12)
ax1.spines[["top", "right"]].set_visible(False)
ax1.grid(axis="y", linestyle=":", alpha=0.5)
ax1.tick_params(axis="x", labelsize=10.5)

years = list(a.index)
emp = a["employment"].values / 1000
ax2.bar([str(y) for y in years], emp, color="#0b3d91", width=0.58)
for x, v in zip(range(len(years)), emp):
    ax2.annotate(f"{v:,.0f}k", (x, v), textcoords="offset points",
                 xytext=(0, 5), ha="center", fontsize=10.5,
                 fontweight="bold", color="#0b3d91")
ax2.set_ylim(0, max(emp) * 1.18)
ax2.set_ylabel("Employment (thousands)", fontsize=10)
ax2.set_title("Headcount grew through the copilot era: 291,880 → 361,980 (+24.0%)",
              fontsize=12, fontweight="bold", loc="left", pad=8)
ax2.spines[["top", "right"]].set_visible(False)
ax2.grid(axis="y", linestyle=":", alpha=0.5)

fig.text(0.01, -0.01,
         "Source: BLS Occupational Employment and Wage Statistics, May 2021–May 2025 releases, "
         "Financial and Investment Analysts (SOC 13-2051), nominal USD. Consecutive releases share "
         "two-thirds of survey panels. Descriptive, not causal. Chart: Junior Analyst deep dive",
         fontsize=7.5, color="#666666")
plt.tight_layout()
out = "posts/post-16-junior-analyst-deep-dive/chart.png"
plt.savefig(out, dpi=200, bbox_inches="tight")
print("chart saved:", out)
