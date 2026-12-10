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
C.push(H1("6. Usare gli indici nel tuo spazio 4D"));
C.push(P("Qui assumo che il tuo spazio 4D sia uno **spazio degli stati**: ad ogni istante (o time bin) lo stato del cervello è un punto con 4 coordinate, per esempio le prime 4 componenti principali degli stati di attività per time bin come in avalanches_dynamics/state_space.py (dove la dinamica oggi usa solo PC1–PC2), oppure 4 indici calcolati su finestre mobili. La traiettoria è la sequenza di questi punti nel tempo."));
C.push(H2("6.1 Preparare i dati"));
C.push(B("**Formato**: array (N, 5) con colonna 0 = tempo (in secondi o in numero di bin, ma a passo costante) e colonne 1–4 = coordinate."));
C.push(B("**Spazio comune**: calcola la PCA una sola volta su tutti i soggetti (come fa già MAIN_IPS_AVALDYN.py) e proietta ogni soggetto sugli stessi assi; con una PCA per soggetto le coordinate non sono confrontabili tra soggetti."));
C.push(B("**Scala degli assi**: nella PCA la varianza decresce da PC1 a PC4, quindi la nuvola è allungata **per costruzione** e l'anisotropia sarà alta in tutti. Decidi prima: (a) assi grezzi, se ti interessa proprio quanto domina PC1; (b) assi standardizzati (divisi per la deviazione standard di ciascuna PC sul campione comune), se vuoi che anisotropia e curtosi riflettano la dinamica e non la PCA. Usa la stessa scelta per tutti i gruppi."));
C.push(B("**Unità**: se le coordinate sono piccole (|x| < 1), la dimensione frattale di trajpy è inaffidabile (arrotondamento a 2 decimali): moltiplica per una costante o usa la versione corretta."));
C.push(H2("6.2 Quali indici funzionano in 4D"));
C.push(TABLE(["Indice", "trajpy in 4D", "Cosa fare"], [
  ["MSD, α", "Funziona, ma rumoroso", "Usa TAMSD sui primi lag (appendice). Calcola anche l'MSD per asse: ti dice quale componente diffonde e quale è confinata."],
  ["MSD ratio", "Funziona", "Scegli τ₁, τ₂ adatti alla tua scala temporale."],
  ["D (Green–Kubo)", "Inaffidabile", "D = MSD(Δt)/(2·4·Δt)."],
  ["Dimensione frattale", "Distorta (N×d, arrotondamento)", "Versione corretta in appendice."],
  ["Tensore di girazione", "Distorto", "Covarianza 4×4 con eigh: 4 autovalori reali."],
  ["Anisotropia", "Sbagliata (ignora λ₄ nel numeratore)", "Formula generale d/(d−1)·Σ(λᵢ−λ̄)²/(Σλᵢ)²."],
  ["Asimmetria", "Errore (solo 2D)", "Usa i rapporti λ₂/λ₁, λ₃/λ₁, λ₄/λ₁ o la participation ratio (Σλ)²/Σλ²: quante dimensioni usa davvero la traiettoria (da 1 a 4)."],
  ["Curtosi", "Funziona (asse distorto)", "Proietta sull'autovettore corretto."],
  ["Straightness, efficienza", "Corrette", "Confronta traiettorie di lunghezza simile."],
  ["Gaussianità", "Spostata (−0,87 sul browniano)", "Formula con fattore d/3."],
  ["Velocità, spettro", "Funzionano per asse", "Sottrai la media prima della FFT."],
], [2000, 2700, 4938]));
C.push(P(""));
C.push(...FIGURE("12_4d", "Traiettoria 4D simulata. A sinistra: 3 assi più il colore per la quarta coordinata. Al centro: i 4 autovalori del tensore di girazione. A destra: l'MSD per asse separa le direzioni che diffondono (1–2) da quelle confinate (3–4), cosa che l'MSD totale nasconde."));
C.push(H2("6.3 Traiettorie corte (es. valanghe)"));
C.push(P("Se ogni traiettoria è una valanga di pochi time bin, gli indici temporali (α, MSD ratio, VACF, D, spettro) **non sono calcolabili** in modo sensato: servono decine di punti. Le strade possibili:"));
C.push(B("**Unire per soggetto**: calcola il TAMSD di ogni valanga, poi fai la media su tutte le valanghe del soggetto per ogni lag (questa è una vera media d'ensemble) e stima α e D sulla curva media."));
C.push(B("**Indici geometrici per valanga** (straightness, efficienza, autovalori, participation ratio) solo per valanghe con almeno ~5–10 bin, poi la mediana per soggetto."));
C.push(B("**Traiettoria continua**: proietta tutti i bin del segnale (non solo quelli dentro le valanghe) e calcola gli indici temporali su finestre lunghe."));
C.push(B("Con stati discreti (conteggi di eventi per canale) molti passi sono nulli o ripetuti: gaussianità e curtosi ne risentono molto. Riportalo nei metodi."));
C.push(H2("6.4 Visualizzare il 4D"));
C.push(B("3 assi + colore per la quarta coordinata (Figura 12 a sinistra), oppure colore = tempo per vedere il verso del moto."));
C.push(B("Matrice di proiezioni a coppie (PC1–PC2, PC1–PC3, … : 6 pannelli)."));
C.push(B("MSD per asse e autovalori: due grafici che riassumono la geometria 4D senza doverla disegnare."));
C.push(H2("6.5 Confronto tra gruppi"));
C.push(P("Calcola gli indici per traiettoria, riassumi per soggetto (mediana), poi confronta i gruppi per soggetto (Mann–Whitney con FDR sugli indici, come nel resto della repository). Non trattare le traiettorie di uno stesso soggetto come osservazioni indipendenti."));

// appendice
C.push(new Paragraph({ children: [new PageBreak()] }));
C.push(H1("Appendice A. Versioni corrette per d dimensioni"));
C.push(P("Funzioni in NumPy che sostituiscono quelle con problemi. Verificate su 50 moti browniani 4D da 300 punti: α = 0,98 ± 0,06; D = 0,497 ± 0,019 (vero 0,5); gaussianità = −0,01 ± 0,05 (vero 0). r è un array (N, d) senza la colonna del tempo."));
C.push(...CODEBLOCK(CODE));
C.push(P(""));
C.push(H1("Appendice B. Riepilogo"));
C.push(TABLE(["Indice", "Misura", "Valori tipici", "Affidabilità in trajpy 1.4.4"], [
  ["α", "Tipo di diffusione", "<1 sub, 1 browniano, >1 super, 2 balistico", "Media corretta, molto rumoroso"],
  ["MSD ratio", "Curvatura dell'MSD", "> 0 confinato, 0 browniano, < 0 diretto", "Buona"],
  ["D", "Velocità di diffusione", "> 0", "Inaffidabile"],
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
