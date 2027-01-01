"""Recreate the README figure with Python and Matplotlib."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np

root = Path(__file__).resolve().parent
blue, orange = "#2466a8", "#d45b16"
plt.rcParams.update(
    {
        "font.size": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#8996a0",
        "axes.titlepad": 13,
        "axes.titleweight": "semibold",
        "axes.axisbelow": True,
        "grid.color": "#dbe2ea",
        "axes.labelpad": 8,
    }
)

import tempfile
from main import snapshot, compare

with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    for name in ("policy.ini", "old.txt", "stable.txt"):
        (folder / name).write_text("v1")
    initial = snapshot(folder)

    def count():
        events = list(compare(initial, snapshot(folder)))
        return [
            sum(k == event for k, _ in events)
            for event in ("modified", "deleted", "added")
        ]

    values = [count()]
    (folder / "policy.ini").write_text("v2")
    values.append(count())
    (folder / "old.txt").unlink()
    values.append(count())
    (folder / "report.csv").touch()
    values.append(count())
fig, ax = plt.subplots(figsize=(9, 4), layout="constrained")
bottom = np.zeros(4)
for label, series, color in zip(
    ["Modified", "Deleted", "Added"], np.array(values).T, [blue, orange, "#219280"]
):
    ax.bar(
        ["Baseline", "Edit policy.ini", "Delete old.txt", "Add report.csv"],
        series,
        bottom=bottom,
        color=color,
        width=0.55,
        label=label,
    )
    bottom += series
ax.set(
    ylabel="Files differing from baseline",
    title="SHA-256 folder comparison after each operation",
    ylim=(0, 3.4),
)
ax.legend(frameon=False, loc="upper left")
ax.yaxis.set_major_locator(MaxNLocator(integer=True))
ax.grid(axis="y")

fig.savefig(root / "preview.jpg", dpi=180, pil_kwargs={"quality": 95, "subsampling": 0})
