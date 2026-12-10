"""Figure per la sezione 6 (spazio 4D Power, Avalanches, Synchrony, Chaos)."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import linregress
sys.path.insert(0, ".")
import traj4d as t

OUT = sys.argv[1]
rng = np.random.default_rng(11)
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.dpi": 150, "savefig.bbox": "tight"})
AX = ["Power", "Avalanches", "Synchrony", "Chaos"]
AXC = ["#c05621", "#2b6cb0", "#2f855a", "#6b46c1"]


def bm(n, d=1):
    return np.cumsum(np.vstack([np.zeros(d), rng.normal(size=(n - 1, d))]), 0)


def confined(n, R=2.5):
    r = np.zeros(n)
    for i in range(1, n):
        p = r[i - 1] + rng.normal()
        r[i] = p if abs(p) < R else r[i - 1]
    return r


def fbm1(n, H):
    k = np.arange(n - 1)
    g = 0.5 * (np.abs(k + 1) ** (2 * H) - 2 * np.abs(k) ** (2 * H) + np.abs(k - 1) ** (2 * H))
    L = np.linalg.cholesky(g[np.abs(k[:, None] - k[None])] + 1e-10 * np.eye(n - 1))
    return np.concatenate([[0], np.cumsum(L @ rng.normal(size=n - 1))])


# ------------------------------------------------------------------ 13: rumore vs N e d; dinamiche miste
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
Ns = [15, 30, 60, 100, 200, 300]
for d, c, ls in [(1, "#a0aec0", "--"), (2, "#4299e1", "-"), (4, "#1a365d", "-")]:
    sd = []
    for N in Ns:
        sd.append(np.std([t.alpha_and_D(bm(N, d))[0] for _ in range(250)]))
    ax[0].plot(Ns, sd, "o" + ls, color=c, label=f"d = {d}")
ax[0].set_xscale("log"); ax[0].set_xticks(Ns); ax[0].set_xticklabels(Ns); ax[0].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
ax[0].set_xlabel("numero di punti indipendenti N"); ax[0].set_ylabel("deviazione standard di α stimato")
ax[0].set_title("Il rumore dipende da N, non dal numero di assi\n(moto browniano, α vero = 1)")
ax[0].legend(frameon=False)

n = 300
r = np.column_stack([bm(n)[:, 0] + 0.5 * np.arange(n), bm(n)[:, 0], confined(n), fbm1(n, 0.3)])
r = r / np.std(np.diff(r, axis=0), axis=0)  # stessi passi tipici su tutti gli assi
a_axis = [t.alpha_and_D(r[:, [q]])[0] for q in range(4)]
a_4d = t.alpha_and_D(r)[0]
ax[1].bar([f"{a}\n({k})" for a, k in zip(AX, ["deriva", "browniano", "confinato", "subdiffusivo"])], a_axis, color=AXC)
ax[1].axhline(a_4d, color="k", lw=2, label=f"α calcolato in 4D = {a_4d:.2f}")
ax[1].axhline(1, color="k", lw=0.8, ls=":")
for i, v in enumerate(a_axis):
    ax[1].text(i, v + 0.03, f"{v:.2f}", ha="center", fontsize=9)
ax[1].set_ylabel("α per asse")
ax[1].set_title("Assi con dinamiche diverse: il valore 4D\nè dominato dall'asse che si sposta di più")
ax[1].legend(frameon=False, fontsize=8, loc="upper right")
fig.savefig(f"{OUT}/13_rumore_dim.png"); plt.close(fig)

# ------------------------------------------------------------------ 14: finestre sovrapposte e rumore di stima
fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
fine = bm(4000, 1)[:, 0]
W = 20  # finestra = 2 s, passo = 0.1 s
over = np.convolve(fine, np.ones(W) / W, mode="valid")
nonover = over[::W]
lags = np.arange(1, 80)
m_over = np.array([np.mean((over[l:] - over[:-l]) ** 2) for l in lags])
ax[0].loglog(lags * 0.1, m_over, color="#b83280", lw=2, label="finestre 2 s, passo 0.1 s")
lg2 = np.arange(1, 12)
m_non = np.array([np.mean((nonover[l:] - nonover[:-l]) ** 2) for l in lg2])
ax[0].loglog(lg2 * 2.0, m_non, "o", color="#2b6cb0", label="finestre non sovrapposte")
ax[0].axvline(W * 0.1, color="k", ls=":", lw=1)
ax[0].text(W * 0.1 * 1.1, m_over.min(), "lag = durata\nfinestra", fontsize=8)
x = np.array([0.1, 0.8]); ax[0].loglog(x, m_over[0] * (x / 0.1) ** 2, "k--", lw=0.8)
ax[0].text(0.11, m_over[0] * 15, "pendenza 2", fontsize=8)
ax[0].set_xlabel("lag (s)"); ax[0].set_ylabel("MSD")
ax[0].set_title("Sovrapposizione: sotto la durata della finestra\nil moto sembra diretto (falso α ≈ 2)", fontsize=9)
ax[0].legend(fontsize=7, frameon=False, loc="upper left")

base = bm(400, 1)[:, 0]
lags = np.arange(1, 40)
for s, c in [(0, "#1a365d"), (1, "#4299e1"), (3, "#90cdf4")]:
    rr = base + rng.normal(0, s, len(base))
    m = np.array([np.mean((rr[l:] - rr[:-l]) ** 2) for l in lags])
    a = linregress(np.log(lags[:10]), np.log(m[:10])).slope
    ax[1].loglog(lags, m, color=c, lw=2, label=f"rumore di stima σ = {s}: α = {a:.2f}")
ax[1].set_xlabel("lag (finestre)"); ax[1].set_ylabel("MSD")
ax[1].set_title("Rumore nella stima degli indici:\nalza l'MSD ai lag piccoli e abbassa α", fontsize=9)
ax[1].legend(fontsize=7, frameon=False)

rr = base + rng.normal(0, 1, len(base))
v = np.diff(rr)
c = [np.mean(v[l:] * v[:len(v) - l]) for l in range(8)]
v0 = np.diff(base)
c0 = [np.mean(v0[l:] * v0[:len(v0) - l]) for l in range(8)]
ax[2].plot(range(8), np.array(c0) / c0[0], "o-", color="#1a365d", label="senza rumore")
ax[2].plot(range(8), np.array(c) / c[0], "o-", color="#4299e1", label="con rumore di stima")
ax[2].axhline(0, color="k", lw=0.7)
ax[2].set_xlabel("lag"); ax[2].set_ylabel("VACF normalizzata")
ax[2].set_title("Il rumore crea una VACF negativa al lag 1:\nsembra confinamento ma non lo è", fontsize=9)
ax[2].legend(fontsize=7, frameon=False)
fig.savefig(f"{OUT}/14_artefatti.png"); plt.close(fig)
print("ok", a_axis, a_4d)
