# Personalized dynamic network models of the human brain as a future tool for planning and optimizing epilepsy therapy
- Dallmer-Zerbe I, Jiruska P, Hlinka J. 2023. Epilepsia 64:2221-2238. DOI: 10.1111/epi.17690 (Critical Review, open access CC BY-NC). Drive: https://drive.google.com/file/d/1u2H2hXGSRvUYNP9LSnb_pT_UgES4exx1/view
- Type: review (nontechnical, "for a broad neuroscientific audience")
- Read: full text (18 pages, all sections, figure captions, Table 1, references 1-122). **Table 2 (in silico stimulation studies) was NOT extracted by Drive** (landscape table on p. 2233; the page came back empty). Its content below is reconstructed only from the main text that cites it (section 3.4). Table 1 came back as scrambled columns; the row-by-row reconstruction below was done by matching the order of the 13 rows in each column - check against the PDF before quoting a single cell.
- Context: this is the review whose reference list is the required reading list of this skill (`../dallmer_zerbe_2023_reading_list.md`). Authors are the Prague group (Institute of Computer Science CAS + 2nd Faculty of Medicine, Charles University) that also wrote Chang 2018 and Pérez-Cervera & Hlinka 2021.

## Question
Where do personalized ("patient-specific") nonlinear dynamic network models of the brain stand as tools for (1) epilepsy surgery planning (virtual resection, EZ localization, outcome prediction) and (2) brain stimulation design (parameters, timing, mechanisms), and what is needed before clinical use?

## Data and methods (of the review)
- Search: PubMed, keywords "seizure", "epilepsy", "abatement", "termination", "suppression", "control", "intervention", "treatment", "surgery", "stimulation", "computational model", "modeling", "model-based", "neural mass model", "neural field model", "brain network model", plus references of references.
- Inclusion: published before February 2023; nonlinear, "personalized" dynamic network model informed by human epilepsy data; seizure intervention as the primary focus. Linear/nonmechanistic network approaches (Ashourvan 2020 control, Gunnarsdottir 2022 source-sink, Kini 2019 virtual resection) are explicitly out of scope.
- Not a systematic review: no PRISMA flow, no quality scoring, no pooled statistics.

## Main content, section by section

### 1. Introduction - why personalization
- >50 million people with epilepsy; about one third pharmacoresistant, a fraction unchanged for decades despite new drugs. Surgery is limited by eligibility and unreliable EZ biomarkers; stimulation works but without mechanistic insight and rarely gives seizure freedom.
- The main obstacle is inter- AND intra-personal variability of seizures and treatment response -> personalization: patient data integrated into a general mechanistic model, decisions case by case.
- Shift from reductionist/molecular/static to dynamic whole-brain network views; Avanzini 2012 "system epilepsy" cited as part of this shift (relevant to photosensitivity).
- Dynamical systems theory = brain activity as an ordered sequence of transitions between states, driven by laws of motion plus endogenous/exogenous perturbations (noise). Models now replicate epileptic activity (Jirsa 2014, 2017), gauge seizure risk (Baud & Rao 2018, Baud 2018, Maturana 2020) and classify seizures into "dynamotypes" (Jirsa 2014, Saggio 2020).
- Key points box: models serve as test beds for safe, fast, patient-specific prediction of treatment outcome; several studies localize epileptogenic tissue and predict surgical outcome; they replicate stimulation effects "taking into account the temporal dynamics in seizure propensity".

### 2.1 EZ vs epileptogenic network (Fig. 1)
- Clinical EZ = area that must be removed/disconnected for seizure freedom; only inferred indirectly from seizure-onset zone, irritative zone, functional-deficit zone, HFO zone and lesion (Fig. 1A, from Tamilia 2017).
- Modelling view (Fig. 1B, from Bartolomei 2017): EZ network, propagation network, non-involved networks, including subcortical nodes. Stresses a spatially distributed set of regions and their dynamic interactions.
- The "ultimate test" of an EZ (does removal give seizure freedom?) cannot be done systematically in vivo but can be in silico (Grigsby 1998 first used simulated neural networks to predict lobectomy outcome).

### 2.2.1 Patient-specific network
- Structural connectivity (SC) from diffusion MRI tractography; functional (FC) or effective connectivity (EC) from scalp/intracranial EEG, MEG, fMRI; built from ictal, interictal-discharge or background data.
- Static network findings: global FC alterations worsen surgical outcome; strong connectivity favours diffuse onset; hubs are the brain's "Achilles' heel" (fast spread) (Janca 2021, Wilke 2011, Zubler 2015). These are static properties; dynamics must be added ("bringing the network to life").

### 2.2.2 Network dynamics; the bistable picture (Fig. 2)
- Each node = one or more equations; coupling via other nodes' variables. Small connectivity changes can change propensity to seize, seizure character and severity (Terry 2012).
- Simplest model: two stable states (interictal, ictal) (Lopes da Silva 2003). Two routes: (a) noise-driven jump -> in principle unpredictable; (b) slow drift of a critical parameter until the current state loses stability -> in principle predictable via critical slowing down (Scheffer 2009). Whether (b) is strong and common enough to be useful is "a matter of heated ongoing debate" (Baud 2018 / Maturana 2020 vs Chang 2018 vs Wilkat 2019).
- Unifying view (Jirsa 2014; Chang 2018; Pérez-Cervera 2021): excitability is itself dynamic and depends on population firing rate -> closed loop, hysteresis: excitability rises slowly while firing is low until the interictal state disappears (onset); during the seizure metabolic cost lowers excitability until the seizure state disappears (offset). This "reunites" noise and parameter change: a strong enough push can cause a transition anywhere in the cycle, but the probability grows with excitability.
- Fig. 2C ball-in-valley: C1 (very low excitability) and C5 (very high) = only one state; C3 = two equally stable states; C2/C4 = near (dis)appearance of a valley, the shallow valley is almost unstable and a previously "safe" push now causes a transition (C4: raised seizure probability). Unstable state (separatrix) not observable under noise.
- Ictogenicity = probability of seizure emergence, linked to the (in)stability of the healthy state; first defined per region, later (section 3.2.1) as space- AND time-dependent.

### Model classes (section 2.2.2, Fig. 3)
Ordered from realistic to abstract:
1. Detailed neuronal network models (single neurons, e.g. neocortex) - biologically most realistic, computationally very demanding (Fig. 3A).
2. Neural mass models (NMM), intermediate complexity: Wendling 2002 (impaired dendritic GABA inhibition; fast onset activity), Suffczynski 2004 (bistable thalamocortical network for non-convulsive/absence phenomena) (Fig. 3B).
3. Whole-brain / brain network models (BNM) on a connectome (Fig. 3C), e.g. VEP (Jirsa 2017).
4. Phenomenological models capturing only key dynamical features: Epileptor (Jirsa 2014) and its 2-D reduction; Kalitzin 2010 bistable oscillator ("Z6"); theta model (canonical SNIC normal form used by Goodfellow/Terry group); Amari 1977 neural field.
5. Out of scope: linear network models for localization/control.
- Fig. 3 also shows one interictal discharge at the neuron, LFP/iEEG and EEG scales (adapted from Wendling 2016): simulated and real signals look alike at each scale.
- Many further arbitrary choices remain even after scale and abstraction are chosen (parameters and their values).

### 2.2.3 In silico resection (Fig. 4) and ictogenicity measures
- Pipeline: connectome -> node model fitted so the network reproduces seizure genesis, patterns and spread ("personalized ictogenesis") -> identify critical nodes -> lesion nodes/edges and measure change in propensity to seize.
- Outcome variables: theoretical (stability) or empirical (seizure frequency, time spent seizing). Brain Network Ictogenicity (BNI, Petkov 2014) = time spent in seizure state relative to a reference period (Lopes 2018); Node Ictogenicity (NI, Goodfellow 2016) = change in BNI on removing one node; predicts surgical outcome.

### 2.3 Table 1 - Human brain modelling in epilepsy surgery (13 studies, row-by-row reconstruction)
| study | n / epilepsy | data (modality, period) | model | connectivity | focus | outcome measure |
|---|---|---|---|---|---|---|
| An 2019 | 7 (possible overlap with Proix 2017 cohort per footnote "a" is for Goodfellow? - footnote a: potential overlap with Goodfellow 2016), partial, various | DW-MRI, peri-ictal | BNM Epileptor (Jirsa 2014) | SC | alternative resection for inoperable EZ; effectiveness, safety, minimal invasiveness | suppression ratio of seizure propagation (modularity analysis) |
| Cao 2022 (Front Neurol) | 13 (6 F), 10-54 y, focal, 3 lesional | HD-EEG, MEG, T1-MRI, CT; ictal | NMM theta model (Wendling-type family) | FC | minimal invasiveness, EZ localization | BNI, NI |
| Goodfellow 2016 | 16 (11 F), 19-59 y, various | iEEG, T1-MRI, CT; peri-ictal | NMM (Wendling 2002 family as listed) | FC | optimal resection, EZ, outcome prediction | BNI, NI, ΔBNI for several resected nodes |
| Hutchings 2015 | 22 + 39 controls, left mTLE with hippocampal sclerosis | DW-MRI; interictal | BNM (Kalitzin 2010) | SC | optimal resection, EZ | escape time (time until 3rd node enters seizure state), improvement after resection |
| Laiou 2019 | 20 (15 F), 10-66 y, 12 TLE | iEEG, T1-MRI, CT; peri-ictal | NMM theta model | FC | optimal resection strategy and site, outcome, minimal invasiveness | set ictogenicity and NI (genetic-algorithm minimization) |
| Liu & Li 2022 | 11, iEEG database, various | iEEG; interictal | BNM Kalitzin 2010 ("Z6") | EC | optimal resection, resected zone, outcome, neuromodulation | change in escape time |
| Lopes 2020 | 15 (9 F), EPILEPSIAE, 14 TLE + 1 FLE | scalp EEG source mapping, iEEG, MRI; ictal | NMM theta model | FC | electrode placement, lateralization, outcome | BNI, NI |
| Makhalova 2022 | 53 (28 F), 15-60 y, various | T1, DW-MRI, SEEG; interictal-ictal | BNM "VEP", Epileptor | SC | optimal resection, EZ, outcome | region epileptogenicity by fitting SEEG features |
| Olmi 2019 | same as Proix 2017 | pre-ictal, ictal | BNM Epileptor | SC | optimal disconnection to stop propagation, PZ, minimal invasiveness | linear stability analysis |
| Proix 2017 | 15 (6 M) + 5 controls, 22-56 y, partial | T1, DW-MRI, SEEG; pre-ictal, ictal | BNM Epileptor | SC | optimal resection, PZ, outcome | linear stability analysis |
| Sinha 2017 | 6 (reported as "N = 6, 7 F" - an inconsistency in the table), complex partial | ECoG; interictal | BNM Kalitzin 2010 | FC | optimal resection, EZ, outcome | node seizure likelihood (inverse mean escape time over noise realizations) |
| Yang 2018 | 10 (5 M), partial, seizure-free after resection | SEEG; peri-ictal | NMM Wendling 2002 | EC | EZ localization | maximum node out-degree |
| Sip 2021 | 50 (26 F), various (overlap with Proix 2017) | T1, DW-MRI, SEEG; interictal, ictal | BNM phenomenological (Jirsa 2014) | SC | propagation, optimal resection, EZ, outcome | epileptogenicity via model fitting; number of post-operative seizing regions |

Summary of the table: three model families dominate - Epileptor/VEP (Marseille, SC from dMRI), Wendling/theta NMMs with FC (Exeter/Bern/Goodfellow-Terry), Kalitzin bistable oscillators (Newcastle/Kaiser, Hutchings, Sinha, Liu). Samples 6-53 patients.

### 2.3.1 Prediction of surgical outcome (numbers reported)
- Sensitivity/specificity for individual outcome 0.71-0.92 (Goodfellow 2016, Laiou 2019, Sinha 2017). Virtual resection did not always abolish model seizures (Sip 2021).
- Overlap of high-ictogenicity nodes with resected nodes is higher in good-outcome patients (Laiou 2019, Liu & Li 2022). Pre-to-post virtual-resection ictogenicity of the actually resected nodes predicts outcome (Goodfellow 2016, Sinha 2017, Sip 2021).
- Static measures (average degree, max out-degree, centrality) correlate with simulated NI, supporting hub targeting (Laiou 2019, Yang 2018), BUT high-"dynamic" and high-"static" nodes do not necessarily coincide (Laiou 2019) -> the dynamic model adds information.
- EZ replication: in seizure-free cases identified EZ = resected EZ, accuracy 82.86%, detection rate 85.29% (Yang 2018). Propagation zones predicted (Proix 2017; Gerster 2021) and used to choose resection (Sip 2021; Millán 2022).
- Non-invasive: optimal resection predicted from MEG/EEG (Cao 2022 Front Neurol); MEG source modelling producing "virtual intracranial EEG" (Cao 2022 Nat Commun); with scalp EEG source space, outcome relates to correct lateralization (Lopes 2020) -> could guide electrode implantation.
- Method point the authors stress: comparison with random resection (or random networks, Lopes 2020) as null model - the same validation standard required in seizure prediction (Gadhoumi 2016).

### 2.3.2 Better surgical target selection
- Poor outcome correlates with the number of high-ictogenicity regions left unexplored by SEEG (Proix 2017).
- Alternative resection sites when EZ is inoperable, maximizing suppression of propagation with minimal loss of transmission capacity (An 2019). Disconnection rather than removal (Olmi 2019); classical disconnections (callosotomy, multiple subpial transection) rarely give seizure freedom except hemispherotomy. Targets may lie OUTSIDE the clinical EZ (Lopes 2020, An 2019, Wang 2015); distant connections can strongly change synchronization propensity (Orlandi 2013 "noise focusing"). Enabled by thermocoagulation, laser ablation, MR-guided focused ultrasound.

### 2.4 Ready for clinic? (authors' assessment)
- Pros: replicate EZ where resection worked; may help patients now ineligible or failed; minimally invasive propagation block.
- Cons: model tuning -> overfitting and poor generalizability; very small samples; testing targets outside the EZ in trials is hard; surgeons need unbiased, representative, large-cohort, (quasi-)prospective studies on non-selected patients with experimenters blinded to clinical decisions. First trials launched (EPINOV, Human Brain Project).

### 3.1 Stimulation: challenges
- Stimulation keeps the connectome intact, wider eligibility, adjustable; DBS, RNS, VNS, transcranial. Long-term seizure-frequency reduction about 50-69% (Fisher & Velasco 2014); strong dependence on protocol, target, parameters; large inter-patient variability with the same setup.
- Closed-loop (responsive) stimulation needs an input biomarker; no definite biomarker or cross-patient prediction/detection measure exists yet (Gadhoumi 2016; Walker 2016; Baumgartner 2018). Next target: automatic individual optimization of stimulation parameters.
- Two uses of in silico models: test bed for parameters/protocols (incl. closed-loop) and mechanism discovery (biomarkers, targets).

### 3.2 Timing and parameter optimization
- Stimulation, unlike surgery, is time-sensitive: location AND timing/pattern matter.
- 3.2.1 Seizure propensity fluctuates (intra-individual seizure variability: Kudlacek 2021, Schroeder 2020; circadian/multidien cycles: Karoly 2018, Cook 2014, Baud 2018, Maturana 2020). In the preictal state, carefully tuned low-amplitude stimulation can lower seizure likelihood (Pérez-Cervera 2021) while strong stimulation risks triggering one; interictally, many strategies can reinforce a still-resilient state.
- Paradoxes explained by the dynamical view (Fig. 2C): stimulation inhibitory in normal tissue can promote seizures if given during a seizure; depolarizing stimulation can stop a seizure by depolarization block (Bikson 2001, 2003, 2004; Jiruska 2010). Chang 2018: stimulation mimicking interictal discharges delays/suppresses seizures early in the interictal period (low excitability) but promotes/triggers them near the transition point (also Barbarosie & Avoli 1997, Jensen & Yaari 1988, Librizzi & de Curtis 2003).
- Conceptual update: ictogenicity is a property of a region at a given time, not a fixed regional property. This may explain heterogeneity of stimulation response; predictive value of ictogenicity markers still needs large-cohort validation.
- 3.2.2 Fitting: tune parameters until selected signal features match; minimize an error function between real and simulated features; fit on interictal or ictal data, with or without stimulation; optimization can include extra goals (limit stimulation time/intensity). Stimulation models need much more precise temporal dynamics than surgery models.

### 3.3-3.4 Stimulation targets, mechanisms, state of the art (Table 2 not extracted; studies named in text)
- Mina 2013 (Fig. 5): personalized thalamocortical model of a focal cortical dysplasia patient with DBS of the centromedian nucleus; three candidate mechanisms (thalamocortical feed-forward inhibition, short-term synaptic depression, inhibition of thalamic output via reticular nucleus). LFS (<2 Hz) needs FFI + short-term depression; HFS (>70 Hz) depends on thalamic output inhibition; IFS about 50 Hz. Mechanisms tested by removing them one at a time.
- Basu 2018: NMM predicting stimulation-evoked responses in human and non-human primate; test bed for parameter optimization (frequency-specific effects).
- Giannakakis 2020: noninvasive stimulation of more strongly connected and more excitable nodes gives stronger long-term connectivity change; effects differ between patient and healthy connectomes -> personalization needed.
- Stamoulis & Chang 2013: structured or random noise added "offline" to EEG and "online" in the model during ictal propagation; noise disrupts aberrant synchronization; timing of the noise strongly matters.
- Taylor 2015: optimal-control time-varying stimuli that abate simulated seizures with minimal input power (battery, side effects), patient-derived connectivity.
- Chang S 2021: data-driven hardware-in-the-loop system for online optimization; suppressed seizures in personalized models. Also Stanslaski 2022 closed-loop test environment; Sandler 2018 and Scheid 2021 as linear/time-windowed heuristics.
- In silico advantage: two strategies tested under identical initial conditions, impossible in human trials.
- Sunderam 2010 and Wang, Hutchings & Kaiser 2015 recommended as methodological frameworks.

### 3.5 and 4 - Open questions and recommendations (authors' own list)
1. Do current dynamical descriptions capture the fundamentals of epilepsy, in particular the exact mechanisms of seizure transition?
2. In what sense does a specialized epileptogenic network exist, and how far can it be inferred from available data and methods?
3. Recording modality bias: limited iEEG coverage, ECoG vs SEEG give different connectivity (Bernabei 2021).
4. Model choice: predictions can be inconsistent across models (Junges 2020).
5. Implicit assumptions: does presurgical connectivity remain after surgery?
6. Why do so different and so simplified models, built with many (sometimes arbitrary) choices, reach similarly high predictive values? Which methodological choices determine predictive value? (They find it "almost intriguing".)
7. Recommendations: unbiased, (quasi-)prospective, multicentre, large and representative cohorts; blinded comparison of model-predicted vs actual stimulation efficacy; random-resection/random-network null comparisons; take the timing of stimulation relative to current ictogenicity/resilience into account; see Zaveri 2020 (ICTALS debates) and Lopes 2018 discussion.

## Claims about criticality / dynamics and the evidence behind them
- Seizures = transitions between coexisting states; mechanism mixes noise and slow parameter drift; excitability varies on several timescales. Evidence: cited models and in vitro work (Chang 2018), not new data.
- Critical slowing down as warning is explicitly flagged as debated (Maturana 2020 vs Wilkat 2019).
- Ictogenicity is time-dependent; the same perturbation can delay or trigger a seizure depending on the distance to the transition (Chang 2018, Pérez-Cervera 2021).
- No claim about "brain criticality" in the avalanche/SOC sense; "critical" here means bifurcation/transition point.

## Limitations and criticisms
- Stated: overfitting, small n, retrospective, model-choice dependence, coverage bias, untested post-surgical connectivity assumptions, no definite biomarker for closed-loop.
- Own: narrative review, no risk-of-bias assessment; reported accuracies (0.71-0.92) come from 6-53-patient retrospective studies without independent test sets, so they are likely optimistic; several samples overlap (Proix/Olmi/Sip/An; Goodfellow/An per footnote). The review is focal-epilepsy and surgery centred; generalized and reflex epilepsies (including photosensitive) are not discussed except through Avanzini's "system epilepsy" citation. Stimulation discussed is electrical/invasive or transcranial; sensory stimulation (e.g. photic) as a probe is not considered, although Kalitzin 2010 (cited as a model) is exactly about that.

## Relevance to this project
- Axes: Chaos/dynamics (transition mechanisms, multistability), Synchrony (network propagation, hubs), indirectly Avalanches (excitability/distance to transition as the dynamical meaning of "near critical").
- PPR as a stimulus-provoked transition: Fig. 2C is the cleanest framework for our dataset. IPS is a repeated "push"; PS subjects would sit in C3-C4 (bistable, shallow interictal valley) and NPS in C1-C2. The prediction is that the SAME photic push gives a transition only when the valley is shallow -> a PPR is a readout of time-varying ictogenicity, not a fixed trait. Testable in our data: does PPR probability depend on time of day/session order/hyperventilation/sleep deprivation (proxies of slow excitability)? Do pre-PPR epochs (within the IPS train or before it) show reduced resilience (slower recovery after each flash, larger evoked response variance) compared with non-PPR trains in the same PS subject?
- "Ictogenicity is a property of a region at a time" -> we should compare PS subjects' trains that did vs did not elicit a PPR (within-subject) rather than only PS vs NPS (between-group).
- Null models: the authors insist on random-resection/random-network controls; for us, any index that "predicts" PPR needs surrogates (phase-randomized, time-shuffled train labels) and a within-subject baseline.
- Limits for us: all reviewed personalization relies on iEEG/SEEG/MEG or dMRI. With ~19 scalp channels, volume conduction and a 5-ICA-component reconstruction, our "network" has very few effective degrees of freedom: node-level ictogenicity or hub identification is not feasible; at most a 2-5 node phenomenological model (e.g. occipital vs frontal vs thalamic driver) fitted to global features. Lopes 2020 (scalp EEG source space) is the closest precedent and still used more channels. AC coupling removes the DC shifts that Epileptor-type models use to classify onset.
- Copy: the idea of fitting a model to features of the response to stimulation (section 3.2.2: "fit with or without stimulation") - our IPS responses (SSVEP harmonics, evoked amplitude by flash frequency) are a natural fitting target for a Kalitzin/Suffczynski-type bistable model.
- Avoid: claiming patient-level localization or prediction from our data; reporting accuracy without a null comparison.

## Key equations / definitions
- Ictogenicity: probability/propensity of a network (BNI) or node (NI) to generate seizures; BNI = fraction of time in seizure state in simulations; NI = relative change in BNI when a node is removed.
- Escape time: time for a node (or the 3rd node) to enter the seizure state from the interictal state under noise (Kalitzin-type models); seizure likelihood = 1 / mean escape time.
- EZ, PZ (propagation zone), seizure onset zone, irritative zone, functional deficit zone.

## Related papers cited that we should know
- Lopes da Silva et al. 2003 - noise vs parameter routes to seizures in bistable systems (already read).
- Kalitzin, Velis & Lopes da Silva 2010 - stimulation-based anticipation (note in this folder).
- Suffczynski, Kalitzin & Lopes da Silva 2004 - bistable thalamocortical model of absence (note in this folder).
- Wendling et al. 2002 - dendritic GABA impairment and fast onset activity (note in this folder).
- Terry, Benjamin & Richardson 2012 - nodes and networks in seizure generation (note in this folder).
- Amari 1977 - lateral-inhibition neural fields (note in this folder).
- Petkov 2014; Goodfellow 2016; Lopes 2018; Laiou 2019; Lopes 2020 - BNI/NI line (several read in this folder).
- Proix 2017; Olmi 2019; An 2019; Sip 2021; Makhalova 2022 - VEP line.
- Hutchings 2015; Sinha 2017; Liu & Li 2022 - Kalitzin-based escape-time line.
- Chang 2018; Pérez-Cervera & Hlinka 2021 - stimulation timing and resilience (read).
- Mina 2013 - thalamocortical DBS frequency effects in a personalized model.
- Junges 2020 - robustness of surgery predictions across models.
- Bernabei 2021 - ECoG vs SEEG connectivity differ.
- Zaveri 2020 - ICTALS network-theory controversies (read).
- Orlandi 2013 - noise focusing in cultures.
