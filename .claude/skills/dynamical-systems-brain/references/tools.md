# Software (Python unless noted)

| task | tool | note |
|---|---|---|
| PCA, Isomap, LLE, spectral embedding | `scikit-learn` | linear and classical nonlinear embeddings |
| UMAP, PHATE | `umap-learn`, `phate` | visualization; distances not preserved |
| intrinsic dimension (TwoNN, MLE, CorrInt, ...) | `scikit-dimension` (`skdim`) | compare several estimators |
| delay embedding, persistent homology | `giotto-tda`, `ripser`, `teaspoon` | topology of trajectories |
| Lyapunov, correlation dimension, DFA, Hurst | `nolds`, `neurokit2` | short noisy data: interpret with surrogates |
| recurrence quantification | `pyrqa`, `pyunicorn` | RQA, recurrence networks |
| HMM, switching LDS, rSLDS | `ssm` (Linderman lab), `dynamax` (JAX), `hmmlearn`, `osl-dynamics` (MEG/EEG HMM, DyNeMo) | |
| GPFA | `elephant` | spikes |
| LFADS | `lfads-torch` | spikes / trials |
| CEBRA | `cebra` | contrastive embeddings with behaviour/time labels |
| SINDy | `pysindy` | equation discovery |
| Koopman / DMD | `pydmd`, `pykoopman` | linear operator approximation |
| whole-brain models | The Virtual Brain (`tvb-library`), `neurolib`, `BrainPy` | |
| bifurcation analysis | AUTO / `PyDSTool`, XPPAUT (C), MatCont (MATLAB) | |
| chaos benchmark systems | `dysts` | test methods on known attractors |
| aperiodic / 1/f | `specparam` (FOOOF) | |
| EEG/MEG pipeline | `mne`, `mne-connectivity` | already used in this repository |
