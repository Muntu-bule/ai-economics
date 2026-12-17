"""Post #18 chart — Experience Is the Prompt.
Left: completed-task gains by seniority (Cui et al., 4,867 developers).
Right: mastery quiz scores with/without AI help (Anthropic RCT, n=52).
Run from the repo root: python3 code/make_chart18.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.6),
                               gridspec_kw={"width_ratios": [1.25, 1]})
cats = ["Junior /\nshort-tenure", "Senior /\nlong-tenure"]
lo, hi = [21, 7], [40, 16]
for i, (l, h) in enumerate(zip(lo, hi)):
    ax1.barh(i, h, color="#dbe4f3", height=0.5)
    ax1.barh(i, l, color="#1d428a", height=0.5)
    ax1.text(h + 1, i, f"+{l}–{h}%", va="center", fontsize=12,
             fontweight="bold", color="#1d428a")
ax1.set_yticks([0, 1])
ax1.set_yticklabels(cats, fontsize=11)
ax1.invert_yaxis()
ax1.set_xlim(0, 52)
ax1.set_xlabel("Completed tasks with Copilot (%)", fontsize=10.5)
ax1.set_title("Juniors gain most output", fontsize=13,
              fontweight="bold", loc="left")
ax1.spines[["top", "right", "left"]].set_visible(False)
ax1.grid(axis="x", alpha=0.15)

bars = ax2.bar(["Coded\nby hand", "With AI\nhelp"], [67, 50],
               color=["#1d428a", "#c9a227"], width=0.55)
for b, v in zip(bars, [67, 50]):
    ax2.text(b.get_x() + b.get_width() / 2, v + 2, f"{v}%",
             ha="center", fontsize=13, fontweight="bold")
ax2.set_ylim(0, 80)
ax2.set_ylabel("Quiz score after the task (%)", fontsize=10.5)
ax2.set_title("…and keep less of the skill", fontsize=13,
              fontweight="bold", loc="left")
ax2.spines[["top", "right"]].set_visible(False)
ax2.grid(axis="y", alpha=0.15)

fig.suptitle("Experience is the prompt. Output rises; formation falls.",
             fontsize=14.5, fontweight="bold", x=0.02, ha="left")
fig.text(0.01, 0.01,
         "Left: Cui et al., 4,867 developers, 3 field experiments "
         "(tasks, not quality).  Right: Anthropic RCT, 52 engineers, "
         "Trio library.", fontsize=8.5, color="#555555")
fig.tight_layout(rect=[0, 0.05, 1, 0.92])
fig.savefig("posts/post-18-experience-is-the-prompt/chart.png", dpi=200)
print("wrote posts/post-18-experience-is-the-prompt/chart.png")
