# -*- coding: utf-8 -*-
import re
import sys
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

A = Path(sys.argv[1]); PF = Path(sys.argv[2]); OUT = sys.argv[3]
d = docx.Document()
sec = d.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, m, Cm(2))
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
for lvl, sz in ((1, 16), (2, 13)):
    h = d.styles[f"Heading {lvl}"]; h.font.name = "Calibri"; h.font.size = Pt(sz); h.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
TOK = re.compile(r"(\*\*|//)")


def para(text, style=None, color=None):
    p = d.add_paragraph(style=style)
    b = i = False
    for t in TOK.split(text):
        if t == "**":
            b = not b; continue
        if t == "//":
            i = not i; continue
        if t:
            r = p.add_run(t); r.bold = b or None; r.italic = i or None
            if color:
                r.font.color.rgb = color
    p.paragraph_format.space_after = Pt(4)
    return p


def bullet(text):
    return para(text, style="List Bullet")


def img(path, w=17):
    d.add_picture(str(path), width=Cm(w)); d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER


def q(n, title, question):
    d.add_heading(f"{n}. {title}", 2)
    para(f"//Domanda: {question}//", color=RGBColor(0x44, 0x72, 0xC4))


def verdict(text):
    para("**Giudizio e proposta.** " + text, color=RGBColor(0x8A, 0x4B, 0x00))


d.add_heading("Risposte ai dubbi (note blu) del methodology paper v3", 0)
para("Documento separato: niente di quello che segue è stato aggiunto al paper. Ogni risposta è verificata sul codice "
     "del repository; dove la giustificazione è debole c'è una proposta di modifica (in marrone). Figure su dati "
     "sintetici.")

# 1 FIR
q(1, "Che cos'è un filtro FIR", "cosa è FIR filter?")
para("Un filtro digitale calcola ogni campione in uscita come una somma pesata di campioni in ingresso. **FIR** "
     "(//finite impulse response//) usa solo campioni dell'ingresso, in numero finito: se gli dai un singolo impulso, "
     "la risposta dura esattamente quanto il filtro e poi è zero. **IIR** (//infinite impulse response//, es. "
     "Butterworth) usa anche le proprie uscite passate: la risposta all'impulso decade ma in teoria non finisce mai.")
bullet("FIR: sempre stabile, fase lineare per costruzione (con il filtraggio zero-phase di MNE non sposta i picchi), "
       "transizione tra banda passante e banda tagliata ripida, ma servono filtri lunghi (centinaia di campioni).")
bullet("IIR Butterworth: pochi coefficienti, risposta piatta in banda passante, transizione più dolce; applicato "
       "avanti e indietro (sosfiltfilt) diventa anch'esso a fase zero.")
img(A / "a01_fir_iir.png")
para("**Come leggere B.** L'asse verticale è il fattore per cui viene moltiplicata l'ampiezza di ogni frequenza: 1 = "
     "passa intatta, 0.5 = dimezzata, 0 = eliminata. Non diventa mai negativo. Spesso lo stesso fattore si scrive in "
     "decibel: dB = 20·log10(fattore), quindi 0 dB = ×1, −6 dB ≈ ×0.5, −20 dB = ×0.1, −40 dB = ×0.01, −60 dB = "
     "×0.001. Un valore negativo in dB vuol dire solo «fattore minore di 1»: un'oscillazione a 50 Hz di 10 µV "
     "attenuata di −12 dB esce a circa 2.5 µV, non a −10 µV. (Sulla potenza il fattore va al quadrato.)")
bullet("Butterworth (ordine 4, taglio a 45 Hz, applicato avanti e indietro): a 40 Hz ×0.77, a 45 Hz ×0.5, a 50 Hz "
       "×0.25, a 60 Hz ×0.04, a 70 Hz ×0.005, a 80 Hz ×0.001. Il calo è graduale perché un IIR di ordine 4 ha una "
       "pendenza limitata; quindi tra 45 e 60 Hz resta ancora un po' di segnale (inclusa l'eventuale rete a 50 Hz), "
       "sopra 70 Hz praticamente nulla. Questi numeri valgono per fs = 250 Hz: il Butterworth dipende un po' "
       "dalla frequenza di campionamento (a 500–1000 Hz, 50 Hz esce ×0.28–0.29 invece di ×0.25); il FIR di MNE no.")
bullet("FIR di MNE (1–40 Hz): MNE sceglie da solo una banda di transizione di 10 Hz sopra i 40 Hz, quindi ×1 fino "
       "a 40 Hz, ×0.5 a 45 Hz, ×0.003 a 50 Hz e meno di ×0.001 oltre. In scala dB, dopo 50 Hz si vedono delle "
       "«oscillazioni»: sono le piccole ondulazioni residue (lobi laterali) dovute al fatto che il filtro ideale è "
       "stato troncato a una lunghezza finita con una finestra di Hamming; le punte verso il basso sono frequenze "
       "eliminate esattamente. Restano tutte sotto circa −50 dB (fattore < 0.003), cioè irrilevanti.")
para("Verifica: questi valori non vengono solo dalla formula del filtro. Ho passato sinusoidi pure nelle funzioni "
     "del codice (mne.filter.filter_data come in MAIN_IPS_AVALAN, bandpass_filter di synchrony_criticality/phase.py) "
     "e misurato l'ampiezza in uscita: coincide con la curva fino alla terza cifra decimale. Unica differenza: "
     "su epoche brevi (circa 4 s) i bordi dell'epoca lasciano passare un fondo dell'ordine dell'1% a tutte le "
     "frequenze alte, che è un effetto di bordo e non del filtro.")
para("Nel codice: le valanghe usano mne.filter.filter_data (FIR, default MNE, 1–40 Hz); caos e sincronia usano "
     "Butterworth di ordine 4 in SOS, zero-phase (1–45 Hz). Per lo scopo (ottenere bande) sono equivalenti; la "
     "differenza pratica è la ripidità del taglio (B) e i transitori ai bordi (A: l'IIR ha una coda più lunga, per "
     "questo togliamo 1 s per lato).")
verdict("non è un errore, ma due filtri diversi nella stessa pipeline sono una cosa in più da giustificare. Opzione "
        "semplice: usare lo stesso filtro (Butterworth SOS zero-phase) anche per le valanghe, con la stessa banda "
        "(vedi punto 8).")

# 2 Fig3
q(2, "Figura 3: filtriamo tutto in una banda stretta fissa?", "non penso abbiamo filtrato tutti i segnali a narrow band fissa, o sì?")
para("No. La banda 8–13 Hz della Figura 3 è solo un esempio illustrativo. In edge_of_chaos/config_chaos.py ogni "
     "indice viene calcolato sul segnale broadband (BROADBAND = 1–45 Hz, Butterworth ordine 4) e, separatamente, su "
     "ciascuna banda canonica (SIGNAL_BANDS: δ, θ, α, β, γ). Lo stesso vale per la sincronia. Nel paper v4 la "
     "didascalia lo dice esplicitamente (era una nota arancione).")

# 3 boundary
q(3, "Esiste un filtro ai bordi delle epoche concatenate?", "mi pareva che avessimo aggiunto un filtro che dà poca importanza a cosa succede ai boundaries")
para("No, non c'è. Il codice (CONCATENATE_EPOCHS = True) fa: filtro su ogni epoca separatamente → taglio di 1 s per "
     "lato (EDGE_TRIM_S = 1, toglie i transitori del filtro e di Hilbert) → np.concatenate delle parti rimaste, "
     "senza taper e senza raccordo. Il salto a ogni giunzione resta.")
img(A / "a03_concatenation.png")
para("Quanto pesa: un salto è un campione; su DFA con finestre 1–10 s e su fE/I con finestre di 5 s il peso è "
     "piccolo ma non nullo (il salto entra nel profilo integrato come un gradino), e il test 0-1 lavora su massimi e "
     "minimi locali, quindi un salto può creare un estremo spurio.")
verdict("se ricordavi un filtro, probabilmente pensavi al taglio di 1 s, che però agisce sui transitori, non sul "
        "salto. Opzioni nel codice, dalla più semplice: (a) togliere la media di ogni epoca prima di concatenare "
        "(riduce l'ampiezza dei salti di livello); (b) raccordo con finestra Tukey breve (es. 50 ms) a ogni "
        "giunzione; (c) nella DFA scartare le finestre che contengono una giunzione. (a)+(c) è la soluzione più "
        "pulita e facile da descrivere.")

# 4 FDR
q(4, "Le correzioni FDR: giustificazione", "se la giustificazione è debole possiamo ripensare completamente alle correzioni")
para("Oggi: Mann-Whitney (Kruskal-Wallis con più gruppi) + Benjamini-Hochberg, con famiglie diverse a seconda "
     "dell'analisi (tutti gli indici di una banda; tutti i bin di uno stimatore; tutti i canali di una topografia).")
para("La regola generale (Bender e Lange, 2001) è: una famiglia è l'insieme dei test che rispondono alla stessa "
     "domanda e che verranno letti insieme. Le tre famiglie attuali corrispondono a tre domande diverse (quali indici "
     "differiscono in questa banda? lo stimatore differisce, e a quali bin? dove sullo scalpo?), quindi la logica "
     "regge ed è quella scritta ora nel paper. Due punti deboli:")
bullet("le bande: correggere dentro la banda ma non tra bande significa che con 6 bande (broadband + 5) i falsi "
       "positivi complessivi crescono. Se le bande sono una scelta esplorativa va bene dichiararlo; se si vuole una "
       "conclusione del tipo 'l'asse X differisce', bisogna correggere su indici × bande;")
bullet("i bin dello stimatore (σ vs bin) sono fortemente correlati: BH regge sotto dipendenza positiva, quindi è "
       "corretto, ma è conservativo; un test unico sulla curva (es. permutazione sul massimo o sull'area) "
       "risponderebbe meglio a 'lo stimatore differisce?'.")
verdict("tenere BH, ma (1) definire per ogni figura la domanda e quindi la famiglia, scritta nella didascalia; (2) "
        "per i risultati principali sugli assi (che sono pochi: 4 assi × bande) correggere su tutto l'insieme; (3) "
        "per le curve (σ vs bin, FF(W), MSE per scala) usare un test di permutazione sul massimo invece di BH bin per "
        "bin. Il punto (3) è una modifica al codice.")

# 5 Welch Hann
q(5, "Welch e finestra di Hann", "cosa è Welch, cosa è la Hann window?")
para("Lo spettro di un segnale finito è stimato con la trasformata di Fourier. Due problemi: (1) tagliare un pezzo di "
     "segnale crea bordi netti, che 'sporcano' lo spettro facendo colare potenza nelle frequenze vicine (leakage); "
     "(2) lo spettro di un singolo pezzo è molto rumoroso.")
bullet("**Finestra di Hann** (Harris, 1978): prima della FFT il pezzo viene moltiplicato per una campana che va a zero "
       "ai bordi. Il bordo netto sparisce e il leakage crolla (B: grigio senza finestra, blu con Hann). Il prezzo è un "
       "picco un po' più largo.")
bullet("**Metodo di Welch** (Welch, 1967): si calcolano tanti spettri su pezzi diversi e se ne fa la media (C). La "
       "varianza scende con il numero di pezzi. Da noi un pezzo = un'epoca intera, poi media sulle epoche.")
img(A / "a05_welch_hann.png")

# 6 2-40
q(6, "Perché 2–40 Hz per l'esponente aperiodico invece di 1–45 Hz", "perché qui usiamo 2-40 invece di 1-45? se la giustificazione è debole possiamo cambiarlo")
para("Motivo: il fit di una retta (o di una curva con knee) in log-log è molto sensibile agli estremi. Vicino a 1 Hz "
     "agiscono il filtro passa-alto del preprocessing e le derive lente; vicino a 45 Hz il passa-basso, il muscolo "
     "e, appena sopra, la rete a 50 Hz. Restringere a 2–40 Hz tiene il fit lontano da dove lo spettro è piegato da "
     "cose non neurali. È una scelta comune nella letteratura FOOOF e Gerster et al. (2022) raccomandano proprio di "
     "scegliere e dichiarare un range lontano dagli effetti dei filtri. Nel paper v4 è scritto così.")
verdict("la giustificazione è ragionevole. Debole è solo l'incoerenza percepita con 1–45: si può tenere 1–45 come "
        "'banda analizzata' e 2–40 come 'banda di fit', e dirlo. Non cambierei il codice; eventualmente si può "
        "aggiungere un controllo di robustezza (esponente su 3–30 Hz) da riportare in supplementare.")

# 7 fixed knee
q(7, "Fixed mode vs knee mode, e perché uno nel power e uno nel caos", "cosa vuol dire fixed mode e perché una entra qui e una entra in chaos?")
para("FOOOF modella la parte aperiodica dello spettro in due modi:")
bullet("**fixed**: log P = b − χ·log f, una retta in log-log. Un solo esponente χ per tutto il range.")
bullet("**knee**: log P = b − log(k + f^χ). Lo spettro è piatto alle basse frequenze e scende con pendenza χ sopra il "
       "ginocchio f_knee = k^(1/χ). χ descrive solo la parte sopra il ginocchio.")
img(A / "a07_fixed_knee.png", 13)
para("Nel codice: descriptive_analysis/spectral.py usa knee (asse power, descrizione più fedele dello spettro), "
     "edge_of_chaos/config_chaos.py usa fixed (APERIODIC_MODE = 'fixed'), che è la versione usata nella letteratura "
     "che lega la pendenza a E/I e criticità (Gao et al., 2017; Donoghue et al., 2020), dove serve un numero solo "
     "confrontabile tra soggetti. Se c'è un ginocchio, il fixed dà una pendenza 'media' più bassa (figura: 1.80 "
     "contro 2.2).")
verdict("avere lo stesso concetto in due assi con due definizioni è il punto più fragile, perché i due esponenti "
        "sono correlati e un revisore chiederà perché lo stesso spettro entra due volte. Opzioni: (a) tenere "
        "l'esponente solo nel power (knee) e toglierlo dal caos; (b) tenerlo solo nel caos (fixed) e lasciare nel "
        "power solo offset e picco alfa; (c) tenerli entrambi ma verificare con la matrice di correlazione (passo III) "
        "che non siano ridondanti. Io sceglierei (b): nel power restano le potenze di banda, l'esponente è "
        "l'indicatore 'di transizione' e sta meglio nel caos.")

# 8 1-40
q(8, "Perché 1–40 Hz per le valanghe e 1–45 Hz altrove", "perché qui torniamo a 1-40 se prima avevamo 1-45?")
para("L'unica ragione nel codice è la comparabilità con Maschke et al. (2024): in config_ips_avalan.py la banda "
     "broadband è (1, 40) con il commento 'come Maschke'. Non c'è un motivo fisiologico per la differenza di 5 Hz.")
verdict("giustificazione debole. Due scelte coerenti: (a) 1–45 Hz ovunque (stesso filtro Butterworth del resto), "
        "dichiarando che il confronto con Maschke è indiretto; (b) 1–40 Hz ovunque. Proposta: (a), più eventuale "
        "1–40 come analisi di robustezza per il confronto con Maschke. Modifica: BANDS in config_ips_avalan.py.")

# 9 bootstrap
q(9, "Intervallo di confidenza bootstrap per la soglia", "cosa vuol dire esattamente, cos'è il bootstrap e perché lo abbiamo implementato diversamente da altri?")
para("Il bootstrap stima l'incertezza ricampionando i dati che hai. Qui le unità indipendenti sono i soggetti:")
bullet("per ogni soggetto si calcola la densità delle ampiezze z-scored; la densità del gruppo è la media (A);")
bullet("si estraggono 12 soggetti su 12 //con reinserimento// (alcuni due volte, altri mai, B) e si ricalcola la media; "
       "si ripete 2000 volte;")
bullet("tra le 2000 curve, i percentili 2.5 e 97.5 in ogni punto danno la fascia di confidenza al 95% (C, azzurro);")
bullet("si fitta una gaussiana sulla curva media; la soglia è il primo punto oltre 1 SD dove la gaussiana esce dalla "
       "fascia per almeno 3 bin di fila (min_run = 3: con ~200 bin, il 5% cadrebbe fuori per caso).")
img(A / "a09_bootstrap_threshold.png")
para("Differenza con la letteratura: Shriki et al. (2013) e Maschke et al. (2024) scelgono la soglia dove la "
     "distribuzione si allontana dalla gaussiana, ma a occhio o con un criterio fisso sul rapporto dati/gaussiana. "
     "Il bootstrap rende 'si allontana' una regola statistica: la deviazione conta solo se supera la variabilità tra "
     "soggetti. Il principio è loro, la regola è nostra (e il paper lo dice).")

# 10 median x 5
q(10, "Che cosa vuol dire 'median × 5'", "cosa vuol dire questa frase?")
para("È l'ultimo paracadute per separare intervalli intra-valanga e pause (avalanche_criticality/iei.py, "
     "IEI_FALLBACK_FACTOR = 5). Ordine: (1) GMM a due gaussiane, accettata se Ashman's D ≥ 2; (2) se no, valle "
     "dell'istogramma smussato; (3) se non c'è una valle, soglia = mediana di tutti gli intervalli × 5. Poi, in tutti "
     "e tre i casi, Δt = media degli intervalli sotto la soglia.")
img(A / "a10_median5.png", 12)
verdict("il fattore 5 è arbitrario (nessuna fonte). Va bene come paracadute purché il tool segnali quando viene "
        "usato (il campo 'method' = 'fallback' c'è già) e il paper lo dichiari. In alternativa si può eliminare e, "
        "senza bimodalità, usare semplicemente l'IEI medio di Beggs e Plenz (metodo 1), che ha una fonte.")

# 11 Clauset bootstrap
q(11, "Bootstrap di Clauset per il p-value", "spiegamelo meglio, magari con un disegno")
para("Problema: la distanza D tra dati e power law non è mai zero; quanto deve essere grande per dire 'non è una power "
     "law'? Dipende da n e dal modello, quindi non c'è una tabella: la si costruisce simulando.")
bullet("1. Fit della power law ai dati e calcolo di D = massima distanza tra le due CDF.")
bullet("2. Dal modello fittato si generano tanti dataset finti, della stessa dimensione (100 nel codice, 1000–2500 "
       "consigliati). Sono veri dataset power law, ma con il loro rumore da campionamento.")
bullet("3. Su ognuno si rifà il fit e si misura D. Si ottiene la distribuzione di D 'sotto l'ipotesi power law'.")
bullet("4. p = frazione di dataset finti con D ≥ D dei dati veri. Se p ≥ 0.1, i dati non sono più lontani dal modello "
       "di quanto lo siano campioni veri di quel modello: la power law è plausibile (non dimostrata).")
img(A / "a11_clauset_bootstrap.png")
para("'Semiparametrico': i dataset finti usano il modello sopra x_min e i dati veri ricampionati sotto x_min. Con "
     "x_min = minimo (default del codice) la parte sotto x_min è vuota e il bootstrap è semplicemente parametrico.")

# 12 Vuong
q(12, "Test di Vuong", "spiegami questo Vuong")
para("Clauset dice se la power law è plausibile, non se è la migliore. Vuong (1989) confronta due modelli. Per ogni "
     "valanga si calcola la log-verosimiglianza sotto i due modelli e la differenza ℓ_PL − ℓ_exp: positiva se la "
     "power law spiega meglio quella valanga (A). Poi si guarda la media delle differenze rispetto alla loro "
     "variabilità: R = somma / (√n · SD). Se R è grande e positivo vince la power law, se grande e negativo vince "
     "l'altro, se |R| è piccolo (p alto) i dati non bastano a decidere.")
img(A / "a12_vuong.png")

# 13 nested
q(13, "Modelli annidati (nested)", "cos'è un nested model, fammi un disegno")
para("Un modello è annidato in un altro quando ne è un caso particolare, ottenuto fissando un parametro. La power law "
     "troncata x^(−τ)·e^(−λx) diventa una power law per λ = 0 e un'esponenziale per τ = 0. Log-normale e power law "
     "invece sono famiglie diverse: nessuna è un caso dell'altra.")
img(A / "a13_nested.png")
bullet("Annidati: il modello grande vince sempre un po' (ha un parametro in più). Si chiede se il miglioramento è più "
       "grande di quello atteso per caso: 2·Δℓ segue un χ² con 1 grado di libertà.")
bullet("Non annidati: non c'è un modello 'più grande', quindi si usa Vuong.")
para("Nel codice (compare_all_distributions): coppie annidate PL/TPL, exp/TPL, exp/stretched exp con χ²; tutte le "
     "altre con Vuong.")

# 14 chaos for kids
d.add_heading("14. Gli indici di caos spiegati semplici", 2)
para("//Domanda: spiegami ogni indice di caos come a un bambino di 10 anni, con un'immagine per ognuno (non per "
     "entropie e Katz).//", color=RGBColor(0x44, 0x72, 0xC4))
para("**Test 0-1 (K).** Immagina di camminare: a ogni passo il segnale ti dice quanto lungo è il passo, e intanto "
     "giri sempre dello stesso angolo. Se il segnale è regolare, i passi si compensano e giri in tondo dentro un "
     "recinto (K ≈ 0). Se è caotico, i passi non si compensano mai e ti allontani come un ubriaco (K ≈ 1). Limite: "
     "anche il rumore colorato fa allontanare, per questo il segnale va prima ripulito.")
img(A / "a14_01test.png")
para("**λmax e 'seconda criticità'.** Pensa a una classe: se tutti parlano un po' con tutti allo stesso modo, la "
     "classe è tranquilla. Se invece ci sono coppie che parlano tantissimo e altre per niente, basta poco perché un "
     "gruppetto si scaldi e trascini gli altri. λmax misura quanto sono diverse tra loro le 'conversazioni' "
     "(covarianze) tra i canali: più sono disperse, più la rete è vicina al punto in cui una piccola spinta cresce "
     "invece di spegnersi (λmax → 1). È 'seconda criticità' (Dahmen et al., 2019) perché non riguarda valanghe "
     "grandi dell'intera rete (quella è la prima, con σ = 1), ma l'eterogeneità delle interazioni: la rete può avere "
     "attività media tranquilla e comunque un modo 'quasi instabile'.")
img(A / "a14_lambdamax.png")
para("**Lempel-Ziv.** Trasformi il segnale in 0 e 1 e lo leggi da sinistra a destra, tagliandolo ogni volta che "
     "trovi un pezzo mai visto prima. Una filastrocca che si ripete si descrive con pochi pezzi; una sequenza a caso "
     "ne richiede tanti. Il numero di pezzi (normalizzato) è la complessità. LZ76 è semplicemente l'algoritmo del "
     "1976 di Lempel e Ziv (la versione '78' è quella usata per comprimere file).")
img(A / "a14_lz.png", 15)
para("**DFA.** Domanda: il segnale ha memoria? Sommi il segnale passo dopo passo (come un conto in banca), lo tagli "
     "in finestre e guardi quanto si allontana dalla sua tendenza in ogni finestra. Se non c'è memoria, raddoppiando "
     "la finestra la fluttuazione cresce poco (α = 0.5). Se c'è memoria lunga, un periodo 'alto' tende a essere "
     "seguito da altri alti e la fluttuazione cresce di più (0.5 < α < 1).")
img(PF / "fig13_dfa.png")
para("**fE/I.** Divido l'inviluppo in finestre e per ognuna misuro quanto è forte (ampiezza) e quanto è 'nervoso' "
     "(fluttuazione). Se quando il segnale è forte diventa anche più calmo, c'è un freno che interviene: "
     "inibizione (fE/I < 1). Se quando è forte diventa ancora più nervoso, l'acceleratore prevale: eccitazione "
     "(fE/I > 1).")
img(PF / "fig14_fei.png")
para("**Esponente aperiodico.** Lo spettro è come una discesa con qualche gobba. Le gobbe sono i ritmi (alfa, beta); "
     "la discesa sotto le gobbe è la parte aperiodica. L'esponente è quanto è ripida la discesa: più è ripida, meno "
     "potenza alle frequenze alte rispetto alle basse.")
img(PF / "fig15_aperiodic.png", 14)

# 15 circular shift
q(15, "Surrogati con shift circolare", "non ho capito questa ultima frase")
para("Per sapere quanto è alto R 'per caso' serve un riferimento con gli stessi segnali ma senza relazione di fase "
     "tra canali. Il codice (kuramoto.circular_shift_surrogate) prende ogni canale e lo fa ruotare in avanti di un "
     "ritardo casuale diverso per ogni canale: quello che esce dalla fine rientra all'inizio. Ogni canale resta "
     "identico a se stesso (stesso spettro, stessa ampiezza, stessi ritmi), ma il suo allineamento con gli altri è "
     "distrutto. R calcolato sui surrogati (20 volte) è il livello di riferimento; GS e metastabilità normalizzati "
     "sono il valore vero diviso per quello dei surrogati.")
img(A / "a15_circular_shift.png")

# 16 k-means states
q(16, "Gli '8 k-means states' nell'entropy production", "8 k-means states, cosa vuol dire?")
para("Per misurare l'irreversibilità serve contare quante volte si passa da uno stato A a uno stato B e quante da B "
     "ad A. Con un segnale continuo a 19 canali gli 'stati' possibili sono infiniti, quindi si raggruppano: in ogni "
     "istante il vettore dei 19 canali (z-scored) è un punto in uno spazio a 19 dimensioni; k-means divide la nuvola "
     "di punti in 8 gruppi (A, con 2 canali per poterlo disegnare). Ogni istante diventa il numero del suo gruppo e "
     "il segnale diventa una sequenza di stati (B). Poi si contano le transizioni i → j a 10 ms: se A→B è frequente "
     "quanto B→A, il processo è reversibile (EP = 0).")
img(A / "a16_kmeans_states.png")
verdict("8 è un valore fisso scelto da noi, senza una fonte che lo giustifichi. "
        "EP cresce con il numero di stati e con pochi dati, quindi il numero va tenuto uguale tra gruppi (già "
        "scritto) e si può aggiungere una verifica di robustezza con 4 e 16 stati.")

d.add_heading("Riferimenti citati qui", 2)
for r in ["Bender R, Lange S (2001) J Clin Epidemiol 54:343.", "Clauset A, Shalizi CR, Newman MEJ (2009) SIAM Rev 51:661.",
          "Dahmen D, et al. (2019) PNAS 116:13051.", "Donoghue T, et al. (2020) Nat Neurosci 23:1655.",
          "Gao R, Peterson EJ, Voytek B (2017) NeuroImage 158:70.", "Gerster M, et al. (2022) Neuroinformatics 20:991.",
          "Harris FJ (1978) Proc IEEE 66:51.", "Lynn CW, et al. (2021) PNAS 118:e2109889118.",
          "Maschke C, et al. (2024) Commun Biol 7:946.", "Shriki O, et al. (2013) J Neurosci 33:7079.",
          "Vuong QH (1989) Econometrica 57:307.", "Welch P (1967) IEEE Trans Audio Electroacoust 15:70."]:
    para(r)
d.save(OUT)
print("saved", OUT)
