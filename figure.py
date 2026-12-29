"""Render the published aggregates with Matplotlib 3.10.8."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
results = json.loads((root / "results.json").read_text())
plt.rcParams.update({
    "svg.fonttype": "none", "svg.hashsalt": "reference",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": "#b5c4ce",
    "axes.labelcolor": "#233950", "text.color": "#162d45",
    "xtick.color": "#364f63", "ytick.color": "#364f63",
    "font.size": 11, "axes.titleweight": "bold",
})
teal, blue, grey = "#00766d", "#3357ac", "#617585"
details = json.loads((root / "diagnostics.json").read_text())

fig, ax = plt.subplots(figsize=(9, 4.6))
ax.plot([0, 100], [0, 100], "--", color=grey, label="Random expectation")
for key, label, colour in [("tree", "Decision tree", blue), ("logistic", "Logistic regression", teal)]:
    rows = details[key]
    ax.plot([0] + [100*r["contacts"]/results["holdout"] for r in rows],
            [0] + [100*r["captured"]/results["subscribers"] for r in rows],
            "o-", ms=4, lw=2, color=colour, label=label)
ax.axvline(20, color=grey, ls=":")
ax.set(xlabel="Share of holdout contacted (%)", ylabel="Subscribers captured (%)")
ax.legend(frameon=False)

fig.suptitle("Cumulative gains across contact budgets", fontsize=16, fontweight="bold")
fig.tight_layout(pad=1.5)
fig.savefig(root / "figure.svg", metadata={"Date": None})
