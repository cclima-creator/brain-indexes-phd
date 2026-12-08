# -*- coding: utf-8 -*-
"""Schematic IEI figure for the time-bin choice (simulated, broadband-like). python make_iei_figure.py"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm
from sklearn.mixture import GaussianMixture

OUT = Path(__file__).parent / "figures" / "fig5_iei_time_bin.png"
INK, INK2 = "#191919", "#666666"
INTRA, INTER, DATA = "#257de0", "#f47230", "#9aa4b0"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": INK2, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "savefig.dpi": 200, "savefig.bbox": "tight"})

rng = np.random.default_rng(3)
# log10(IEI in ms): short intervals within avalanches, long intervals between avalanches
logiei = np.r_[rng.normal(0.25, 0.28, 60000), rng.normal(1.45, 0.45, 25000)]
gm = GaussianMixture(2, random_state=0).fit(logiei[:, None])
o = np.argsort(gm.means_.ravel())
mu, sd, w = gm.means_.ravel()[o], np.sqrt(gm.covariances_.ravel()[o]), gm.weights_[o]

x = np.linspace(-1, 4, 1000)
c1, c2 = w[0] * norm.pdf(x, mu[0], sd[0]), w[1] * norm.pdf(x, mu[1], sd[1])
cross = x[(x > mu[0]) & (x < mu[1])][np.argmin(np.abs((c1 - c2)[(x > mu[0]) & (x < mu[1])]))]
iei = 10 ** logiei
mean_all = iei.mean()                      # approach 1: mean of all IEIs (Beggs & Plenz 2003)
mean_intra = iei[logiei < cross].mean()    # approach 2: mean of the intervals below the crossing point
D = np.sqrt(2) * abs(mu[1] - mu[0]) / np.sqrt(sd[0] ** 2 + sd[1] ** 2)   # Ashman's D

fig, ax = plt.subplots(figsize=(10, 5.2))
h, e = np.histogram(logiei, bins=np.arange(-1, 4.01, 0.05), density=True)
ax.plot((e[:-1] + e[1:]) / 2, h, color=DATA, lw=1.6, label="IEI distribution")
ax.fill_between(x, c1, color=INTRA, alpha=.25, lw=0); ax.plot(x, c1, color=INTRA, lw=2)
ax.fill_between(x, c2, color=INTER, alpha=.25, lw=0); ax.plot(x, c2, color=INTER, lw=2)
ax.plot(x, c1 + c2, color=INK, lw=1, ls=":")

top = h.max()
ax.annotate("short intervals:\nevents of the\nsame avalanche\n(intra-avalanche)", xy=(mu[0] - 0.33, w[0] * norm.pdf(mu[0] - 0.33, mu[0], sd[0])),
            xytext=(-0.97, top * 1.1), color=INTRA, fontsize=10, weight="bold",
            arrowprops=dict(arrowstyle="-|>", color=INTRA, lw=1.5))
ax.annotate("long intervals:\nsilences between\navalanches\n(inter-avalanche)", xy=(mu[1] + 0.3, c2.max() * 0.7),
            xytext=(2.5, top * 0.62), color=INTER, fontsize=10, weight="bold",
            arrowprops=dict(arrowstyle="-|>", color=INTER, lw=1.5))

ax.axvline(np.log10(mean_intra), color=INTRA, lw=1.8, ymax=0.97)
ax.axvline(cross, color=INK2, ls=":", lw=1.8, ymax=0.83)
ax.axvline(np.log10(mean_all), color=INK, ls="--", lw=1.6, ymax=0.69)
ax.text(np.log10(mean_intra) + 0.04, top * 1.62, f"② Δt = mean of the intervals below threshold ≈ {mean_intra:.1f} ms",
        va="top", fontsize=9.5, color=INTRA, weight="bold")
ax.text(cross + 0.04, top * 1.39, f"threshold = crossing of the two Gaussians ≈ {10 ** cross:.0f} ms\n"
        f"accepted if Ashman's D ≥ 2 (here D = {D:.1f})", va="top", fontsize=9.5, color=INK2)
ax.text(np.log10(mean_all) + 0.04, top * 1.16, f"① Δt = mean IEI of all events ≈ {mean_all:.0f} ms\n(Beggs & Plenz 2003)",
        va="top", fontsize=9.5, color=INK)
ax.set_xlim(-1, 4); ax.set_ylim(0, top * 1.68)
ax.set_xticks(range(-1, 5), ["$10^{-1}$", "$10^{0}$", "$10^{1}$", "$10^{2}$", "$10^{3}$", "$10^{4}$"])
ax.set_xlabel("inter-event interval, IEI (ms, log scale)"); ax.set_ylabel("density / decade")
ax.set_title("Choosing the time bin Δt from the inter-event intervals", loc="left", fontsize=12.5,
             weight="bold", color=INK)
fig.text(0.01, -0.02, "③ suggested: repeat the analysis over a set of Δt (e.g. ②, ①, 4, 8, 20 ms) and keep only "
         "conclusions that hold across them.", fontsize=9.5, color=INK)
fig.text(0.99, -0.06, "schematic - simulated intervals, two-Gaussian fit on log10(IEI)", ha="right",
         fontsize=8, color="#c8361f", style="italic")
fig.savefig(OUT)
print(OUT, mean_intra, mean_all, 10 ** cross)
