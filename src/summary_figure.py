"""Four-panel figure for the summary: angle dependence, forecast, measurement, overlap."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

A, d = np.load("angles.npz"), np.load("conf.npz")
r, y, m, h = d["r"], d["y"], d["m"], d["h"]
size = 246 * 10 / 256
lo, hi = np.percentile(h, [2, 98])
plt.rcParams.update({"font.size": 13})
fig, ax = plt.subplots(1, 4, figsize=(19, 5.1), constrained_layout=True, width_ratios=[1.15, 1, 1, 0.8])
for k, c, n in (
    ("HH", "#eda100", "HH, positive bias"),
    ("CC", "#2a78d6", "CC, positive bias"),
    ("DD", "#d1495b", "DD, negative bias"),
):
    p, low, high = A[k]
    ax[0].errorbar(A["mid"], p, yerr=[p - low, high - p], fmt="o-", c=c, capsize=3, label=n)
ax[0].set(xlabel="angle to the lamellae (degrees)", ylabel="advance probability per frame", ylim=(0, 0.48))
ax[0].set_title("CC and DD: same area, opposite bias")
ax[0].legend(frameon=False, fontsize=11, loc="lower left")
ax[0].spines[["top", "right"]].set_visible(False)
for a, q, title in ((ax[1], r, "HH forecast, frame 38"), (ax[2], y, "HH measured, frame 38")):
    a.imshow(
        h, cmap="gray", origin="lower", extent=[0, size, 0, size], vmin=lo - 0.25 * (hi - lo), vmax=hi + 0.6 * (hi - lo)
    )
    Z = np.full(m.shape, np.nan)
    Z[m] = q
    im = a.imshow(Z, cmap="viridis", origin="lower", extent=[0, size, 0, size], vmin=0, vmax=1)
    a.set(title=title, xlabel="µm", xlim=(0, 8.6), ylim=(1, 9.6))
fig.colorbar(im, ax=ax[2], shrink=0.75, label="probability of switching")
names = ["Our model", "Shifted topography\n(best of 12)", "No topography", "Uniform shrinking"][::-1]
v = [0.54, 0.46, 0.42, 0.39][::-1]  # printed by blind_test.py
ax[3].barh(names, v, color=["#b9b7af"] * 3 + ["#2a78d6"])
for i, q in enumerate(v):
    ax[3].text(q + 0.01, i, f"{q:.2f}", va="center")
ax[3].set(xlim=(0, 0.65), title="HH overlap with measurement")
ax[3].set_xticks([])
ax[3].spines[["top", "right", "bottom"]].set_visible(False)
fig.savefig("HH_summary.png", dpi=90)
