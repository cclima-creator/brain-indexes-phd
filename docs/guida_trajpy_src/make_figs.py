"""Figure per la guida a trajpy: una per indice, su traiettorie simulate con proprieta' note."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import linregress

OUT = sys.argv[1]
rng = np.random.default_rng(7)
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.dpi": 150, "savefig.bbox": "tight"})
C = {"browniano": "#2b6cb0", "confinato": "#c05621", "diretto": "#2f855a", "sub": "#6b46c1",
     "super": "#b83280"}
N = 400


# ------------------------------------------------------------------ generatori (2D)
def brownian(n=N, d=2, s=1.0):
    return np.cumsum(np.vstack([np.zeros(d), rng.normal(0, s, (n - 1, d))]), 0)


def confined(n=N, R=4.0, d=2):
    r = np.zeros((n, d))
    for i in range(1, n):
        p = r[i - 1] + rng.normal(0, 1, d)
        r[i] = p if np.linalg.norm(p) < R else r[i - 1]
    return r


def directed(n=N, v=0.6, d=2):
    r = brownian(n, d)
    r[:, 0] += v * np.arange(n)
    return r


def fbm(n=N, H=0.5, d=2):
    """fBm esatto (Cholesky) con esponente di Hurst H: MSD ~ t^(2H)."""
    t = np.arange(1, n)
    k = np.arange(n - 1)
    g = 0.5 * (np.abs(k + 1) ** (2 * H) - 2 * np.abs(k) ** (2 * H) + np.abs(k - 1) ** (2 * H))
    cov = g[np.abs(k[:, None] - k[None, :])]
    L = np.linalg.cholesky(cov + 1e-10 * np.eye(n - 1))
    inc = L @ rng.normal(0, 1, (n - 1, d))
    return np.vstack([np.zeros(d), np.cumsum(inc, 0)])


def tamsd(r, lags):
    return np.array([np.mean(np.sum((r[l:] - r[:-l]) ** 2, 1)) for l in lags])


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png")
    plt.close(fig)


trajs = {"browniano": brownian(), "confinato": confined(), "diretto": directed(),
         "sub": fbm(H=0.3), "super": fbm(H=0.8)}
lab = {"browniano": "browniano (α=1)", "confinato": "confinato", "diretto": "diretto (deriva)",
       "sub": "subdiffusivo (α=0.6)", "super": "superdiffusivo (α=1.6)"}

# 0. panoramica dei tipi di moto
fig, ax = plt.subplots(1, 4, figsize=(11, 2.9))
for a, k in zip(ax, ["browniano", "confinato", "diretto", "sub"]):
    r = trajs[k]
    a.plot(r[:, 0], r[:, 1], color=C[k], lw=0.8)
    a.plot(*r[0], "ko", ms=4)
    a.plot(*r[-1], "s", color="k", ms=4)
    a.set_title(lab[k]); a.set_aspect("equal", "datalim"); a.set_xticks([]); a.set_yticks([])
fig.suptitle("Tipi di moto usati negli esempi (● inizio, ■ fine)", y=1.1)
save(fig, "00_tipi")

# 1. MSD
lags = np.unique(np.logspace(0, np.log10(N // 4), 25).astype(int))
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
r = trajs["browniano"]
l = 20
i = 60
ax[0].plot(r[:, 0], r[:, 1], color="0.75", lw=0.7)
for i0 in range(0, 300, 25):
    ax[0].annotate("", r[i0 + l], r[i0], arrowprops=dict(arrowstyle="->", color=C["browniano"], lw=1))
ax[0].set_title(f"Spostamenti con lo stesso lag τ = {l} passi")
ax[0].set_aspect("equal", "datalim"); ax[0].set_xticks([]); ax[0].set_yticks([])
for k in ["sub", "browniano", "super", "confinato", "diretto"]:
    m = tamsd(trajs[k], lags)
    ax[1].loglog(lags, m, "o-", ms=3, color=C[k], label=lab[k])
ax[1].set_xlabel("lag τ (passi)"); ax[1].set_ylabel("MSD(τ)")
ax[1].set_title("MSD: media dei |Δr|² su tutti i τ")
ax[1].legend(fontsize=7, frameon=False)
save(fig, "01_msd")

# 2. esponente anomalo
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
for k in ["sub", "browniano", "super"]:
    m = tamsd(trajs[k], lags)
    s = linregress(np.log(lags[:10]), np.log(m[:10]))
    ax[0].loglog(lags, m, "o", ms=3, color=C[k])
    ax[0].loglog(lags, np.exp(s.intercept) * lags ** s.slope, "-", color=C[k],
                 label=f"{lab[k]}: α stimato = {s.slope:.2f}")
ax[0].set_xlabel("log τ"); ax[0].set_ylabel("log MSD"); ax[0].legend(fontsize=7, frameon=False)
ax[0].set_title("α = pendenza in scala log-log")
# variabilita' di alpha su molte traiettorie corte vs lunghe
for n, ls in [(50, ":"), (400, "-")]:
    est = []
    for _ in range(150):
        rr = fbm(n, 0.5)
        lg = np.arange(1, max(3, n // 10))
        est.append(linregress(np.log(lg), np.log(tamsd(rr, lg))).slope)
    ax[1].hist(est, bins=25, histtype="step", lw=1.5, ls=ls, color=C["browniano"], label=f"N = {n} punti")
ax[1].axvline(1, color="k", lw=0.8)
ax[1].set_xlabel("α stimato (vero α = 1)"); ax[1].set_ylabel("n traiettorie")
ax[1].set_title("Con traiettorie corte α è molto rumoroso"); ax[1].legend(fontsize=8, frameon=False)
save(fig, "02_alpha")

# 3. MSD ratio
fig, ax = plt.subplots(figsize=(6, 3.4))
names = ["confinato", "sub", "browniano", "super", "diretto"]
vals = []
for k in names:
    m = tamsd(trajs[k], [2, 10])
    vals.append(m[0] / m[1] - 2 / 10)
ax.bar([lab[k] for k in names], vals, color=[C[k] for k in names])
ax.axhline(0, color="k", lw=0.8)
ax.set_ylabel("MSD(2)/MSD(10) − 2/10")
ax.set_title("MSD ratio: > 0 confinato/sub, ≈ 0 browniano, < 0 diretto/super")
plt.setp(ax.get_xticklabels(), rotation=20, fontsize=8)
save(fig, "03_msdratio")


# 4. dimensione frattale (Katz)
def katz(r):
    L = np.sum(np.linalg.norm(np.diff(r, axis=0), axis=1))
    d = np.max(np.linalg.norm(r[:, None] - r[None], axis=2))
    n = len(r) - 1
    return np.log(n) / (np.log(n) + np.log(d / L))


fig, ax = plt.subplots(1, 3, figsize=(11, 3.4))
for a, k in zip(ax, ["diretto", "browniano", "confinato"]):
    r = trajs[k]
    D = np.linalg.norm(r[:, None] - r[None], axis=2)
    i, j = np.unravel_index(D.argmax(), D.shape)
    a.plot(r[:, 0], r[:, 1], color=C[k], lw=0.7)
    a.plot(r[[i, j], 0], r[[i, j], 1], "k--", lw=1.2, label="d = distanza max")
    a.set_title(f"{lab[k]}\nD_f = {katz(r):.2f}")
    a.set_aspect("equal", "datalim"); a.set_xticks([]); a.set_yticks([])
ax[0].legend(fontsize=7, frameon=False, loc="lower right")
fig.suptitle("Dimensione frattale di Katz: log N / (log N + log(d/L)),  L = lunghezza del cammino", y=1.12)
save(fig, "04_fractal")

# 5. tensore di girazione, anisotropia, asimmetria
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
for a, k in zip(ax, ["browniano", "diretto"]):
    r = trajs[k]
    c = r.mean(0)
    T = np.cov((r - c).T, bias=True)
    lam, vec = np.linalg.eigh(T)
    lam, vec = lam[::-1], vec[:, ::-1]
    a.plot(r[:, 0], r[:, 1], color=C[k], lw=0.6, alpha=0.8)
    th = np.linspace(0, 2 * np.pi, 200)
    ell = c[:, None] + vec @ (np.sqrt(lam)[:, None] * 2 * np.vstack([np.cos(th), np.sin(th)]))
    a.plot(*ell, "k", lw=1.3)
    for q in range(2):
        a.annotate("", c + 2 * np.sqrt(lam[q]) * vec[:, q], c,
                   arrowprops=dict(arrowstyle="->", color="crimson" if q == 0 else "orange", lw=2))
    A2 = ((lam[0] - lam[1]) ** 2) / (lam.sum() ** 2)
    a.set_title(f"{lab[k]}\nλ₁={lam[0]:.0f}, λ₂={lam[1]:.0f}, anisotropia (2D) = {A2:.2f}")
    a.set_aspect("equal", "datalim"); a.set_xticks([]); a.set_yticks([])
fig.suptitle("Tensore di girazione: ellisse della nuvola di punti; frecce = autovettori (rosso = e₁)", y=1.12)
save(fig, "05_gyration")

# 6. curtosi della proiezione
fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
for k in ["browniano", "confinato", "diretto"]:
    r = trajs[k]
    rc = r - r.mean(0)
    lam, vec = np.linalg.eigh(np.cov(rc.T))
    p = rc @ vec[:, -1]
    K = np.mean((p - p.mean()) ** 4) / p.std() ** 4
    ax[0].hist(p / p.std(), bins=30, density=True, histtype="step", lw=1.5, color=C[k], label=f"{lab[k]}: K = {K:.2f}")
x = np.linspace(-4, 4, 200)
ax[0].plot(x, np.exp(-x ** 2 / 2) / np.sqrt(2 * np.pi), "k:", lw=1, label="gaussiana: K = 3")
ax[0].set_xlabel("posizione proiettata su e₁ (standardizzata)"); ax[0].legend(fontsize=7, frameon=False)
ax[0].set_title("Distribuzione delle posizioni lungo l'asse principale")
ex = {"uniforme (K=1.8)": rng.uniform(-1, 1, 20000), "gaussiana (K=3)": rng.normal(size=20000),
      "Laplace (K=6)": rng.laplace(size=20000)}
for nm, v in ex.items():
    ax[1].hist(v / v.std(), bins=60, range=(-5, 5), density=True, histtype="step", lw=1.5, label=nm)
ax[1].set_title("Riferimento: K basso = piatta, K alto = piccata e code lunghe")
ax[1].legend(fontsize=7, frameon=False)
save(fig, "06_kurtosis")

# 7. straightness ed efficienza
fig, ax = plt.subplots(1, 3, figsize=(11, 3.4))
for a, k in zip(ax, ["diretto", "browniano", "confinato"]):
    r = trajs[k][:150]
    st = np.linalg.norm(r[-1] - r[0]) / np.sum(np.linalg.norm(np.diff(r, axis=0), axis=1))
    ef = np.sum((r[-1] - r[0]) ** 2) / ((len(r) - 1) * np.sum(np.diff(r, axis=0) ** 2))
    a.plot(r[:, 0], r[:, 1], color=C[k], lw=0.8)
    a.annotate("", r[-1], r[0], arrowprops=dict(arrowstyle="->", color="k", lw=1.5, ls="--"))
    a.set_title(f"{lab[k]}\nS = {st:.2f}   E = {ef:.3f}")
    a.set_aspect("equal", "datalim"); a.set_xticks([]); a.set_yticks([])
fig.suptitle("Straightness S = |fine − inizio| / lunghezza;  efficienza E = |fine − inizio|² / ((N−1)·Σ|passo|²)", y=1.12)
save(fig, "07_straight")

# 8. gaussianita'
fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
steps = {"passi gaussiani": rng.normal(0, 1, (5000, 2)),
         "passi di Lévy (code lunghe)": rng.standard_t(5, (5000, 2)),
         "passi a lunghezza fissa": np.column_stack([np.cos(t := rng.uniform(0, 2 * np.pi, 5000)), np.sin(t)])}
cols = ["#2b6cb0", "#b83280", "#2f855a"]
for (nm, s), c in zip(steps.items(), cols):
    g = (2 / 3) * np.mean(np.sum(s ** 4, 1)) / np.mean(np.sum(s ** 2, 1)) ** 2 - 1
    ax[0].hist(s[:, 0] / s[:, 0].std(), bins=60, range=(-6, 6), density=True, histtype="step", lw=1.5, color=c,
               label=f"{nm}: g = {g:.2f}")
ax[0].set_yscale("log"); ax[0].set_xlabel("Δx standardizzato"); ax[0].legend(fontsize=7, frameon=False)
ax[0].set_title("Distribuzione dei passi (scala log)")
r = np.cumsum(steps["passi di Lévy (code lunghe)"][:300], 0)
ax[1].plot(r[:, 0], r[:, 1], color=cols[1], lw=0.8)
ax[1].set_title("Traiettoria con salti rari e grandi: g > 0")
ax[1].set_aspect("equal", "datalim"); ax[1].set_xticks([]); ax[1].set_yticks([])
save(fig, "08_gauss")

# 9. velocita' e VACF
fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
taus = np.arange(0, 30)


def vacf(v, taus):
    return np.array([np.mean(np.sum(v[t:] * v[:len(v) - t], 1)) for t in taus])


def ou_vel(n, tau_c):
    v = np.zeros((n, 2))
    a = np.exp(-1 / tau_c)
    for i in range(1, n):
        v[i] = a * v[i - 1] + np.sqrt(1 - a ** 2) * rng.normal(size=2)
    return v


for nm, v, c in [("browniano (passi indipendenti)", np.diff(brownian(3000), axis=0), C["browniano"]),
                 ("persistente (memoria della direzione)", ou_vel(3000, 6), C["super"]),
                 ("confinato (rimbalza indietro)", np.diff(confined(3000, R=2.5), axis=0), C["confinato"])]:
    cv = vacf(v, taus)
    ax[0].plot(taus, cv / cv[0], "o-", ms=3, color=c, label=nm)
ax[0].axhline(0, color="k", lw=0.7); ax[0].set_xlabel("lag τ"); ax[0].set_ylabel("VACF(τ)/VACF(0)")
ax[0].set_title("Autocorrelazione della velocità"); ax[0].legend(fontsize=7, frameon=False)
v = ou_vel(3000, 6)
cv = vacf(v, np.arange(200))
ax[1].fill_between(np.arange(200), cv, color=C["super"], alpha=0.3)
ax[1].plot(np.arange(200), cv, color=C["super"])
ax[1].axhline(0, color="k", lw=0.7)
ax[1].set_title(f"Green–Kubo: D = (1/d)·∫ VACF dτ  (area = {cv.sum():.1f})")
ax[1].set_xlabel("lag τ")
save(fig, "09_vacf")

# 10. spettro
fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
t = np.arange(512) * 0.1
r = np.column_stack([3 * np.sin(2 * np.pi * 0.4 * t), 3 * np.cos(2 * np.pi * 0.4 * t)]) + np.cumsum(rng.normal(0, 0.3, (512, 2)), 0)
ax[0].plot(r[:, 0], r[:, 1], color=C["diretto"], lw=0.7)
ax[0].set_title("Moto rotatorio + rumore"); ax[0].set_aspect("equal", "datalim"); ax[0].set_xticks([]); ax[0].set_yticks([])
F = np.fft.rfft(r[:, 0] - r[:, 0].mean())
f = np.fft.rfftfreq(len(t), 0.1)
ax[1].plot(f[1:], 2 * np.abs(F[1:]) / len(t), color=C["diretto"])
ax[1].axvline(0.4, color="k", ls=":", lw=1)
ax[1].set_xlabel("frequenza (1/unità di tempo)"); ax[1].set_ylabel("ampiezza di x")
ax[1].set_title("FFT della coordinata x: picco alla frequenza dominante")
save(fig, "10_fft")

# 11. confinamento
fig, ax = plt.subplots(figsize=(6, 3.4))
x = np.linspace(-8, 8, 400)
for tt, c in [(1, "#90cdf4"), (4, "#4299e1"), (16, "#2b6cb0")]:
    p = np.exp(-x ** 2 / (4 * tt)) / np.sqrt(4 * np.pi * tt)
    ax.plot(x, p, color=c, label=f"D·t = {tt}")
    ax.fill_between(x, p, where=np.abs(x) < 2, color=c, alpha=0.25)
ax.axvline(-2, color="k", ls=":"); ax.axvline(2, color="k", ls=":")
ax.set_title("P(|x| < r₀) = area colorata; trajpy restituisce 1 − P")
ax.legend(fontsize=8, frameon=False); ax.set_xlabel("x")
save(fig, "11_confinement")

# 12. 4D: come guardarlo
r4 = np.column_stack([fbm(300, 0.7, 2), confined(300, 3.0, 2)])
fig = plt.figure(figsize=(11, 3.6))
ax = fig.add_subplot(1, 3, 1, projection="3d")
sc = ax.scatter(r4[:, 0], r4[:, 1], r4[:, 2], c=r4[:, 3], s=4, cmap="viridis")
ax.plot(r4[:, 0], r4[:, 1], r4[:, 2], color="0.6", lw=0.4)
ax.set_title("3 assi + colore = Chaos", fontsize=9)
ax.set_xlabel("Power"); ax.set_ylabel("Avalanches"); ax.set_zlabel("Synchrony")
ax2 = fig.add_subplot(1, 3, 2)
lam = np.linalg.eigvalsh(np.cov(r4.T))[::-1]
ax2.bar([f"λ{i + 1}" for i in range(4)], lam, color="#4a5568")
ax2.set_title("Autovalori del tensore di girazione 4×4", fontsize=9)
ax3 = fig.add_subplot(1, 3, 3)
lg = np.arange(1, 60)
for q, c, nm in zip(range(4), ["#c05621", "#2b6cb0", "#2f855a", "#6b46c1"], ["Power", "Avalanches", "Synchrony", "Chaos"]):
    m = np.array([np.mean((r4[l:, q] - r4[:-l, q]) ** 2) for l in lg])
    ax3.loglog(lg, m, color=c, label=nm)
ax3.loglog(lg, tamsd(r4, lg), "k", lw=2, label="totale (4D)")
ax3.set_title("MSD per asse vs totale", fontsize=9); ax3.legend(fontsize=7, frameon=False)
fig.suptitle("Traiettoria 4D simulata: Power e Avalanches superdiffusivi, Synchrony e Chaos confinati", y=1.04)
save(fig, "12_4d")
print("ok")
