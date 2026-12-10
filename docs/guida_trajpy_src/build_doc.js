const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, HeadingLevel, AlignmentType, Table, TableRow,
  TableCell, WidthType, ShadingType, BorderStyle, LevelFormat, TableOfContents, PageBreak, Footer,
  PageNumber,
} = require("docx");

const FIG = process.argv[2];
const OUT = process.argv[3];
const CODE = fs.readFileSync(process.argv[4], "utf8");
const FONT = "Calibri";
const CONTENT_W = 9638; // A4 con margini di 2 cm, in DXA

// ---------------------------------------------------------------- helper
function runs(text, base = {}) {
  // **grassetto** e _corsivo_ minimali
  const out = [];
  const re = /(\*\*[^*]+\*\*|~[^~]+~)/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
    const t = m[0];
    if (t.startsWith("**")) out.push(new TextRun({ text: t.slice(2, -2), bold: true, ...base }));
    else out.push(new TextRun({ text: t.slice(1, -1), italics: true, ...base }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
}
const P = (t, opt = {}) => new Paragraph({ children: runs(t), spacing: { after: 120 }, ...opt });
const H1 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(t)] });
const H2 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(t)] });
const B = (t) => new Paragraph({ children: runs(t), numbering: { reference: "bul", level: 0 }, spacing: { after: 60 } });
const F = (t) => new Paragraph({
  alignment: AlignmentType.CENTER, spacing: { before: 100, after: 160 },
  children: [new TextRun({ text: t, font: "Cambria Math", size: 24 })],
});

function pngSize(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}
let figN = 0;
function FIGURE(name, caption) {
  const file = path.join(FIG, name + ".png");
  const { w, h } = pngSize(file);
  const W = 620;
  figN += 1;
  return [
    new Paragraph({
      alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 120 },
      children: [new ImageRun({ type: "png", data: fs.readFileSync(file), transformation: { width: W, height: Math.round(W * h / w) } })],
    }),
    new Paragraph({
      alignment: AlignmentType.CENTER, spacing: { after: 200 },
      children: [new TextRun({ text: `Figura ${figN}. `, bold: true, size: 18 }), ...runs(caption, { size: 18, color: "444444" })],
    }),
  ];
}

function NOTE(title, lines) {
  const border = { style: BorderStyle.SINGLE, size: 18, color: "C05621", space: 8 };
  const sh = { type: ShadingType.CLEAR, fill: "FFF5EB", color: "auto" };
  const mk = (children, extra = {}) => new Paragraph({
    children, shading: sh, border: { left: border }, indent: { left: 200, right: 200 }, spacing: { after: 0 }, ...extra,
  });
  const out = [mk([new TextRun({ text: "⚠ Nota – da tenere d'occhio: " + title, bold: true, color: "9C4221" })], { spacing: { before: 120, after: 0 }, keepNext: true })];
  lines.forEach((l, i) => out.push(mk([new TextRun({ text: "• ", color: "9C4221" }), ...runs(l)],
    { spacing: { after: i === lines.length - 1 ? 200 : 0 }, keepLines: true })));
  return out;
}

function TABLE(headers, rows, widths) {
  const border = { style: BorderStyle.SINGLE, size: 4, color: "BBBBBB" };
  const borders = { top: border, bottom: border, left: border, right: border };
  const cell = (t, i, head) => new TableCell({
    borders, width: { size: widths[i], type: WidthType.DXA },
    shading: head ? { type: ShadingType.CLEAR, fill: "2B6CB0", color: "auto" } : undefined,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: [new Paragraph({ children: runs(t, head ? { bold: true, color: "FFFFFF", size: 18 } : { size: 18 }) })],
  });
  return new Table({
    width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA }, columnWidths: widths,
    rows: [new TableRow({ tableHeader: true, children: headers.map((h, i) => cell(h, i, true)) }),
      ...rows.map((r) => new TableRow({ children: r.map((t, i) => cell(t, i, false)) }))],
  });
}

function CODEBLOCK(src) {
  return src.replace(/\s+$/, "").split("\n").map((l, i, a) => new Paragraph({
    shading: { type: ShadingType.CLEAR, fill: "F4F4F4", color: "auto" },
    spacing: { after: 0, before: i === 0 ? 120 : 0, line: 240 },
    children: [new TextRun({ text: l.length ? l : " ", font: "Consolas", size: 16 })],
  }));
}

// ---------------------------------------------------------------- contenuto
const C = [];
C.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun("Guida a TrajPy")] }));
C.push(new Paragraph({ spacing: { after: 240 }, children: [new TextRun({ text: "Gli indici di traiettoria spiegati con matematica e figure, con le note sui problemi di implementazione e l'uso in uno spazio degli stati a 4 dimensioni", size: 26, color: "555555" })] }));
C.push(P("Basata sul codice sorgente di **trajpy 1.4.4** (PyPI; documentazione: ocbe-uio.github.io/trajpy). Tutte le figure sono generate da traiettorie simulate con proprietà note, così si vede che cosa ogni indice dovrebbe misurare. I numeri riportati nelle note sono stati verificati eseguendo trajpy su moti browniani simulati (40 ripetizioni, 300 punti)."));
C.push(new TableOfContents("Indice", { hyperlink: true, headingStyleRange: "1-2" }));
C.push(new Paragraph({ children: [new PageBreak()] }));

// 0
C.push(H1("1. Concetti di base"));
C.push(P("Una **traiettoria** è una sequenza di N posizioni r₀, r₁, …, r_{N−1} in uno spazio a d dimensioni, campionate a tempi t₀, t₁, … equispaziati con passo Δt. Ogni posizione è un vettore r_i = (x_i, y_i, …). Il **passo** (o incremento) è Δr_i = r_{i+1} − r_i."));
C.push(P("Gli indici di trajpy rispondono a tre domande diverse:"));
C.push(B("**Come si espande nel tempo?** (MSD, esponente anomalo α, MSD ratio, diffusività D): indici ~temporali~, richiedono traiettorie lunghe."));
C.push(B("**Che forma ha la nuvola di punti?** (tensore di girazione, anisotropia, asimmetria, curtosi, dimensione frattale): indici ~geometrici~."));
C.push(B("**Com'è fatto il singolo passo?** (straightness, efficienza, gaussianità, velocità, VACF, spettro): indici sui ~passi~."));
C.push(P("Quattro tipi di moto di riferimento ricorrono in tutta la guida: browniano (passi indipendenti e gaussiani), confinato (dentro un raggio), diretto (con una deriva costante) e anomalo (sub- o superdiffusivo, con memoria)."));
C.push(...FIGURE("00_tipi", "I quattro tipi di moto usati negli esempi."));
C.push(H2("Come si usa trajpy"));
C.push(P("La classe è **Trajectory**. L'input è un array di forma (N, 1+d): la colonna 0 è il tempo, le altre le coordinate (oppure il percorso di un CSV). **compute_features()** calcola tutto e restituisce una stringa CSV con nove valori, in quest'ordine: α, MSD ratio, dimensione frattale, anisotropia, curtosi, straightness, gaussianità, efficienza, diffusività. Ogni indice è anche un metodo statico richiamabile da solo, ad esempio Trajectory.straightness_(r)."));
C.push(...NOTE("assunzioni generali", [
  "Il passo temporale deve essere **costante**: ovunque si usa Δt = t₁ − t₀. Con campioni mancanti o tempi irregolari i risultati sono sbagliati senza errori espliciti.",
  "Analizza **una traiettoria alla volta**; non esiste una vera media su più traiettorie (ensemble).",
  "Quasi tutto è scritto con cicli Python: con migliaia di punti è lento, e la dimensione frattale richiede memoria O(N²).",
  "Alcuni risultati escono come numeri complessi (es. (0.70+0j)), perché gli autovalori sono calcolati con np.linalg.eig su una matrice non simmetrica: prendi la parte reale.",
]));

// MSD
C.push(H1("2. Indici temporali"));
C.push(H2("2.1 Spostamento quadratico medio (MSD)"));
C.push(P("**Che cosa misura.** Di quanto si sposta in media la traiettoria in un intervallo di tempo τ (il ~lag~). È la grandezza centrale per classificare la diffusione."));
C.push(F("MSD(τ) = ⟨ |r(t+τ) − r(t)|² ⟩ₜ = 1/(N−τ) · Σₜ |r_{t+τ} − r_t|²"));
C.push(P("Si prendono tutte le coppie di punti distanti τ passi, si calcola il quadrato della distanza e se ne fa la media. Ripetendo per molti τ si ottiene la curva MSD(τ). In scala log-log: retta con pendenza 1 = browniano; pendenza minore = subdiffusivo; pendenza maggiore = superdiffusivo o diretto; curva che si appiattisce = confinato (raggiunge un plateau ≈ dimensione della gabbia)."));
C.push(...FIGURE("01_msd", "A sinistra: gli spostamenti che entrano nella media per un lag fisso. A destra: curve MSD per i diversi tipi di moto; il confinato raggiunge un plateau, il diretto cresce come τ²."));
C.push(P("**In trajpy** ci sono due funzioni: msd_time_averaged_ (media nel tempo su una traiettoria, la formula sopra) e msd_ensemble_averaged_, che dovrebbe mediare su più traiettorie."));
C.push(...NOTE("MSD", [
  "**msd_ensemble_averaged_ non è una media d'ensemble**: calcola |r(t) − r(0)|² su una sola traiettoria (distanza dal punto di partenza) e divide per la costante N−1. È questa la curva usata per α.",
  "**msd_time_averaged_ ha una normalizzazione sbagliata**: divide per (N·d − τ + 1) invece che per (N − τ). La forma della curva in log-log resta quasi la stessa, ma i valori assoluti sono scalati di circa 1/d.",
  "Gli ultimi lag sono stimati con pochissime coppie e sono molto rumorosi: usa solo i primi ~10–25% dei lag.",
]));

// alpha
C.push(H2("2.2 Esponente anomalo α"));
C.push(P("**Che cosa misura.** Il tipo di diffusione, cioè come cresce l'MSD col tempo: MSD(τ) ∝ τ^α."));
C.push(F("α = d log MSD / d log τ   (pendenza della retta in scala log-log)"));
C.push(B("α ≈ 1: diffusione normale (browniana)."));
C.push(B("α < 1: subdiffusione (ostacoli, trappole, memoria antipersistente)."));
C.push(B("α > 1: superdiffusione; α ≈ 2: moto balistico/diretto."));
C.push(P("**In trajpy**: regressione lineare (scipy linregress) di log MSD contro log t, usando **tutti** i tempi tranne t = 0, poi arrotondata a 2 decimali."));
C.push(...FIGURE("02_alpha", "A sinistra: α come pendenza del fit. A destra: distribuzione di α stimato su molte traiettorie browniane; con 50 punti l'errore è molto più grande che con 400."));
C.push(...NOTE("α", [
  "Usa la curva |r(t) − r(0)|² di una sola traiettoria (vedi nota MSD) e **tutti** i tempi: la stima è corretta in media ma **molto rumorosa**. Verifica: su moti browniani 4D di 300 punti trajpy dà α = 0,98 ± 0,33; con il TAMSD sui primi 30 lag (codice in appendice) si ottiene 1,00 ± 0,07.",
  "Il fit usa i tempi t, non i lag: se il tempo non parte da 0 la pendenza cambia.",
  "Arrotondare a 2 decimali è inutile e toglie informazione nei test statistici.",
  "Il rumore dipende dal numero di punti indipendenti, **non dal numero di assi**: in 4D, con la formula corretta, α è anzi più preciso che in 2D (sezione 6.1).",
]));

// msd ratio
C.push(H2("2.3 MSD ratio"));
C.push(P("**Che cosa misura.** Quanto la curva MSD si discosta da una retta a pendenza 1 tra due lag fissi. È un modo rapido per distinguere confinato da diretto senza fare un fit."));
C.push(F("MSD ratio = MSD(τ₁) / MSD(τ₂) − τ₁/τ₂,   con τ₁ = 2, τ₂ = 10"));
C.push(P("Per un moto browniano MSD(τ) = cτ, quindi il rapporto vale esattamente τ₁/τ₂ e l'indice vale 0. Positivo: l'MSD cresce meno del lineare (confinato, subdiffusivo). Negativo: cresce più del lineare (diretto, superdiffusivo)."));
C.push(...FIGURE("03_msdratio", "MSD ratio per i diversi tipi di moto."));
C.push(...NOTE("MSD ratio", [
  "I lag 2 e 10 sono **fissi** nel codice di compute_features: richiede almeno 11 punti e ha senso solo se la scala temporale del fenomeno è tra 2 e 10 campioni.",
  "Eredita la normalizzazione di msd_time_averaged_, che non si semplifica nel rapporto (il denominatore dipende dal lag e da d): con traiettorie corte introduce un piccolo errore sistematico.",
]));

// diffusivity
C.push(H2("2.4 Velocità, autocorrelazione della velocità (VACF) e diffusività D"));
C.push(P("**Velocità**: differenze finite, v_i = (r_{i+1} − r_i)/Δt. **velocity_description_** ne restituisce media, mediana, moda (sui valori arrotondati a 0,01), varianza, deviazione standard, range, asimmetria (skewness) e curtosi in eccesso, separatamente per ogni asse."));
C.push(P("**VACF** misura quanto la velocità \"ricorda\" la direzione precedente:"));
C.push(F("VACF(τ) = ⟨ v(t+τ) · v(t) ⟩ₜ"));
C.push(P("Browniano: la VACF cade a 0 subito (passi indipendenti). Persistente: decade lentamente. Confinato: diventa negativa al lag 1 (la particella rimbalza indietro)."));
C.push(P("**Diffusività D (relazione di Green–Kubo)**: l'integrale della VACF dà il coefficiente di diffusione:"));
C.push(F("D = (1/d) · ∫₀^∞ VACF(τ) dτ        (equivalente a MSD(τ) ≈ 2·d·D·τ)"));
C.push(...FIGURE("09_vacf", "A sinistra: VACF normalizzata per tre tipi di moto. A destra: D è l'area sotto la VACF divisa per la dimensione d."));
C.push(...NOTE("VACF e D", [
  "Nel codice la VACF è **cumulativa**: a ogni τ somma anche il valore del lag precedente, poi green_kubo_ somma di nuovo. Non è la formula della documentazione.",
  "Verifica su moti browniani con D vero = 0,5: trajpy dà **0,57 ± 2,32 in 2D e 0,96 ± 1,97 in 4D**. La dispersione è enorme e in 4D la stima è anche spostata. Inutilizzabile così com'è.",
  "Alternativa semplice e stabile: D = MSD(Δt) / (2·d·Δt) dal TAMSD → 0,499 ± 0,020 sugli stessi dati (codice in appendice).",
  "In compute_features la VACF viene calcolata due volte (spreco di tempo, non un errore).",
  "Qui il problema è il codice, non il numero di dimensioni: con la formula corretta D in 4D è più preciso che in 2D.",
]));

// spectrum
C.push(H2("2.5 Spettro di frequenza"));
C.push(P("**Che cosa misura.** Se il moto contiene oscillazioni periodiche. Si applica la trasformata di Fourier (FFT) a ogni coordinata e si guarda a quale frequenza c'è più ampiezza."));
C.push(F("A(f) = 2·|FFT(x)(f)| / N,   frequenza dominante = argmax_f A(f)"));
C.push(...FIGURE("10_fft", "Un moto rotatorio con rumore: lo spettro di x ha un picco alla frequenza di rotazione."));
C.push(...NOTE("spettro", [
  "La componente a frequenza 0 è esclusa, ma la media non viene sottratta prima: una traiettoria che deriva (browniano, diretto) ha sempre il massimo alle frequenze più basse, che quindi risultano \"dominanti\" senza essere vere oscillazioni.",
  "Restituisce un risultato per asse: in 4D ottieni 4 frequenze dominanti, non una.",
]));

// geometria
C.push(H1("3. Indici geometrici"));
C.push(H2("3.1 Dimensione frattale"));
C.push(P("**Che cosa misura.** Quanto la traiettoria \"riempie\" lo spazio. Una retta ha dimensione 1; un moto browniano nel piano tende a 2; un cammino che si ripiega su se stesso in uno spazio piccolo dà valori alti."));
C.push(F("D_f = log N / ( log N + log(d_max / L) )"));
C.push(P("N = numero di passi, L = lunghezza totale del cammino (somma dei passi), d_max = distanza massima tra due punti qualsiasi della traiettoria (formula di Katz, 1988). Se il cammino è dritto, L ≈ d_max e D_f ≈ 1; più il cammino è tortuoso, più L supera d_max e più D_f cresce."));
C.push(...FIGURE("04_fractal", "Dimensione frattale per un moto diretto, uno browniano e uno confinato. La linea tratteggiata è d_max."));
C.push(...NOTE("dimensione frattale", [
  "Per N usa trajectory.size, cioè **punti × dimensioni**: in 4D N è quadruplicato e il valore cambia con la dimensione dello spazio.",
  "Arrotonda le coordinate a **2 decimali** prima di calcolare L: se le tue coordinate sono piccole (es. componenti PCA dell'ordine di 0,01) la lunghezza diventa quasi zero e il risultato è senza senso. Il valore dipende dalle unità di misura.",
  "Nel calcolo di d_max l'ultimo punto è escluso.",
  "La memoria cresce come N²: con 10 000 punti servono ~800 MB.",
  "La formula di Katz non è limitata a [1, d]: il confinato in figura dà 2,8 nel piano. Va usata per confronti relativi, non come dimensione frattale \"vera\".",
]));

C.push(H2("3.2 Tensore di girazione"));
C.push(P("**Che cosa misura.** La forma e l'orientazione della nuvola di punti. È la matrice di covarianza delle posizioni (d × d):"));
C.push(F("T_mn = (1/N) · Σᵢ (r_{i,m} − r̄_m)(r_{i,n} − r̄_n)"));
C.push(P("I suoi **autovalori** λ₁ ≥ λ₂ ≥ … sono la varianza lungo gli assi principali (gli assi dell'ellisse/ellissoide che contiene la traiettoria), gli **autovettori** e₁, e₂, … sono le direzioni di quegli assi. Il raggio di girazione è R_g = √(λ₁ + λ₂ + …). Tutti gli indici seguenti (anisotropia, asimmetria, curtosi) partono da qui."));
C.push(...FIGURE("05_gyration", "Ellisse del tensore di girazione per un moto browniano e uno diretto. Rosso = autovettore principale e₁."));
C.push(...NOTE("tensore di girazione", [
  "trajpy non usa il tensore T ma **√|T / (N·d)| calcolato elemento per elemento**, e poi ne prende gli autovalori. Questa matrice non è la covarianza e può avere **autovalori negativi**: nella verifica in 4D è successo in 2 traiettorie su 40.",
  "Usa np.linalg.eig invece di eigh, quindi gli autovalori escono come numeri complessi.",
  "Anisotropia, asimmetria e curtosi ereditano questo problema.",
]));

C.push(H2("3.3 Anisotropia e asimmetria"));
C.push(P("**Anisotropia**: quanto la nuvola è allungata. Vale 0 se è una sfera (autovalori uguali) e 1 se tutti i punti stanno su una retta."));
C.push(F("A² = 1 − 3·(λ₁λ₂ + λ₂λ₃ + λ₃λ₁) / (λ₁ + λ₂ + λ₃)²"));
C.push(P("**Asimmetria** (solo 2D): stessa idea, con un'altra scala."));
C.push(F("a = −log( 1 − (λ₁ − λ₂)² / (2(λ₁ + λ₂)²) )"));
C.push(P("Nella Figura 5 il moto browniano ha anisotropia 0,87 (un singolo cammino browniano è quasi sempre allungato), il diretto 0,99."));
C.push(...NOTE("anisotropia e asimmetria", [
  "La formula usa solo **i primi 3 autovalori** (in 2D aggiunge λ₃ = 0). In 4D λ₄ entra nel denominatore ma non nel numeratore: il risultato è sbagliato. Formula generale per d dimensioni: A = d/(d−1) · Σ(λᵢ − λ̄)² / (Σλᵢ)² (0 = sferica, 1 = un solo asse).",
  "L'asimmetria funziona solo in 2D (in 4D dà errore) e **non è inclusa** in compute_features.",
  "Entrambe le funzioni riordinano l'array che ricevono (lo modificano sul posto): passale una copia.",
]));

C.push(H2("3.4 Curtosi"));
C.push(P("**Che cosa misura.** Come sono distribuite le posizioni lungo l'asse principale. Si proiettano tutti i punti sull'autovettore e₁ e si calcola il momento quarto normalizzato:"));
C.push(F("K = (1/N) · Σᵢ (pᵢ − p̄)⁴ / σ_p⁴,     pᵢ = rᵢ · e₁"));
C.push(P("K = 3 per una gaussiana, K ≈ 1,8 per una distribuzione uniforme (punti sparsi uniformemente, tipico del moto diretto), K > 3 se la traiettoria passa molto tempo in una zona e ogni tanto fa escursioni lontane."));
C.push(...FIGURE("06_kurtosis", "A sinistra: distribuzione delle posizioni proiettate per tre tipi di moto. A destra: distribuzioni di riferimento con K noto."));
C.push(...NOTE("curtosi", [
  "Usa l'autovettore della matrice sbagliata (vedi nota sul tensore): di solito l'asse principale è simile, ma non è garantito.",
  "Non è la curtosi \"in eccesso\": il riferimento gaussiano è 3, non 0. Invece in velocity_description_ la curtosi è in eccesso (gaussiana = 0). Attenzione a non confonderle.",
]));

// passi
C.push(H1("4. Indici sui passi"));
C.push(H2("4.1 Straightness ed efficienza"));
C.push(P("**Straightness**: rapporto tra la distanza in linea d'aria inizio–fine e la lunghezza del cammino. 1 = linea retta, ≈ 0 = cammino che torna su se stesso."));
C.push(F("S = |r_{N−1} − r₀| / Σᵢ |rᵢ − r_{i−1}|"));
C.push(P("**Efficienza**: la stessa idea con i quadrati, divisa per il numero di passi. Penalizza di più i passi lunghi e decresce con N anche per un moto diretto."));
C.push(F("E = |r_{N−1} − r₀|² / ( (N−1) · Σᵢ |rᵢ − r_{i−1}|² )"));
C.push(...FIGURE("07_straight", "Straightness ed efficienza su 150 punti. La freccia tratteggiata è lo spostamento netto inizio–fine."));
C.push(...NOTE("straightness ed efficienza", [
  "Sono implementate correttamente e funzionano in qualsiasi dimensione.",
  "Dipendono **solo** dal primo e dall'ultimo punto: un singolo punto rumoroso agli estremi cambia il risultato. Dipendono anche dalla lunghezza della traiettoria (per un browniano S ~ 1/√N): confronta solo traiettorie di lunghezza simile, oppure tagliale alla stessa lunghezza.",
]));

C.push(H2("4.2 Gaussianità"));
C.push(P("**Che cosa misura.** Se i passi seguono una distribuzione gaussiana. Confronta il momento quarto dei passi con il quadrato del momento secondo; per passi gaussiani il rapporto ha un valore fisso, e l'indice è costruito per valere 0."));
C.push(F("g = (d/3) · ⟨Σₖ Δxₖ⁴⟩ / ⟨Σₖ Δxₖ²⟩² − 1        (in 2D: g = (2/3)·⟨Δr⁴⟩/⟨Δr²⟩² − 1)"));
C.push(P("g ≈ 0: passi gaussiani. g > 0: code lunghe (pochi salti molto grandi, tipo voli di Lévy, o mescolanza di fasi lente e veloci). g < 0: passi di lunghezza quasi costante."));
C.push(...FIGURE("08_gauss", "A sinistra: distribuzione dei passi e valore di g. A destra: una traiettoria con salti rari e grandi."));
C.push(...NOTE("gaussianità – errore confermato", [
  "La funzione ausiliaria moment_ scrive lo stesso valore in tutte le d colonne di un array e poi le somma: il momento risulta **moltiplicato per d**. Il rapporto ⟨Δr⁴⟩/⟨Δr²⟩² risulta quindi diviso per d.",
  "Verifica su moti browniani (dove deve valere 0): trajpy dà **−0,50 in 2D e −0,87 in 4D**, sempre. La formula corretta per d dimensioni è quella sopra (codice in appendice): sugli stessi dati 4D dà −0,01 ± 0,05.",
  "Le differenze tra gruppi restano visibili (l'errore è un fattore costante per d fisso), ma il valore assoluto e lo \"0 = gaussiano\" non valgono.",
]));

C.push(H2("4.3 Probabilità di confinamento"));
C.push(P("**Che cosa misura.** La probabilità che una particella browniana con diffusività D resti entro ±r₀ dopo un tempo t. È l'integrale della gaussiana di diffusione sull'intervallo:"));
C.push(F("P = ∫_{−r₀}^{r₀} (4πDt)^{−1/2} · exp(−x² / 4Dt) dx"));
C.push(...FIGURE("11_confinement", "La gaussiana di diffusione si allarga col tempo; P è l'area dentro ±r₀."));
C.push(...NOTE("probabilità di confinamento", [
  "Il codice restituisce **1 − P**, cioè la probabilità di essere **usciti** dall'intervallo, al contrario del nome.",
  "È un modello 1D che non guarda la traiettoria: dipende solo da D, t, r₀. È commentata in compute_features.",
]));

// ausiliarie
C.push(H1("5. Funzioni ausiliarie e generatori"));
C.push(TABLE(["Funzione", "Che cosa fa", "Da tenere d'occhio"], [
  ["unfold", "Toglie gli effetti delle condizioni periodiche (minimum image, Allen & Tildesley). Si attiva con box_length.", "Usa sempre la prima posizione come riferimento invece del passo precedente: corretto solo se la particella non si allontana più di mezza scatola dall'inizio."],
  ["moment_", "Momento di ordine n dei passi.", "Moltiplica per d (vedi gaussianità)."],
  ["parse_lammps_dump_yaml", "Legge un dump YAML di LAMMPS (dinamica molecolare).", "Solo coordinate x, y, z."],
  ["anomalous_diffusion", "Traiettorie anomale con la funzione di Weierstrass–Mandelbrot (metodo di Saxton).", "1D: combina due serie per il 2D."],
  ["normal_diffusion", "Passi uniformi accettati/rifiutati confrontandoli con la densità dei passi.", "Criterio insolito (rand ≥ pdf): verifica che α ≈ 1 prima di usarla."],
  ["confined_diffusion", "Blocchi di 100 passi browniani, tenuti se sotto il raggio.", "Controlla solo il limite superiore, non |y|."],
  ["superdiffusion", "Moto a velocità costante.", "Deterministico: nessun rumore."],
], [2100, 3600, 3938]));
C.push(P(""));

// 4D
C.push(H1("6. Il tuo spazio 4D: Power, Avalanches, Synchrony, Chaos"));
C.push(P("I quattro assi sono la **PC1 di ciascuna categoria di indici** (Power, Avalanches, Synchrony, Chaos), costruita come nel workflow degli assi: indici non ridondanti, PCA sul database, prima componente. Una **traiettoria** è la sequenza dei punti (P, A, S, C) calcolati su finestre successive di segnale: per esempio le finestre scorrevoli attorno all'esordio di una PPR (come in ppr_topo4d), o le epoche successive di un soggetto. Ogni punto è lo stato di criticità del cervello in quella finestra; la traiettoria dice **come quello stato cambia nel tempo**."));

C.push(H2("6.1 \"Rumoroso\" e \"inaffidabile\" non dipendono dalle 4 dimensioni"));
C.push(P("Nelle sezioni precedenti queste due parole indicano due problemi diversi. **Nessuno dei due si risolve togliendo dimensioni.**"));
C.push(B("**Inaffidabile = errore nel codice di trajpy** (D, gaussianità, tensore di girazione, anisotropia, dimensione frattale). Alcuni errori peggiorano con il numero di assi: la gaussianità di un moto browniano vale −0,50 in 2D e −0,87 in 4D invece di 0; l'anisotropia ignora λ₄; la dimensione frattale usa N × d. La soluzione è usare le formule corrette (Appendice A), che funzionano in qualsiasi dimensione."));
C.push(B("**Rumoroso = errore statistico perché la traiettoria ha pochi punti.** Dipende dal numero di punti **indipendenti** N, non dal numero di assi. Con più assi il rumore anzi **diminuisce**, perché ogni asse è un'osservazione in più dello stesso processo."));
C.push(P("Simulazione con le funzioni corrette (moto browniano, 300 ripetizioni per ogni caso), deviazione standard di α stimato (valore vero 1):"));
C.push(TABLE(["Punti indipendenti N", "1 asse", "2 assi", "4 assi"], [
  ["30", "0,27", "0,19", "0,13"],
  ["100", "0,16", "0,11", "0,07"],
  ["300", "0,13", "0,09", "0,06"],
], [3200, 2146, 2146, 2146]));
C.push(P(""));
C.push(...FIGURE("13_rumore_dim", "A sinistra: l'errore su α diminuisce con N e con il numero di assi. A destra: quattro assi con dinamiche diverse; l'α calcolato in 4D (linea nera) non corrisponde a nessuno degli assi, è dominato da quello che si sposta di più."));
C.push(P("Alcuni indici hanno però un **valore di riferimento** che cambia con d (non è un errore, ma bisogna saperlo): per un moto browniano con N = 300 la dimensione frattale di Katz vale circa 1,67 in 1D, 1,77 in 2D e 1,87 in 4D; l'anisotropia vale circa 0,39 sia in 2D che in 4D; la straightness non dipende da d (circa 0,10 con N = 100, 0,06 con N = 300). Quindi **confronta solo traiettorie con lo stesso numero di assi e lo stesso N**."));
C.push(P("La vera ragione per ridurre le dimensioni è **l'interpretazione**, non il rumore: la Figura 13 a destra mostra che un indice 4D mescola assi con comportamenti diversi. Vedi 6.4."));

C.push(H2("6.2 Le cose che contano davvero nei tuoi dati"));
C.push(P("**Punti indipendenti.** Con finestre sovrapposte hai molti punti ma pochi indipendenti: N_eff ≈ durata del segmento / durata della finestra. Un segmento di 10 s con finestre di 2 s ogni 0,1 s dà 81 punti ma solo ~5 indipendenti. Gli indici degli assi Avalanches (branching ratio, power law) e Chaos (λmax, test 0–1) richiedono finestre lunghe, quindi questi assi limitano N per tutta la traiettoria."));
C.push(P("**Sovrapposizione delle finestre.** Finestre sovrapposte equivalgono a una media mobile: la traiettoria diventa liscia. Per lag più brevi della durata della finestra l'MSD cresce come τ² (falso moto diretto, α ≈ 2), la VACF è positiva (falsa persistenza) e lo spettro è tagliato sopra 1/durata. Usa finestre non sovrapposte per gli indici temporali, oppure solo i lag ≥ durata della finestra."));
C.push(P("**Rumore di stima.** Ogni coordinata è stimata su una finestra breve, quindi ha un errore (come l'errore di localizzazione in microscopia, Michalet 2010). Questo errore aggiunge un gradino all'MSD ai lag piccoli: MSD(τ) ≈ 2·d·D·τ^α + 2·d·σ². Effetti: α più basso, VACF negativa al lag 1 (sembra confinamento), gaussianità e straightness alterate. Fitta l'MSD con il termine di offset, oppure stima σ² dalla variabilità in una baseline stabile."));
C.push(...FIGURE("14_artefatti", "Artefatti tipici di indici calcolati su finestre. A sinistra: con finestre sovrapposte l'MSD ha pendenza 2 sotto la durata della finestra. Al centro: il rumore di stima alza l'MSD ai lag piccoli e abbassa α (1,04 → 0,67 → 0,18). A destra: lo stesso rumore crea una VACF negativa al lag 1."));
C.push(P("**Scala degli assi.** Le quattro PC1 hanno varianze diverse (la varianza dello score è l'autovalore λ₁ della PCA di ogni categoria). Prima di calcolare distanze fai lo **z-score di ogni asse su un riferimento comune**: tutte le finestre di tutti i soggetti, oppure la baseline pre-stimolo di ciascun soggetto se ti interessa il cambiamento rispetto alla baseline. Altrimenti l'asse con la varianza più grande domina MSD, R_g e anisotropia."));
C.push(P("**Segno delle PC1.** Il segno di una componente principale è arbitrario. Orienta ogni asse (per esempio: positivo = valore più alto dell'indice con il peso maggiore) e tienilo fisso per tutti i soggetti. MSD, R_g, anisotropia, straightness, curtosi e gaussianità non dipendono dal segno; ne dipendono la velocità media, il verso degli autovettori e la direzione della deriva."));
C.push(P("**Assi correlati.** Le quattro PC1 sono costruite separatamente, quindi nel tempo possono essere correlate (per esempio Power e Chaos). Se due assi hanno |ρ| > 0,8 lo spazio è di fatto a 3 dimensioni; la participation ratio (6.3) lo misura."));

C.push(H2("6.3 Indice per indice: che cosa significa nel tuo spazio"));
C.push(P("La terza colonna dice dove calcolarlo: **4D** (tutti gli assi insieme), **per asse** (1D, un valore per Power, Avalanches, Synchrony, Chaos) o **su un piano** (2D, una coppia di assi)."));
C.push(TABLE(["Indice", "Che cosa ti dice nello spazio P–A–S–C", "Dove calcolarlo"], [
  ["MSD", "Quanto lo stato di criticità si allontana da dove era dopo un tempo τ. Il plateau è l'ampiezza della regione esplorata, cioè la variabilità dello stato.", "4D per l'ampiezza totale e **sempre anche per asse**: dice quale dimensione cambia (es. solo Synchrony durante la stimolazione)."],
  ["α", "Come lo stato esplora lo spazio. α < 1: resta intrappolato vicino a uno stato stabile (attrattore) e ci torna. α ≈ 1: fluttuazioni casuali senza memoria. α > 1: cambiamento sistematico in una direzione (es. avvicinamento progressivo a una PPR).", "Prima per asse, poi 4D. Il valore 4D è una media pesata sulla varianza degli assi: se gli α per asse sono diversi (Fig. 13), riporta quelli."],
  ["MSD ratio", "Lo stesso di α, a una scala fissa. Scegli τ₁ e τ₂ in secondi, con τ₁ ≥ durata della finestra.", "Come α."],
  ["D", "Velocità con cui lo stato cambia (unità: z²/s). D alto = stato instabile che fluttua in fretta.", "4D (è la media sugli assi) e per asse."],
  ["R_g (raggio di girazione)", "Ampiezza complessiva delle fluttuazioni dello stato: quanto spazio di criticità occupa il soggetto.", "4D."],
  ["Autovettori del tensore", "e₁ è la combinazione di assi lungo cui lo stato varia di più. Esempio: pesi grandi e dello stesso segno su Avalanches e Synchrony = nel tempo le due dimensioni salgono e scendono insieme. È l'indice più informativo per il tuo progetto: dice **come le dimensioni della criticità sono accoppiate dentro il singolo soggetto**.", "4D: gli accoppiamenti esistono solo nello spazio completo."],
  ["Anisotropia e participation ratio", "Anisotropia 0 = le quattro dimensioni fluttuano indipendenti e con la stessa ampiezza; 1 = lo stato si muove lungo una sola combinazione. Participation ratio PR = (Σλ)²/Σλ² = numero effettivo di dimensioni usate, da 1 a 4.", "4D con assi z-scored. Un moto browniano 4D dà già anisotropia ≈ 0,39: confronta con surrogati (6.5)."],
  ["Asimmetria", "Allungamento della nuvola su un piano.", "Solo 2D (es. piano Avalanches–Synchrony). In 4D usa la PR."],
  ["Curtosi su e₁", "K ≈ 1,5–2: lo stato passa tra due regimi distinti (distribuzione bimodale, es. prima e durante una PPR). K ≈ 3: fluttuazioni gaussiane attorno a uno stato. K > 3: stato stabile con rare escursioni ampie.", "4D (proiezione su e₁) e per asse."],
  ["Straightness ed efficienza", "Alta: transizione diretta da una regione all'altra. Bassa: lo stato vaga. Utile prima di una PPR: la traiettoria va dritta verso la regione della PPR?", "4D, solo tra traiettorie con lo stesso N (S ~ 1/√N)."],
  ["Dimensione frattale", "Quanto la traiettoria riempie lo spazio. Il riferimento cresce con d: è poco interpretabile da sola.", "4D, solo come confronto tra gruppi con stessi N e d."],
  ["Gaussianità", "g > 0: cambiamenti di stato bruschi (salti rari e grandi, es. all'esordio di una PPR).", "Per asse: dice quale dimensione salta. Molto sensibile al rumore di stima."],
  ["Velocità media, skewness", "Direzione media del cambiamento e asimmetria tra salite e discese. Dipende dal segno delle PC1.", "Per asse."],
  ["VACF", "Persistenza: lo stato tende a continuare nella stessa direzione? Attenzione agli artefatti (Fig. 14).", "Per asse, con finestre non sovrapposte."],
  ["Spettro", "Modulazione periodica dello stato (es. legata ai blocchi di stimolazione). Frequenza massima = 1/(2·passo); sopra 1/durata della finestra è attenuato.", "Per asse."],
  ["Probabilità di confinamento", "Non utile: non guarda la traiettoria.", "—"],
], [1900, 4500, 3238]));
C.push(P(""));

C.push(H2("6.4 Quando ridurre le dimensioni"));
C.push(P("Riduci le dimensioni per **interpretare**, non per abbassare il rumore. I casi in cui conviene:"));
C.push(B("**Per sapere quale dimensione cambia.** Ogni indice 4D mescola gli assi. Per dire \"è la sincronizzazione che cambia\" serve l'indice per asse. Strategia consigliata: calcola sempre il valore 4D più i quattro valori per asse."));
C.push(B("**Assi con dinamiche diverse.** Se gli α per asse sono molto diversi (Fig. 13 a destra), il valore 4D non va interpretato: riporta quelli per asse."));
C.push(B("**Un asse molto più rumoroso degli altri.** Per esempio Avalanches su finestre brevi con pochi eventi. Aggiunge rumore a tutti gli indici 4D. Confronta il gradino dell'MSD al primo lag tra gli assi; se uno è molto più alto, escludilo dagli indici 4D o calcolali con e senza quell'asse."));
C.push(B("**Assi ridondanti.** |ρ| > 0,8 tra due assi nel tempo, o PR intorno a 2–3: lo spazio è di fatto più piccolo. Puoi unire i due assi, oppure fare la PCA delle quattro coordinate e tenere le componenti che spiegano la maggior parte della varianza."));
C.push(B("**Ipotesi su una coppia di assi.** Alcune ipotesi riguardano un piano, per esempio Avalanches–Synchrony (valanghe al bordo della sincronizzazione, di Santo et al. 2018). Sul piano 2D funziona anche l'asimmetria, e puoi usare il campo di deriva e i punti fissi di avalanches_dynamics/state_space.py."));
C.push(B("**Per disegnare.** I grafici 2D sono più leggibili (6.6)."));
C.push(P("**Non ridurre** quando ti interessa la geometria complessiva (R_g, autovettori, anisotropia, PR): queste grandezze esistono solo nello spazio completo."));

C.push(H2("6.5 Procedura consigliata"));
[
  "Calcola le quattro PC1 su finestre a passo costante, preferibilmente non sovrapposte per gli indici temporali. Annota durata della finestra e passo.",
  "Orienta il segno di ogni asse e fai lo z-score su un riferimento comune.",
  "Controlla le correlazioni tra assi e la participation ratio.",
  "Per ogni traiettoria (soggetto, epoca o PPR) calcola gli indici in 4D e per asse con le funzioni dell'Appendice A, non con trajpy.",
  "Stima il rumore di stima per asse (MSD al primo lag in una baseline) e usa solo lag ≥ durata della finestra per α, MSD ratio e VACF.",
  "Per gli indici di forma (anisotropia, PR, autovettori) confronta con surrogati: permuta l'ordine dei passi in modo indipendente su ogni asse e ricostruisci la traiettoria. Così rompi gli accoppiamenti tra assi ma tieni la distribuzione dei passi di ciascuno.",
  "Riassumi per soggetto (mediana sulle traiettorie) e confronta i gruppi per soggetto (Mann–Whitney con FDR, come nel resto della repository). Le traiettorie di uno stesso soggetto non sono osservazioni indipendenti.",
].forEach((s, i) => C.push(P(`**${i + 1}.** ${s}`, { indent: { left: 360, hanging: 360 }, spacing: { after: 60 } })));

C.push(H2("6.6 Visualizzare il 4D"));
C.push(...FIGURE("12_4d", "Traiettoria 4D simulata. A sinistra: tre assi più il colore per il quarto. Al centro: i quattro autovalori del tensore di girazione. A destra: l'MSD per asse separa le dimensioni che diffondono da quelle confinate, cosa che l'MSD totale nasconde."));
C.push(B("Tre assi più il colore per il quarto, oppure colore = tempo per vedere il verso del moto."));
C.push(B("Matrice dei sei piani a coppie (P–A, P–S, P–C, A–S, A–C, S–C)."));
C.push(B("MSD per asse e autovalori: due grafici che riassumono la geometria 4D senza doverla disegnare."));

C.push(H2("6.7 Stato di trajpy in 4D"));
C.push(TABLE(["Indice", "trajpy 1.4.4 in 4D", "Tipo di problema", "Cosa usare"], [
  ["MSD, α", "Funziona", "Rumoroso con pochi punti (non dipende da d)", "TAMSD sui primi lag, per asse e in 4D"],
  ["MSD ratio", "Funziona", "Lag fissi 2 e 10", "Lag scelti in secondi"],
  ["D (Green–Kubo)", "Sbagliato", "Errore nel codice, peggiore in 4D", "D = MSD(Δt)/(2·4·Δt)"],
  ["Dimensione frattale", "Distorta", "Errore nel codice (N × d, arrotondamento)", "katz_fd dell'Appendice A"],
  ["Tensore di girazione", "Distorto", "Errore nel codice", "Covarianza 4×4 con eigh"],
  ["Anisotropia", "Sbagliata", "Errore nel codice: ignora λ₄", "Formula generale e PR"],
  ["Asimmetria", "Non funziona", "Solo 2D", "PR, o asimmetria su un piano"],
  ["Curtosi", "Funziona", "Asse principale da una matrice sbagliata", "Proiezione sull'autovettore corretto"],
  ["Straightness, efficienza", "Corrette", "Dipendono da N", "Confronto a N uguale"],
  ["Gaussianità", "Spostata", "Errore nel codice: −0,87 sul browniano 4D", "Formula con fattore d/3"],
  ["Velocità, spettro", "Funzionano per asse", "Artefatti delle finestre", "Sottrarre la media prima della FFT"],
], [1800, 1700, 3100, 3038]));
C.push(P(""));
// appendice
C.push(new Paragraph({ children: [new PageBreak()] }));
C.push(H1("Appendice A. Versioni corrette per d dimensioni"));
C.push(P("Funzioni in NumPy che sostituiscono quelle con problemi. Comprendono anche participation ratio, indici per asse e surrogati per i confronti in 4D (sezione 6). Verificate su 50 moti browniani 4D da 300 punti: α = 0,98 ± 0,06; D = 0,497 ± 0,019 (vero 0,5); gaussianità = −0,01 ± 0,05 (vero 0). r è un array (N, d) senza la colonna del tempo."));
C.push(...CODEBLOCK(CODE));
C.push(P(""));
C.push(H1("Appendice B. Riepilogo"));
C.push(TABLE(["Indice", "Misura", "Valori tipici", "Affidabilità in trajpy 1.4.4"], [
  ["α", "Tipo di diffusione", "<1 sub, 1 browniano, >1 super, 2 balistico", "Media corretta, rumoroso con pochi punti"],
  ["MSD ratio", "Curvatura dell'MSD", "> 0 confinato, 0 browniano, < 0 diretto", "Buona"],
  ["D", "Velocità di diffusione", "> 0", "Errore nel codice"],
  ["Dim. frattale", "Riempimento dello spazio", "1 retta, ~2 browniano", "Distorta da unità e d"],
  ["Anisotropia", "Allungamento", "0 sfera, 1 retta", "Ok in 2D/3D (salvo tensore), sbagliata in 4D"],
  ["Asimmetria", "Allungamento (2D)", "≥ 0", "Solo 2D"],
  ["Curtosi", "Distribuzione lungo e₁", "1,8 uniforme, 3 gaussiana", "Buona"],
  ["Straightness", "Linearità", "0–1", "Corretta"],
  ["Efficienza", "Linearità (quadratica)", "0–1", "Corretta"],
  ["Gaussianità", "Forma dei passi", "0 gaussiana", "Spostata: −0,5 (2D), −0,87 (4D)"],
  ["Spettro", "Periodicità", "Frequenza dominante", "Ok, attenzione alla deriva"],
], [1700, 2300, 2900, 2738]));
C.push(H1("Riferimenti"));
[
  "Moreira-Soares M. et al. TrajPy: empowering feature engineering for trajectory analysis across domains. Documentazione e codice: ocbe-uio.github.io/trajpy.",
  "Wagner T. et al. (2017) Classification and segmentation of nanoparticle diffusion trajectories in cellular micro environments. PLoS ONE.",
  "Kowalek P., Loch-Olszewska H., Szwabiński J. (2019) Classification of diffusion modes in single-particle tracking data: feature-based versus deep-learning approach. Phys. Rev. E.",
  "Metzler R., Jeon J.-H., Cherstvy A., Barkai E. (2014) Anomalous diffusion models and their properties. Phys. Chem. Chem. Phys.",
  "Michalet X. (2010) Mean square displacement analysis of single-particle trajectories with localization error. Phys. Rev. E.",
  "Katz M.J. (1988) Fractals and the analysis of waveforms. Comput. Biol. Med. (dimensione frattale di Katz).",
  "Benhamou S. (2004) How to reliably estimate the tortuosity of an animal's path. J. Theor. Biol.",
  "Allen M.P., Tildesley D.J. Computer Simulation of Liquids. Oxford University Press (MSD, VACF, Green–Kubo, condizioni periodiche).",
  "Saxton M.J. (2001) Anomalous subdiffusion in fluorescence photobleaching recovery: a Monte Carlo study. Biophys. J. (funzione di Weierstrass–Mandelbrot).",
].forEach((r) => C.push(B(r)));

// ---------------------------------------------------------------- documento
const doc = new Document({
  creator: "Guida TrajPy",
  title: "Guida a TrajPy",
  styles: {
    default: { document: { run: { font: FONT, size: 22 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", run: { font: FONT, size: 52, bold: true, color: "1A365D" }, paragraph: { spacing: { before: 0, after: 120 }, keepNext: true } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 32, bold: true, color: "1A365D" }, paragraph: { spacing: { before: 360, after: 160 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 26, bold: true, color: "2B6CB0" }, paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: [{ reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  features: { updateFields: true },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "888888" })] })] }) },
    children: C,
  }],
});
Packer.toBuffer(doc).then((b) => { fs.writeFileSync(OUT, b); console.log("scritto", OUT); });
