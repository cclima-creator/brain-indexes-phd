import numpy as np
from scipy.stats import linregress


def tamsd(r, lags):
    """MSD mediato nel tempo per traiettoria r di forma (N, d)."""
    return np.array([np.mean(np.sum((r[l:] - r[:-l]) ** 2, axis=1)) for l in lags])


def alpha_and_D(r, dt=1.0, max_lag=None):
    """Esponente anomalo e coefficiente di diffusione dai primi lag del TAMSD."""
    n, d = r.shape
    lags = np.arange(1, max_lag or max(4, n // 10))
    m = tamsd(r, lags)
    fit = linregress(np.log(lags * dt), np.log(m))
    D = m[0] / (2 * d * dt)  # D dal primo lag: MSD(dt) = 2 d D dt
    return fit.slope, D


def gyration(r):
    """Tensore di girazione d x d e autovalori in ordine decrescente."""
    T = np.atleast_2d(np.cov((r - r.mean(0)).T, bias=True))
    lam, vec = np.linalg.eigh(T)  # simmetrico: autovalori reali >= 0
    return T, lam[::-1], vec[:, ::-1]


def anisotropy(lam):
    """Anisotropia di forma in d dimensioni: 0 = sferica, 1 = tutta su un asse."""
    d = len(lam)
    return d / (d - 1) * np.sum((lam - lam.mean()) ** 2) / np.sum(lam) ** 2


def kurtosis_main_axis(r):
    _, _, vec = gyration(r)
    p = (r - r.mean(0)) @ vec[:, 0]
    return np.mean((p - p.mean()) ** 4) / p.var() ** 2


def gaussianity(r):
    """0 per passi gaussiani in qualsiasi dimensione d."""
    dr = np.diff(r, axis=0)
    d = r.shape[1]
    return (d / 3) * np.mean(np.sum(dr ** 4, 1)) / np.mean(np.sum(dr ** 2, 1)) ** 2 - 1


def straightness(r):
    return np.linalg.norm(r[-1] - r[0]) / np.sum(np.linalg.norm(np.diff(r, axis=0), axis=1))


def efficiency(r):
    return np.sum((r[-1] - r[0]) ** 2) / ((len(r) - 1) * np.sum(np.diff(r, axis=0) ** 2))


def katz_fd(r):
    L = np.sum(np.linalg.norm(np.diff(r, axis=0), axis=1))
    dmax = np.max(np.linalg.norm(r[:, None] - r[None], axis=2))  # O(N^2) in memoria
    n = len(r) - 1
    return np.log(n) / (np.log(n) + np.log(dmax / L))


def all_indices(r, dt=1.0):
    a, D = alpha_and_D(r, dt)
    _, lam, _ = gyration(r)
    return dict(alpha=a, D=D, anisotropy=anisotropy(lam), kurtosis=kurtosis_main_axis(r),
                gaussianity=gaussianity(r), straightness=straightness(r),
                efficiency=efficiency(r), fractal_dim=katz_fd(r))


def participation_ratio(r):
    """Numero effettivo di dimensioni usate dalla traiettoria (da 1 a d)."""
    _, lam, _ = gyration(r)
    return np.sum(lam) ** 2 / np.sum(lam ** 2)


def zscore_axes(r, ref=None):
    """z-score di ogni asse; ref = punti di riferimento comuni (es. tutte le finestre di tutti i soggetti)."""
    ref = r if ref is None else ref
    return (r - ref.mean(0)) / ref.std(0)


def per_axis(r, fn):
    """Applica un indice a ogni asse separatamente: un valore per Power, Avalanches, Synchrony, Chaos."""
    return [fn(r[:, [q]]) for q in range(r.shape[1])]


def shuffled_surrogate(r, rng):
    """Permuta i passi in modo indipendente su ogni asse: rompe gli accoppiamenti tra assi."""
    dr = np.diff(r, axis=0)
    dr = np.column_stack([rng.permutation(dr[:, q]) for q in range(r.shape[1])])
    return np.vstack([r[:1], r[0] + np.cumsum(dr, axis=0)])


# Esempio con r = array (N, 4): colonne Power, Avalanches, Synchrony, Chaos
# r = zscore_axes(r, ref=tutte_le_finestre)
# ind4d = all_indices(r, dt=durata_passo_s)
# alpha_per_asse = per_axis(r, lambda x: alpha_and_D(x)[0])
# pr = participation_ratio(r)
# rng = np.random.default_rng(0)
# pr_null = [participation_ratio(shuffled_surrogate(r, rng)) for _ in range(200)]
