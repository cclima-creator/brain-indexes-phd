# -*- coding: utf-8 -*-
"""
Figures of the methodology paper that were redrawn (all on synthetic / schematic data).
python docs/methodology_paper/make_paper_figures.py   -> docs/methodology_paper/figures/*.png

fig08_power_law        power-law fit: x_min = min to x_max = max vs widest power-law range, exponential
fig09_size_duration    P(S), P(T) and <S>(T) of a simulated critical branching process
fig10_branching        arithmetic (bins) vs geometric branching ratio on the same avalanche
fig11_fano             Fano curve with two regimes and the two readings of the steep segment
fig12_patterns         avalanche patterns on a 10-20 montage
fig13_dfa              DFA step by step
fig14_fei              fE/I step by step
fig15_aperiodic        aperiodic exponent: spectrum = aperiodic line + peaks
fig04_zero_lag         zero-lag vs lagged phase relations
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from avalanche_criticality.power_law import fit_power_law, mle_alpha, third_exponent  # noqa: E402

OUT = Path(__file__).parent / "figures"
OUT.mkdir(exist_ok=True)
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, AQUA, YELLOW, RED, GREEN, VIOLET = ("#257de0", "#f47230", "#00b894", "#f2a600", "#c8361f",
                                                  "#0aac23", "#6a4ce2")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": INK2, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.linewidth": 0.8,
                     "savefig.dpi": 220, "savefig.bbox": "tight", "savefig.facecolor": "white"})


def title(ax, s):
    ax.set_title(s, loc="left", fontsize=11, weight="bold", color=INK, pad=8)


def note(fig, s="schematic - synthetic data"):
    fig.text(0.995, 0.0, s, ha="right", va="bottom", fontsize=8, color=INK2, style="italic")


# ============================================================ fig 8: power law
def fig_power_law():
    rng = np.random.default_rng(4)
    # discrete power law (tau 1.5) with an exponential cutoff, thinned at small sizes so that the
    # distribution bends below ~4: the power-law range then starts above the minimum
    k = np.arange(1, 3000)
    p = k ** -1.5 * np.exp(-k / 60.0) * (1 - 0.75 * np.exp(-(k - 1) / 1.6))
    x = rng.choice(k, 6000, p=p / p.sum()).astype(float)
    f = fit_power_law(x, xmin="min", n_boot=0, n_sim=100, lr_tests=False, rng=1)
    xmin, xmax = f["xmin"], x.max()
    lo, hi, ar = f["range_xmin"], f["xmax_cutoff"], f["alpha_range"]
    frac = np.mean((x >= lo) & (x <= hi)) * 100
    edges = np.unique(np.floor(np.logspace(0, np.log10(xmax + 1), 22)))
    cnt, _ = np.histogram(x, bins=edges)
    cen = np.sqrt(edges[:-1] * edges[1:]); pdf = cnt / np.diff(edges) / x.size; ok = pdf > 0
    fig, ax = plt.subplots(figsize=(7.6, 5))
    ax.axvspan(lo, hi, color="#fbf0c4", lw=0)
    ax.loglog(cen[ok], pdf[ok], "o", color=INK, ms=6, zorder=3, label="data (log bins)")
    xx = np.logspace(np.log10(xmin), np.log10(xmax), 60)
    ref = pdf[ok][0] / cen[ok][0] ** -f["alpha"]
    ax.loglog(xx, ref * xx ** -f["alpha"], color=INK, ls="--", lw=1.6,
              label=f"power law, x_min = min ({xmin:.0f}) to x_max = max ({xmax:.0f}): τ = {f['alpha']:.2f}")
    xr = np.logspace(np.log10(lo), np.log10(hi), 40)
    i0 = np.argmin(np.abs(cen - lo))
    ref_r = pdf[i0] / cen[i0] ** -ar
    ax.loglog(xr, ref_r * xr ** -ar, color=RED, lw=2.6,
              label=f"power law on the widest range [{lo:.0f}, {hi:.0f}]: τ = {ar:.2f}")
    m = x >= xmin
    lam = 1 / (x[m].mean() - xmin)
    ax.loglog(xx, lam * np.exp(-lam * (xx - xmin)), color=BLUE, ls=":", lw=1.8, label="exponential alternative")
    ax.text(np.sqrt(lo * hi), pdf[ok].min() * 1.6, f"power-law range\n{frac:.0f}% of avalanches", ha="center",
            fontsize=9, color="#8a6d00")
    ax.set_ylim(pdf[ok].min() * 0.4, pdf[ok].max() * 3)
    ax.set_xlabel("avalanche size S"); ax.set_ylabel("P(S)")
    ax.legend(frameon=False, fontsize=9, loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2)
    fig.text(0.99, 0.99, "synthetic sizes: power law with exponential cutoff, bent at small sizes", ha="right", va="top", fontsize=8, color=INK2, style="italic")
    fig.savefig(OUT / "fig08_power_law.png"); plt.close(fig)
    return f


# ============================================================ fig 9: size, duration, <S>(T)
def branching_avalanches(n_av, sigma=1.0, max_T=2000, rng=None):
    S, T = np.empty(n_av), np.empty(n_av)
    for i in range(n_av):
        a, s, t = 1, 1, 1
        while a > 0 and t < max_T:
            a = rng.poisson(sigma * a)
            s += a; t += 1 if a > 0 else 0
        S[i], T[i] = s, t
    keep = T < max_T
    return S[keep], T[keep]


def fig_size_duration():
    rng = np.random.default_rng(2)
    S, T = branching_avalanches(30000, 1.0, 3000, rng)
    XM = 10  # fits start at 10 (finite-size bending of T at small durations)
    tau = mle_alpha(S, XM)[0]; alp = mle_alpha(T, XM)[0]
    th = third_exponent(S, T, XM, 300)
    pred = (alp - 1) / (tau - 1)
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.4))
    for ax, v, ex, lab, col in [(axs[0], S, tau, "size S (events)", BLUE), (axs[1], T, alp, "duration T (bins)", ORANGE)]:
        e = np.unique(np.floor(np.logspace(0, np.log10(v.max() + 1), 25)))
        c, _ = np.histogram(v, bins=e); cen = np.sqrt(e[:-1] * e[1:]); pdf = c / np.diff(e) / v.size; ok = pdf > 0
        ax.loglog(cen[ok], pdf[ok], "o", color=col, ms=5)
        xx = np.logspace(1, np.log10(v.max()), 40)
        j = np.argmin(abs(cen - 10)); ax.loglog(xx, pdf[j] * (xx / cen[j]) ** -ex, color=INK, lw=1.4, ls="--")
        ax.set_xlabel(lab); ax.set_ylabel("probability")
        sym = "τ" if v is S else "α"
        ax.text(0.95, 0.9, f"P ∝ {'S' if v is S else 'T'}$^{{-{sym}}}$\n{sym} = {ex:.2f}", transform=ax.transAxes, ha="right",
                va="top", fontsize=10)
    title(axs[0], "A   Size distribution")
    title(axs[1], "B   Duration distribution")
    ax = axs[2]
    ax.loglog(th["T"], th["mean_S"], "o", color=AQUA, ms=4)
    tt = np.logspace(1, np.log10(300), 30)
    Tm, Sm = np.asarray(th["T"], float), np.asarray(th["mean_S"], float)
    c3 = np.exp(np.median(np.log(Sm) - th["third"] * np.log(Tm))); cp = np.exp(np.median(np.log(Sm) - pred * np.log(Tm)))
    ax.loglog(tt, c3 * tt ** th["third"], color=INK, lw=1.6, label=f"fitted slope 1/(σνz) = {th['third']:.2f}")
    ax.loglog(tt, cp * tt ** pred, color=RED, lw=1.4, ls="--",
              label=f"predicted (α−1)/(τ−1) = {pred:.2f}")
    ax.set_xlabel("duration T (bins)"); ax.set_ylabel("mean size ⟨S⟩")
    ax.legend(frameon=False, fontsize=8.8, loc="upper left")
    ax.text(0.95, 0.08, f"DCC = |{pred:.2f} − {th['third']:.2f}| = {abs(pred - th['third']):.2f}", transform=ax.transAxes,
            ha="right", fontsize=10, weight="bold")
    title(ax, "C   Mean size vs duration")
    fig.tight_layout(w_pad=2.5)
    note(fig, "synthetic avalanches of a critical branching process (σ = 1)")
    fig.savefig(OUT / "fig09_size_duration.png"); plt.close(fig)
    return tau, alp, th["third"], pred


# ============================================================ fig 10: branching ratio
def fig_branching():
    n = [2, 4, 3, 2, 1]
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax, kind in zip(axs, ["arith", "geom"]):
        x = np.arange(len(n) + 1)
        vals = n + [0]
        ax.bar(x, vals, color=[YELLOW] * len(n) + ["#eeeeee"], width=0.62)
        for xi, v in zip(x, vals):
            ax.text(xi, v + 0.12, str(v), ha="center", fontsize=12, weight="bold")
        ax.set_xticks(x, [f"t{i + 1}" for i in x]); ax.set_yticks([]); ax.spines["left"].set_visible(False)
        ax.set_ylim(0, 6.2)
        steps = list(zip(vals[:-1], vals[1:]))
        if kind == "geom":
            steps = steps[:-1]
        for j, (a, b) in enumerate(steps):
            col = RED if kind == "arith" else ORANGE
            ax.add_patch(FancyArrowPatch((j, a + 0.55), (j + 1, b + 0.55), connectionstyle="arc3,rad=-0.45",
                                         arrowstyle="-|>", mutation_scale=13, color=col, lw=1.6))
            ax.text(j + 0.5, max(a, b) + 1.25, f"×{b / a:.2g}", ha="center", color=col, fontsize=10)
    r = [b / a for a, b in zip(n + [0], n[1:] + [0])][:len(n)]
    arith = np.mean(r)
    geo = np.prod(r[:-1]) ** (1 / (len(n) - 1))
    title(axs[0], "A   Arithmetic mean of n(t+1)/n(t) over all bins")
    axs[0].text(0, -1.25, f"σ_bins = (2 + 0.75 + 0.67 + 0.5 + 0) / 5 = {arith:.2f}", fontsize=10.5, transform=axs[0].transData)
    axs[0].text(0, -1.6, "every bin with n(t) > 0 counts,\nincluding the step to the empty bin after the avalanche",
                fontsize=8.8, color=INK2, va='top', transform=axs[0].transData)
    title(axs[1], "B   Geometric mean of the steps inside the avalanche")
    axs[1].text(0, -1.25, f"σ_geom = (2 · 0.75 · 0.67 · 0.5)$^{{1/4}}$ = {geo:.2f}", fontsize=10.5, transform=axs[1].transData)
    axs[1].text(0, -1.6, "the product reduces to (n_last / n_first)$^{1/(N_b − 1)}$:\nonly the first and last bins matter",
                fontsize=8.8, color=INK2, va='top', transform=axs[1].transData)
    fig.subplots_adjust(bottom=0.3, wspace=0.15)
    fig.savefig(OUT / "fig10_branching.png"); plt.close(fig)
    return arith, geo


# ============================================================ fig 11: Fano curve
def fig_fano():
    rng = np.random.default_rng(5)
    fig = plt.figure(figsize=(13, 4.8))
    ax = fig.add_axes([0.05, 0.13, 0.42, 0.78])
    W = np.logspace(1, 3.2, 14)
    x0 = np.log10(50)
    y = 0.1 * (np.log10(W) - 1) + 0.6 * np.maximum(np.log10(W) - x0, 0) + rng.normal(0, 0.015, W.size)
    ax.plot(np.log10(W), y, "o", color=INK, ms=6)
    b = np.polyfit(np.log10(W), y, 1)
    xs = np.linspace(1, 3.2, 50)
    ax.plot(xs, np.polyval(b, xs), ls="--", color=INK2, lw=1.2)
    ax.plot(xs, 0.1 * (xs - 1) + 0.6 * np.maximum(xs - x0, 0), color=RED, lw=2.2)
    ax.axvline(x0, color=RED, ls=":", lw=1.2)
    ax.text(x0 + 0.04, y.max() * 0.95, "break point W₀", color=RED, fontsize=10)
    ax.text(1.05, 0.2, "β_short ≈ 0.1", color=RED, fontsize=10)
    ax.text(2.45, 0.5, "β_long ≈ 0.7", color=RED, fontsize=10)
    ax.text(3.15, -0.02, "dashed: single line", color=INK2, fontsize=9, ha="right")
    ax.set_xticks([1, 2, 3], ["10 ms", "100 ms", "1 s"]); ax.set_xlabel("window W (log)"); ax.set_ylabel("log FF(W)")
    t = np.arange(1500)
    ax1 = fig.add_axes([0.56, 0.55, 0.42, 0.3]); ax2 = fig.add_axes([0.56, 0.12, 0.42, 0.3])
    pink = np.cumsum(rng.normal(size=t.size)); pink = pink - np.convolve(pink, np.ones(200) / 200, "same")
    ax1.plot(t, pink + rng.normal(0, 2, t.size), color=INK, lw=0.7)
    drift = 6 * np.sin(2 * np.pi * t / 1400)
    ax2.plot(t, drift + rng.normal(0, 2.5, t.size), color=INK, lw=0.7); ax2.plot(t, drift, color=RED, lw=1.8)
    for a in (ax1, ax2):
        a.set_xticks([]); a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]
    fig.text(0.56, 0.93, "1 · long-range correlations", fontsize=11, weight="bold")
    fig.text(0.56, 0.88, "fluctuations at all scales above W₀", fontsize=9, color=INK2)
    fig.text(0.56, 0.47, "2 · slow non-stationarity", fontsize=11, weight="bold")
    fig.text(0.56, 0.43, "independent events with a drifting rate (red)", fontsize=9, color=INK2)
    note(fig)
    fig.savefig(OUT / "fig11_fano.png"); plt.close(fig)


# ============================================================ fig 12: patterns on 10-20
POS1020 = {"Fp1": (-0.31, 0.95), "Fp2": (0.31, 0.95), "F7": (-0.81, 0.59), "F3": (-0.39, 0.53), "Fz": (0, 0.5),
           "F4": (0.39, 0.53), "F8": (0.81, 0.59), "T7": (-1.0, 0.0), "C3": (-0.5, 0.0), "Cz": (0, 0.0),
           "C4": (0.5, 0.0), "T8": (1.0, 0.0), "P7": (-0.81, -0.59), "P3": (-0.39, -0.53), "Pz": (0, -0.5),
           "P4": (0.39, -0.53), "P8": (0.81, -0.59), "O1": (-0.31, -0.95), "O2": (0.31, -0.95)}


def head(ax, active, col):
    ax.add_patch(Circle((0, 0), 1.18, fill=False, ec=INK2, lw=1.2))
    ax.add_patch(Polygon([[-0.14, 1.16], [0, 1.34], [0.14, 1.16]], closed=False, fill=False, ec=INK2, lw=1.2))
    for name, (x, y) in POS1020.items():
        on = name in active
        ax.add_patch(Circle((x * 0.95, y * 0.95), 0.105, fc=col if on else "white", ec=col if on else "#9aa4b0", lw=1))
    ax.set_xlim(-1.35, 1.35); ax.set_ylim(-1.3, 1.45); ax.set_aspect("equal"); ax.axis("off")


def fig_patterns():
    P = {"P1": ["O1", "O2", "Pz", "P3", "P4"], "P2": ["F3", "Fz", "F4", "Fp1"], "P3": ["T7", "C3", "P7"],
         "P4": ["C4", "Cz", "Pz", "P4", "O2", "P8"]}
    cols = {"P1": RED, "P2": BLUE, "P3": AQUA, "P4": YELLOW}
    seq = ["P1", "P2", "P1", "P3", "P4"]
    fig, axs = plt.subplots(1, 5, figsize=(14, 3.9))
    names = list(POS1020)
    for i, (ax, p) in enumerate(zip(axs, seq)):
        head(ax, P[p], cols[p])
        bits = "".join("1" if n in P[p] else "0" for n in names)
        ax.text(0, -1.55, f"avalanche {i + 1}", ha="center", fontsize=11)
        ax.text(0, -1.85, bits, ha="center", fontsize=7.4, family="DejaVu Sans Mono", color=INK2)
        ax.text(0, -2.15, p, ha="center", fontsize=12, weight="bold", color=cols[p])
        ax.set_ylim(-2.3, 1.45)
    d12 = sum((n in P["P1"]) != (n in P["P2"]) for n in names) / len(names)
    fig.text(0.02, 0.0, f"repertoire = {{P1, P2, P3, P4}}: 4 unique patterns in 5 avalanches · "
             f"d_H(P1, P2) = {int(d12 * 19)}/19 = {d12:.2f} · P1 occurs twice", fontsize=10.5)
    fig.text(0.02, 0.95, "Pattern = electrodes with at least one event in the avalanche (19-channel 10-20 montage; "
             "bits in the order Fp1 … O2)", fontsize=10.5, weight="bold")
    fig.subplots_adjust(top=0.88, bottom=0.08, wspace=0.05)
    fig.savefig(OUT / "fig12_patterns.png"); plt.close(fig)


# ============================================================ fig 13: DFA
def dfa_curve(x, scales):
    y = np.cumsum(x - x.mean())
    F = []
    for s in scales:
        n = y.size // s
        seg = y[:n * s].reshape(n, s); t = np.arange(s)
        r = [np.sqrt(np.mean((g - np.polyval(np.polyfit(t, g, 1), t)) ** 2)) for g in seg]
        F.append(np.mean(r))
    return np.array(F)


def fig_dfa():
    rng = np.random.default_rng(8)
    fs, dur = 250, 60
    tt = np.arange(fs * dur) / fs
    # alpha oscillation whose amplitude is a long-range correlated (1/f^0.5) process -> envelope alpha ~ 0.75
    from scipy.signal import butter, hilbert, sosfiltfilt
    fr = np.fft.rfftfreq(tt.size, 1 / fs); spec = rng.normal(size=fr.size) + 1j * rng.normal(size=fr.size)
    spec[1:] /= fr[1:] ** 0.25; spec[0] = 0
    lrc = np.fft.irfft(spec, tt.size); lrc = (lrc - lrc.mean()) / lrc.std()
    env_true = np.exp(0.45 * lrc)
    sig = env_true * np.sin(2 * np.pi * 10 * tt) + rng.normal(0, 0.3, tt.size)
    alpha = sosfiltfilt(butter(4, [8, 13], "bandpass", fs=fs, output="sos"), sig)
    env = np.abs(hilbert(alpha))
    fig, axs = plt.subplots(1, 4, figsize=(17, 3.9), gridspec_kw=dict(width_ratios=[1.2, 1.2, 1, 0.9]))
    ax = axs[0]; m = tt < 4
    ax.plot(tt[m], alpha[m], color="#b8bec6", lw=0.7); ax.plot(tt[m], env[m], color=INK, lw=1.6)
    ax.set_xlabel("time (s)"); ax.set_yticks([]); title(ax, "1  Amplitude envelope")
    ax = axs[1]
    prof = np.cumsum(env - env.mean()); m = tt < 40
    ax.plot(tt[m], prof[m], color=INK, lw=1)
    w = 5 * fs
    for k in range(8):
        s = slice(k * w, (k + 1) * w); tk = tt[s]
        ax.plot(tk, np.polyval(np.polyfit(tk, prof[s], 1), tk), color=RED, lw=1.8)
        ax.axvline(k * 5, color=GRID, lw=0.8)
    ax.set_xlabel("time (s)"); ax.set_yticks([]); title(ax, "2  Profile and local trends (window n)")
    ax = axs[2]
    scales = np.unique(np.logspace(np.log10(fs), np.log10(10 * fs), 10).astype(int))
    for x, lab, col in [(rng.normal(size=tt.size), "white noise", INK2), (env, "envelope", BLUE),
                        (np.cumsum(rng.normal(size=tt.size)), "random walk", ORANGE)]:
        F = dfa_curve(x, scales); a = np.polyfit(np.log10(scales / fs), np.log10(F), 1)[0]
        ax.plot(np.log10(scales / fs), np.log10(F) - np.log10(F[0]), "o-", color=col, ms=3.5, lw=1.4,
                label=f"{lab}: α = {a:.2f}")
    ax.set_xlabel("log10 window n (s)"); ax.set_ylabel("log10 F(n), shifted"); ax.legend(frameon=False, fontsize=8.5)
    title(ax, "3  Slope = α")
    ax = axs[3]
    for lo, hi, c, lab in [(0.2, 0.5, "#e6e6e6", "anti-\ncorrelated"), (0.5, 1.0, "#cfeedd", "long-range\ncorrelations"),
                           (1.0, 1.5, "#d6e6fa", "non-stationary")]:
        ax.axvspan(lo, hi, color=c, lw=0); ax.text((lo + hi) / 2, 0.5, lab, ha="center", va="center", fontsize=9.5)
    ax.axvline(0.5, color=INK, lw=1.2); ax.text(0.5, 0.92, "0.5\nuncorrelated", ha="center", fontsize=8.5, va="top",
                                               bbox=dict(fc="white", ec="none", pad=1))
    ax.set_xlim(0.2, 1.5); ax.set_yticks([]); ax.set_xlabel("α"); title(ax, "4  Reading α")
    fig.tight_layout(w_pad=1.5)
    note(fig)
    fig.savefig(OUT / "fig13_dfa.png"); plt.close(fig)


# ============================================================ fig 14: fE/I
def fig_fei():
    rng = np.random.default_rng(9)
    fig, axs = plt.subplots(1, 4, figsize=(17, 3.9), gridspec_kw=dict(width_ratios=[1.4, 1, 1, 1]))
    ax = axs[0]
    t = np.arange(0, 60, 0.02)
    env = np.abs(np.convolve(rng.normal(size=t.size), np.ones(40) / 6, "same")) + 0.3
    ax.plot(t, env, color=INK, lw=0.6)
    for k in range(0, 55, 6):
        ax.add_patch(plt.Rectangle((k, env.max() * 1.05), 5, env.max() * 0.06, color=AQUA, lw=0))
    ax.set_xlabel("time (s)"); ax.set_yticks([]); ax.set_ylim(0, env.max() * 1.2)
    title(ax, "1  Envelope cut in windows")
    ax.text(0.02, -0.33, "in each window: mean amplitude wAmp and\nnormalised fluctuation wnF (DFA residual / wAmp)",
            transform=ax.transAxes, fontsize=9, color=INK2)
    for ax, r, lab, col in [(axs[1], 0.35, "inhibition-dominated", BLUE), (axs[2], 0.0, "balanced", GREEN),
                            (axs[3], -0.6, "excitation-dominated", RED)]:
        a = rng.normal(1, 0.3, 300); f = r * (a - 1) / 0.3 + rng.normal(0, np.sqrt(1 - r ** 2), 300)
        f = 1 + 0.25 * f
        rr = np.corrcoef(a, f)[0, 1]
        ax.scatter(a, f, s=6, color=col, alpha=0.5, lw=0)
        ax.plot(np.sort(a), np.polyval(np.polyfit(a, f, 1), np.sort(a)), color=INK, lw=1.6)
        ax.set_xlabel("window amplitude wAmp"); ax.set_ylabel("wnF"); ax.set_xticks([]); ax.set_yticks([])
        title(ax, lab)
        ax.text(0.97, 0.95, f"r = {rr:+.2f}\nfE/I = 1 − r = {1 - rr:.2f}", transform=ax.transAxes, ha="right", va="top",
                fontsize=9.5, bbox=dict(fc="white", ec="none", pad=1))
    fig.tight_layout(w_pad=1.5)
    note(fig)
    fig.savefig(OUT / "fig14_fei.png"); plt.close(fig)


# ============================================================ fig 15: aperiodic
def fig_aperiodic():
    rng = np.random.default_rng(3)
    f = np.linspace(2, 40, 400)
    b, chi = 1.0, 1.6
    ap = b - chi * np.log10(f)
    pk = 0.55 * np.exp(-0.5 * ((f - 10) / 1.3) ** 2) + 0.18 * np.exp(-0.5 * ((f - 20) / 2.0) ** 2)
    y = ap + pk + rng.normal(0, 0.025, f.size)
    fig = plt.figure(figsize=(11, 5))
    ax = fig.add_axes([0.07, 0.12, 0.55, 0.8])
    ax.plot(np.log10(f), y, color=INK, lw=1.8)
    ax.plot(np.log10(f), ap, color=GREEN, lw=2, ls="--")
    ax.fill_between(np.log10(f), ap, ap + pk, where=pk > 0.02, color="#f6d3b5", lw=0)
    ax.text(np.log10(10), ap[np.argmin(abs(f - 10))] + 0.62, "α peak", ha="center", color=ORANGE, fontsize=11)
    ax.text(np.log10(20), ap[np.argmin(abs(f - 20))] + 0.25, "β", ha="center", color=ORANGE, fontsize=11)
    ax.text(np.log10(2.6), ap[0] - 0.05, "aperiodic component", color=GREEN, fontsize=11)
    ax.set_xticks(np.log10([2, 5, 10, 20, 40]), ["2", "5", "10", "20", "40"])
    ax.set_xlabel("frequency (Hz, log)"); ax.set_ylabel("log10 power"); ax.set_yticks([])
    fig.text(0.66, 0.78, "1 · Welch spectrum, averaged over epochs", fontsize=11)
    fig.text(0.66, 0.68, "2 · straight line in log-log:\n    log10 P = b − χ · log10 f  (fixed mode)", fontsize=11, color=GREEN)
    fig.text(0.66, 0.53, "3 · peaks above the line are fitted\n    as Gaussians and removed", fontsize=11, color=ORANGE)
    fig.text(0.66, 0.38, "χ = minus the slope\nb = offset (overall level)", fontsize=11, weight="bold")
    note(fig, "schematic - synthetic spectrum, 2-40 Hz")
    fig.savefig(OUT / "fig15_aperiodic.png"); plt.close(fig)


# ============================================================ fig 4: zero lag
def fig_zero_lag():
    t = np.linspace(0, 3, 600)
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.2))
    for ax, lag, ttl, txt in [(axs[0], 0.0, "A   Zero lag: Δφ = 0", "zero-lag-sensitive indexes ≈ 1\nzero-lag-insensitive indexes ≈ 0"),
                              (axs[1], np.pi / 3, "B   Constant lag: Δφ = π/3",
                               "zero-lag-sensitive indexes ≈ 1\nzero-lag-insensitive indexes ≈ 1")]:
        ax.plot(t, np.sin(2 * np.pi * 2 * t) + 1.4, color=INK, lw=1.8)
        ax.plot(t, np.sin(2 * np.pi * 2 * t - lag) - 1.4, color=BLUE, lw=1.8)
        for k in range(6):
            p1 = (0.25 + k) / 2
            ax.plot([p1, p1], [-2.6, 2.6], color=INK2, lw=0.8, ls=":")
            if lag:
                p2 = p1 + lag / (2 * np.pi * 2)
                ax.plot([p2, p2], [-2.6, 0.2], color=BLUE, lw=0.8, ls=":")
        ax.set_ylim(-3.6, 2.7); ax.axis("off")
        ax.text(0, -3.5, txt, fontsize=10.5, va="bottom")
        title(ax, ttl)
    fig.text(0.5, -0.02, "Zero-lag-insensitive indexes use only the imaginary part of the cross-spectrum, which is 0 when "
             "Δφ = 0 or π.", ha="center", fontsize=9.5, color=INK2)
    fig.savefig(OUT / "fig04_zero_lag.png"); plt.close(fig)


if __name__ == "__main__":
    print("power law", {k: fig_power_law()[k] for k in ("xmin", "alpha", "range_xmin", "xmax_cutoff", "alpha_range")})
    print("size/duration", fig_size_duration())
    print("branching", fig_branching())
    fig_fano(); fig_patterns(); fig_dfa(); fig_fei(); fig_aperiodic(); fig_zero_lag()


def paper_fig1_fig2():
    """Fig 1 (workflow) and Fig 2 (categories) in the paper order: Power, Synchronization, Avalanches, Chaos."""
    sys.path.insert(0, str(ROOT / "docs" / "axes_workflow"))
    import make_figures as mf
    order = ["Power", "Synchronization", "Avalanches", "Chaos"]
    mf.fig_workflow(order=order, out=OUT / "fig01_workflow.png", paper=True)
    mf.fig_categories(order=order, out=OUT / "fig02_categories.png", paper=True)


if __name__ == "__main__" and "--fig12" in sys.argv:
    paper_fig1_fig2()
