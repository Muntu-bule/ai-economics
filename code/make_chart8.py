"""Post #8 chart — DRAFT, pending Mo's angle approval.
Regenerates byte-identically from data/statcan/wage_series.csv:
annual mean average weekly earnings (nominal, CAD) for
NAICS 52 finance & insurance vs NAICS 54 professional services.
2026 is Jan–Jul only (7 months in the CSV) and is labelled YTD.
Run from ~/workspace/rbc-ai-wages: python3 make_chart8.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/statcan/wage_series.csv", parse_dates=["date"])
df["year"] = df["date"].dt.year
annual = df.groupby("year")[["finance_insurance_52", "prof_services_54"]].mean()
counts = df.groupby("year").size()
print(annual.round(1).to_string())
print("months per year:", counts.to_dict())
for col in ["finance_insurance_52", "prof_services_54"]:
    g = (annual.loc[2025, col] / annual.loc[2021, col] - 1) * 100
    print(f"{col}: 2021 ${annual.loc[2021, col]:.0f} -> 2025 ${annual.loc[2025, col]:.0f} "
          f"({g:+.1f}%), gap 2021 ${annual.loc[2021, 'finance_insurance_52'] - annual.loc[2021, 'prof_services_54']:.0f} "
          f"-> 2025 ${annual.loc[2025, 'finance_insurance_52'] - annual.loc[2025, 'prof_services_54']:.0f}")

years = list(annual.index)
fin = annual["finance_insurance_52"].values
prof = annual["prof_services_54"].values

fig, ax = plt.subplots(figsize=(10, 5.2))
ax.plot(years, fin, marker="o", color="#0b3d91", linewidth=2.5,
        label="Finance & insurance (NAICS 52)")
ax.plot(years, prof, marker="s", color="#d48806", linewidth=2.5, linestyle="--",
        label="Professional services (NAICS 54) — control")
for x, y in zip(years, fin):
    ax.annotate(f"${y:,.0f}", (x, y), textcoords="offset points",
                xytext=(0, -18), ha="center", fontsize=9, color="#0b3d91")
for x, y in zip(years, prof):
    ax.annotate(f"${y:,.0f}", (x, y), textcoords="offset points",
                xytext=(0, 8), ha="center", fontsize=9, color="#8a5a00")
ax.set_xticks(years)
ax.set_xticklabels(["2021", "2022", "2023", "2024", "2025", "2026*"])
ax.set_ylabel("Average weekly earnings, annual mean (CAD, nominal)", fontsize=10)
ax.set_title("Finance pay grew slower than professional services\n"
             "through the copilot era — CAD 1,479 to 1,762 (+19.1%) vs CAD 1,535 to 1,872 (+22.0%)",
             fontsize=13.5, fontweight="bold", loc="left", pad=12)
ax.legend(loc="upper left", fontsize=10, frameon=False)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", linestyle=":", alpha=0.5)
ax.set_ylim(1400, 2000)
fig.text(0.01, -0.01,
         "Sources: Statistics Canada, average weekly earnings by industry (Table 14-10-0203-01), "
         "annual means computed from monthly series Jan 2021–Jul 2026. *2026 is Jan–Jul only. "
         "Nominal dollars, industry level — descriptive, not causal. Chart: What the Big Five Missed #2",
         fontsize=7.5, color="#666666")
plt.tight_layout()
plt.savefig("linkedin-post-08-chart.png", dpi=200, bbox_inches="tight")
print("chart saved: linkedin-post-08-chart.png")
