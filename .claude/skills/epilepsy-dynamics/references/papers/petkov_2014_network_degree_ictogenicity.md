# A critical role for network structure in seizure onset: a computational modeling approach
- Petkov G, Goodfellow M, Richardson MP, Terry JR. 2014. Frontiers in Neurology 5:261. DOI: 10.3389/fneur.2014.00261. Source: PubMed Central PMC4259126 (full text XML; figures as captions only)
- Type: model (applied to functional networks from clinical scalp EEG)
- Read: full (main text, methods, figure captions; no supplementary)

## Question
Can the higher mean node degree of resting-state EEG functional networks in idiopathic generalized epilepsy (IGE), reported by Chowdhury et al. 2014, explain a higher propensity to generate seizures (ictogenicity) when those networks are used as the coupling of a bistable dynamical model?

## Data and methods
- Data (re-used from Chowdhury et al. 2014): 19-channel scalp EEG, 10-20 system, average reference, 256 Hz, band-pass 1-70 Hz, notch 48-52 Hz. 35 people with heterogeneous IGE, 40 healthy controls. One artifact-free eyes-closed 20 s resting segment per subject.
- Band: "low alpha" 6-9 Hz (where Chowdhury found group differences). Hilbert phase; phase-locking factor (PLF = PLV = mean phase coherence) for every electrode pair -> undirected weighted 19 x 19 network.
- Graph measures: mean degree MD (mean weighted degree), degree variance DV, local clustering coefficient CC.
- Surrogate networks: threshold the weighted matrix to a binary one with the same MD; then degree-preserving randomization (node swaps, Maslov-Sneppen type); 30 random binary networks per subject.
- Node model (Kalitzin "Z6" normal form): dZ/dt = (a|Z|^4 + b|Z|^2 + c + iω) Z + Σ_j G_ij Z_j + ε_i(t); {a, b, c, ω} = {-1, 2, -0.9, 1 + δω}, δω uniform in [-0.2, 0.2] to avoid artificial phase locking; G scaled by 0.1; independent white noise per node; each node bistable between a stable steady state (background) and a stable limit cycle (seizure).
- Seizure state = solution with local extrema of magnitude > 0.5. Brain network ictogenicity (BNI) = time each node spends on the limit cycle / simulation time, averaged over nodes. 30 simulations per network with random initial conditions.
- Statistics: Kruskal-Wallis, Bonferroni post hoc, p < 0.05.

## Main results
- MD of the binary surrogates matches the original MD per subject (Fig. 1); the patient > control MD difference survives; DV is higher in binary surrogates than in originals but the group difference is kept; CC difference is lost in surrogates (so clustering is not what drives the result).
- BNI is significantly higher for networks derived from patients than from controls (Fig. 4): higher MD -> faster escape from the background attractor to the seizure attractor. No effect sizes or exact p-values reported in the text.
- Higher MD together with higher DV = more hub-like nodes; authors suggest hubs that enter the seizure state drag the rest of the network.

## Claims about criticality / dynamics and the evidence behind them
- Generalized seizures are framed as noise-driven transitions in a bistable system (Lopes da Silva et al. 2003 scenario): no parameter change is needed; BNI is effectively an escape-time / occupancy measure.
- Claim: network structure alone (independent of node excitability) can raise ictogenicity. Evidence: only simulations on surrogate networks; no relation to actual seizure frequency, and the relatives of IGE patients (who also have higher MD, Chowdhury 2014) do not have seizures, which the authors themselves use to argue that network abnormality is necessary but not sufficient.

## Limitations and criticisms
- Stated: functional (not structural) networks; binary networks; result depends on noise level, initial conditions, coupling strength; not a model of real brain regions.
- Own: the coupling of the model is a functional-connectivity matrix from scalp EEG, which at 19 channels with average reference is heavily inflated by volume conduction and common reference (zero-lag PLF), so higher "MD" may partly reflect higher alpha power/SNR rather than stronger interaction. A higher MD trivially increases total input to each node in a linearly coupled bistable system, so the result is close to built-in (more coupling -> easier escape); no control matching total coupling strength with different topology. Single 20 s segment per subject; no effect sizes; BNI depends on arbitrary threshold 0.5 and simulation length.

## Relevance to this project
- Axis: Synchrony (PLV networks, node strength) and Chaos/criticality (bistability, escape). Our `synchrony_criticality/plv.py` and `phase_coherence.py::node_strength` compute the same quantities (mean degree = mean node strength of a PLF matrix); this is the exact pipeline we would need to replicate BNI on our data.
- PPR: BNI could be computed on PS vs NPS resting/pre-IPS EEG networks as a model-based "ictogenicity" of the scalp network; the PPR itself is a stimulus-provoked transition, so a natural extension is to add a periodic input (flash frequency) to ε(t) and measure whether PS-derived networks escape more readily at specific frequencies. Petkov's model has no stimulus term, so this would be new work.
- Avoid/check: with ~19 scalp channels, volume conduction and a 5-ICA-component reconstruction, PLF matrices will be strongly low-rank (at most ~5 independent sources), so mean degree is dominated by mixing. Use lag-insensitive measures (`synchrony_criticality/lag_insensitive.py`, imaginary coherence/wPLI) before building any model coupling matrix, and report power-matched controls. AC-coupled recordings are fine for 6-9 Hz.
- Note that their 6-9 Hz "low alpha" band overlaps the flash frequencies that most often provoke PPR (around 15-20 Hz is peak; 6-9 Hz is within the IPS range), so stimulus-locked SSVEP would inflate PLF during IPS: compute networks only outside stimulation or after removing the stimulus-locked response.

## Key equations / definitions
- dZ_i/dt = (a|Z_i|^4 + b|Z_i|^2 + c + iω) Z_i + Σ_j G_ij Z_j + ε_i(t)
- PLF_ij = (1/N_s) |Σ_k exp(iΔφ_ij(t_k))|
- BNI = mean over nodes of (time on limit cycle / total time)

## Related papers cited that we should know
- Chowdhury et al. 2014 (PLoS ONE) - higher mean degree of resting EEG networks in IGE and their unaffected relatives.
- Lopes da Silva et al. 2003 (Epilepsia) - bistability: seizures as noise-driven jumps between coexisting attractors.
- Kalitzin et al. 2010 (Epilepsy Res / IEEE TBME) - Z6 normal-form model of bistable seizure transitions; "relative impulse response" excitability.
- Benjamin et al. 2012 (J Math Neurosci) - escape times in small networks of bistable nodes depend on topology.
- Goodfellow, Schindler & Baier 2011/2012 - spatiotemporal intermittency / self-organized transient seizure models.
- Terry, Benjamin & Richardson 2012 (Epilepsia) - seizure generation: role of nodes and networks.
- Clemens et al. 2013 - no efficiency differences in JME resting EEG networks.
