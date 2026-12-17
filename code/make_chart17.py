"""Post #17 chart — Verification & Trust.
Stacked bars: agent-executable share by 2030 vs human-core remainder
for the three scored occupations (AEI task maps).
Run from the repo root: python3 code/make_chart17.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# AEI task maps already published in this series (rounded for display):
# Junior Analyst 64.75% (10 tasks), Contact Centre 69.83% (9 tasks),
# Junior Developer 71.88% (10 tasks). Shares of mapped task time,
# not employment. Descriptive, not causal.
labels = ["Junior Analyst", "Contact Centre", "Junior Developer"]
agent = [65, 70, 72]
human = [100 - a for a in agent]

fig, ax = plt.subplots(figsize=(10, 5.6))
y = range(len(labels))
b1 = ax.barh(y, agent, color="#1d428a", height=0.52,
             label="Agent-executable by 2030")
b2 = ax.barh(y, human, left=agent, color="#c9a227", height=0.52,
             label="Human-core remainder")
for i, (a, h) in enumerate(zip(agent, human)):
    ax.text(a / 2, i, f"{a}%", ha="center", va="center",
            fontsize=13, fontweight="bold", color="white")
    ax.text(a + h / 2, i, f"{h}%", ha="center", va="center",
            fontsize=13, fontweight="bold", color="black")
ax.set_yticks(list(y))
ax.set_yticklabels(labels, fontsize=11)
ax.invert_yaxis()
ax.set_xlim(0, 100)
ax.set_xticks([0, 25, 50, 75, 100])
ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
ax.set_xlabel("Share of mapped task time", fontsize=10.5)
ax.set_title("Generation expands. The human core is what remains to check.",
             fontsize=14, fontweight="bold", loc="left", pad=12)
ax.spines[["top", "right", "left"]].set_visible(False)
ax.grid(axis="x", linestyle="-", alpha=0.15)
ax.set_axisbelow(True)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2,
          frameon=False, fontsize=10.5)
fig.text(0.01, 0.01,
         "AEI task maps: 10, 9 and 10 tasks. Task time, not employment. "
         "Descriptive, not causal.",
         fontsize=9, color="#555555")
fig.tight_layout(rect=[0, 0.06, 1, 1])
fig.savefig("posts/post-17-verification-trust/chart.png", dpi=200)
print("wrote posts/post-17-verification-trust/chart.png")
