# -*- coding: utf-8 -*-
"""Explanatory figures for the answers to the open questions on the methodology paper (synthetic data).
python docs/methodology_paper/make_answer_figures.py  -> docs/methodology_paper/answers_figures/*.png"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Ellipse, FancyArrowPatch
from scipy import signal, stats

OUT = Path(__file__).parent / "answers_figures"
OUT.mkdir(exist_ok=True)
INK, INK2 = "#191919", "#666666"
BLUE, ORANGE, AQUA, YELLOW, RED, GREEN, VIOLET = ("#257de0", "#f47230", "#00b894", "#f2a600", "#c8361f",
                                                  "#0aac23", "#6a4ce2")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": INK2, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "savefig.dpi": 200, "savefig.bbox": "tight",
                     "savefig.facecolor": "white"})


def T(ax, s):
    ax.set_title(s, loc="left", fontsize=11, weight="bold", color=INK)


def off(ax):
    ax.set_xticks([]); ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]


def save(fig, name):
    fig.savefig(OUT / name); plt.close(fig)


# ---------------------------------------------------------------- 1 FIR vs IIR
def fir_iir():
    """The two filters actually used: MNE default FIR 1-40 Hz and Butterworth 1-45 Hz order 4 applied with
    sosfiltfilt (forward + backward, so the gain in dB is doubled)."""
    import mne
    fs = 250
    fir = mne.filter.create_filter(None, fs, 1, 40, verbose=False)
    sos = signal.butter(4, [1, 45], "bandpass", fs=fs, output="sos")
    imp = np.zeros(1000); imp[500] = 1
    iir = signal.sosfiltfilt(sos, imp)
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.2))
    ax = axs[0]
    tf = (np.arange(fir.size) - fir.size // 2) / fs
    ax.plot(tf, fir / np.abs(fir).max(), color=BLUE, lw=1.2, label="FIR (MNE): finito, dura %.1f s" % (fir.size / fs))
    ax.plot((np.arange(1000) - 500) / fs, iir / np.abs(iir).max() - 1.4, color=ORANGE, lw=1.2,
            label="Butterworth, avanti e indietro")
    ax.set_xlim(-2, 2); ax.set_yticks([]); ax.set_xlabel("time (s)"); ax.legend(frameon=False, fontsize=8.5)
    T(ax, "A  Risposta a un impulso")
    ax = axs[1]
    w, h = signal.freqz(fir, worN=8192, fs=fs); w2, h2 = signal.sosfreqz(sos, worN=8192, fs=fs)
    g1 = np.abs(h); g2 = np.abs(h2) ** 2                       # filtfilt: modulo al quadrato
    ax.plot(w, g1, color=BLUE, lw=2, label="FIR MNE 1–40 Hz")
    ax.plot(w2, g2, color=ORANGE, lw=2, label="Butterworth 1–45 Hz (filtfilt)")
    for f0 in (50,):
        i1, i2 = np.argmin(abs(w - f0)), np.argmin(abs(w2 - f0))
        ax.axvline(f0, color=INK2, ls=":", lw=1)
        ax.annotate(f"×{g2[i2]:.2f}", (f0, g2[i2]), (f0 + 4, g2[i2] + 0.2), color=ORANGE, fontsize=10,
                    arrowprops=dict(arrowstyle="->", color=ORANGE))
        ax.annotate(f"×{g1[i1]:.3f}", (f0, g1[i1]), (f0 + 4, 0.08), color=BLUE, fontsize=10,
                    arrowprops=dict(arrowstyle="->", color=BLUE))
    ax.text(50.5, 1.02, "50 Hz (rete)", fontsize=8.5, color=INK2)
    ax.set_xlim(0, 80); ax.set_ylim(0, 1.1); ax.set_xlabel("frequency (Hz)")
    ax.set_ylabel("fattore per cui si moltiplica l'ampiezza")
    ax.legend(frameon=False, fontsize=8.5, loc="center left")
    T(ax, "B  Quanto di ogni frequenza resta (scala lineare, fs = 250 Hz)")
    fig.tight_layout(); save(fig, "a01_fir_iir.png")


# ---------------------------------------------------------------- 3 concatenation
def concat():
    rng = np.random.default_rng(1); fs = 100
    eps = [np.cumsum(rng.normal(size=4 * fs)) * 0.15 + rng.normal(0, 0.4, 4 * fs) + rng.normal(0, 2) for _ in range(3)]
    fig, ax = plt.subplots(figsize=(12, 3.2))
    x0 = 0
    for y in eps:
        t = x0 + np.arange(y.size) / fs
        ax.plot(t[:fs + 1], y[:fs + 1], color="#bbbbbb", lw=0.8); ax.plot(t[-fs - 1:], y[-fs - 1:], color="#bbbbbb", lw=0.8)
        ax.plot(t[fs:-fs], y[fs:-fs], color=INK, lw=0.9)
        x0 = t[-1] + 0.5
    x0, prev = 0, None
    for y in eps:
        mid = y[fs:-fs]; t = x0 + np.arange(mid.size) / fs
        ax.plot(t, mid - 14, color=BLUE, lw=0.9)
        if prev is not None:
            ax.plot([prev[0], t[0]], [prev[1] - 14, mid[0] - 14], color=RED, lw=2.2)
            ax.annotate("salto", (t[0], mid[0] - 14), (t[0] + 0.4, mid[0] - 10), color=RED,
                        arrowprops=dict(arrowstyle="->", color=RED))
        prev = (t[-1], mid[-1]); x0 = t[-1] + 1 / fs
    ax.text(0, 6, "3 epoche filtrate separatamente; grigio = 1 s tagliato a ogni bordo", fontsize=9.5)
    ax.text(0, -22, "concatenazione: le parti nere vengono attaccate una dopo l'altra, senza raccordo", fontsize=9.5,
            color=BLUE)
    off(ax); save(fig, "a03_concatenation.png")


# ---------------------------------------------------------------- 5 Welch and Hann
def welch_hann():
    fs, n = 250, 500
    t = np.arange(n) / fs
    x = np.sin(2 * np.pi * 10.3 * t)
    fig, axs = plt.subplots(1, 3, figsize=(15, 3.6))
    ax = axs[0]
    ax.plot(t, np.ones(n), color=INK2, label="rettangolare (nessuna finestra)")
    ax.plot(t, signal.windows.hann(n), color=BLUE, lw=2, label="Hann")
    ax.plot(t, x * signal.windows.hann(n) * 0.45 + 0.5, color=BLUE, lw=0.6, alpha=0.6)
    ax.set_ylim(-0.05, 1.3); ax.legend(frameon=False, fontsize=8.5, loc="upper right"); ax.set_xlabel("time (s)")
    T(ax, "A  La finestra di Hann")
    ax = axs[1]
    for w, c, lab in [(np.ones(n), INK2, "rettangolare"), (signal.windows.hann(n), BLUE, "Hann")]:
        f = np.fft.rfftfreq(8 * n, 1 / fs); P = np.abs(np.fft.rfft(x * w, 8 * n)) ** 2
        ax.semilogy(f, P / P.max(), color=c, label=lab)
    ax.set_xlim(0, 30); ax.set_ylim(1e-7, 2); ax.set_xlabel("frequency (Hz)"); ax.legend(frameon=False, fontsize=8.5)
    T(ax, "B  Spettro di una sinusoide a 10.3 Hz")
    ax.text(18, 1e-2, "leakage:\nla potenza 'cola'\nnelle frequenze vicine", fontsize=8.5, color=INK2)
    ax = axs[2]
    rng = np.random.default_rng(0)
    for k in range(6):
        y = rng.normal(size=n) + 2 * np.sin(2 * np.pi * 10 * t + rng.uniform(0, 6))
        f, P = signal.periodogram(y, fs, window="hann")
        ax.semilogy(f, P, color="#c9d6e8", lw=0.7)
    f, P = signal.welch(rng.normal(size=6 * n) + 2 * np.sin(2 * np.pi * 10 * np.arange(6 * n) / fs), fs,
                        window="hann", nperseg=n, noverlap=0)
    ax.semilogy(f, P, color=BLUE, lw=2, label="media (Welch)")
    ax.set_xlim(0, 30); ax.set_xlabel("frequency (Hz)"); ax.legend(frameon=False, fontsize=8.5)
    T(ax, "C  Welch: media di tanti spettri")
    fig.tight_layout(); save(fig, "a05_welch_hann.png")


# ---------------------------------------------------------------- 7 fixed vs knee
def fixed_knee():
    f = np.linspace(1, 45, 300)
    k, chi, b = 30.0, 2.2, 3.0
    ap = b - np.log10(k + f ** chi)
    y = ap + 0.4 * np.exp(-0.5 * ((f - 10) / 1.3) ** 2)
    m = (f >= 2) & (f <= 40)
    sl, ic = np.polyfit(np.log10(f[m]), ap[m], 1)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.plot(np.log10(f), y, color=INK, lw=2, label="spettro")
    ax.plot(np.log10(f), ap, color=ORANGE, lw=2, ls="--", label=f"knee: curva, piatta in basso, pendenza χ = {chi} in alto")
    ax.plot(np.log10(f), ic + sl * np.log10(f), color=GREEN, lw=2, ls=":", label=f"fixed: una retta, pendenza media = {-sl:.2f}")
    fk = k ** (1 / chi); ax.axvline(np.log10(fk), color=INK2, lw=0.8)
    ax.text(np.log10(fk) + 0.02, ap.min() + 0.3, f"knee ≈ {fk:.1f} Hz", color=INK2)
    ax.set_xticks(np.log10([1, 2, 5, 10, 20, 40]), ["1", "2", "5", "10", "20", "40"])
    ax.set_xlabel("frequency (Hz, log)"); ax.set_ylabel("log10 power"); ax.legend(frameon=False, fontsize=9)
    save(fig, "a07_fixed_knee.png")


# ---------------------------------------------------------------- 9 bootstrap CI threshold
def boot_ci():
    rng = np.random.default_rng(3)
    c = np.linspace(-6, 6, 241)
    D = []
    for s in range(12):
        nu = rng.uniform(4, 12)
        d = stats.t.pdf(c * np.sqrt(nu / (nu - 2)), nu) * np.sqrt(nu / (nu - 2))
        D.append(d * rng.uniform(0.9, 1.1))
    D = np.array(D); dens = D.mean(0)
    boot = np.array([D[rng.integers(0, 12, 12)].mean(0) for _ in range(2000)])
    lo, hi = np.percentile(boot, [2.5, 97.5], 0)
    from scipy.optimize import curve_fit
    (mu, sg), _ = curve_fit(lambda x, m, s: stats.norm.pdf(x, m, s), c, dens, p0=[0, 1])
    g = stats.norm.pdf(c, mu, sg)
    fig, axs = plt.subplots(1, 3, figsize=(15, 3.8))
    ax = axs[0]
    for d in D:
        ax.semilogy(c, d, color="#c9d6e8", lw=0.8)
    ax.semilogy(c, dens, color=INK, lw=2); ax.set_ylim(1e-5, 1); ax.set_xlabel("z")
    T(ax, "A  Una curva per soggetto, nera = media")
    ax = axs[1]
    picks = rng.integers(0, 12, 12)
    ax.bar(range(12), np.bincount(picks, minlength=12), color=BLUE)
    ax.set_xticks(range(12), [f"s{i + 1}" for i in range(12)], fontsize=7.5); ax.set_ylabel("volte ripescato")
    T(ax, "B  Un ricampionamento: 12 soggetti\n    estratti con reinserimento")
    ax = axs[2]
    ax.fill_between(c, lo, hi, color="#c9d6e8", label="IC 95% (2000 ricampionamenti)")
    ax.semilogy(c, dens, color=INK, lw=1.5, label="media dei soggetti")
    ax.semilogy(c, g, color=RED, lw=1.5, ls="--", label="gaussiana fittata")
    out = (g < lo) & (c > 1)
    thr = c[np.argmax(out)]
    ax.axvline(thr, color=ORANGE, lw=1.5); ax.text(thr + 0.15, 0.3, f"θ ≈ {thr:.1f}", color=ORANGE)
    ax.set_ylim(1e-5, 1); ax.set_xlim(0, 6); ax.set_xlabel("z"); ax.legend(frameon=False, fontsize=8.5, loc="lower left")
    T(ax, "C  La gaussiana esce dall'IC → soglia")
    fig.tight_layout(); save(fig, "a09_bootstrap_threshold.png")


# ---------------------------------------------------------------- 10 median x 5
def median5():
    rng = np.random.default_rng(2)
    lx = np.r_[rng.normal(0.4, 0.35, 3000), rng.normal(1.0, 0.45, 2500)]
    iei = 10 ** lx
    med = np.median(iei); thr = 5 * med
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.hist(lx, 60, color="#c9d6e8")
    ax.axvline(np.log10(med), color=INK, lw=1.4); ax.text(np.log10(med) - 0.02, ax.get_ylim()[1] * 0.9, "mediana", fontsize=9, ha="right")
    ax.axvline(np.log10(thr), color=RED, lw=1.8); ax.text(np.log10(thr) + 0.02, ax.get_ylim()[1] * 0.75, "mediana × 5\n= soglia", color=RED, fontsize=9)
    intra = iei[iei <= thr].mean()
    ax.axvline(np.log10(intra), color=BLUE, lw=1.8, ls="--")
    ax.text(np.log10(intra) + 0.03, ax.get_ylim()[1] * 0.6, "Δt = media\nsotto soglia", color=BLUE, fontsize=9)
    ax.set_xlabel("log10 IEI (ms)"); ax.set_yticks([])
    T(ax, "Distribuzione non bimodale: GMM e valle falliscono")
    save(fig, "a10_median5.png")


# ---------------------------------------------------------------- 11 Clauset bootstrap
def clauset_boot():
    rng = np.random.default_rng(5)
    fig, axs = plt.subplots(1, 3, figsize=(15, 3.8))
    x = np.sort((1 - rng.uniform(size=400)) ** (-1 / 0.6))
    ax = axs[0]
    ccdf = 1 - np.arange(x.size) / x.size
    ax.loglog(x, ccdf, color=INK, lw=1.8, label="dati")
    ax.loglog(x, x ** -0.6, color=RED, ls="--", label="modello fittato")
    i = int(np.argmax(np.abs(np.log(ccdf) - np.log(x ** -0.6))[:-5]))
    ax.annotate("", (x[i], ccdf[i]), (x[i], x[i] ** -0.6), arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=1.6))
    ax.text(x[i] * 1.2, np.sqrt(ccdf[i] * x[i] ** -0.6), "D = distanza\nmassima", color=ORANGE, fontsize=9)
    ax.set_xlabel("size"); ax.set_ylabel("P(X ≥ x)"); ax.legend(frameon=False, fontsize=8.5)
    T(ax, "1  Distanza tra dati e modello")
    ax = axs[1]; off(ax)
    ax.text(0.5, 0.92, "modello fittato", ha="center", fontsize=11, weight="bold", color=RED)
    for k, xx in enumerate(np.linspace(0.08, 0.92, 6)):
        ax.add_patch(FancyArrowPatch((0.5, 0.85), (xx, 0.5), arrowstyle="-|>", mutation_scale=12, color=INK2))
        ax.text(xx, 0.42, f"dataset\nfinto {k + 1}" if k < 5 else "…", ha="center", fontsize=8.5)
        ax.text(xx, 0.22, f"D{k + 1}" if k < 5 else "", ha="center", fontsize=10, color=ORANGE)
    ax.text(0.5, 0.02, "stessa n, rifitto il modello su ognuno, misuro D", ha="center", fontsize=9, color=INK2)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); T(ax, "2  Tanti dataset finti dal modello")
    ax = axs[2]
    Ds = rng.gamma(6, 0.006, 1000)
    ax.hist(Ds, 40, color="#c9d6e8")
    dobs = 0.048
    ax.axvline(dobs, color=ORANGE, lw=2); ax.text(dobs + 0.002, ax.get_ylim()[1] * 0.85, "D dei dati veri", color=ORANGE)
    p = np.mean(Ds >= dobs)
    ax.fill_between([dobs, Ds.max()], 0, ax.get_ylim()[1] * 0.05, color=ORANGE, alpha=0.4)
    ax.set_xlabel("D dei dataset finti"); ax.set_yticks([])
    T(ax, f"3  p = frazione con D ≥ D vero = {p:.2f}")
    fig.tight_layout(); save(fig, "a11_clauset_bootstrap.png")


# ---------------------------------------------------------------- 12 Vuong
def vuong():
    rng = np.random.default_rng(1)
    x = (1 - rng.uniform(size=600)) ** (-1 / 0.7)
    a = 1 + x.size / np.sum(np.log(x)); lpl = np.log((a - 1)) - a * np.log(x)
    lam = 1 / (x.mean() - 1); lex = np.log(lam) - lam * (x - 1)
    dlt = lpl - lex
    R = dlt.sum() / (np.sqrt(x.size) * dlt.std())
    fig, axs = plt.subplots(1, 2, figsize=(12, 3.8))
    ax = axs[0]
    o = np.argsort(x)[::30]
    ax.bar(range(o.size), dlt[o], color=[BLUE if v > 0 else RED for v in dlt[o]])
    ax.axhline(0, color=INK2, lw=0.8); ax.set_xlabel("avalanche (ordinate per size)"); ax.set_ylabel("ℓ_PL − ℓ_exp")
    T(ax, "A  Per ogni valanga: quale modello la spiega meglio?")
    ax.text(0.02, 0.12, "blu: meglio power law\nrosso: meglio esponenziale", transform=ax.transAxes, fontsize=9, va="bottom")
    ax = axs[1]
    ax.hist(np.clip(dlt, -6, 8), 50, color="#c9d6e8"); ax.axvline(0, color=INK2); ax.axvline(dlt.mean(), color=BLUE, lw=2)
    ax.set_yticks([]); ax.set_xlabel("ℓ_PL − ℓ_exp")
    ax.text(0.97, 0.9, f"R = somma / (√n · SD) = {R:.1f}\nR > 0 → vince power law\n|R| piccolo → pareggio",
            transform=ax.transAxes, ha="right", va="top", fontsize=9.5)
    T(ax, "B  La media è lontana da 0 rispetto al rumore?")
    fig.tight_layout(); save(fig, "a12_vuong.png")


# ---------------------------------------------------------------- 13 nested
def nested():
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.2))
    ax = axs[0]
    x = np.logspace(0, 3, 200)
    for lam, c in [(0, INK), (0.003, BLUE), (0.02, ORANGE), (0.1, RED)]:
        ax.loglog(x, x ** -1.5 * np.exp(-lam * x), color=c, lw=2, label=f"λ = {lam}" + ("  → power law" if lam == 0 else ""))
    ax.set_ylim(1e-7, 2); ax.legend(frameon=False, fontsize=9); ax.set_xlabel("size")
    T(ax, "A  Truncated PL: x^(−τ)·e^(−λx)")
    ax = axs[1]; off(ax)
    ax.add_patch(Ellipse((0.42, 0.5), 0.8, 0.85, fc="#fdf1df", ec=ORANGE, lw=1.5))
    ax.text(0.42, 0.88, "truncated power law  (τ, λ)", ha="center", color=ORANGE, weight="bold")
    ax.add_patch(Ellipse((0.27, 0.45), 0.3, 0.32, fc="white", ec=INK, lw=1.3)); ax.text(0.27, 0.45, "power law\n(λ = 0)", ha="center", va="center")
    ax.add_patch(Ellipse((0.58, 0.45), 0.3, 0.32, fc="white", ec=BLUE, lw=1.3)); ax.text(0.58, 0.45, "exponential\n(τ = 0)", ha="center", va="center", color=BLUE)
    ax.add_patch(Ellipse((0.93, 0.75), 0.18, 0.22, fc="white", ec=GREEN, lw=1.3)); ax.text(0.93, 0.75, "log-normal", ha="center", va="center", color=GREEN, fontsize=9)
    ax.text(0.5, -0.08, "dentro = caso particolare (nested) → test χ² con 1 grado di libertà\n"
            "fuori = famiglie diverse (non-nested) → test di Vuong", ha="center", fontsize=9.5)
    ax.set_xlim(0, 1.05); ax.set_ylim(0, 1); T(ax, "B  Modelli annidati")
    save(fig, "a13_nested.png")


# ---------------------------------------------------------------- 14 chaos for kids
def zero_one():
    def pq(x, c=1.7):
        j = np.arange(1, x.size + 1)
        return np.cumsum(x * np.cos(j * c)), np.cumsum(x * np.sin(j * c))
    n = 3000
    reg = np.sin(0.3 * np.arange(n)) + 0.5 * np.sin(0.71 * np.arange(n))
    lg = np.empty(n); lg[0] = 0.3
    for i in range(1, n):
        lg[i] = 3.97 * lg[i - 1] * (1 - lg[i - 1])
    fig, axs = plt.subplots(1, 4, figsize=(16, 3.6), gridspec_kw=dict(width_ratios=[1.3, 1, 1.3, 1]))
    for k, (x, lab, col) in enumerate([(reg, "regolare", BLUE), (lg - lg.mean(), "caotico", RED)]):
        axs[2 * k].plot(x[:120], color=col, lw=1); off(axs[2 * k]); T(axs[2 * k], f"segnale {lab}")
        p, q = pq(x); axs[2 * k + 1].plot(p, q, color=col, lw=0.5); off(axs[2 * k + 1])
        T(axs[2 * k + 1], "passeggiata:\n" + ("resta in un recinto, K≈0" if k == 0 else "si allontana, K≈1"))
    save(fig, "a14_01test.png")


def lambda_max():
    rng = np.random.default_rng(0)
    fig, axs = plt.subplots(1, 3, figsize=(15, 3.8))
    for ax, sd, lab, col in [(axs[0], 0.02, "covarianze tutte simili → λmax lontano da 1", BLUE),
                             (axs[1], 0.12, "covarianze molto disperse → λmax vicino a 1", RED)]:
        C = rng.normal(0.02, sd, 3000)
        ax.hist(C, 60, color=col, alpha=0.7); ax.axvline(0, color=INK2, lw=0.8); ax.set_xlim(-0.45, 0.45)
        ax.set_yticks([]); ax.set_xlabel("covarianza tra coppie di canali"); T(ax, lab)
    ax = axs[2]
    w = np.linspace(0, 1, 200); N = 19
    ax.plot(w, np.sqrt(1 - np.sqrt(1 / (1 + N * w ** 2))), color=INK, lw=2)
    ax.axhline(1, color=RED, ls="--", lw=1); ax.set_xlabel("larghezza w (SD covarianze / varianza media)")
    ax.set_ylabel("λmax"); T(ax, "più larghe → più vicino all'instabilità")
    fig.tight_layout(); save(fig, "a14_lambdamax.png")


def lz():
    fig, ax = plt.subplots(figsize=(13, 2.6)); off(ax)

    def phrases(s):
        out, i = [], 0
        while i < len(s):
            k = 1
            while i + k <= len(s) and s[i:i + k] in s[:i + k - 1]:
                k += 1
            out.append(s[i:i + k]); i += k
        return out
    rng = np.random.default_rng(4)
    for row, (s, lab) in enumerate([("01" * 12, "regolare"), ("".join(rng.choice(["0", "1"], 24)), "casuale")]):
        ph = phrases(s); x = 0.02
        ax.text(0.0, 0.75 - row * 0.5, f"{lab}:", fontsize=11, weight="bold", ha="right")
        for k, p in enumerate(ph):
            ax.text(x, 0.75 - row * 0.5, p, fontsize=13, family="DejaVu Sans Mono", color=[BLUE, ORANGE][k % 2])
            x += 0.024 * len(p) + 0.012
        ax.text(0.95, 0.75 - row * 0.5, f"{len(ph)} frasi", fontsize=11, ha="right")
    ax.set_xlim(-0.08, 1); ax.set_ylim(0, 1)
    save(fig, "a14_lz.png")


# ---------------------------------------------------------------- 15 circular shift
def circ_shift():
    t = np.linspace(0, 2, 500)
    rng = np.random.default_rng(1)
    fig, axs = plt.subplots(1, 2, figsize=(13, 3.6))
    x = [np.sin(2 * np.pi * 3 * t + ph) for ph in (0, 0.2, 0.4)]
    for k, y in enumerate(x):
        axs[0].plot(t, y - 2.4 * k, color=[INK, BLUE, ORANGE][k], lw=1.5)
    T(axs[0], "A  Originale: fasi allineate → R alto")
    shifts = [0, 140, 333]
    for a in axs:
        for pk in (np.arange(6) + 0.25) / 3:
            a.axvline(pk, color=INK2, ls=":", lw=0.8)
    for k, (y, s) in enumerate(zip(x, shifts)):
        axs[1].plot(t, np.roll(y, s) - 2.4 * k, color=[INK, BLUE, ORANGE][k], lw=1.5)
        if s:
            axs[1].text(2.02, -2.4 * k, f"ruotato di {s / 250:.2f} s", fontsize=8.5, va="center")
    T(axs[1], "B  Surrogato: ogni canale ruotato a caso → R di riferimento")
    for a in axs:
        off(a)
    save(fig, "a15_circular_shift.png")


# ---------------------------------------------------------------- 16 k-means states
def kmeans_states():
    from scipy.cluster.vq import kmeans2
    rng = np.random.default_rng(0)
    t = np.arange(0, 4, 0.004)
    X = np.c_[np.sin(2 * np.pi * 1.5 * t) + rng.normal(0, 0.35, t.size), np.cos(2 * np.pi * 1.5 * t) + rng.normal(0, 0.35, t.size)]
    cent, lab = kmeans2(X, 8, minit="++", seed=1)
    cols = plt.cm.tab10(np.arange(8))
    fig, axs = plt.subplots(1, 2, figsize=(13, 3.8), gridspec_kw=dict(width_ratios=[1, 1.8]))
    axs[0].scatter(X[:, 0], X[:, 1], s=4, c=cols[lab], lw=0)
    axs[0].scatter(cent[:, 0], cent[:, 1], s=60, c="k", marker="x")
    axs[0].set_xlabel("canale 1 (z)"); axs[0].set_ylabel("canale 2 (z)"); axs[0].set_aspect("equal")
    T(axs[0], "A  Ogni istante = un punto; k-means → 8 stati")
    ax = axs[1]
    ax.scatter(t[:500], lab[:500], c=cols[lab[:500]], s=6)
    ax.set_yticks(range(8)); ax.set_ylabel("stato"); ax.set_xlabel("time (s)")
    T(ax, "B  Il segnale diventa una sequenza di stati: si contano i passaggi i → j")
    fig.tight_layout(); save(fig, "a16_kmeans_states.png")


if __name__ == "__main__":
    for f in (fir_iir, concat, welch_hann, fixed_knee, boot_ci, median5, clauset_boot, vuong, nested,
              zero_one, lambda_max, lz, circ_shift, kmeans_states):
        f()
    print(sorted(p.name for p in OUT.glob("*.png")))
