import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
axes[0].bar(["Mar 2026", "Sep 2026"], [17, 40], color=["#9db8d2", "#1d428a"])
axes[0].set_title("PRs started with an agent (%)"); axes[0].set_ylim(0, 50)
for i, v in enumerate([17, 40]): axes[0].text(i, v + 1, f"{v}%+" if v == 40 else f"{v}%", ha="center")
axes[1].bar(["Agent PRs\nFeb", "Agent PRs\nSep", "No detected agent"], [83, 90, 86], color=["#9db8d2", "#1d428a", "#c9c9c9"])
axes[1].set_title("Merged within two weeks (%)"); axes[1].set_ylim(0, 100)
for i, v in enumerate([83, 90, 86]): axes[1].text(i, v + 1.5, f"{v}%", ha="center")
fig.suptitle("Agents do more first drafts — platform-wide, detected agents only (GitHub Octoverse 2026)", fontsize=10)
fig.tight_layout(); fig.savefig("posts/copilot-cannot-learn/chart.png", dpi=200)
print("wrote posts/copilot-cannot-learn/chart.png")
