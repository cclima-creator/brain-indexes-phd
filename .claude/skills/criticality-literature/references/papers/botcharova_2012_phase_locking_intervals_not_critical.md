# Power-law distribution of phase-locking intervals does not imply critical interaction
- Maria Botcharova, Simon F. Farmer, Luc Berthouze, 2012, Physical Review E 86:051920. DOI: 10.1103/PhysRevE.86.051920
- Drive: not on Drive (full text via Undermind, cite key Bot12)
- Type: model / method (critic of a synchrony-criticality marker)
- Read: full (via Undermind full-text reader)

## Question
Is a power-law distribution of phase-locking intervals (PLIs) specific to critical (collective) interaction between oscillators? Is global lability of synchronisation (GLS) a better marker?

## Data and methods
- Kuramoto model, N = 44 oscillators, ω ~ N(0,1), all start at phase 0, deterministic (no noise). K = 0, 1.596 (theoretical K_c for N → ∞), 2 (effective K_c of the finite system), 4 (and 3 for GLS).
- "Independent pairs" null model: 1000 pairs, each internally coupled (dΔ/dt = Δω − K sinΔ), Δω ~ N(0,2); pairs do not interact → no global order parameter, no collective critical point; each pair locks when K > |Δω|.
- 1000 s simulations. Hilbert–wavelet phase at scales 3–11 (125–0.25 Hz); phase difference from smoothed normalised wavelet cross-coefficients (moving average over 8 cycles of the top frequency of each scale).
- PLI = duration with |Δφ| < π/4. GLS = squared change between successive time points of the number of pairs significantly locked (|Δφ| < π/4 and coefficient magnitude > 1/2) (Shanahan/Kitzbichler-type measure).
- Model comparison: power law vs exponential vs lognormal on binned distributions by corrected AIC (no Clauset KS p-value).
- No DFA in this paper.

## Main results
- PLI: at K = 2 power law preferred at 4/9 scales (Kuramoto) and **5/9 (independent pairs)**; at K_c 3/9 vs 4/9. Power laws also appear away from criticality → PLI cannot separate critical from non-critical interaction.
- Mechanism: pooling intervals from many pairs with different Δω (different characteristic locking times) gives a heavy-tailed mixture that looks power-law; thresholding also contributes.
- GLS: Kuramoto power law at 8/9 scales for K_c and K = 3 but only 2/9 at K = 0; independent pairs GLS changes little with K → GLS discriminates better, but it is not sharply sensitive to the critical region.

## Claims and evidence
Power-law PLI distributions (Kitzbichler 2009-type evidence for criticality in MEG/fMRI phase synchrony) are not evidence of criticality; a mixture of independent pair-wise processes reproduces them.

## Limitations and criticisms
- Stated: finite size; GLS interpretation depends on how "oscillators" are defined in data.
- Own: deterministic model, no noise and no volume conduction; AIC on binned histograms is weaker than MLE + KS + LLR. Still a strong, general point: mixtures of heterogeneous exponentials produce apparent power laws (same logic as Touboul & Destexhe for avalanches).

## Relevance to this project
- Axis Synchrony (`synchrony_criticality/`): if we compute phase-locking interval or synchrony-burst duration distributions across channel pairs, pooling pairs will produce heavy tails regardless of criticality; fit per pair or compare to a pair-wise independent surrogate; on scalp EEG, volume conduction adds zero-lag locking that inflates PLIs. Prefer GLS-like global measures or LRTC of phase-difference derivative (Botcharova 2015) with surrogates.

## Key equations
Kuramoto dθ_i/dt = ω_i + (K/N) Σ sin(θ_j − θ_i); PLI: −π/4 < Δφ < π/4.

## Related papers cited that we should know
Kitzbichler et al. 2009 PLoS CB (broadband criticality of human brain synchronisation; PLI and GLS); Shanahan 2010 (metastability); Clauset 2009.
