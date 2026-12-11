"""Riscrive le modifiche dell'utente sulla v5 del Drive; chiude i commenti 1 e 3, lascia 0 e 2 (agente)."""
import copy
import sys
import unicodedata
from lxml import etree

D = sys.argv[1]
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
W14 = "{http://schemas.microsoft.com/office/word/2010/wordml}"
W15 = "{http://schemas.microsoft.com/office/word/2012/wordml}"
doc = etree.parse(D + "/word/document.xml")
body = doc.getroot().find(W + "body")


def txt(p):
    return "".join(x.text or "" for x in p.iter(W + "t"))


def ts_with(s):
    return [t for t in body.iter(W + "t") if t.text and s in t.text]


def uncolor(t):
    rpr = t.getparent().find(W + "rPr")
    if rpr is not None:
        for c in rpr.findall(W + "color"):
            rpr.remove(c)


def sub_once(old, new, uncolour=False):
    hits = ts_with(old)
    assert len(hits) == 1, (old, len(hits))
    hits[0].text = hits[0].text.replace(old, new)
    hits[0].set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    if uncolour:
        uncolor(hits[0])


# 1. nuovo paragrafo dell'utente (introduzione)
par = [p for p in body.iter(W + "p") if txt(p).startswith("On another side of the same medal")]
assert len(par) == 1
ts = list(par[0].iter(W + "t"))
ts[0].text = ("Approaching the brain from the side of nonlinear dynamics is no easier. Systems that are both "
              "nonlinear and made of many interacting units are the hardest to study, because their behaviour is "
              "complicated in time and in space at once. In his textbook on nonlinear dynamics, Strogatz places "
              "neural networks in the corner of his map of dynamical systems where nonlinearity meets a large number "
              "of variables (Strogatz, 2024, Section 1.3): a region that is not unexplored, but lies at the limits of "
              "current understanding, like the “here be dragons” written on the uncharted parts of old maps. "
              "Epilepsy, as a disorder of such networks, falls in the same corner.")
ts[0].set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
for t in ts[1:]:
    t.text = ""
for t in ts:
    uncolor(t)

# 2. "Fourth" e citazione Strogatz
sub_once("strogatz,2024 chapter 2.1", "Strogatz, 2024, Section 2.1", uncolour=True)
four = [t for t in body.iter(W + "t") if t.text == "Fourth "]
assert len(four) == 1
four[0].text = "Fourth, "

# 3. "All analyses meant to de compose ..."
sub_once("meant to de compose the eeg in the exis", "that decompose the EEG into the axes", uncolour=True)

# 4. commento C1: piu' riferimenti per categoria
sub_once("(Kitzbichler et al., 2009; di Santo et al., 2018), avalanches (Beggs and Plenz, 2003; Shriki et al., 2013) "
         "and chaos (Toker et al., 2022; Dahmen et al., 2019).",
         "(Kitzbichler et al., 2009; Deco and Kringelbach, 2016; di Santo et al., 2018; Cabral et al., 2022), "
         "avalanches (Beggs and Plenz, 2003; Shriki et al., 2013; Priesemann et al., 2014; Fosque et al., 2021) and "
         "chaos (Bertschinger and Natschläger, 2004; Dahmen et al., 2019; Toker et al., 2022).")

# 5. commento C3: riferimenti per sonno, anestesia, veglia
sub_once("such as active wakefulness.",
         "such as active wakefulness (Steriade et al., 1993; Purdon et al., 2013).")

# 6. Strogatz 3a edizione
sub_once("(Strogatz, 2015)", "(Strogatz, 2024)")
sub_once("Strogatz SH (2015) Nonlinear Dynamics and Chaos, 2nd ed. Westview Press.",
         "Strogatz SH (2024) Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and "
         "Engineering, 3rd ed. CRC Press.")

# 7. nuovi riferimenti
NEW = [
    "Bertschinger N, Natschläger T (2004) Real-time computation at the edge of chaos in recurrent neural networks. Neural Comput 16:1413.",
    "Purdon PL, et al. (2013) Electroencephalogram signatures of loss and recovery of consciousness from propofol. PNAS 110:E1142.",
    "Steriade M, McCormick DA, Sejnowski TJ (1993) Thalamocortical oscillations in the sleeping and aroused brain. Science 262:679.",
]


def key(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def ref_block():
    ps = list(body.iter(W + "p"))
    a = [i for i, p in enumerate(ps) if txt(p).strip() == "References"][0]
    b = [i for i, p in enumerate(ps) if txt(p).startswith("Software:")][0]
    return ps[a + 1:b]


tmpl = [p for p in ref_block() if txt(p).startswith("Tufte ER")][0]
for r in NEW:
    refs = ref_block()
    assert not any(txt(p).startswith(r[:15]) for p in refs), r
    p = copy.deepcopy(tmpl)
    ts = list(p.iter(W + "t"))
    ts[0].text = r
    for t in ts[1:]:
        t.text = ""
    nxt = next(q for q in refs if key(txt(q)) > key(r))
    nxt.addprevious(p)

# 8. chiude i commenti 1 e 3 (risolti nel testo); 0 e 2 restano per l'agente
CLOSE = {"1", "3"}
for tag in ("commentRangeStart", "commentRangeEnd"):
    for el in list(body.iter(W + tag)):
        if el.get(W + "id") in CLOSE:
            el.getparent().remove(el)
for ref in list(body.iter(W + "commentReference")):
    if ref.get(W + "id") in CLOSE:
        r = ref.getparent()
        r.getparent().remove(r)
doc.write(D + "/word/document.xml", xml_declaration=True, encoding="UTF-8", standalone=True)

com = etree.parse(D + "/word/comments.xml")
para_ids = set()
for c in list(com.getroot()):
    if c.get(W + "id") in CLOSE:
        para_ids |= {p.get(W14 + "paraId") for p in c.iter(W + "p")}
        com.getroot().remove(c)
com.write(D + "/word/comments.xml", xml_declaration=True, encoding="UTF-8", standalone=True)
ext = etree.parse(D + "/word/commentsExtended.xml")
for e in list(ext.getroot()):
    if e.get(W15 + "paraId") in para_ids:
        ext.getroot().remove(e)
ext.write(D + "/word/commentsExtended.xml", xml_declaration=True, encoding="UTF-8", standalone=True)
print("ok, commenti rimasti:", [c.get(W + "id") for c in com.getroot()])
