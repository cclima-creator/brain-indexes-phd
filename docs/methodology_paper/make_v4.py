# -*- coding: utf-8 -*-
"""methodology_paper_v3.docx -> methodology_paper_v4.docx: apply the orange notes, drop orange/blue notes."""
import copy
import re
import sys
import unicodedata
from pathlib import Path

import docx
from docx.shared import Emu, Pt, RGBColor
from docx.oxml.ns import qn

SRC = Path(sys.argv[1]); DST = Path(sys.argv[2]); FIG = Path(sys.argv[3])
d = docx.Document(SRC)
P = list(d.paragraphs)          # P[n-1] = paragraph "Pn" of the dump
TW = 6120130                    # text width (EMU)
NOTE_COLORS = {"C45911", "ED7D31", "4472C4"}


def p_(n):
    return P[n - 1]


# ------------------------------------------------------------------ helpers
TOK = re.compile(r"(\*\*|//|_\{[^}]*\}|\^\{[^}]*\})")


def fill(par, markup, size=None, font=None, keep_runs=False):
    """Replace the content (runs) of a paragraph with mini-markup: **bold**, //italic//, _{sub}, ^{sup}."""
    if not keep_runs:
        for r in list(par._p.iter(qn("w:r"))):
            if not r.xpath(".//w:drawing"):
                r.getparent().remove(r)
        for h in par._p.findall(qn("w:hyperlink")):
            par._p.remove(h)
    bold = ital = False
    for t in TOK.split(markup):
        if not t:
            continue
        if t == "**":
            bold = not bold; continue
        if t == "//":
            ital = not ital; continue
        sub = sup = False
        if t.startswith("_{"):
            t, sub = t[2:-1], True
        elif t.startswith("^{"):
            t, sup = t[2:-1], True
        r = par.add_run(t)
        if bold: r.bold = True
        if ital: r.italic = True
        if sub: r.font.subscript = True
        if sup: r.font.superscript = True
        if size: r.font.size = size
        if font:
            r.font.name = font
            r._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:hAnsi"), font)
    return par


def new_par_after(anchor, markup="", template=None, size=None, font=None):
    tpl = template if template is not None else anchor
    p = copy.deepcopy(tpl._p)
    for ch in list(p):
        if ch.tag != qn("w:pPr"):
            p.remove(ch)
    anchor._p.addnext(p)
    par = docx.text.paragraph.Paragraph(p, anchor._parent)
    if markup:
        fill(par, markup, size=size, font=font)
    return par


def drawings(par):
    return [r for r in par._p.iter(qn("w:r")) if r.xpath(".//w:drawing")]


def set_image(par, png, frac=1.0):
    for r in drawings(par):
        r.getparent().remove(r)
    for r in list(par._p.iter(qn("w:r"))):
        r.getparent().remove(r)
    run = par.add_run()
    run.add_picture(str(FIG / png), width=Emu(int(TW * frac)))
    par.paragraph_format.alignment = 1


def delete(par):
    par._p.getparent().remove(par._p)


CAP = Pt(10)


def caption(par, markup):
    fill(par, markup, size=CAP)


# ------------------------------------------------------------------ 0. strip notes everywhere
for par in P:
    for r in list(par._p.iter(qn("w:r"))):
        c = r.find(qn("w:rPr") + "/" + qn("w:color"))
        if c is not None and c.get(qn("w:val"), "").upper() in NOTE_COLORS:
            r.getparent().remove(r)
for t in d.tables:
    pass

# ------------------------------------------------------------------ 1. renumber figures / sections in untouched text
FIGMAP = {4: 5, 5: 6, 6: 7, 7: 8, 8: 10, 9: 11, 10: 12, 11: 15, 12: 4}
SECMAP = {6: 7, 7: 8, 8: 6}


def renum(s):
    s = re.sub(r"Figure (\d+)", lambda m: f"Figure {FIGMAP.get(int(m.group(1)), int(m.group(1)))}", s)
    s = re.sub(r"Section (\d+)", lambda m: f"Section {SECMAP.get(int(m.group(1)), int(m.group(1)))}", s)
    return s


def renum_runs(par):
    for r in par.runs:
        nt = renum(r.text)
        if nt != r.text:
            r.text = nt
    full = par.text
    if re.search(r"Figure\s*$|Section\s*$", "".join(x.text for x in par.runs[:1])):
        print("WARN split ref", full[:60])


for par in P:
    if par.style.name.startswith("Heading"):
        m = re.match(r"(\d+)(\.\d*)?\s", par.text)
        if m and int(m.group(1)) in SECMAP:
            old = m.group(1)
            for r in par.runs:
                if r.text.startswith(old):
                    r.text = str(SECMAP[int(old)]) + r.text[len(old):]
                    break
        continue
    renum_runs(par)

# ------------------------------------------------------------------ 2. text edits (new numbering)
fill(p_(3), "[Draft v4: orange comments of v3 applied; sections reordered (power, synchronization, avalanches, "
            "chaos); figures 4 and 8–15 redrawn on synthetic data. Next parts, not written yet: what the user can do "
            "in the space (clusters, trajectories with the choice of time windows, topology) and an example section "
            "with sample results.]")
for r in p_(3).runs:
    r.font.color.rgb = RGBColor(0xB0, 0x00, 0x20)

fill(p_(6), "When one digs into the literature to understand how this physical framework has been applied to the "
            "brain, it is easy to get lost. Formal models of criticality exist, but empirical studies rarely state "
            "which model their measures refer to, and without one the terms subcritical and supercritical are often "
            "used in ambiguous ways.")

fill(p_(11), "This work focuses on scalp electroencephalography (EEG). EEG is widely available, inexpensive and "
             "clinically established, which makes a shared descriptive space useful to many groups; it is also a "
             "difficult case, with few channels, mixing of sources at the sensors (volume conduction) and a strong "
             "subsampling of the underlying networks. Every index and default parameter below is chosen for EEG, and "
             "its limits on EEG are stated with it.")

fill(p_(15), "**Categories.** From the literature on phase transitions in the brain we identify three families of "
             "transitions: synchronization (Kitzbichler et al., 2009; di Santo et al., 2018), avalanches (Beggs and "
             "Plenz, 2003; Shriki et al., 2013) and chaos (Toker et al., 2022; Dahmen et al., 2019). For the "
             "theoretical foundations of criticality in the brain we refer to the reviews of Tian et al. (2022) and "
             "O'Byrne and Jerbi (2022). A fourth dimension, power, is added because most EEG studies rely on "
             "classical spectral statistics: keeping it as an axis lets the user compare with the literature and "
             "validate the space, and it also describes a transition of its own, between states dominated by low "
             "frequencies and states dominated by high frequencies.")
fill(p_(16), "**Indexes.** For each category we list the indexes that are used and accepted for EEG (Sections 5 to 8).")

fill(p_(22), "The axes depend on the database the user chooses, and this is both an opportunity and a responsibility. "
             "Two steps of the workflow are dataset-dependent: which indexes survive the redundancy step (III), "
             "because the correlations between indexes are computed on the chosen data, and the weights of the first "
             "principal component (IV). The same index can enter an axis in one database and be excluded in another, "
             "so two spaces built on different data do not share the same coordinates. A space can be "
             "patient-specific (one EEG), group-based (e.g. epileptic vs non-epileptic patients) or much wider: one "
             "could pool several conditions (epilepsy, autism, Parkinson's disease, meditation…) and look for common "
             "axes on which to study their differences. The choice must be weighed carefully. A single-EEG space "
             "describes the dynamics and trajectory of that recording extremely well, but it cannot be compared with "
             "other single-EEG spaces, because each is built on its own data. A space built on several databases has "
             "the opposite problem: different tasks, environments and even preprocessing can create differences that "
             "have nothing to do with the brain state. The tool is powerful, and it is up to the intellectual honesty "
             "of the user to build spaces from groups with reasonably similar conditions and the same preprocessing.")

fill(p_(24), "The choice of the categories comes from the literature on phase transitions in neuroscience. The "
             "framework is driven by dynamical phase transitions rather than by criticality itself. The idea comes "
             "from the criticality literature, where three main pictures have been proposed, each with its own order "
             "and control parameter (Figure 2). Whether the brain operates at a critical point, and whether EEG can "
             "show it, is still debated (Section 7), so criticality is treated here as a hypothesis to be tested, for "
             "example by asking whether avalanche sizes follow a power law, and not as a premise. That the brain moves "
             "between distinct dynamical regimes is instead widely accepted, and such transitions can be studied with "
             "the general tools of dynamical systems; criticality is a special case that the user can reach if the "
             "data support it. Power is the fourth category: the most used in the EEG literature, and also a "
             "description of the transition between low- and high-frequency-dominated states.")

caption(p_(26), "**Figure 2. **The four categories (schematic curves, textbook behaviour, not data). Power: spectrum "
                "with its aperiodic 1/f component and canonical bands; the balance between low and high frequencies "
                "changes between brain states. Synchronization: Kuramoto order parameter R and metastability as a "
                "function of the coupling K. Avalanches: size distributions in the subcritical, critical (power law, "
                "τ ≈ 1.5) and supercritical regimes, control parameter the branching ratio σ. Chaos: largest Lyapunov "
                "exponent as a function of the gain g, with λ = 0 at the edge of chaos.")
fill(p_(30), "**Power.** Classical spectral EEG statistics, the most used in the EEG literature. The balance between "
             "low- and high-frequency power also describes transitions between states dominated by slow rhythms, "
             "such as deep sleep or anaesthesia, and states dominated by fast ones, such as active wakefulness.")
# list order: Power, Synchronization, Avalanches, Chaos
p_(27)._p.addprevious(p_(30)._p)
p_(27)._p.addprevious(p_(28)._p)

fill(p_(33), "**Preprocessing.** Preprocessing (artefact removal, rejection or interpolation of bad channels and "
             "epochs, re-referencing, independent component analysis) is left to the user and is not part of the "
             "tool. The tool runs on raw as well as on preprocessed data; the examples of Section 11 use data "
             "preprocessed with EEGLAB (Delorme and Makeig, 2004). All the recordings that build one space should "
             "share the same preprocessing (Section 2.1).")

fill(p_(34), "**Band-pass filtering and Hilbert transform.** Chaos and synchronization indexes work on band-limited "
             "signals (Figure 3). We use a 4th-order Butterworth band-pass in second-order sections, applied forward "
             "and backward (zero phase) (Widmann et al., 2015). The Hilbert transform then gives the analytic signal "
             "(Le Van Quyen et al., 2001; Bruns, 2004), the standard route to phase and amplitude in current "
             "connectivity and oscillation analyses (Cohen, 2014; Bastos and Schoffelen, 2016):")

caption(p_(38), "**Figure 3. **From the raw trace to envelope and phase (synthetic example; the α band is only "
                "illustrative). 1: raw broadband signal with two 10 Hz bursts, 1/f noise and a slow drift. 2: "
                "zero-phase band-pass filter, here 8–13 Hz. In the tool every chaos and synchronization index is "
                "computed on the broadband signal (1–45 Hz, same Butterworth filter) and, separately, on each "
                "canonical band. 3: Hilbert transform; envelope |a(t)| in green, instantaneous phase φ(t) in blue. "
                "Grey: the first and last second, discarded. Chaos indexes use the filtered signal or the envelope; "
                "synchronization uses the phase.")

fill(p_(39), "**Epochs.** Some chaos indexes need long windows (DFA, 0-1 test, fE/I) and are computed on the "
             "concatenation of the epochs. Each epoch is filtered on its own and one second is trimmed at each edge, "
             "which removes the filter and Hilbert transients; the trimmed epochs are then joined end to end, with no "
             "taper or boundary filter. A discontinuity therefore remains at every junction: it affects a single "
             "sample and has little weight on measures computed over many seconds, but if epochs belong to different "
             "conditions the measure mixes intrinsic dynamics and condition changes. With short epochs concatenation "
             "is the only way to get long windows; for truly separate trials the user can switch it off.")

fill(p_(40), "**Group statistics.** Groups are compared with Mann-Whitney U tests (Kruskal-Wallis for more groups) and "
             "Benjamini-Hochberg FDR correction (Benjamini and Hochberg, 1995). The correction is applied within a "
             "family of tests, defined as the tests that answer one question and are read together, usually one "
             "figure or one table (Bender and Lange, 2001): all indexes within a band (which indexes differ between "
             "groups in this band?), all time bins of one estimator (does the estimator differ, and at which bins?), "
             "all channels of a topography (where does the index differ?). Different analyses ask different "
             "questions, so their families differ: correcting across all the tests of the paper would mix unrelated "
             "questions and inflate false negatives, while correcting nothing would inflate false positives. The "
             "family is stated with each result. With small groups the Mann-Whitney test has few possible p-values, "
             "so we report exact p, both uncorrected and FDR-corrected.")

fill(p_(42), "Power indexes are the most familiar ones and anchor the space to the classical EEG literature, where "
             "they are the most used measures. They are not only a reference: the balance between low- and "
             "high-frequency power describes a transition of its own, between states dominated by slow rhythms and "
             "states dominated by fast ones, and the aperiodic exponent summarises it in one number. They are "
             "computed on the unfiltered signal, in µV.")

fill(p_(43), "**Power spectral density.** Welch estimate (Welch, 1967): the signal is cut into segments, each segment "
             "is multiplied by a window and Fourier-transformed, and the squared moduli are averaged. The window is a "
             "Hann window, a raised cosine that goes smoothly to zero at both ends and reduces the spectral leakage "
             "caused by cutting the signal (Harris, 1978). By default one segment equals the whole epoch (frequency "
             "resolution 1/T Hz), and spectra are averaged over epochs per channel. One segment gives maximal "
             "resolution but a noisy estimate per epoch; averaging over epochs reduces the variance.")

fill(p_(45), "**Absolute, relative and log band power.** Trapezoidal integration of the PSD over each band, divided by "
             "the 1–45 Hz total for the relative power. Absolute power is approximately log-normal across subjects "
             "(Gasser et al., 1982), so comparisons should use the log or the relative power.")

fill(p_(47), "**Broadband SNR.** Mean PSD in 1–45 Hz over mean PSD in 55–70 Hz, in dB. The 55–70 Hz band is a proxy "
             "for the noise floor: above the line-noise peak (50 Hz in Europe; with 60 Hz mains the band must be "
             "moved) the scalp spectrum is dominated by non-neural sources, mainly muscle activity and instrumental "
             "noise. It is an imperfect proxy, because it can still contain genuine high-gamma activity and it "
             "depends on the preprocessing filters, so the SNR is a quality index and not a neural one. The analysed "
             "range stops at 45 Hz for the same reason: scalp EEG in the gamma range is strongly contaminated by "
             "muscle activity, increasingly with frequency (Whitham et al., 2007; Muthukumaraswamy, 2013), and the "
             "range stays below the line noise; below 1 Hz, drifts and sweat artefacts dominate.")

fill(p_(48), "**Aperiodic (1/f) component and individual alpha peak.** The PSD is parameterised as an aperiodic "
             "component plus Gaussian peaks (FOOOF/specparam; Donoghue et al., 2020), here in knee mode on 2–40 Hz. "
             "The fit range keeps away from the edges of the analysed band, where high-pass and low-pass filters and "
             "residual drifts bend the spectrum, and from line noise; it must be stated, because the exponent "
             "depends on it (Gerster et al., 2022):")

fill(p_(52), "**Variance and autocorrelation width.** Signal variance per epoch and channel (with its coefficient of "
             "variation across epochs). The autocorrelation window ACFW = 2τ_{0.5}, twice the first lag where the "
             "autocorrelation drops below 0.5, is a measure of intrinsic timescale (Honey et al., 2012; Golesorkhi et "
             "al., 2021); on the unfiltered signal it is dominated by slow rhythms.")

# 5.1 Stationarity and quality checks (replaces the note P53)
h2 = next(p for p in P if p.style.name == "Heading 2")
h = new_par_after(p_(53), template=h2)
fill(h, "5.1 Stationarity and quality checks")
s1 = new_par_after(h, template=p_(52))
fill(s1, "**Stationarity.** Most indexes of the space assume, explicitly or implicitly, that the statistics of the "
         "signal do not change within the analysed window. EEG is not stationary on long time scales (Kaplan et al., "
         "2005), so the practical question is whether non-stationarity can bias a given index, and whether it is "
         "comparable between the groups being compared. The tool tests stationarity with the Reverse Arrangement "
         "Test on the variance of 20 consecutive segments of each epoch (Bendat and Piersol): it detects amplitude "
         "trends, not spectral changes at constant variance, and about 5% of epochs are flagged by chance. The "
         "sensitivity to non-stationarity differs between indexes:")
s2 = new_par_after(s1, template=p_(52))
fill(s2, "**Most sensitive.** Indexes computed on long concatenated windows or over many time scales: DFA, fE/I and "
         "the 0-1 test (Section 8), the slope of the Fano curve at long windows, which a drifting event rate can "
         "produce (Section 7.5), and multiscale entropy at large scales. Slow amplitude drifts also move events "
         "across the avalanche threshold.")
s3 = new_par_after(s2, template=p_(52))
fill(s3, "**Moderately sensitive.** Indexes that depend on a threshold or a normalisation set on the whole recording, "
         "such as avalanche counts, sizes and branching ratio; λ_{max}, which integrates covariances over windows; "
         "Welch spectra averaged over epochs, which return the mean of a changing spectrum.")
s4 = new_par_after(s3, template=p_(52))
fill(s4, "**Least sensitive.** Indexes computed within short epochs and then averaged, such as phase synchrony, LZC, "
         "Katz FD and Rényi entropy, as long as each epoch is short compared with the drift.")
s5 = new_par_after(s4, template=p_(52))
fill(s5, "The tool reports the fraction of non-stationary epochs per subject and group. It is up to the user to "
         "decide whether to include the indexes that depend strongly on stationarity, to exclude non-stationary "
         "epochs or subjects, or to keep everything after checking that the fraction of non-stationary epochs does "
         "not differ between groups; the choice must be declared.")
delete(p_(53))

fill(p_(56), "This category is also the most debated in EEG, in particular because of power laws. They are a "
             "necessary condition for a branching system to be at a critical point, but whether they exist in the "
             "brain, and more concretely whether EEG can detect them, is debated for several reasons. (1) The brain "
             "is not a closed system: it is continuously driven by, and interacts with, the environment, whereas the "
             "classical theory assumes a slow drive well separated from the relaxation of the system (Priesemann et "
             "al., 2014). (2) EEG has a finite spatial and temporal resolution and records a small, spatially "
             "averaged subsample of the network, and subsampling alone distorts avalanche distributions (Priesemann "
             "et al., 2009). (3) Volume conduction correlates nearby channels, so one event can be counted on several "
             "electrodes (Nunez and Srinivasan, 2006). (4) Sizes, durations and exponents depend on the threshold and "
             "on the time bin (Beggs and Plenz, 2003; Priesemann et al., 2013). (5) Power laws, and even the scaling "
             "relation between exponents, can arise from non-critical mechanisms (Touboul and Destexhe, 2017). "
             "Destexhe and Touboul (2021) ran the standard criticality tests on spike trains from two systems known "
             "not to be critical, and both passed: their conclusion is that the usual methods cannot prove "
             "criticality and that the question is still open. Beggs (2022) answers their objections one by one.")

fill(p_(57), "With this methodology the user can contribute to the debate. The analysis follows a fixed order: (1) "
             "detect the avalanches; (2) test how good the power-law description is, comparing it quantitatively with "
             "other distributions (Clauset et al., 2009); (3) if the user judges the evidence sufficient, keep the "
             "indexes that presuppose a power law in the construction of the axis, otherwise exclude them; (4) "
             "compute the indexes that do not presuppose it in any case. All indexes are computed on the same "
             "avalanches, so threshold and time bin are the most delicate choices of the whole pipeline.")

fill(p_(62), "**Z-score per channel.** z = (x − μ)/σ, with μ and σ of each channel computed over all its epochs, so "
             "that a threshold in SD means the same thing in every epoch of a subject (Shriki et al., 2013; Maschke "
             "et al., 2024).")

caption(p_(66), "**Figure 6. **Choosing the threshold. Top: group-mean density of per-channel z-scored amplitudes "
                "(95% CI) and the fitted Gaussian; shaded: amplitudes where the data are significantly above (orange) "
                "or below (purple) the Gaussian, i.e. where the Gaussian falls outside the confidence interval; white: "
                "amplitudes where the Gaussian stays inside the confidence interval (no significant deviation). "
                "Bottom: log ratio data/Gaussian. Table: fraction of samples beyond ±k SD in the data and in the "
                "Gaussian fit.")

fill(p_(70), "//Intra-avalanche IEI.// The distribution of log-IEIs is typically bimodal: short intervals are events "
             "of the same avalanche, long intervals the silences between avalanches. A mixture of two Gaussians is "
             "fitted and the crossing point separates the two populations (Figure 7); Δt is the mean of the intervals "
             "below it, so it is not inflated by the pauses. The fit is accepted only if the Gaussians are well "
             "separated, Ashman's D = √2·|μ_{1} − μ_{2}| / √(σ_{1}^{2} + σ_{2}^{2}) ≥ 2 (Ashman et al., 1994); "
             "otherwise the valley of the smoothed histogram is used, and as a last resort the median × 5.")

fill(p_(71), "//Robustness over a set of bins (suggested).// Because no single Δt is uniquely justified, the analysis "
             "is repeated over a range of widths, e.g. the values from the first two approaches and fixed values "
             "from the literature such as 4, 8 (Maschke et al., 2024) and 20 ms. Conclusions are kept only if they "
             "hold across the range. Single exponents shift with Δt, so conclusions should rest on how the measures "
             "behave across the range rather than on one value; this holds both for quantities derived from the "
             "power-law fit, such as the DCC, and for those that do not presuppose a power law, such as mean "
             "avalanche size and duration, branching ratio and Fano factor.")

fill(p_(84), "**Comparison with alternative distributions.** The power law is compared with exponential, log-normal, "
             "stretched exponential and truncated power law through the normalised log-likelihood ratio R of Vuong "
             "(1989) for non-nested models and a χ^{2} test for nested ones. All five models are also compared "
             "pairwise, and the best model is the simplest one never beaten, with a confidence label (strong, "
             "moderate, ambiguous). This is a relative test: it says which model explains the data better, not "
             "whether either is true. Maschke et al. (2024) found the truncated power law preferred in most "
             "subjects, and so does the example dataset of Section 11.")

set_image(p_(87), "fig08_power_law.png", 0.78)
caption(p_(88), "**Figure 8. **Goodness of the power law on synthetic avalanche sizes (a power law with an exponential "
                "cutoff, bent at small sizes). Dots: log-binned distribution. Dashed black: power law fitted from "
                "x_{min} = minimum to x_{max} = maximum of the data. Red: power law on the widest range where it is "
                "not rejected (yellow, with the percentage of avalanches inside it); here the range starts above the "
                "minimum (x_{min} = 8) and its exponent is steeper (τ = 1.79 against 1.51). Dotted blue: exponential "
                "alternative.")

# P94: real images -> parked; new synthetic figure 9
old94 = drawings(p_(94))
for r in old94:
    r.getparent().remove(r)
set_image(p_(94), "fig09_size_duration.png")
cap9 = new_par_after(p_(94), template=p_(88))
caption(cap9, "**Figure 9. **Size, duration and their scaling on synthetic avalanches of a critical branching process "
              "(σ = 1). A: size distribution P(S) with the maximum-likelihood exponent τ. B: duration distribution "
              "P(T) with exponent α. C: mean size ⟨S⟩ against duration T; black: fitted slope 1/(σνz); dashed red: "
              "slope predicted by the scaling relation (α − 1)/(τ − 1); their distance is the DCC. Fits start at 10 "
              "events or bins.")
cap9.paragraph_format.alignment = None

fill(p_(95), "**Size and duration exponents τ and α.** P(S) ∝ S^{−τ}, P(T) ∝ T^{−α} (Figure 9A, B). Reference "
             "mean-field values are τ ≈ 1.5 and α ≈ 2 (Beggs and Plenz, 2003). Used on MEG and EEG by Shriki et al. "
             "(2013), Meisel et al. (2013) and Maschke et al. (2024); deviations have been reported in interictal "
             "epileptiform activity (Arviv et al., 2016). With x_{min} = minimum the exponent includes the initial "
             "curvature and tends to be less steep than the Clauset fit.")
fill(p_(96), "**Third exponent 1/(σνz).** The slope of the mean size against duration in log-log (Figure 9C), fitted "
             "by ordinary least squares over the power-law durations (at least three distinct durations). Expected "
             "≈ 2 in mean field; with few short durations the slope is unstable, so its r^{2} is reported (Sethna et "
             "al., 2001; Friedman et al., 2012).")

fill(p_(101), "**Branching ratio σ.** The mean number of events triggered by one event in the next bin; σ < 1 "
              "subcritical, σ = 1 critical, σ > 1 supercritical (Harris, 1963). Two estimators are used (Figure 10): "
              "the arithmetic mean of the ratios n(t+1)/n(t) over all consecutive bins of a global grid with "
              "n(t) > 0 (σ_{bins}; Maschke et al., 2024, through edgeofpy), and the geometric mean of all consecutive "
              "ratios within each avalanche, then across avalanches (σ_{geom}; Sorrentino et al., 2021). The "
              "original descendants/ancestors ratio on the first step of each avalanche (Beggs and Plenz, 2003) is "
              "not used for the axes, because it relies on one step per avalanche while the later estimators use "
              "all of them. The geometric product telescopes, so σ_{geom} reflects only how much an avalanche grows "
              "or fades from start to end, not its internal shape; σ_{bins} also counts the step to the empty bin "
              "that ends each avalanche. The two estimators can therefore disagree on the same avalanche.")
fill(p_(102), "σ_{bins} = ⟨n(t+1)/n(t)⟩_{t: n(t)>0},   σ_{i} = Π_{j}(n_{j+1}/n_{j})^{1/(N}_{b}^{−1)},   "
              "σ_{geom} = Π_{i} σ_{i}^{1/N}_{av}", font="Cambria Math")

set_image(p_(104), "fig10_branching.png", 0.95)
caption(p_(105), "**Figure 10. **Two estimators of the branching ratio on the same avalanche (2, 4, 3, 2, 1 events per "
                 "bin). A: the arithmetic mean of n(t+1)/n(t) over all bins with events, including the step to the "
                 "empty bin after the avalanche, gives σ_{bins} = 0.78. B: the geometric mean of the steps inside the "
                 "avalanche gives σ_{geom} = 0.84, because the product reduces to "
                 "(n_{last}/n_{first})^{1/(N}_{b}^{−1)}. Both read this avalanche as subcritical, for different reasons.")

set_image(p_(108), "fig11_fano.png")
set_image(p_(112), "fig12_patterns.png")
img13 = drawings(p_(113))
for r in img13:
    r.getparent().remove(r)
caption(p_(113), "**Figure 12. **Avalanche patterns on a 19-channel 10-20 montage. Each avalanche becomes a binary "
                 "vector of the electrodes that had at least one event. Avalanches 1 and 3 share the same pattern, so "
                 "five avalanches give a repertoire of four patterns; P1 and P2 differ in 9 of 19 electrodes "
                 "(d_{H} = 0.47).")

fill(p_(118), "**λ_{max} from covariance width.** The dispersion of the integrated covariances between channels gives "
              "the largest eigenvalue of the effective connectivity of the network (Dahmen et al., 2019); "
              "λ_{max} → 1 marks the linear stability boundary. Dahmen et al. (2019) called this a \"second type of "
              "criticality\": avalanche criticality concerns the mean propagation of activity (a branching ratio of "
              "one), whereas this one concerns the heterogeneity of the interactions. A network can have weak mean "
              "coupling, and no critical avalanches, while its strongest interaction mode is close to instability; "
              "the signature is a broad distribution of covariances between pairs of units, with a small mean, "
              "rather than large population events. Covariances are integrated over 1 s windows on the amplitude "
              "envelope or on binarized events, because on band-passed signals the integrated covariance (the "
              "cross-spectrum at 0 Hz) vanishes.")

fill(p_(120), "Note that λ_{max} is not the Lyapunov exponent of the time series. The latter, λ_{1}, is the mean rate at "
              "which two nearby trajectories of the same signal diverge in its reconstructed phase space (Rosenstein "
              "et al., 1993), and λ_{1} > 0 indicates chaos; it is available for single channels but not part of "
              "the axis. The theory behind λ_{max} was derived for large networks of units and tested on multi-unit "
              "recordings in macaque cortex (Dahmen et al., 2019); to our knowledge it has not been validated on "
              "scalp EEG. EEG channels are mixtures of sources, so the covariance width also reflects volume "
              "conduction and the reference, and λ_{max} depends on the number of channels N. We therefore treat it "
              "as exploratory: groups must be compared with the same N, montage and reference, and λ_{max} is read "
              "as a relative index of the dispersion of covariances, not as an estimate of the stability of the "
              "underlying network.")

fill(p_(121), "**Lempel-Ziv complexity.** The signal is binarized around its median and parsed from left to right with "
              "the LZ76 algorithm of Lempel and Ziv (1976): each new phrase is the shortest substring not seen "
              "earlier in the sequence, so a regular sequence is described by few phrases and a random one by many. "
              "The number of phrases c(n) is normalised, LZC = c(n) log_{2} n / n (≈ 1 for a long random sequence) "
              "(Kaspar and Schuster, 1987). Widely used as a marker of conscious level (Schartner et al., 2015, "
              "2017). It depends on length and sampling rate and is low by construction on narrow-band signals.")

set_image(p_(127), "fig13_dfa.png")
cap13 = new_par_after(p_(127), template=p_(88))
caption(cap13, "**Figure 13. **Detrended fluctuation analysis (synthetic). 1: amplitude envelope of a band-passed "
               "oscillation. 2: the integrated envelope (profile) is cut into windows of length n and a linear trend "
               "is removed in each. 3: the mean fluctuation F(n) grows as n^{α}: α ≈ 0.5 for white noise, "
               "0.5 < α < 1 for long-range correlations, ≈ 1.5 for a random walk. 4: reading α.")
cap13.paragraph_format.alignment = None

for r in drawings(p_(128)):
    r.getparent().remove(r)
fill(p_(128), "**Functional E/I ratio (optional).** fE/I = 1 − r(wnF, wAmp), the correlation across windows between "
              "normalised fluctuation and amplitude of the envelope (Bruining et al., 2020; Figure 14): > 1 "
              "excitation-dominated, < 1 inhibition-dominated, ≈ 1 balanced. It is defined only with long-range "
              "correlations (DFA α > 0.6). We treat it as an interpretative index, computed only if the user asks for "
              "it and not used to build the axes.")
img14 = new_par_after(p_(128), template=p_(127))
set_image(img14, "fig14_fei.png")
cap14 = new_par_after(img14, template=p_(88))
caption(cap14, "**Figure 14. **Functional E/I ratio (synthetic). 1: the amplitude envelope is cut into windows; in each "
               "window the mean amplitude wAmp and the normalised fluctuation wnF are computed. 2–4: across windows, a "
               "positive correlation between wnF and wAmp gives fE/I < 1 (inhibition-dominated), no correlation "
               "fE/I ≈ 1 (balanced), a negative correlation fE/I > 1 (excitation-dominated).")
cap14.paragraph_format.alignment = None

fill(p_(129), "**Aperiodic exponent.** The specparam exponent in fixed mode on 2–40 Hz, broadband only (Figure 15). "
              "As for the power axis (Section 5), the range avoids the edges of the analysed band, where filters and "
              "residual drifts bend the spectrum, and line noise (Gerster et al., 2022). It differs from the "
              "knee-mode exponent of the power axis, and the two values are not interchangeable.")
set_image(p_(130), "fig15_aperiodic.png", 0.85)
caption(p_(131), "**Figure 15. **Aperiodic exponent (synthetic spectrum, 2–40 Hz). The spectrum is split into an "
                 "aperiodic line in log-log (green, slope −χ, offset b) and Gaussian peaks above it (orange). A larger "
                 "χ means relatively less power at high frequencies.")

fill(p_(134), "A practical issue dominates sensor-level EEG: one source seen by several electrodes (volume conduction), "
              "the common reference, or channels rebuilt from a few components produce phase differences fixed at 0 "
              "or π, and therefore high synchrony that may not reflect an interaction between distinct sources "
              "(Figure 4). Zero-lag coupling between sources can also be genuine, so a zero lag alone does not prove "
              "mixing. Indexes thus fall into two families, and it is up to the user to decide whether to consider "
              "only the second.")
set_image(p_(135), "fig04_zero_lag.png", 0.95)
caption(p_(136), "**Figure 4. **Zero-lag versus lagged phase relations between two oscillations of the same frequency; "
                 "vertical lines mark the peaks of each. A: zero lag, Δφ = 0: zero-lag-sensitive indexes are close to "
                 "1, zero-lag-insensitive ones close to 0. B: constant lag, Δφ = π/3: both families are high. "
                 "Zero-lag-insensitive indexes use only the imaginary part of the cross-spectrum, which is zero when "
                 "Δφ = 0 or π.")
delete(p_(137))

fill(p_(143), "With the cross-spectrum S_{ij}(t) = z_{i}(t) z̄_{j}(t), instantaneous mixing changes only its real part, "
              "so the indexes built on its imaginary part are not inflated by volume conduction. In exchange, they are "
              "blind to genuine zero-lag coupling and underestimate coupling at very small lags.")
a = new_par_after(p_(143))
fill(a, "**Phase-lag index.** PLI = |⟨sign Im S⟩|, the asymmetry of the distribution of phase differences around 0 "
        "(Stam et al., 2007). It ignores the size of Im S, so small, noise-driven phase differences near 0 or π flip "
        "the sign and lower it.")
b = new_par_after(a)
fill(b, "**Weighted phase-lag index.** wPLI = |⟨Im S⟩|/⟨|Im S|⟩ weights each sample by |Im S|, so phase differences "
        "close to 0 or π contribute little (Vinck et al., 2011).")
c = new_par_after(b)
fill(c, "**Debiased wPLI.** dwPLI removes the positive bias of the squared wPLI with few samples (Vinck et al., "
        "2011); it has zero expectation without coupling and can be slightly negative.")
e = new_par_after(c)
fill(e, "**Imaginary coherence.** iCOH = |Im⟨S⟩| / √(⟨|z_{i}|^{2}⟩⟨|z_{j}|^{2}⟩), the imaginary part of the "
        "coherency (Nolte et al., 2004). Unlike PLI and wPLI it keeps the amplitudes, so periods of large amplitude "
        "weigh more.")

fill(p_(148), "Table 1 lists the indexes available for each axis. Those that presuppose a power law, or that are "
              "sensitive to zero-lag mixing, enter the axes only if the user keeps them (Sections 7.3 and 6.3).")

set_image(p_(19), "fig01_workflow.png")
set_image(p_(25), "fig02_categories.png")

fill(p_(125), "**Entropy production.** The multichannel signal is reduced to a sequence of 8 discrete states, "
              "obtained by k-means clustering of the channel vectors at each time point, and EP = Σ P_{ij} "
              "ln(P_{ij}/P_{ji}) over transitions at a 10 ms lag measures how much the dynamics break time-reversal "
              "symmetry (Lynn et al., 2021). EP = 0 for a reversible process; it is biased upwards with finite data, "
              "so groups must share states, lag and duration.")

# ------------------------------------------------------------------ 3. move section 8 (synchronization) before 6 (avalanches)
body = p_(55)._p.getparent()
start, stop = p_(132)._p, p_(147)._p
block, el = [], start
while el is not stop:
    block.append(el); el = el.getnext()
for el in block:
    p_(55)._p.addprevious(el)

# ------------------------------------------------------------------ 4. table rows: Power, Sync, Avalanches, Chaos
tbl = d.tables[0]
rows = tbl.rows[1:]
order = {"Power": 0, "Sync": 1, "Avalanches": 2, "Chaos": 3}
rows_sorted = sorted(rows, key=lambda r: order[r.cells[0].text.strip()])
for r in rows_sorted:
    tbl._tbl.append(r._tr)
for r in tbl.rows[1:]:
    if r.cells[0].text.strip() == "Sync":
        r.cells[0].paragraphs[0].runs[0].text = "Synchronization"
        for x in r.cells[0].paragraphs[0].runs[1:]:
            x.text = ""

# ------------------------------------------------------------------ 5. references
NEW_REFS = [
    "Bastos AM, Schoffelen JM (2016) A tutorial review of functional connectivity analysis methods and their "
    "interpretational pitfalls. Front Syst Neurosci 9:175.",
    "Bender R, Lange S (2001) Adjusting for multiple testing—when and how? J Clin Epidemiol 54:343.",
    "Benjamini Y, Hochberg Y (1995) Controlling the false discovery rate: a practical and powerful approach to "
    "multiple testing. J R Stat Soc B 57:289.",
    "Cohen MX (2014) Analyzing Neural Time Series Data: Theory and Practice. MIT Press.",
    "Delorme A, Makeig S (2004) EEGLAB: an open source toolbox for analysis of single-trial EEG dynamics including "
    "independent component analysis. J Neurosci Methods 134:9.",
    "Gasser T, Bächer P, Möcks J (1982) Transformations towards the normal distribution of broad band spectral "
    "parameters of the EEG. Electroencephalogr Clin Neurophysiol 53:119.",
    "Gerster M, et al. (2022) Separating neural oscillations from aperiodic 1/f activity: challenges and "
    "recommendations. Neuroinformatics 20:991.",
    "Harris FJ (1978) On the use of windows for harmonic analysis with the discrete Fourier transform. Proc IEEE "
    "66:51.",
    "Kaplan AY, et al. (2005) Nonstationary nature of the brain activity as revealed by EEG/MEG: methodological, "
    "practical and conceptual challenges. Signal Process 85:2190.",
    "Muthukumaraswamy SD (2013) High-frequency brain activity and muscle artifacts in MEG/EEG: a review and "
    "recommendations. Front Hum Neurosci 7:138.",
    "Nunez PL, Srinivasan R (2006) Electric Fields of the Brain: The Neurophysics of EEG. Oxford University Press.",
    "Priesemann V, Munk MHJ, Wibral M (2009) Subsampling effects in neuronal avalanche distributions recorded in "
    "vivo. BMC Neurosci 10:40.",
    "Tian Y, et al. (2022) Theoretical foundations of studying criticality in the brain. Netw Neurosci 6:1148.",
    "Touboul J, Destexhe A (2017) Power-law statistics and universal scaling in the absence of criticality. Phys Rev "
    "E 95:012413.",
    "Whitham EM, et al. (2007) Scalp electrical recording during paralysis: quantitative evidence that EEG "
    "frequencies above 20 Hz are contaminated by EMG. Clin Neurophysiol 118:1877.",
]
refs = [p for p in d.paragraphs if re.match(r"^[A-Z][^\s]*.*\(\d{4}\)|^Bendat", p.text)
        and p._p.getparent() is body]
first_ref = p_(155)
assert first_ref.text.startswith("Acebrón"), first_ref.text
refs = []
el = first_ref._p
while el is not None and not docx.text.paragraph.Paragraph(el, first_ref._parent).text.startswith("Software"):
    refs.append(el); el = el.getnext()
software = el
for t in NEW_REFS:
    np_ = copy.deepcopy(first_ref._p)
    for ch in list(np_):
        if ch.tag != qn("w:pPr"):
            np_.remove(ch)
    par = docx.text.paragraph.Paragraph(np_, first_ref._parent)
    par.add_run(t)
    refs.append(np_)


def key(el):
    s = docx.text.paragraph.Paragraph(el, first_ref._parent).text
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return s.replace("'", "")


for el in sorted(refs, key=key):
    software.addprevious(el)

# ------------------------------------------------------------------ 6. parked figures
last = [p for p in d.paragraphs if p.text.startswith("Power-law fits per subject")][0]
pk = new_par_after(last, template=p_(19))
for r in old94:
    pk._p.append(r)
pkc = new_par_after(pk, template=last)
fill(pkc, "Real-data figures moved from Section 7.4 in v3: mean size against duration per band, and amplitude tails per "
          "subject. Replaced in the methods by the synthetic Figure 9.")
pk2 = new_par_after(pkc, template=p_(19))
for r in img13:
    pk2._p.append(r)
pk2c = new_par_after(pk2, template=last)
fill(pk2c, "Real-data topography of frequent avalanche patterns (from v3, Figure 10). Replaced in the methods by the "
           "schematic 10-20 montage of Figure 12.")

# empty paragraphs left by note removal
for par in d.paragraphs:
    if not par.text.strip() and not drawings(par) and par.style.name == "Normal" \
            and par._p.getprevious() is not None and par._p.getnext() is not None \
            and par._p.getnext().tag != qn("w:sectPr"):
        if not par._p.xpath(".//w:br[@w:type='page']") and not par._p.xpath(".//w:sectPr"):
            delete(par)

d.save(DST)
print("saved", DST)
