# Data-driven method to infer the seizure propagation patterns in an epileptic brain from intracranial electroencephalography
- Sip V, Hashemi M, Vattikonda AN, Woodman MM, Wang H, Scholly J, Medina Villalon S, Guye M, Bartolomei F, Jirsa VK. 2021. PLoS Computational Biology 17(2):e1008689. DOI: 10.1371/journal.pcbi.1008689. Source: PubMed Central PMC7920393 (full text; S1 Text with synthetic-data validation and tables not included). Authors verified against PubMed record PMID 33596194.
- Type: method (simplified whole-brain propagation model + hierarchical Bayesian inversion) validated on SEEG cohort
- Read: partial (main text and methods full; S1 Text not available)

## Question
SEEG samples only part of the brain. If seizures spread along structural connections, can partial SEEG observations of recruitment plus the patient's connectome be used to infer whether and when unobserved regions are recruited, and to estimate regional excitability?

## Data and methods
- 50 patients from La Timone (Marseille); T1 and diffusion MRI (64 or 200 directions, 3T). Custom 162-region parcellation (72 cortical + 9 subcortical per hemisphere), probabilistic tractography (MRtrix iFOD2, 15 million streamlines), fibre counts scaled by target-region volume, anterior-posterior hippocampus link boosted to the 98th percentile weight, normalized so the maximal row sum is 1.
- SEEG: only seizures longer than 30 s; 45 patients had at least one; 137 seizures from 44 patients used after mapping. Onset per bipolar channel: log-power in 1-12.4 Hz and 12.4-100 Hz normalized to 60 s preictal baseline; seizing if either band exceeds a five-fold change (delta = 5), smoothed with a 20 s window, segments shorter than 20 s removed. Channels mapped to nearest region (ambiguous contacts discarded); median onset per region. Onsets shifted so first region seizes at 30 s; t_lim = 90 s (60 s window ~ median seizure duration 65.95 s).
- Model: each region has a slow variable that only increases; rate depends on regional excitability c_i and on the summed weighted input from regions already seizing (Heaviside). Region seizes when z crosses 1. The excitation function is an exponentiated bilinear function with 4 hyperparameters, constrained to increase with c.
- Inference: Stan NUTS. Multi-seizure hierarchical model learns shared hyperparameters q (two folds of 22 patients, at most 2 seizures per patient, cross-fold use of q). Single-seizure model infers c ~ N(0,1) per seizure. Observation noise sigma_t = 5 s.
- Validation: leave-one-region-out (predict state and onset of a held-out observed region) against two simpler estimates (unweighted mean of other observed regions; connectome-weighted mean). Resection comparison in operated patients (regions resected > 50%) with Engel outcome.

## Main results
- Leave-one-out over 3027 inferences: median state prediction accuracy 80.5%, onset accuracy (within T = 5 s) 29.9%.
- Inference beats the unweighted empirical estimate but is on the same level as the connectome-weighted estimate; prediction worse for weakly connected regions.
- Resection (n = 18): relative reduction of seizing regions after virtual resection larger for Engel I-II than III-IV (Mann-Whitney U = 67, n = 10 vs 8, p = 0.019). Virtual resection rarely stopped seizures entirely.
- High-excitability regions (c > 2) overlapped with resections; precision-recall ordering by outcome class II > I > IV > III (so not monotone with outcome).
- Inferred recruitment patterns are often widespread, which the authors attribute partly to the unbiased-implantation assumption.

## Claims about criticality / dynamics and the evidence behind them
- Claim: large-scale spatio-temporal seizure organization is substantially shaped by the structural connectome. Evidence: connectome-weighted estimates and the model predict held-out regions better than structure-free estimates. Note the simple weighted average already captures this; the dynamical model adds no predictive gain.
- Seizure dynamics are reduced to a threshold crossing of a monotone slow variable (an Epileptor-like slow permittivity abstraction); no offset, no fast dynamics, no bifurcation structure is modelled. The authors state the micro/meso complexity is hidden in one excitability parameter.
- Excitability inferred is seizure-specific, not patient-specific; links to the epileptogenic zone are suggestive (n = 18) not proven.

## Limitations and criticisms
- Binary seizing/non-seizing state; regions assumed to keep seizing until t_lim; single shared t_lim and excitation function across all patients and seizure types (focal and secondarily generalized mixed).
- Normal prior on excitability (justified by maximum entropy/central limit arguments) may misfit lesional cases with bimodal epileptogenicity.
- Implantation is clinically biased, not random; the leave-one-out framework cannot validate predictions for hidden regions, which are the actual target.
- Onset detection relies on an arbitrary five-fold power threshold; seizures < 30 s excluded.
- Small resection cohort; outcome association weak and non-monotone.
- Authors note non-invasive use requires source inversion of whole propagating seizures, which they consider not yet solved.

## Relevance to this project
- The PPR is an evoked, usually brief, generalized or posterior-onset discharge; the 30 s minimum duration and t_lim logic would exclude most PPRs, so the method does not transfer directly.
- The authors explicitly say scalp EEG would need reliable source reconstruction of extended, time-varying sources. With ~19 channels, strong volume conduction and our 5-ICA reconstruction (rank ~5 data), region-level onset times over a 162-region parcellation are not identifiable; at most a few coarse regions (occipital vs frontal/central) could be used.
- Useful conceptually: "spread follows structural connections" predicts a stereotyped posterior-to-anterior recruitment order for occipital-onset PPR; we could test whether PPR onset latency differences across channel groups (or ICA components) follow a consistent order across trials, while keeping in mind that volume conduction makes near-zero-lag "onsets" unreliable.
- The finding that a simple connectivity-weighted average equals the full model is a caution: before fitting dynamical models to PS vs NPS EEG, compare with trivial statistical baselines.

## Key equations / definitions
- dz_i/dt = f_q(c_i, sum_j w_ij H(z_j - 1)), z_i(0) = 0; onset t_i = min{t : z_i(t) >= 1}; region non-seizing if t_i > t_lim = 90 s.
- f_q(c, y) = exp(bilinear interpolation over c in [-1, 1], y in [0, 1]), increasing in c.
- State accuracy = posterior probability that predicted state (t_i < t_lim) matches the held-out truth; onset accuracy = posterior probability |t_i - t_true| < 5 s.

## Related papers cited that we should know
- Refs. 30, 32 (regional parameter inference linking models to intracranial recordings; authors not named in text read here) and Ref. 33 (whole-brain-scale inference).
- Ref. 4 (two-band epileptogenicity quantification underlying the onset detection).
- Ref. 67 (review of seizure models across scales).
