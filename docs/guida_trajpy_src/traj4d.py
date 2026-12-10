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
    T = np.cov((r - r.mean(0)).T, bias=True)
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
