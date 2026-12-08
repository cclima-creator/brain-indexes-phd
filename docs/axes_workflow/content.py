# -*- coding: utf-8 -*-
"""Text, references and index table shared by the Word document and the HTML page.

# in the reference lists = number of the reference in O'Byrne & Jerbi 2022 (Trends Neurosci),
as in Criticality_modelli_e_fasi_brain.docx. check=True: the EEG use was not re-read, verify
before citing.
"""

TITLE = "Construction of the four axes"
SUBTITLE = "Methodology workflow: from the criticality literature to one score per axis"

STEPS = [
    ("I", "Categories",
     "From the criticality and dynamical-systems literature we identify three families of phase "
     "transitions: avalanches, synchronization, chaos. A fourth axis, Power, is added: most EEG "
     "studies use classic spectral statistics, so this axis lets us compare with that literature "
     "and validate the analysis."),
    ("II", "Indexes per axis",
     "For each of the four categories we collect the indexes that are commonly accepted in the "
     "literature and already applied to EEG."),
    ("III", "Remove redundancy",
     "For each database and each axis we compute the correlation between all its indexes. The "
     "acceptance threshold is left to the user; we advise keeping only one index of every pair "
     "with |ρ| > 0.8."),
    ("IV", "PCA → axis",
     "On the remaining indexes we compute the principal components on the database and keep the "
     "first one: PC1 is the axis, and its weights give the composition of the axis."),
]

CATEGORY_NOTE = {
    "Avalanches": "Cascades of activity whose sizes and durations follow power laws at the critical "
                  "point; control parameter: branching ratio σ (σ = 1 critical).",
    "Synchronization": "Transition from asynchronous to synchronous oscillations; control parameter: "
                       "coupling K. Near Kc synchrony fluctuates the most (metastability).",
    "Chaos": "Transition between ordered and chaotic dynamics (edge of chaos); control parameter: gain "
             "or spectral radius g; largest Lyapunov exponent λ = 0 at the transition.",
    "Power": "Not a phase transition: reference axis built from the classic spectral EEG statistics "
             "(band power, peak and aperiodic slope).",
}

FRAME_REFS = [
    "O'Byrne J, Jerbi K (2022) How critical is brain criticality? Trends Neurosci 45:820-837",
    "Muñoz MA (2018) Colloquium: Criticality and dynamical scaling in living systems. Rev Mod Phys 90:031001 (#21)",
]

BIBLIO = {
    "Avalanches": [
        "Beggs JM, Plenz D (2003) Neuronal avalanches in neocortical circuits. J Neurosci (#13)",
        "Shriki O et al. (2013) Neuronal avalanches in the resting MEG of the human brain. J Neurosci (#46)",
        "Priesemann V et al. (2014) Spike avalanches in vivo suggest a driven, slightly subcritical brain state. Front Syst Neurosci (#19)",
        "Ma Z et al. (2019) Cortical circuit dynamics are homeostatically tuned to criticality in vivo. Neuron (#24)",
        "Wilting J, Priesemann V (2019) Between perfectly critical and fully irregular: a reverberating model captures and predicts cortical spike propagation. Cereb Cortex (#40)",
        "Fosque LJ et al. (2021) Evidence for quasicritical brain dynamics. Phys Rev Lett (#26)",
        "Plenz D et al. (2021) Self-organized criticality in the brain. Front Phys (#25, review)",
    ],
    "Synchronization": [
        "Kitzbichler MG et al. (2009) Broadband criticality of human brain network synchronization. PLoS Comput Biol (#51)",
        "Breakspear M et al. (2010) Generative models of cortical oscillations. Front Hum Neurosci (#189)",
        "Deco G, Kringelbach ML (2016) Metastability and coherence. Trends Neurosci (#168)",
        "di Santo S et al. (2018) Landau-Ginzburg theory of cortex dynamics: scale-free avalanches emerge at the edge of synchronization. PNAS (#167)",
        "Lee H et al. (2019) Relationship of critical dynamics, functional connectivity, and states of consciousness in large-scale human brain networks. NeuroImage (#190, EEG)",
        "Kim H, Lee U (2019) Criticality as a determinant of integrated information Φ in human brain networks. Entropy (#138, EEG)",
        "Cabral J et al. (2022) Metastable oscillatory modes emerge from synchronization in the brain spacetime connectome. Commun Phys (#191)",
    ],
    "Chaos": [
        "Sompolinsky H, Crisanti A, Sommers HJ (1988) Chaos in random neural networks. Phys Rev Lett (#117)",
        "Bertschinger N, Natschläger T (2004) Real-time computation at the edge of chaos in recurrent neural networks. Neural Comput (#29)",
        "Legenstein R, Maass W (2007) Edge of chaos and prediction of computational performance for neural circuit models. Neural Netw (#110)",
        "Kanders K et al. (2017) Avalanche and edge-of-chaos criticality do not necessarily co-occur in neural networks. Chaos (#72)",
        "Dahmen D et al. (2019) Second type of criticality in the brain uncovers rich multiple-neuron dynamics. PNAS (#23, edge of instability)",
        "Toker D et al. (2022) Consciousness is supported by near-critical slow cortical electrodynamics. PNAS (#27)",
    ],
    "Power": [
        "Klimesch W (1999) EEG alpha and theta oscillations reflect cognitive and memory performance. Brain Res Rev (not in the review)",
        "Buzsáki G (2006) Rhythms of the Brain. Oxford Univ Press (#185)",
        "Newson JJ, Thiagarajan TC (2019) EEG frequency bands in psychiatric disorders: a review of resting state studies. Front Hum Neurosci (not in the review)",
        "Linkenkaer-Hansen K et al. (2001) Long-range temporal correlations and scaling behavior in human brain oscillations. J Neurosci (#1)",
        "He BJ et al. (2010) The temporal structures and functional significance of scale-free brain activity. Neuron (#9)",
        "Lendner JD et al. (2020) An electrophysiological marker of arousal level in humans. eLife (#8, aperiodic slope)",
    ],
}

# (axis, index, equation / definition reference, EEG-MEG users, check)
INDEXES = [
    ("Avalanches", "Branching ratio σ", "Harris 1963 (branching process); estimator: Beggs & Plenz 2003",
     "Shriki et al. 2013 (MEG); Hobbs et al. 2010 (EEG)", True),
    ("Avalanches", "Size / duration exponents τ, α", "Clauset, Shalizi & Newman 2009 (discrete MLE, xmin, KS)",
     "Shriki et al. 2013 (MEG); Meisel et al. 2013 (EEG); Maschke et al. 2024 (EEG)", False),
    ("Avalanches", "Deviation from criticality coefficient (DCC)",
     "Sethna, Dahmen & Myers 2001 (scaling relation); Ma et al. 2019 (DCC)", "Maschke et al. 2024 (EEG)", False),
    ("Avalanches", "Repertoire of avalanche patterns", "Sorrentino et al. 2021",
     "Sorrentino et al. 2021 (MEG)", True),
    ("Avalanches", "Fano factor", "Fano 1947; Teich et al. 1997", "to be found", True),
    ("Synchronization", "Global synchrony (mean Kuramoto R)", "Kuramoto 1984; Acebrón et al. 2005",
     "Lee et al. 2019 (EEG)", True),
    ("Synchronization", "Metastability (std of R)", "Shanahan 2010", "Cabral et al. 2022; Deco & Kringelbach 2016", True),
    ("Synchronization", "Phase coherence (PC)", "Mormann et al. 2000", "Mormann et al. 2000 (intracranial EEG)", False),
    ("Synchronization", "Phase locking value (PLV) / PPC", "Lachaux et al. 1999; PPC: Vinck et al. 2010",
     "Rodriguez et al. 1999 (EEG); Varela et al. 2001", False),
    ("Synchronization", "PLI / wPLI / debiased wPLI", "Stam, Nolte & Daffertshofer 2007; Vinck et al. 2011",
     "Stam et al. 2007 (EEG/MEG); Chennu et al. 2014 (EEG); Lee et al. 2019 (EEG)", False),
    ("Synchronization", "Imaginary coherence (iCOH)", "Nolte et al. 2004", "Nolte et al. 2004 (EEG)", False),
    ("Chaos", "0-1 chaos test K", "Gottwald & Melbourne 2004, 2009",
     "Toker et al. 2022; Maschke et al. 2024 (EEG)", False),
    ("Chaos", "λmax (largest eigenvalue / Lyapunov)", "Dahmen et al. 2019; Rosenstein et al. 1993",
     "to be found", True),
    ("Chaos", "Lempel-Ziv complexity (LZ76)", "Lempel & Ziv 1976",
     "Casali et al. 2013 (TMS-EEG); Schartner et al. 2015 (EEG)", False),
    ("Chaos", "Multiscale entropy (MSE)", "Costa, Goldberger & Peng 2002",
     "Bosl et al. 2011 (EEG); Catarino et al. 2011 (EEG)", False),
    ("Chaos", "Katz fractal dimension", "Katz 1988", "Esteller et al. 2001 (EEG)", True),
    ("Chaos", "Rényi entropy H₂", "Rényi 1961", "to be found", True),
    ("Chaos", "Entropy production", "Lynn et al. 2021", "to be found", True),
    ("Chaos", "DFA exponent α", "Peng et al. 1994; Hardstone et al. 2012",
     "Linkenkaer-Hansen et al. 2001 (EEG/MEG)", False),
    ("Chaos", "fE/I", "Bruining et al. 2020", "Bruining et al. 2020 (EEG)", False),
    ("Power", "Absolute / relative band power (Welch PSD)", "Welch 1967",
     "Klimesch 1999; Newson & Thiagarajan 2019", False),
    ("Power", "Median frequency (SEF50)", "Rampil 1998", "Rampil 1998 (EEG, anaesthesia)", True),
    ("Power", "Individual alpha peak frequency", "Klimesch 1999", "Corcoran et al. 2018 (EEG)", False),
    ("Power", "Aperiodic exponent (1/f slope)", "Donoghue et al. 2020 (specparam)",
     "Lendner et al. 2020 (EEG); Gao et al. 2017", False),
]

STEP2_NOTE = ("For every index: first reference = the most used source of the equation; second "
              "= studies that apply it to EEG (or MEG). ⚑ = EEG use still to be verified before citing.")

STEP3_TEXT = [
    "Spearman correlation across subjects between all the indexes of one axis, separately for each database.",
    "|ρ| > threshold (advised 0.8): the two indexes carry the same information. Keep one, preferably the one "
    "most used in the EEG literature or easiest to interpret, and drop the other.",
    "Negative correlations count too (|ρ|).",
]

STEP4_TEXT = [
    "Principal component analysis (PCA) rotates the indexes into new uncorrelated directions ordered by how "
    "much of the differences between subjects they explain. The first one, PC1, is the single direction that "
    "captures most of what the indexes have in common.",
    "Before PCA every index is z-scored, so that no index dominates because of its units.",
    "PC1 weights (loadings) = composition of the axis; projection of a subject on PC1 = its score on the axis. "
    "The sign of PC1 is fixed so that a higher score means more of the category.",
    "The variance explained by PC1 is reported: it says how well one number summarises the axis.",
]

FIGS = {
    "workflow": ("figures/fig0_workflow.png", "Graphical workflow of the axis construction."),
    "categories": ("figures/fig1_categories.png",
                   "Step I. Textbook behaviour of the four categories (schematic curves, not data)."),
    "correlation": ("figures/fig3_correlation.png",
                    "Step III. Redundancy check on the Synchronization indexes. Illustrative figure on simulated "
                    "data: to be replaced with the figure computed on the database."),
    "pca": ("figures/fig4_pca.png",
            "Step IV. A: PC1 as the direction of maximum shared variance; B-C: example of one axis "
            "(Synchronization) with its explained variance and loadings. Illustrative, simulated data."),
}
