# Agenti esperti (Claude Code + Claude.ai)

Il "sapere" di ogni esperto sta in una **skill** (`.claude/skills/<nome>/`: istruzioni `SKILL.md`
+ bibliografia e profili in file accanto). Le skill sono lo stesso formato in Claude Code e in
Claude.ai, quindi si scrivono una volta sola. In Claude Code ogni skill ha anche un **subagente**
(`.claude/agents/<nome>.md`) che la carica e lavora in un contesto separato.

| esperto | skill | subagente (Claude Code) |
|---|---|---|
| criticità e oppositori | `criticality-literature` | `criticality-expert` |
| sistemi dinamici, dimensionalità, attrattori | `dynamical-systems-brain` | `dynsys-expert` |
| il tuo surrogato (stile testi e figure) | `my-style` | `my-surrogate` |
| epilessia come malattia dinamica (modelli, transizioni, VEP) | `epilepsy-dynamics` | `epilepsy-dynsys-expert` |
| EEG intracranico nell'epilessia (SEEG, HFO, CCEP, zona epilettogena) | `ieeg-epilepsy` | `ieeg-epilepsy-expert` |

## Claude Code
Già attivi in questo repository. Esempi:
- "usa criticality-expert: quali critiche si applicano al branching ratio su EEG?"
- "chiedi a dynsys-expert quale stima di dimensionalità ha senso con 19 canali EEG"
- "my-surrogate: scrivi la discussion dei risultati di edge_of_chaos nel mio stile"
- `/agents` mostra e modifica i subagenti. Le skill si attivano anche da sole quando la domanda
  corrisponde alla loro descrizione.

## Claude.ai (app e web)
1. `bash scripts/package_skills.sh` → `dist/skills/*.zip`
2. Claude.ai → Impostazioni → Capabilities → Skills → carica lo zip (serve la funzione
   "code execution" attiva).
3. In alternativa: un **Project** per esperto, con `SKILL.md` come istruzioni del progetto e i
   file `references/` (più i PDF dei paper chiave) come conoscenza del progetto.
Dopo ogni modifica alle skill, ricarica lo zip.

## Letteratura "completa"
Nessun modello conosce tutta la letteratura a memoria: le bibliografie qui sono un punto di
partenza da verificare. Gli agenti cercano con i connettori di letteratura del tuo account
(Undermind, PubMed, Consensus, Elicit) e propongono i paper verificati per
`references/reading-log.md`, che così cresce nel tempo. Per far leggere i full text, carica i PDF
in un workspace Undermind o nel Project di Claude.ai.

## Surrogato
Metti i tuoi testi in `skills/my-style/samples/papers/` e le tue figure in `samples/figures/`,
poi: "aggiorna il mio profilo di stile dai campioni". Correggi a mano `style-profile.md`
(le regole scritte da te finiscono con `(author)` e non vengono sovrascritte).
