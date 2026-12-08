# -*- coding: utf-8 -*-
"""HTML page (artifact) of the axis-construction workflow -> site/index.html + site/figures/*.png"""
import html
import shutil
from pathlib import Path

import content as C

HERE = Path(__file__).parent
SITE = HERE / "site"
(SITE / "figures").mkdir(parents=True, exist_ok=True)
for f in (HERE / "figures").glob("*.png"):
    shutil.copy(f, SITE / "figures" / f.name)

COL = {"Avalanches": "#257de0", "Synchronization": "#f47230", "Chaos": "#00b894", "Power": "#f2a600"}
e = html.escape


def fig(key, cls=""):
    path, cap = C.FIGS[key]
    return f'<figure class="{cls}"><img src="{path}" alt="{e(cap)}"><figcaption>{e(cap)}</figcaption></figure>'


steps = "".join(f'<li><b>{n}</b><h3>{e(t)}</h3><p>{e(x)}</p></li>' for n, t, x in C.STEPS)
biblio = "".join(
    f'<div class="cat" style="--c:{COL[a]}"><h3>{a}</h3><p class="note">{e(C.CATEGORY_NOTE[a])}</p><ul>'
    + "".join(f"<li>{e(r)}</li>" for r in refs) + "</ul></div>" for a, refs in C.BIBLIO.items())
rows, last = [], None
for ax, name, eq, eeg, chk in C.INDEXES:
    if ax != last:
        rows.append(f'<tr class="grp" style="--c:{COL[ax]}{";--t:#0b0b0b" if ax == "Power" else ""}"><th colspan="3">{ax}</th></tr>'); last = ax
    flag = ' <span class="flag" title="EEG use to be verified">⚑</span>' if chk else ""
    rows.append(f"<tr><td><b>{e(name)}</b></td><td>{e(eq)}</td><td>{e(eeg)}{flag}</td></tr>")
s3 = "".join(f"<li>{e(t)}</li>" for t in C.STEP3_TEXT)
s4 = "".join(f"<li>{e(t)}</li>" for t in C.STEP4_TEXT)

PAGE = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{C.TITLE}</title>
<meta name="claude:search" content="Illustrated methodology note on how four EEG analysis axes (avalanches, synchronization, chaos, power) are built: literature categories, indexes with equation and EEG references, a correlation-based redundancy check and a first principal component per axis. Reads like a short figure-led methods section.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;700;800&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<style>
/* VOICE: clinical methods note, few words, figures carry it
   IDEA: a printed methods figure plate with numbered panels I-IV
   PICTURE: the graphical workflow at full width in the first screen
   COLOUR and TYPE: white sheet, ink #101418, the four axis hues as identity only; Manrope + Source Sans 3
   LAYOUT: title, workflow plate, four step cards, then one band per step */
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#101418);--ink:light-dark(#101418,#eceff2);--mute:light-dark(#5b6470,#9aa4b0);--line:light-dark(#e3e6ea,#2a3038);--card:light-dark(#f7f8f9,#171c22)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 "Source Sans 3",system-ui,sans-serif;overflow-x:clip}}
html{{scroll-padding-top:72px}}
.band{{padding:clamp(28px,4vw,56px) max(5vw,16px);max-width:1320px;margin:0 auto}}
h1,h2,h3{{font-family:Manrope,system-ui,sans-serif;line-height:1.1;text-wrap:balance;margin:0}}
h1{{font-size:clamp(32px,4.4vw,50px);font-weight:800}}
h2{{font-size:clamp(24px,2.6vw,32px);font-weight:800;margin-bottom:14px}}
h2 small{{color:var(--mute);font-weight:700;margin-right:10px}}
h3{{font-size:17px;font-weight:700}}
.lede{{color:var(--mute);margin:10px 0 22px;font-size:18px}}
nav.scroll{{display:flex;gap:6px;overflow-x:auto;padding:10px max(5vw,16px);border-bottom:1px solid var(--line);background:var(--bg)}}
nav a{{flex:none;color:var(--ink);text-decoration:none;font:600 14px Manrope,sans-serif;padding:10px 14px;border-radius:8px;border:1px solid var(--line)}}
nav a:hover,nav a:focus-visible{{background:var(--card);outline:none}}
@media(min-width:900px){{nav.scroll{{position:sticky;top:0;z-index:3}}}}
figure{{margin:0 0 8px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px}}
figure img{{display:block;width:100%;height:auto}}
figcaption{{color:#5b6470;font-size:14px;margin-top:8px}}
.wide{{overflow-x:auto}}.wide img{{min-width:760px}}
ol.steps{{list-style:none;padding:0;margin:22px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}}
ol.steps li{{background:var(--card);border-radius:10px;padding:16px}}
ol.steps b{{font:800 28px Manrope,sans-serif;color:var(--mute)}}
ol.steps p{{margin:6px 0 0;font-size:15.5px}}
.cats{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:18px}}
.cat{{border-top:4px solid var(--c);background:var(--card);border-radius:0 0 10px 10px;padding:14px 16px}}
.cat .note{{color:var(--mute);font-size:14.5px;margin:6px 0 8px}}
.cat ul{{margin:0;padding-left:18px;font-size:14px}}.cat li{{margin-bottom:6px}}
.frame{{color:var(--mute);font-size:14.5px;margin-top:14px}}
table{{width:100%;border-collapse:collapse;font-size:15px}}
th,td{{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}}
thead th{{font:700 14px Manrope,sans-serif;color:var(--mute)}}
tr.grp th{{background:var(--c);color:var(--t,#fff);font:800 15px Manrope,sans-serif}}
.flag{{color:#dc3c3d}}
.two{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:28px;align-items:start}}
ul.pts{{padding-left:20px;margin:0}}ul.pts li{{margin-bottom:10px}}
.warn{{font-size:14.5px;color:var(--mute);border-left:3px solid #dc3c3d;padding-left:10px;margin-top:14px}}
@media(max-width:900px){{ol.steps,.cats{{grid-template-columns:repeat(2,minmax(0,1fr))}}.two{{grid-template-columns:1fr}}}}
@media(max-width:600px){{ol.steps,.cats{{grid-template-columns:1fr}}table{{font-size:13px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px}}.stack td{{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}}.stack td::before{{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;color:var(--mute)}}.stack td:empty{{display:none}}}}
</style><script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').tHead.rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script></head><body>
<header class="band" style="padding-bottom:0"><h1>{C.TITLE}</h1><p class="lede">{C.SUBTITLE}</p></header>
<nav class="scroll"><a href="#workflow">Workflow</a><a href="#categories">I Categories</a><a href="#indexes">II Indexes</a><a href="#redundancy">III Redundancy</a><a href="#pca">IV PCA</a></nav>
<section class="band" id="workflow">{fig("workflow", "wide")}<ol class="steps">{steps}</ol></section>
<section class="band" id="categories"><h2><small>I</small>Categories and their literature</h2>{fig("categories", "wide")}
<div class="cats">{biblio}</div>
<p class="frame">Frame: {e("; ".join(C.FRAME_REFS))}. # = number of the reference in O'Byrne &amp; Jerbi 2022, as in Criticality_modelli_e_fasi_brain.docx.</p></section>
<section class="band" id="indexes"><h2><small>II</small>Indexes per axis</h2><p class="lede" style="font-size:16px">{e(C.STEP2_NOTE)}</p>
<div class="scroll"><table class="stack"><thead><tr><th>Index</th><th>Equation (reference)</th><th>Used on EEG / MEG</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div></section>
<section class="band" id="redundancy"><h2><small>III</small>Remove redundant indexes</h2><div class="two"><ul class="pts">{s3}</ul>{fig("correlation")}</div>
<p class="warn">Figure on simulated data: replace with the correlation matrix computed on the database.</p></section>
<section class="band" id="pca"><h2><small>IV</small>First principal component = axis</h2><ul class="pts">{s4}</ul>{fig("pca", "wide")}
<p class="warn">Panels B and C use simulated data: replace with one axis computed on the database.</p></section>
</body></html>"""
(SITE / "index.html").write_text(PAGE, encoding="utf-8")
print(SITE / "index.html")
