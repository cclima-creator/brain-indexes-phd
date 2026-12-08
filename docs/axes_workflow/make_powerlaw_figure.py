# -*- coding: utf-8 -*-
"""
Schematic figure of the power-law test of Clauset, Shalizi & Newman (2009), on SIMULATED avalanche
sizes, computed with the functions of avalanche_criticality/power_law.py.
python docs/axes_workflow/make_powerlaw_figure.py
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.special import zeta

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from avalanche_criticality.power_law import (compare_distributions, find_xmin, ks_distance, mle_alpha,
                                             sample_power_law)

OUT = Path(__file__).parent / "figures" / "fig6_power_law_clauset.png"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
DATA, FIT, BAD, ACC = "#9aa4b0", "#257de0", "#c8361f", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": INK2, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.linewidth": 0.8,
                     "savefig.dpi": 220, "savefig.bbox": "tight"})
rng = np.random.default_rng(11)

# ---- simulated avalanche sizes: non-power-law body below ~6, power-law tail with exponent 1.6
n_tail, TRUE_A = 2500, 2.0
body = rng.choice(np.arange(1, 6), size=1500, p=[.12, .18, .24, .25, .21]).astype(float)
x = np.r_[body, sample_power_law(n_tail, TRUE_A, 6, None, True, rng)]
# (no upper cut: a cut would itself make the tail deviate from a power law)

xmin, a, se, d_obs, nt = find_xmin(x, True, min_tail=50)

# least-squares line on the log-binned histogram (the method Clauset et al. advise against)
edges = np.unique(np.floor(np.logspace(0, np.log10(x.max() + 1), 26)))
cnt, _ = np.histogram(x, bins=edges)
cen = np.sqrt(edges[:-1] * edges[1:]); pdf = cnt / np.diff(edges) / x.size
ok = pdf > 0
b_ls = np.polyfit(np.log10(cen[ok]), np.log10(pdf[ok]), 1)

# D for every candidate xmin
cands = np.unique(x)[:-50]
cands = cands[cands <= 80]
Ds = np.array([ks_distance(x, mle_alpha(x, c)[0], c) for c in cands])

# semiparametric bootstrap: keep every D (power_law.gof_pvalue returns only p)
N_BOOT = 300
body_obs = x[x < xmin]; p_tail = np.mean(x >= xmin); d_sim = []
for _ in range(N_BOOT):
    k = rng.binomial(x.size, p_tail)
    s = np.r_[rng.choice(body_obs, x.size - k), sample_power_law(k, a, xmin, None, True, rng)]
    d_sim.append(find_xmin(s, True, min_tail=50)[3])
d_sim = np.array(d_sim); p_gof = np.mean(d_sim >= d_obs)

lr = compare_distributions(x, xmin, True)

# ================================================================== figure
fig, axs = plt.subplots(2, 3, figsize=(15, 8.6))
(A, B, C), (D, E, F) = axs


def letter(ax, s, title):
    ax.set_title(f"{s}   {title}", loc="left", fontsize=11, weight="bold", color=INK, pad=10)


# A - model and MLE
A.axvspan(edges[0] * 0.8, xmin, color="#f2f2f2", lw=0)
A.loglog(cen[ok], pdf[ok], "o", ms=5, color=DATA, mec="white", mew=0.6, label="data (log bins)")
xx = np.logspace(np.log10(xmin), np.log10(x.max()), 50)
A.loglog(xx, p_tail * xx ** -a / zeta(a, xmin), color=FIT, lw=2.2, label=f"MLE fit, α̂ = {a:.2f} ± {se:.2f}")
xl = np.logspace(0, np.log10(x.max()), 50)
A.loglog(xl, 10 ** np.polyval(b_ls, np.log10(xl)), color=BAD, lw=1.4, ls="--",
         label=f"least squares on log-log, α = {-b_ls[0]:.2f}")
A.axvline(xmin, color=INK2, lw=1, ls=":")
A.text(xmin * 1.15, pdf[ok].min() * 0.3, f"x_min = {xmin:.0f}", color=INK2, fontsize=9)
A.text(1.15, pdf[ok].min() * 30, "x < x_min:\nnot modelled", color=INK2, fontsize=8.5)
A.set_xlabel("avalanche size S"); A.set_ylabel("P(S)")
A.legend(frameon=False, fontsize=8.3, loc="upper right")
A.set_xlim(edges[0] * 0.8, x.max() * 1.5)
letter(A, "A", "Model and maximum-likelihood exponent")

# B - choice of xmin
B.plot(cands, Ds, color=INK, lw=1.4, marker="o", ms=3)
i = np.argmin(Ds)
B.plot(cands[i], Ds[i], "o", ms=10, mfc="none", mec=ACC, mew=2)
B.annotate(f"chosen x_min = {cands[i]:.0f}\n(minimum D)", xy=(cands[i], Ds[i]), xytext=(cands[i] * 3, Ds.max() * 0.6),
           color=ACC, fontsize=9, arrowprops=dict(arrowstyle="-|>", color=ACC, lw=1.2))
B.set_xscale("log"); B.set_xlabel("candidate x_min"); B.set_ylabel("KS distance D")
B.grid(axis="y", color=GRID); B.set_axisbelow(True)
letter(B, "B", "x_min that minimises the KS distance")

# C - KS distance on the CDF
t = np.sort(x[x >= xmin]); u = np.unique(t)
emp = 1 - np.searchsorted(t, u, side="right") / t.size + 1 / t.size * 0
mod = zeta(a, u + 1) / zeta(a, xmin)                     # P(X > u) of the model
emp_ccdf = 1 - np.searchsorted(t, u, side="right") / t.size
C.step(u, emp_ccdf, where="post", color=DATA, lw=2, label="data")
C.plot(u, mod, color=FIT, lw=1.8, label="fitted power law")
j = np.argmax(np.abs(emp_ccdf - mod))
C.annotate("", xy=(u[j], emp_ccdf[j]), xytext=(u[j], mod[j]),
           arrowprops=dict(arrowstyle="<->", color=ACC, lw=1.6))
C.text(u[j] * 1.25, np.sqrt(emp_ccdf[j] * mod[j]), f"D = max |data − model|\n   = {d_obs:.3f}", color=ACC, fontsize=9)
C.set_xscale("log"); C.set_yscale("log"); C.set_xlabel("avalanche size S (S ≥ x_min)"); C.set_ylabel("P(X > S)")
C.legend(frameon=False, fontsize=8.5, loc="lower left")
letter(C, "C", "Kolmogorov-Smirnov distance")

# D - bootstrap
D.hist(d_sim, bins=25, color="#b6d5f8", edgecolor="white")
D.axvline(d_obs, color=ACC, lw=2)
D.set_ylim(0, D.get_ylim()[1] * 1.25)
D.text(d_obs, D.get_ylim()[1] * 0.97, f" D observed:  p = {p_gof:.2f}  (≥ 0.1: plausible)", color=ACC,
       fontsize=9, va="top", bbox=dict(fc="white", ec="none", pad=1))
D.set_xlabel("D of synthetic power-law data sets"); D.set_ylabel("count")
D.text(0.98, 0.62, f"{N_BOOT} synthetic sets:\nbody resampled,\ntail drawn from the fit,\nx_min and α refitted",
       transform=D.transAxes, ha="right", fontsize=8.3, color=INK2)
letter(D, "D", "Goodness of fit: semiparametric bootstrap")

# E - likelihood-ratio tests
alts = [("exponential", "exponential"), ("lognormal", "lognormal"), ("stretched_exponential", "stretched exp.")]
R = [lr[f"R_vs_{k}"] for k, _ in alts]; P = [lr[f"p_vs_{k}"] for k, _ in alts]
yy = np.arange(len(alts))[::-1]
E.barh(yy, R, color=[FIT if r > 0 else BAD for r in R], height=0.55)
E.axvline(0, color=INK2, lw=1)
for y, r, p in zip(yy, R, P):
    E.text(r + (0.4 if r >= 0 else -0.4), y, f"R = {r:.1f}, p = {p:.2g}", va="center",
           ha="left" if r >= 0 else "right", fontsize=8.5)
E.set_yticks(yy, [lab for _, lab in alts]); E.set_xlabel("normalised log-likelihood ratio R (Vuong)")
lim = max(abs(np.nanmin(R)), abs(np.nanmax(R))) * 1.9 + 1
E.set_xlim(-lim, lim)
E.text(0.02, -0.25, "← alternative preferred", transform=E.transAxes, color=BAD, fontsize=8.5)
E.text(0.98, -0.25, "power law preferred →", transform=E.transAxes, ha="right", color=FIT, fontsize=8.5)
E.text(0.02, 0.98, "R < 0 and p < 0.05:\n  alternative better\np ≥ 0.05: data cannot\n  tell them apart",
       transform=E.transAxes, fontsize=8.3, color=INK2, va="top")
letter(E, "E", "Power law vs alternative distributions")

# F - decision
F.axis("off")
rows = [("1", "α̂ by discrete MLE above x_min", f"α̂ = {a:.2f} ± {se:.2f}"),
        ("2", "x_min = argmin KS distance", f"x_min = {xmin:.0f}, n_tail = {nt}"),
        ("3", "bootstrap p ≥ 0.1", f"p = {p_gof:.2f}"),
        ("4", "no alternative significantly better", "R ≥ 0 or p ≥ 0.05 for all"),
        ("5", "tail spans ≥ ~2 decades", f"{np.log10(x.max() / xmin):.1f} decades")]
F.text(0, 1.0, "Power law supported if all hold", fontsize=11, weight="bold", va="top", transform=F.transAxes)
for k, (n, crit, val) in enumerate(rows):
    y = 0.84 - k * 0.15
    F.text(0.0, y, n, fontsize=13, weight="bold", color=ACC, transform=F.transAxes, va="center")
    F.text(0.08, y + 0.03, crit, fontsize=9.5, transform=F.transAxes, va="center")
    F.text(0.08, y - 0.04, val, fontsize=9, color=INK2, transform=F.transAxes, va="center")
F.text(0, 0.06, f"simulated sizes: true tail exponent {TRUE_A}", fontsize=8.5, color=INK2,
       transform=F.transAxes)

fig.text(0.995, 0.0, "schematic - simulated avalanche sizes; method of Clauset, Shalizi & Newman (2009)",
         ha="right", fontsize=8, color=BAD, style="italic")
fig.tight_layout(h_pad=3.2, w_pad=2.5)
fig.savefig(OUT)
print(OUT, dict(xmin=xmin, a=a, se=se, D=d_obs, p=p_gof, ls=-b_ls[0], R=R, P=P))
