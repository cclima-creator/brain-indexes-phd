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
