# Regole per Claude in questo repository

Valgono per ogni domanda, risposta, figura, numero o testo (paper, documenti di risposte, report).

## Verifica contro il codice

1. **Usa le funzioni del repo, non una tua versione.** Ogni figura o numero che descrive cosa fa la
   pipeline deve chiamare le funzioni e leggere i config del repository (es. `bandpass_filter` di
   `synchrony_criticality/phase.py`, `band_filter` di `photosensitive/MAIN_IPS_AVALAN.py`,
   `config_*.py`). Non riscrivere un metodo "equivalente" e non andare a memoria.
2. **Controlla con dati di cui si conosce la risposta** prima di consegnare: sinusoidi per i filtri,
   rumore con esponente noto per DFA e aperiodico, power law sintetica per Clauset, ecc. Se il valore
   misurato non coincide con quello mostrato, la figura o il testo sono sbagliati: correggi prima di
   rispondere.
3. **Indica la fonte di ogni numero** (file e riga, o funzione + parametri). Se non puoi indicarla,
   scrivi esplicitamente che è una stima.
4. **Esegui i test** quando tocchi filtri, figure o testi che citano numeri del codice:
   `python3 -m pytest -q docs/methodology_paper/test_paper_filters.py` (e i test del modulo
   interessato, es. `pytest synchrony_criticality/`). Se un test fallisce, dillo con l'output.
   Quando aggiungi una figura "come nel codice" per un altro metodo, aggiungi anche un test simile.

Nella risposta, dichiara in breve quale verifica hai fatto (o perché non è stata possibile).
Se qualcosa non è verificabile (es. la frequenza di campionamento vera dei dati), dillo.

## Dati
Non pubblicare nel repo materiale con dati di pazienti (screenshot, ID, registrazioni).
