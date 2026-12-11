# Istruzioni per Claude

## Artifact "Code Update Explained"

Esiste un artifact che spiega in italiano ogni file del repository:
https://claude.ai/artifact/8M2HBmKjDbWMJHoTqsHs4f

Ogni volta che in una sessione modifichi il codice (aggiungi, cambi, rinomini o elimini file),
prima di chiudere il lavoro aggiorna questo artifact:

1. Leggi la versione pubblicata con l'Artifact tool (`action: "read"`, `url` sopra) e parti da quella.
2. Aggiorna le schede dei file toccati (descrizione, funzioni, numero di righe); aggiungi le schede
   dei file nuovi nella cartella giusta e togli quelle dei file eliminati.
3. Aggiungi una riga in cima alla tabella "Registro degli aggiornamenti" con data, commit e
   una frase semplice su cosa è cambiato.
4. Aggiorna il footer (data, commit, numero di file e righe).
5. Ripubblica sullo stesso `url`. Il titolo resta "Code Update Explained", il testo resta in italiano,
   scritto per chi conosce la scienza ma non la programmazione.

## Esperti (subagenti in `.claude/agents/`)

- `criticality-expert`, `dynsys-expert`, `aya-expert`, `ppr-expert`, `epilepsy-dynsys-expert`, `ieeg-epilepsy-expert`, `project-expert`, `my-surrogate`.
- **Regola:** ogni volta che una domanda va a `dynsys-expert`, `aya-expert`, `ppr-expert`,
  `epilepsy-dynsys-expert`, `ieeg-epilepsy-expert` o `project-expert` e tocca dinamica cerebrale, stati o risultati, consulta in parallelo anche
  `criticality-expert` e integra la sua risposta (regime riverberante, modelli nulli, critiche).
- Prima di modificare il codice di analisi, chiedi a `project-expert` dove e come è calcolato l'indice.
- Testi per l'autrice: passa la bozza finale a `my-surrogate`.
