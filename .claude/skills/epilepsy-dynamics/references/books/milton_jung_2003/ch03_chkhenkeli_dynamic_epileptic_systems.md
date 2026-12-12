# Ch. 3 - Dynamic Epileptic Systems Versus Static Epileptic Foci? (S.A. Chkhenkeli, J. Milton), pp. 25-36

- Read status: FULL (figures are SEEG traces, read via captions).

## Sections
3.1 Failures of epilepsy surgery - 3.2 Dynamic epileptic systems - 3.3 Amygdalo-hippocampal interactions - 3.4 Propagation pathways - 3.5 Extratemporal seizure propagation - 3.6 Inhibitory mechanisms - 3.7 Conclusion.

## Main ideas (own words)
- Why surgery fails: (1) semiology points to the wrong site (orbitofrontal or occipital onsets mimic TLE); (2) electrophysiological localization is misleading ("jack-in-the-box", projected activity); (3) one focus dominates others that emerge after resection; (4) the focus concept itself is wrong.
- **Epileptic system** (Chkhenkeli's term, early network concept): functionally cooperating groups of neurons in several, mostly deep, structures whose mutual dominance shifts with internal (sleep-wake, hormones, motivation) and external factors and over years of disease. Three consecutive seizures in one patient had different onset and propagation (hippocampus->fronto-temporal cortex; hippocampus->fornix->late amygdala; simultaneous amygdala+hippocampus->fornix).
- Amygdala can be a pacemaker: rhythmic amygdala stimulation entrains the whole amygdalo-hippocampal complex; cooling or cryo-destruction of dorsomedial amygdala abolishes hippocampal discharges. Entorhinal cortex and area tempestas are more excitable but act as **triggers**, not foci.
- Bilateral independent interictal activity in ~86% of 385 MIE patients with depth electrodes even if scalp looks unilateral.
- Interhemispheric spread: > 50 s associated with good outcome; 0.5-5 s is a bad prognostic sign. Anterior commissure is unimportant in primates; dorsal hippocampal commissure may convey some seizures; but the main route is ipsilateral and vertical through deep structures: hippocampus -> fornix -> mammillary body -> anterior thalamus -> posterior cingulate; amygdala -> mediodorsal thalamus -> insula/frontal/anterior cingulate; mesencephalic reticular formation for near-instant generalization after brief desynchronization. Common pattern: temporal -> ipsilateral frontal -> contralateral frontal -> contralateral temporal.
- **Inhibition inside the system**: "active" inhibition (a seizure in one temporal lobe suppresses the other, Fig. 3.6, stimulation 5 mA, 0.2 ms, 50 Hz) and "passive" release (destroying or anaesthetising one side unmasks the other: post-ictal, WADA, post-resection).
- Clinical modulators (stress, catamenial cycle, sleep stage; light NREM enhances, REM can facilitate temporal discharges; thalamic non-specific nuclei lesions suppress seizures) imply that the system's state is controlled by thalamus/brainstem - natural targets for a stimulator.

## Evidence type
Human SEEG/depth recordings, intra-operative stimulation, cooling and cryo-lesions (Tbilisi group), anatomical tracing literature.

## Limits
Case-based, qualitative, few quantitative statistics; no connectivity measures; no control group. Much of the evidence was published in Russian and is hard to verify.

## Relevance to our project
- Prefigures the modern **epileptogenic network** view (Bartolomei, Spencer 2002, Jirsa's VEP). For our scalp data the message is that the same patient can produce different spatial onset patterns; for PPR this argues for per-trial (per-train) analysis rather than averaging all PPR trains into one topography.
- **Triggers vs foci**: in photosensitivity the visual cortex can be seen as the "trigger" region (stimulus-driven), while generalization depends on thalamo-cortical state. The PPR propagated to anterior regions may reflect recruitment of a wider system. Useful framing for the Synchrony regional analysis (`photosensitive/MAIN_IPS_SYNC_REGIONS.py`): occipital-only vs occipital->frontal coupling.
- **State dependence**: sleep/vigilance and hormonal state modulate the system; IPS is done with eyes open/closed and at variable vigilance -> include eye condition and alpha level as covariates (same lesson as Wilkat 2019 for sleep-wake).
- **Active inhibition** is a reminder that decreases in synchrony or power in some regions during a provoked transition can be part of the system, not "no effect".
- Scalp constraint: almost all evidence comes from deep structures invisible to scalp EEG (see Ch. 5).
