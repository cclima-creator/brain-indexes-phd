# -*- coding: utf-8 -*-
"""
Figures for the "construction of the 4 axes" workflow document.

fig0_workflow      graphical workflow (steps I-IV)
fig1_categories    the 4 categories, schematic sub / critical / super behaviour
fig3_correlation   redundancy check: correlation matrix with |rho| > 0.8 pairs   (ILLUSTRATIVE, simulated)
fig4_pca           what PC1 is + example of one axis                             (ILLUSTRATIVE, simulated)

Figures 3 and 4 use simulated data and say so on the figure: replace them with the ones
computed on the database.  Run:  python docs/axes_workflow/make_figures.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

OUT = Path(__file__).parent / "figures"
OUT.mkdir(exist_ok=True)

INK, INK2, GRID, SURF = "#191919", "#666666", "#e6e6e6", "#ffffff"
AX_COL = {"Avalanches": "#257de0", "Synchronization": "#f47230",
          "Chaos": "#00b894", "Power": "#f2a600"}
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.edgecolor": INK2, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.8,
    "savefig.dpi": 200, "savefig.bbox": "tight", "savefig.facecolor": SURF,
})
DIVERGING = LinearSegmentedColormap.from_list("div", ["#1757ac", "#84b9f3", "#efefef", "#f18a59", "#c8361f"])
rng = np.random.default_rng(7)


def stamp(fig, text="ILLUSTRATIVE - simulated data, replace with the database figure"):
    fig.text(0.995, 0.005, text, ha="right", va="bottom", fontsize=8, color="#c8361f", style="italic")


# --------------------------------------------------------------------------- icons
def icon_avalanches(ax, c):
    n_ch, n_t = 8, 60
    r = rng.random((n_ch, n_t)) < 0.04
    for t0, w, h in [(8, 3, 3), (24, 5, 6), (44, 2, 2)]:
        r[rng.choice(n_ch, h, replace=False)[:, None], np.arange(t0, t0 + w)] |= rng.random((h, w)) < 0.8
    ys, xs = np.nonzero(r)
    ax.scatter(xs, ys, s=6, marker="s", color=c, lw=0)
    for t0, w in [(8, 3), (24, 5), (44, 2)]:
        ax.add_patch(Rectangle((t0 - 1, -0.8), w + 1, n_ch + 0.6, fill=False, ec=INK2, lw=0.8, ls="--"))
    ax.set_xlim(-1, n_t); ax.set_ylim(-1, n_ch)


def icon_sync(ax, c):
    t = np.linspace(0, 4 * np.pi, 300)
    for k, ph in enumerate([0, 0.25, 0.5]):
        ax.plot(t, np.sin(t + ph) + 2.6 * k, color=c, lw=1.6)


def icon_chaos(ax, c):
    x = np.empty(3000); x[0] = 0.3
    y = np.empty(3000); y[0] = 0.1
    for i in range(1, 3000):                       # Henon map: a chaotic attractor
        x[i] = 1 - 1.4 * x[i - 1] ** 2 + y[i - 1]
        y[i] = 0.3 * x[i - 1]
    ax.scatter(x[100:], y[100:], s=0.6, color=c, lw=0)


def icon_power(ax, c):
    f = np.linspace(1, 45, 300)
    p = 1 / f ** 1.2 + 0.25 * np.exp(-0.5 * ((f - 10) / 1.5) ** 2)
    ax.fill_between(f, p, color=c, alpha=0.25, lw=0)
    ax.plot(f, p, color=c, lw=1.6)
    ax.set_yscale("log"); ax.set_xscale("log")
    ax.minorticks_off()


ICONS = {"Avalanches": icon_avalanches, "Synchronization": icon_sync, "Chaos": icon_chaos, "Power": icon_power}


def bare(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


# --------------------------------------------------------------------------- fig 0
INDEXES = {
    "Avalanches": ["branching ratio σ", "size exp. τ", "duration exp. α", "DCC", "repertoire", "Fano factor"],
    "Synchronization": ["Kuramoto GS", "metastability", "PC", "PLV / PPC", "PLI / wPLI", "iCOH"],
    "Chaos": ["0-1 test K", "λmax", "Lempel-Ziv", "MSE", "DFA α", "fE/I"],
    "Power": ["abs. band power", "rel. band power", "median freq.", "alpha peak", "aperiodic exp."],
}


def fig_workflow(order=None, out=None, paper=False):
    fig = plt.figure(figsize=(17, 6.2))
    W = [0.02, 0.27, 0.52, 0.765]
    w = 0.21
    titles = ["I   Categories", "II   Indexes per axis", "III   Remove redundancy", "IV   PCA → axis"]
    subt = ["phase transitions\n(power: low- vs high-frequency dominance)" if paper else
            "criticality / phase transitions\n+ power as reference",
            "accepted in the literature\nand used on EEG",
            "correlation matrix per database\nkeep one of each pair with |ρ| > 0.8",
            "1st principal component\nof the remaining indexes"]
    for i in range(4):
        fig.text(W[i] + w / 2, 0.95, titles[i], ha="center", fontsize=15, weight="bold")
        fig.text(W[i] + w / 2, 0.865, subt[i], ha="center", va="center", fontsize=9.5, color=INK2)
        if i < 3:
            fig.add_artist(FancyArrowPatch((W[i] + w + 0.005, 0.45), (W[i + 1] - 0.012, 0.45),
                                           transform=fig.transFigure, arrowstyle="-|>", mutation_scale=22,
                                           color=INK2, lw=1.6))
    # I - four icons
    names = order or list(AX_COL)
    for k, nm in enumerate(names):
        y0 = 0.62 - k * 0.19
        ax = fig.add_axes([W[0] + 0.1, y0 + 0.01, 0.11, 0.13])
        ICONS[nm](ax, AX_COL[nm]); bare(ax)
        fig.text(W[0] + 0.018, y0 + 0.075, nm, ha="left", va="center", fontsize=10.5, weight="bold",
                 color=INK)
        fig.add_artist(Rectangle((W[0] + 0.004, y0 + 0.066), 0.008, 0.018, color=AX_COL[nm],
                                 transform=fig.transFigure))
    fig.text(W[0] + w / 2, 0.025, "Power = most used in EEG; low- vs high-frequency dominance" if paper else
             "Power = classic EEG analysis, kept as reference",
             ha="center", fontsize=8.5, color=INK2, style="italic")
    # II - lists
    for k, nm in enumerate(names):
        y0 = 0.62 - k * 0.19
        fig.add_artist(FancyBboxPatch((W[1], y0 + 0.005), w, 0.14, boxstyle="round,pad=0.004",
                                      fc="#f9f9f9", ec=AX_COL[nm], lw=1.4, transform=fig.transFigure))
        fig.text(W[1] + 0.008, y0 + 0.12, nm, fontsize=10, weight="bold", va="center")
        items = INDEXES[nm]
        for j, it in enumerate(items):
            col, row = j % 2, j // 2
            fig.text(W[1] + 0.012 + col * 0.105, y0 + 0.085 - row * 0.032, "• " + it, fontsize=8.6,
                     va="center", color=INK)
    # III - correlation matrix (schematic)
    ax = fig.add_axes([W[2] + 0.02, 0.16, 0.17, 0.6])
    labs = ["A", "B", "C", "D", "E", "F"]
    C = np.array([[1, .92, .3, .1, .2, .05], [.92, 1, .35, .15, .25, .1], [.3, .35, 1, .85, .4, .2],
                  [.1, .15, .85, 1, .3, .15], [.2, .25, .4, .3, 1, .5], [.05, .1, .2, .15, .5, 1]])
    ax.imshow(C, cmap=DIVERGING, vmin=-1, vmax=1)
    for (a, b) in [(0, 1), (1, 0), (2, 3), (3, 2)]:
        ax.add_patch(Rectangle((b - .5, a - .5), 1, 1, fill=False, ec=INK, lw=2.2))
    for a in range(6):
        for b in range(6):
            if a != b:
                ax.text(b, a, f"{C[a, b]:.2f}".lstrip("0"), ha="center", va="center", fontsize=7,
                        color=INK if abs(C[a, b]) < .8 else "white")
    ax.set_xticks(range(6), labs); ax.set_yticks(range(6), labs)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    fig.text(W[2] + w / 2, 0.085, "ρ < 0.8  →  keep      ρ > 0.8  →  keep one, exclude the other",
             ha="center", fontsize=9)
    fig.text(W[2] + w / 2, 0.045, "B and D excluded  (threshold set by the user)", ha="center",
             fontsize=8.5, color=INK2, style="italic")
    # IV - PCA scatter
    ax = fig.add_axes([W[3] + 0.02, 0.2, 0.18, 0.56])
    z = rng.multivariate_normal([0, 0], [[1, .75], [.75, 1]], 120)
    ax.scatter(z[:, 0], z[:, 1], s=12, color=AX_COL["Synchronization"], alpha=.7, lw=0)
    v = np.array([1, 1]) / np.sqrt(2)
    ax.annotate("", xy=2.6 * v, xytext=-2.6 * v, arrowprops=dict(arrowstyle="-|>", color=INK, lw=2))
    ax.text(-2.9, 2.6, "PC1 = axis", fontsize=11, weight="bold")
    ax.set_xlabel("index 1 (z)"); ax.set_ylabel("index 2 (z)")
    ax.set_xlim(-3.2, 3.2); ax.set_ylim(-3.2, 3.2); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    fig.text(W[3] + w / 2, 0.085, "Axis = w₁·z(index 1) + w₂·z(index 2) + …", ha="center", fontsize=9.5)
    fig.text(W[3] + w / 2, 0.045, "one score per subject on each of the 4 axes", ha="center", fontsize=8.5,
             color=INK2, style="italic")
    fig.savefig(out or OUT / "fig0_workflow.png")
    plt.close(fig)


# --------------------------------------------------------------------------- fig 1
def fig_categories(order=None, out=None, paper=False):
    fig, axs0 = plt.subplots(1, 4, figsize=(17, 4))
    order = order or ["Avalanches", "Synchronization", "Chaos", "Power"]
    axs = [axs0[order.index(n)] for n in ["Avalanches", "Synchronization", "Chaos", "Power"]]
    sub, crit, sup = "#84b9f3", INK, "#c8361f"
    # avalanches: size distribution
    ax = axs[0]; s = np.logspace(0, 3, 200)
    ax.loglog(s, s ** -1.5 * np.exp(-s / 15), color=sub, lw=2, label="subcritical")
    ax.loglog(s, s ** -1.5, color=crit, lw=2, label="critical: power law, τ ≈ 1.5")
    sp = s ** -1.5 * np.exp(-s / 40) + 2e-4 * np.exp(-0.5 * ((np.log10(s) - 2.6) / .15) ** 2)
    ax.loglog(s, sp, color=sup, lw=2, label="supercritical")
    ax.set_ylim(1e-6, 2); ax.set_xlabel("avalanche size S"); ax.set_ylabel("P(S)")
    ax.set_title("Avalanches\ncontrol: branching ratio σ (=1 critical)", loc="left", color=AX_COL["Avalanches"],
                 weight="bold", fontsize=10.5)
    ax.legend(frameon=False, fontsize=8, loc="lower left")
    # synchrony: R vs K
    ax = axs[1]; K = np.linspace(0, 4, 300); Kc = 1.6
    R = np.where(K < Kc, 0.08, np.sqrt(np.clip(1 - Kc / np.maximum(K, 1e-9), 0, 1)))
    ax.plot(K, R, color=INK, lw=2)
    ax2 = ax.twinx(); ax2.spines["right"].set_visible(True)
    std = 0.02 + 0.2 * np.exp(-((K - Kc) / 0.3) ** 2)
    ax2.plot(K, std, color=AX_COL["Synchronization"], lw=1.8, ls="--")
    ax2.set_ylim(0, 0.8); ax2.set_ylabel("metastability = std R", color=AX_COL["Synchronization"])
    ax2.tick_params(labelsize=8)
    ax.axvline(Kc, color=INK2, ls="--", lw=1)
    ax.text(0.05, 0.3, "asynchronous", color="#1757ac", weight="bold")
    ax.text(2.4, 0.5, "synchronous", color=sup, weight="bold")
    ax.set_xlabel("coupling K"); ax.set_ylabel("Kuramoto order parameter R")
    ax.set_title("Synchronization\ncontrol: coupling K (Kc critical)", loc="left", color=AX_COL["Synchronization"],
                 weight="bold", fontsize=10.5)
    ax.set_ylim(0, 0.85)
    # chaos: lambda vs g
    ax = axs[2]; g = np.linspace(0.2, 2, 300); lam = np.log(g)
    ax.plot(g, lam, color=INK, lw=2); ax.axhline(0, color=INK2, lw=.8); ax.axvline(1, color=INK2, ls="--", lw=1)
    ax.fill_between(g, lam, 0, where=g < 1, color=sub, alpha=.3, lw=0)
    ax.fill_between(g, lam, 0, where=g > 1, color=sup, alpha=.3, lw=0)
    ax.text(0.3, 0.3, "ordered\nperturbations die out", color="#1757ac", fontsize=8.5)
    ax.text(1.25, -0.8, "chaotic\nperturbations grow", color=sup, fontsize=8.5)
    ax.set_xlabel("gain g (spectral radius)"); ax.set_ylabel("largest Lyapunov exponent λ")
    ax.set_title("Chaos (edge of chaos)\ncontrol: gain g (λ = 0 critical)", loc="left", color=AX_COL["Chaos"],
                 weight="bold", fontsize=10.5)
    # power: PSD
    ax = axs[3]; f = np.linspace(1, 45, 400)
    ap = 1 / f ** 1.3
    bands = [(1, 4, "δ"), (4, 8, "θ"), (8, 13, "α"), (13, 30, "β"), (30, 45, "γ")]
    p = ap + 0.12 * np.exp(-0.5 * ((f - 10) / 1.4) ** 2)
    for lo, hi, nm in bands:
        m = (f >= lo) & (f <= hi)
        ax.fill_between(f[m], p[m], 1e-4, color=AX_COL["Power"], alpha=.15 + .1 * (nm == "α"), lw=0)
        ax.text(np.sqrt(lo * hi), 2e-4, nm, ha="center", color=INK2)
    ax.loglog(f, p, color=INK, lw=2, label="PSD")
    ax.loglog(f, ap, color=INK2, lw=1.2, ls="--", label="aperiodic 1/f^β")
    ax.set_ylim(1e-4, 2); ax.set_xlabel("frequency (Hz)"); ax.set_ylabel("power")
    ax.set_title("Power\nlow- vs high-frequency dominance" if paper else
                 "Power (reference axis)\nclassic spectral EEG statistics", loc="left", color="#b07800",
                 weight="bold", fontsize=10.5)
    ax.legend(frameon=False, fontsize=8, loc="upper right")
    for a in axs0:
        a.tick_params(labelsize=8)
    fig.text(0.995, 0.005, "schematic curves (textbook behaviour, not data)", ha="right", fontsize=8,
             color=INK2, style="italic")
    fig.tight_layout()
    fig.savefig(out or OUT / "fig1_categories.png")
    plt.close(fig)


# --------------------------------------------------------------------------- fig 3
def fig_correlation():
    names = ["GS", "metastability", "PC", "PLV", "PPC", "PLI", "wPLI", "dwPLI", "iCOH"]
    n = 60
    zero_lag = rng.normal(size=n); lagged = rng.normal(size=n); meta = rng.normal(size=n)
    X = np.column_stack([
        0.8 * zero_lag + 0.6 * rng.normal(size=n),
        0.5 * meta + 0.3 * zero_lag + 0.8 * rng.normal(size=n),
        zero_lag + 0.25 * rng.normal(size=n),
        zero_lag + 0.25 * rng.normal(size=n),
        zero_lag + 0.3 * rng.normal(size=n),
        0.6 * lagged + 0.3 * zero_lag + 0.7 * rng.normal(size=n),
        lagged + 0.25 * rng.normal(size=n),
        lagged + 0.3 * rng.normal(size=n),
        0.6 * lagged + 0.8 * rng.normal(size=n),
    ])
    C = np.corrcoef(X, rowvar=False)
    thr = 0.8
    # greedy rule: walk the list in priority order, drop any later index with |rho| > thr to a kept one
    keep = []
    for i in range(len(names)):
        if all(abs(C[i, j]) <= thr for j in keep):
            keep.append(i)
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12, 5.4), gridspec_kw=dict(width_ratios=[1.35, 1]))
    im = ax.imshow(C, cmap=DIVERGING, vmin=-1, vmax=1)
    for a in range(len(names)):
        for b in range(len(names)):
            if a == b:
                continue
            hi = abs(C[a, b]) > thr
            ax.text(b, a, f"{C[a, b]:.2f}", ha="center", va="center", fontsize=7.5,
                    color="white" if hi else INK, weight="bold" if hi else "normal")
            if hi:
                ax.add_patch(Rectangle((b - .5, a - .5), 1, 1, fill=False, ec=INK, lw=1.8))
    ax.set_xticks(range(len(names)), names, rotation=45, ha="right"); ax.set_yticks(range(len(names)), names)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02); cb.set_label("Spearman ρ"); cb.outline.set_visible(False)
    ax.set_title("Synchronization indexes: correlation across subjects\nboxed: |ρ| > 0.8", loc="left",
                 fontsize=11, weight="bold")
    # right: decision list
    bare(ax2); ax2.set_xlim(0, 1); ax2.set_ylim(-0.5, len(names) + 0.5); ax2.invert_yaxis()
    ax2.text(0, -0.2, "Decision (threshold 0.8)", weight="bold", fontsize=11)
    for i, nm in enumerate(names):
        y = i + 0.8
        if i in keep:
            ax2.text(0.02, y, "✔", color="#0aac23", fontsize=13, va="center")
            ax2.text(0.1, y, nm, fontsize=11, va="center", weight="bold")
            ax2.text(0.42, y, "kept", fontsize=9.5, va="center", color=INK2)
        else:
            partner = max(keep, key=lambda j: abs(C[i, j]))
            ax2.text(0.02, y, "✘", color="#dc3c3d", fontsize=13, va="center")
            ax2.text(0.1, y, nm, fontsize=11, va="center", color=INK2)
            ax2.text(0.42, y, f"excluded: ρ = {C[i, partner]:.2f} with {names[partner]}", fontsize=9.5,
                     va="center", color=INK2)
    stamp(fig)
    fig.tight_layout()
    fig.savefig(OUT / "fig3_correlation.png")
    plt.close(fig)
    return [names[k] for k in keep]


# --------------------------------------------------------------------------- fig 4
def fig_pca(kept):
    fig, axs = plt.subplots(1, 3, figsize=(17, 5), gridspec_kw=dict(width_ratios=[1, 0.8, 1.1]))
    # A: what PC1 is
    ax = axs[0]
    z = rng.multivariate_normal([0, 0], [[1, .8], [.8, 1]], 150)
    ev, V = np.linalg.eigh(np.cov(z.T)); v1 = V[:, -1] * np.sign(V[0, -1]); v2 = V[:, 0]
    ax.scatter(z[:, 0], z[:, 1], s=14, color="#9dc8f7", lw=0)
    for p in z[rng.choice(150, 12, replace=False)]:
        q = (p @ v1) * v1
        ax.plot([p[0], q[0]], [p[1], q[1]], color=INK2, lw=0.7, ls=":")
        ax.scatter(*q, s=16, color="#1757ac", zorder=3, lw=0)
    ax.annotate("", xy=3 * v1, xytext=-3 * v1, arrowprops=dict(arrowstyle="-|>", color=INK, lw=2.2))
    ax.annotate("", xy=1.2 * v2, xytext=-1.2 * v2, arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.2))
    ax.text(*(2.4 * v1 + [-1.2, 0.35]), f"PC1  ({ev[-1] / ev.sum():.0%} of variance)", weight="bold")
    ax.text(*(1.2 * v2 + [0.1, 0]), f"PC2 ({ev[0] / ev.sum():.0%})", color=INK2, fontsize=9)
    ax.set_aspect("equal"); ax.set_xlim(-3.5, 3.5); ax.set_ylim(-3.5, 3.5)
    ax.set_xlabel("index 1 (z-score)"); ax.set_ylabel("index 2 (z-score)")
    ax.set_title("A  PC1 = direction of maximum shared variance\nprojection of each subject = axis score",
                 loc="left", fontsize=10.5, weight="bold")
    # B: scree + loadings for the example axis
    n = 60
    lat = rng.normal(size=n)
    load_true = {"GS": .8, "metastability": .5, "PC": .85, "PLI": .6, "wPLI": .7, "iCOH": .45}
    use = [k for k in kept if k in load_true] or list(load_true)
    X = np.column_stack([load_true[k] * lat + np.sqrt(1 - load_true[k] ** 2) * rng.normal(size=n) for k in use])
    Z = (X - X.mean(0)) / X.std(0)
    ev, V = np.linalg.eigh(np.cov(Z.T)); ev, V = ev[::-1], V[:, ::-1]
    w = V[:, 0] * np.sign(V[:, 0].sum())
    ax = axs[1]
    ax.bar(range(1, len(ev) + 1), ev / ev.sum() * 100, color=[AX_COL["Synchronization"]] + ["#f9c9ae"] * (len(ev) - 1),
           width=0.7)
    ax.set_xlabel("principal component"); ax.set_ylabel("explained variance (%)")
    ax.set_xticks(range(1, len(ev) + 1))
    ax.text(1, ev[0] / ev.sum() * 100 + 1.5, f"{ev[0] / ev.sum():.0%}", ha="center", weight="bold")
    ax.set_title("B  Example: Synchronization axis\nkept indexes → PC1 is kept", loc="left", fontsize=10.5,
                 weight="bold")
    ax.grid(axis="y", color=GRID); ax.set_axisbelow(True)
    # C: loadings + subject scores
    ax = axs[2]
    order = np.argsort(w)
    ax.barh(np.arange(len(use)), w[order], color=AX_COL["Synchronization"], height=0.6)
    ax.set_yticks(np.arange(len(use)), [use[i] for i in order])
    for i, val in enumerate(w[order]):
        ax.text(val + 0.01, i, f"{val:+.2f}", va="center", fontsize=9)
    ax.set_xlabel("weight in PC1 (loading)"); ax.set_xlim(0, max(w) * 1.25)
    formula = "Sync axis = " + " + ".join(f"{w[i]:.2f}·z({use[i]})" for i in range(len(use)))
    ax.set_title("C  Composition of the axis", loc="left", fontsize=10.5, weight="bold")
    fig.text(0.5, 0.045, formula, ha="center", fontsize=10, color=INK)
    stamp(fig, "ILLUSTRATIVE - simulated data, replace with the axis computed on the database")
    fig.tight_layout(rect=(0, 0.09, 1, 1))
    fig.savefig(OUT / "fig4_pca.png")
    plt.close(fig)


if __name__ == "__main__":
    fig_workflow()
    fig_categories()
    kept = fig_correlation()
    fig_pca(kept)
    print("kept:", kept)
