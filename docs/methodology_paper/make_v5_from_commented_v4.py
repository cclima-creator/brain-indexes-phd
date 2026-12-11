"""Applica le modifiche v4 -> v5 al document.xml della v4 commentata (cartella scompattata)."""
import copy
import os
import re
import sys
import unicodedata
from lxml import etree

D = sys.argv[1]
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
doc = etree.parse(D + "/word/document.xml")
body = doc.getroot().find(W + "body")


def ps():
    return list(body.iter(W + "p"))


def txt(p):
    return "".join(x.text or "" for x in p.iter(W + "t"))


def find(prefix, contains=None):
    hits = [p for p in ps() if txt(p).startswith(prefix) and (contains is None or contains in txt(p))]
    assert len(hits) == 1, (prefix, len(hits))
    return hits[0]


def mk_run(text, bold=False, sub=False, sup=False, size=None):
    r = etree.Element(W + "r")
    rp = etree.SubElement(r, W + "rPr")
    if bold:
        etree.SubElement(rp, W + "b").set(W + "val", "1")
        etree.SubElement(rp, W + "bCs").set(W + "val", "1")
    if size:
        etree.SubElement(rp, W + "sz").set(W + "val", str(size))
        etree.SubElement(rp, W + "szCs").set(W + "val", str(size))
    if sub or sup:
        etree.SubElement(rp, W + "vertAlign").set(W + "val", "subscript" if sub else "superscript")
    t = etree.SubElement(r, W + "t")
    t.text = text
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    return r


TOK = re.compile(r"(\*\*.+?\*\*|_\{.+?\}|\^\{.+?\})")


def set_text(p, text, size=None):
    """Sostituisce il contenuto del paragrafo: **grassetto**, _{pedice}, ^{apice}."""
    for el in list(p):
        if el.tag != W + "pPr":
            p.remove(el)
    ppr = p.find(W + "pPr")
    if ppr is not None and ppr.find(W + "rPr") is not None:
        for c in list(ppr.find(W + "rPr")):
            ppr.find(W + "rPr").remove(c)
    for part in TOK.split(text):
        if not part:
            continue
        if part.startswith("**"):
            p.append(mk_run(part[2:-2], bold=True, size=size))
        elif part.startswith("_{"):
            p.append(mk_run(part[2:-1], sub=True, size=size))
        elif part.startswith("^{"):
            p.append(mk_run(part[2:-1], sup=True, size=size))
        else:
            p.append(mk_run(part, size=size))
    return p


def new_after(anchor, template, text, size=None):
    p = copy.deepcopy(template)
    set_text(p, text, size)
    anchor.addnext(p)
    return p


def replace_in(p, old, new):
    """Sostituzione dentro un paragrafo che ha un solo run col testo da cambiare."""
    for t in p.iter(W + "t"):
        if t.text and old in t.text:
            t.text = t.text.replace(old, new)
            return
    raise AssertionError((old, txt(p)[:60]))


# ------------------------------------------------------------------ modelli di paragrafo
T_BODY = copy.deepcopy(find("Window of validity."))
T_H2 = copy.deepcopy(find("2.1 Which data"))
T_CAP = copy.deepcopy(find("Figure 17. Minimal"))
T_REF = copy.deepcopy(find("Tufte ER"))

# ------------------------------------------------------------------ 1. Introduzione
set_text(find("Criticality theory gained"),
         "Criticality theory gained a lot of interest in neuroscience about twenty years ago. It seemed reasonable "
         "to borrow the theory that describes complex systems at the edge of a phase transition, because the brain "
         "shares several of their properties: remarkable information-processing capabilities, long-range temporal "
         "correlations (Linkenkaer-Hansen et al., 2001), a balance between segregation and integration, and "
         "scale-free fluctuations such as the 1/f power spectrum of neural signals (He et al., 2010) (Hengen and "
         "Shew, 2025; O'Byrne and Jerbi, 2022). The scale invariance of avalanche sizes and durations, the property "
         "most often quoted as evidence of criticality, is instead not taken as a premise here: whether it holds "
         "is one of the questions the tool is built to test (Section 7).")

set_text(find("When one digs into the literature"),
         "When one digs into the literature to understand how this physical framework has been applied to the "
         "brain, it is easy to get lost. Formal models of criticality exist, but empirical studies rarely state "
         "which model their measures refer to, and without one the terms subcritical and supercritical are often "
         "used in ambiguous ways. The hypothesis itself is still questioned: Sipling et al. (2026) argue that the "
         "brain may have no critical point at all, and propose instead a long-range ordered phase induced by memory "
         "that could explain the same observations.")

set_text(find("Four observations motivate this work."),
         "Four observations motivate this work. First, criticality in the avalanche sense implies, as a consequence "
         "of the theory, scale invariance of avalanche sizes and durations. This raises two distinct problems. The "
         "first is statistical: conclusions about power laws are often drawn without showing the fitted "
         "distribution, or from a straight line on a log-log plot, which many distributions can produce. Studies "
         "that do compare the power law with alternative distributions find that it is not always the preferred "
         "model, and a truncated power law often fits better (Maschke et al., 2024). The second is conceptual: even "
         "a robust power law does not prove criticality, because power laws, and even the scaling relation between "
         "exponents, can arise from non-critical mechanisms (Touboul and Destexhe, 2017; Destexhe and Touboul, "
         "2021). Criticality implies scale invariance, but scale invariance does not imply criticality. Our tool "
         "addresses the first problem with a rigorous goodness-of-fit step (Clauset et al., 2009), so that the "
         "user can decide, objectively, which distribution best describes the data; the second is the reason why "
         "the avalanche axis also contains indexes that do not presuppose a power law (Section 7.5).")

set_text(find("Third, the aim of this methodology"),
         "Third, the aim of this methodology is not, for now, to confirm or reject any of these theories. It is a "
         "descriptive tool that offers a clear, detailed view of the candidate phase transitions (avalanches, "
         "synchronization, chaos) in one shared space, so that one can see which transition is at play before "
         "building a model. We think that the different pictures of phase transitions, critical points in the "
         "criticality literature and bifurcations and attractors in dynamical systems theory, are complementary "
         "rather than contradictory, and that every brain state, pathology and arguably every individual may sit "
         "differently with respect to each of them. Epilepsy, for example, is clearly supercritical in the "
         "avalanche picture; meditation or psychedelics are not, which does not mean that a phase-transition "
         "picture cannot describe them. They may be better captured by a change along the chaos axis than along "
         "the avalanche axis.")

set_text(find("This work focuses on scalp"),
         "This work focuses on scalp electroencephalography (EEG). EEG is widely available, inexpensive and "
         "clinically established, which makes a shared descriptive space useful to many groups; it is also a "
         "difficult case, with few channels, mixing of sources at the sensors (volume conduction) and a strong "
         "subsampling of the underlying networks. Every index and default parameter below is chosen for EEG, and "
         "its limits on EEG are stated with it. We plan to extend the tool to intracranial EEG (iEEG), where the "
         "mixing of sources is much weaker and the indexes can be read closer to the underlying networks.")

_p = find("The main idea is to de-structure")
_t = [t for t in _p.iter(W + "t") if t.text == "phase transition"]
assert len(_t) == 1
_t[0].text = "family of phase transitions (Section 3.1)"

# ------------------------------------------------------------------ 3.1 nuova sottosezione
anchor = find("Chaos. Transition between ordered dynamics")
h = new_after(anchor, T_H2, "3.1 What we call a phase transition")
p1 = new_after(h, T_BODY,
               "In physics a phase transition is a qualitative change in the macroscopic state of a system, described "
               "by an order parameter, that occurs when a control parameter crosses a critical value: the Kuramoto "
               "order parameter, for example, becomes different from zero when the coupling exceeds K_{c}. Strictly, "
               "the transition is sharp only in the limit of infinitely large systems; in finite systems such as a "
               "cortical network, and even more in its subsampled view through EEG, it is smoothed into a gradual "
               "crossover (Muñoz, 2018).")
p2 = new_after(p1, T_BODY,
               "Two consequences matter for reading the space. First, a change of a coordinate is not by itself a "
               "phase transition. The global behaviour of the brain can change gradually, and a small shift along an "
               "axis may be just that: a small change within the same regime. Moving along an axis means moving "
               "closer to or further from the regime that the axis describes, not necessarily crossing it. Second, "
               "transitions come in different kinds. Continuous transitions pass through a critical point, where "
               "fluctuations and correlations grow; this is the picture behind avalanche, synchronization and "
               "edge-of-chaos criticality. Discontinuous transitions, such as many bifurcations of dynamical systems, "
               "switch abruptly between distinct states, often with hysteresis; seizure onset has been modelled in "
               "this way (Jirsa et al., 2014). Some generic signatures can precede such switches, for example a "
               "slower recovery from perturbations and a growth of variance and autocorrelation (Scheffer et al., "
               "2009).")
new_after(p2, T_BODY,
          "We therefore use the term phase transition for the families of transitions that inspired each axis, and "
          "describe the data in terms of regimes and of distances from them. Whether a given change in the space is "
          "a transition or a gradual shift is a question for the data, for example an abrupt jump of the "
          "trajectory, two separate clusters of states, or a slowing down before the change, and not something the "
          "name of the axis can decide.")

# ------------------------------------------------------------------ 10.2 e 10.3
set_text(find("The most immediate use of the tool"),
         "The most immediate use of the tool is to place the groups in the space. Each recording becomes one point "
         "whose coordinates are the values of the four axes, averaged over time and channels, so this view is "
         "informative only when the recording can be considered stationary (Section 5.1) and the user is not "
         "interested in topography.")

set_text(find("In this case every point with his coordinates"),
         "Here each point corresponds to the values of the axes in one time window of a few seconds, rather than in "
         "the whole recording as in the cluster view. Each subject is then represented by a sequence of points in "
         "time, a trajectory, which shows how the four-dimensional representation of the EEG evolves.")

# figure 18-21 -> 19-22 nel testo successivo (dal numero piu' alto)
how = find("How to study and interpret trajectories")
after = False
for p in ps():
    if p is how:
        after = True
    if not after:
        continue
    for t in p.iter(W + "t"):
        if t.text:
            for n in (21, 20, 19, 18):
                t.text = re.sub(rf"Figure {n}(?!\d)", f"Figure {n + 1}", t.text)

# nota "How to study ..." -> paragrafo introduttivo; immagine con didascalia; poi il metodo
set_text(how,
         "**Reading a trajectory.** We suggest proceeding from the simplest view to the most complex one: first each "
         "axis on its own, then the geometry of the trajectory in the full space, and finally its dynamics.")
img = how.getnext()
assert img.find(".//" + W + "drawing") is not None
note = img.getnext()
assert txt(note).startswith("In the image the first thing")
body.remove(note)
cap = new_after(img, T_CAP,
                "**Figure 18. **Time course of the four axes for one participant (P01) during the ayahuasca (red) and "
                "placebo (blue) meditation; each axis is centred on the rest period before the meditation of the same "
                "day (0 = rest). Moving average over 11 points (5 s). Screenshot of the interactive viewer, to be "
                "replaced by a figure.", size=20)
q = new_after(how, T_BODY,
              "**Each axis over time (Figure 18).** The time course of each coordinate already answers several "
              "questions: its mean level relative to a reference period (for example the rest before the session), "
              "its variability, slow trends, and periodicities, which can be read from the spectrum of the "
              "coordinate. Comparing two conditions on the same subject, as in Figure 18, shows on which axes the "
              "conditions differ and whether the difference is a shift of the mean or a change of the fluctuations. "
              "Before computing distances, each axis should be z-scored on a common reference, and the sign of each "
              "first principal component should be fixed, because the sign of a principal component is arbitrary.")
x = new_after(cap, T_BODY,
              "**Geometry of the trajectory.** In the full space, the trajectory can be described with indexes "
              "borrowed from the analysis of particle trajectories in physics and biology (Metzler et al., 2014). "
              "The mean squared displacement MSD(τ), the mean squared distance between points separated by a lag τ, "
              "tells how fast and how far the state moves: its plateau is the size of the region explored, and its "
              "log-log slope α separates a state confined near an attractor (α < 1), random fluctuations (α ≈ 1) and "
              "a systematic drift (α > 1). The gyration tensor, i.e. the covariance matrix of the points, gives the "
              "overall amplitude of the fluctuations (radius of gyration) and, through its first eigenvector, the "
              "combination of axes along which the state varies most: which dimensions rise and fall together within "
              "a subject. The participation ratio (Σλ)^{2}/Σλ^{2} of its eigenvalues counts how many dimensions the "
              "trajectory effectively uses, from 1 to 4. Straightness, the ratio between net displacement and path "
              "length, separates direct transitions from wandering, and the kurtosis of the steps detects abrupt "
              "jumps. Each index should be computed both in the full space and for each axis: a four-dimensional "
              "value mixes axes with different dynamics and is dominated by the axis that moves most.")
x = new_after(x, T_BODY,
              "**Pitfalls.** Three properties of window-based coordinates bias these indexes. (1) Overlapping windows "
              "smooth the trajectory: below the window length the MSD grows as τ^{2} and mimics a directed motion, and "
              "the autocorrelation of the steps is artificially positive; indexes based on time lags should use "
              "non-overlapping windows, or lags at least as long as the window. (2) Each coordinate is estimated with "
              "an error, which depends on the window of validity; like the localisation error in particle tracking, "
              "it adds a constant to the MSD and lowers α at short lags (Michalet, 2010). (3) Independent points are "
              "fewer than plotted points: their number is roughly the duration divided by the window length, and it "
              "sets the precision of every index. The precision does not get worse with the number of axes, it "
              "depends on the number of independent points. Straightness and fractal dimension also depend on the "
              "length of the trajectory, so only trajectories of equal length should be compared.")
x = new_after(x, T_BODY,
              "**Dynamics and fixed points.** When enough points are available, the mean displacement from each "
              "region of the space, D_{1}(x) = ⟨x(t+1) − x(t) | x(t) = x⟩, the drift coefficient of a Kramers-Moyal "
              "expansion (Friedrich et al., 2011), gives a flow field. Its zeros are fixed points, and the "
              "eigenvalues of the field around them tell whether the state is attracted or repelled (Strogatz, 2015). "
              "This step needs many points and is best done on a plane of two axes.")
new_after(x, T_BODY,
          "**Statistics.** Shape indexes have non-trivial values even for random fluctuations (the anisotropy of a "
          "random walk, for instance, is far from zero), so they should be compared with surrogates, for example "
          "trajectories rebuilt after shuffling the steps of each axis independently, which destroys the coupling "
          "between axes. Indexes are summarised per subject, and groups or conditions are compared at subject level "
          "(Section 4), since the windows of one subject are not independent observations.")

# ------------------------------------------------------------------ riferimenti
NEW_REFS = [
    "Friedrich R, Peinke J, Sahimi M, Tabar MRR (2011) Approaching complexity by stochastic methods: from biological systems to turbulence. Phys Rep 506:87.",
    "He BJ, Zempel JM, Snyder AZ, Raichle ME (2010) The temporal structures and functional significance of scale-free brain activity. Neuron 66:353.",
    "Metzler R, Jeon JH, Cherstvy AG, Barkai E (2014) Anomalous diffusion models and their properties: non-stationarity, non-ergodicity, and ageing at the centenary of single particle tracking. Phys Chem Chem Phys 16:24128.",
    "Michalet X (2010) Mean square displacement analysis of single-particle trajectories with localization error: Brownian motion in an isotropic medium. Phys Rev E 82:041914.",
    "Muñoz MA (2018) Colloquium: Criticality and dynamical scaling in living systems. Rev Mod Phys 90:031001.",
    "Scheffer M, et al. (2009) Early-warning signals for critical transitions. Nature 461:53.",
    "Sipling C, Zhang YH, Di Ventra M (2026) A critical assessment of the brain criticality hypothesis. arXiv:2604.21071.",
    "Strogatz SH (2015) Nonlinear Dynamics and Chaos, 2nd ed. Westview Press.",
]


def key(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def ref_block():
    all_p = ps()
    start = [i for i, p in enumerate(all_p) if txt(p).strip() == "References"][0]
    end = [i for i, p in enumerate(all_p) if txt(p).startswith("Software:")][0]
    return all_p[start + 1:end]


for r in NEW_REFS:
    refs = ref_block()
    assert not any(txt(p).startswith(r[:18]) for p in refs), r
    p = copy.deepcopy(T_REF)
    set_text(p, r, size=20)
    nxt = next((q for q in refs if key(txt(q)) > key(r)), None)
    if nxt is not None:
        nxt.addprevious(p)
    else:
        refs[-1].addnext(p)


# ------------------------------------------------------------------ commenti e colori arancioni
for tag in ("commentRangeStart", "commentRangeEnd"):
    for el in list(body.iter(W + tag)):
        el.getparent().remove(el)
for ref in list(body.iter(W + "commentReference")):
    r = ref.getparent()
    r.getparent().remove(r)
ORANGE = {"e69138", "ff9900", "b45f06"}
for c in list(body.iter(W + "color")):
    if c.get(W + "val") in ORANGE:
        c.getparent().remove(c)

doc.write(D + "/word/document.xml", xml_declaration=True, encoding="UTF-8", standalone=True)

# rimuove le parti dei commenti
for f in ("comments.xml", "commentsExtended.xml", "commentsIds.xml", "commentsExtensible.xml"):
    if os.path.exists(f"{D}/word/{f}"):
        os.remove(f"{D}/word/{f}")
rels = etree.parse(D + "/word/_rels/document.xml.rels")
for r in list(rels.getroot()):
    if "comments" in r.get("Target", "").lower():
        rels.getroot().remove(r)
rels.write(D + "/word/_rels/document.xml.rels", xml_declaration=True, encoding="UTF-8", standalone=True)
ct = etree.parse(D + "/[Content_Types].xml")
for o in list(ct.getroot()):
    if "comments" in (o.get("PartName") or "").lower():
        ct.getroot().remove(o)
ct.write(D + "/[Content_Types].xml", xml_declaration=True, encoding="UTF-8", standalone=True)
print("ok")
