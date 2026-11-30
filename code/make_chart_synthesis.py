"""Synthesis chart — AEI public launch, "Eight Occupations, One Pattern".

Rebuilt 2026-11-30 to account for the five occupations added to the
public repo that day (Posts #7, #11, #12, #13). Reads
data/synthesis_eight_occupations.csv and asserts every figure matches
its Task Watch source CSV before drawing anything. Three occupations
are scored (Posts #2, #4, #5); five are draft scores pending a blind
validation pass and are drawn hatched and labelled "(draft)".
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

summary = pd.read_csv("data/synthesis_eight_occupations.csv")
assert len(summary) == 8, "expected eight occupations"
for _, row in summary.iterrows():
    df = pd.read_csv(row["source_csv"])
    hours = df["hours_per_day"].sum()
    pct = round(100 * (df["hours_per_day"] * df["agent_autonomy_2030"]).sum() / hours, 2)
    assert abs(pct - row["agent_executable_pct"]) < 0.01, row["occupation"]
summary = summary.sort_values("agent_executable_pct", ascending=False).reset_index(drop=True)
print(summary.to_string(index=False))
print("verified: figures match the Task Watch CSVs")

agent = summary["agent_executable_pct"]
human = summary["human_core_pct"]
is_draft = summary["status"] == "draft"

fig, ax = plt.subplots(figsize=(11, 6.4))
y = range(len(summary))
for i in y:
    hatch = "///" if is_draft[i] else None
    ax.barh(i, agent[i], color="#1d428a", height=0.55, hatch=hatch,
            label="Agent-executable by 2030" if i == 0 else None)
    ax.barh(i, human[i], left=agent[i], color="#b03a2e", height=0.55, hatch=hatch,
            label="Human-core that remains" if i == 0 else None)
ax.set_yticks(list(y))
ax.set_yticklabels(
    [f"{o} ({p}){' (draft)' if s == 'draft' else ''} — {h}" for o, p, s, h in
     zip(summary["occupation"], summary["post"], summary["status"], summary["human_core_label"])],
    fontsize=10)
ax.invert_yaxis()
ax.set_xlim(0, 112)
ax.set_xlabel("Share of the occupation's task hours (%) — Agentic Exposure Index",
              fontsize=9.5)
ax.set_title("The Agentic Exposure Index — the public launch\n"
             "Eight junior occupations, one pattern — 55% to 72% agent-executable by 2030",
             fontsize=13, fontweight="bold", loc="left", pad=12)
for i, (a, h) in enumerate(zip(agent, human)):
    ax.text(a / 2, i, f"{a:.1f}%", ha="center", va="center",
            fontsize=10, color="white", fontweight="bold")
    ax.text(a + h / 2, i, f"{h:.1f}%", ha="center", va="center",
            fontsize=9.5, color="white")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="x", linestyle=":", alpha=0.5)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.09), ncol=2, fontsize=9, frameon=False)
fig.text(0.01, -0.01,
         "Method: hours-weighted agent-autonomy scores from the Task Watch CSVs. "
         "Three occupations scored; five (hatched) are draft scores pending a blind validation pass.",
         fontsize=7.5, color="#666666")
plt.tight_layout()
plt.savefig("linkedin-synthesis-chart.png", dpi=200, bbox_inches="tight")
print("chart saved: linkedin-synthesis-chart.png")
