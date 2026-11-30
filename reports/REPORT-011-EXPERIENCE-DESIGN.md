# REPORT-011 — Experience Design

**READY FOR REVIEW.** P02 e G-002 prima edizione 0.1.0, WP-011/P02-R1, su `development/v0.2.0`. La verifica interna riguarda questo candidato. L’adozione dipende dal giudizio indipendente e dall’atto competente.

## Stato iniziale e mandato

Working tree pulita al commit WP-010 `bd27e8f7eb042c34fa3ff625d14b8337f109a0a2`. Verificati 156 file nello ZIP revisionato, CRC, commento commit e SHA-256 `e081328b1b2fb83dc02de2a1abe76c903bad5fb2c3527928e6faa862de127515`. Voci adottate P01, standard PRD e G-001 corrispondenti ai blob registrati in DEC-066. Prima delle modifiche tutte le sei modalità di WP-010 hanno terminato con esito 0 su Windows, Python 3.14.6. Baseline stabile `v0.1.0` al commit `0373072a1fe3a911189e23bff93e6a60da3add40`. [Mandato](../work-packages/WP-011-EXPERIENCE-DESIGN.md) · [Decisioni](../DECISIONS.md)

## Decisioni e alternative

| Decisione | Scelta | Alternativa e conseguenza |
| --- | --- | --- |
| DEC-067 | Flow autorevole per gli effetti, DS per la resa. Coppia giudicata su PRD esatto, G-002 con giudizi RV/AP distinti | Usare un diagramma o mockup come unica specifica renderebbe poco tracciabili rientri, stati, condizioni e modifiche. Un gate usato come approvazione rinuncerebbe all’autorità richiesta |
| DEC-068 | Profili condizionali di canale, DS minimo non grafico, accessibilità e motion specificati durante la procedura | Prescrizioni grafiche universali o cataloghi obbligatori aumenterebbero lavoro senza coprire i rischi specifici di canale. La profondità resta adattabile |
| DEC-069 | Distinguere oggetto L08, baseline L27 e prova. Richiesta editoriale P01 separata | Riscrivere direttamente il riferimento adottato comprometterebbe la riproducibilità. La proposta di rettifica resta pendente |
| DEC-070 | Runner parametrico nella linea di sviluppo, preservazione dei sorgenti e delle prove storiche | Un ulteriore wrapper per ogni WP duplicherebbe la gestione dell’inventario e delle identità. Il runner tecnico può evolvere con mandati successivi |

## Implementazione e criteri

| Criterio di mandato | Riscontro |
| --- | --- |
| CA-01 | [P02](../protocols/P02-experience-design.md), [guida e checklist](../protocols/p02/GUIDA.md), [conformità PS V01–V16](evidence/WP-011-CONFORMITA.md) |
| CA-02 | [Glossario](../artifacts/experience/MODELLO-ESPERIENZA.md), [standard Flow](../artifacts/experience/STANDARD-FLOW.md) e [template Flow](../artifacts/experience/TEMPLATE-FLOW.md), [standard DS](../artifacts/experience/STANDARD-DESIGN-SYSTEM.md) e [template DS](../artifacts/experience/TEMPLATE-DESIGN-SYSTEM.md), [stati](../artifacts/experience/STATI-INTERAZIONI.md), [token](../artifacts/experience/TOKEN.md), [componenti](../artifacts/experience/COMPONENTI.md), [motion](../artifacts/experience/MOTION.md), [accessibilità e profili](../artifacts/experience/ACCESSIBILITA.md) |
| CA-03 | [G-002](../protocols/p02/G002-DESIGN-REVIEW.md), [template di registrazione](../protocols/p02/TEMPLATE-GR.md), [matrici e interfacce](../protocols/p02/INTEGRAZIONE.md), [riscontro e richiesta OBS-020](evidence/WP-011-OBS-020.md) |
| CA-04 | [Caso A](../artifacts/experience/examples/turni/ESECUZIONE.md), [caso B](../artifacts/experience/examples/ritiri/ESECUZIONE.md), [PRD simulato correttivo @3](../artifacts/experience/examples/ritiri/PRD-CORRETTO.md) |
| CA-05 | [51 scenari](evidence/WP-011-SCENARI.md), [esiti osservati](evidence/WP-011-ESITI.json), [mutazioni](evidence/WP-011-CONFORMITA.md#riscontri-delle-mutazioni-in-copie-temporanee), [comandi](../docs/VALIDAZIONE-WP-011.md) e [inventario](../development/MANIFEST-WP-011.json) |
| CA-06 | Registri, [stato e confine](../PROJECT-STATUS.md), commit candidato e pacchetto locale `SDP-0.2.0-WP-011-review.zip` |

## Verifiche e risultati

- P02. 12 sezioni PS, 8 clausole, 18 check G-002, 22 transizioni locali proiettate da LC. I 51 scenari hanno riprodotto l’atteso. Nel caso A G-002 ha prodotto AG07 con 16 check sostenuti e due esclusi. La chiusura E6 positiva mantiene cinque verifiche di prodotto pianificate. Nel caso B la baseline WP-010 @2 resta respinta. Solo la distinta adozione simulata @3 consente l’ingresso P02. Il candidato di design conserva un conflitto fra Flow e PRD. G-002 registra AG02, con 15 sostenuti, due negativi e uno escluso. Il PO annulla nella simulazione e RA conclude E6.
- Mutazioni. 18 difetti rilevati in 19 esecuzioni, due modi per il caso L08. OBS-020 è dimostrata con oggetti documentali fissati, dipendenza di piano L27, esiti documentali distinti e rifiuto di L08 indebito. La rettifica P01 rimane sottoposta a mandato separato.
- Sviluppo. 28 scenari WP-009 e 38 WP-010 riprodotti con 36 file storici verificati per digest. Sei identità operative risolte tra adottate e candidate, quattro prenotazioni conservate. Le 7 adozioni Foundation mantengono i blob approvati e le 3 adozioni WP-010 sono state risolte anche con Git.
- Foundation. 12 gruppi PASS nel clone, 11 nell’estrazione senza Git, con Storia Git esplicitamente NON_ESEGUITO nell’archivio. I validatori originari WP-009, WP-010 e Foundation sono stati rieseguiti dai rispettivi checkout storici. Inventario di 189 digest, 1.025 collegamenti interni di cui 148 ad ancore, 12 file Python verificati per sintassi 3.10 e libreria standard. [Riscontri](evidence/WP-011-CONFORMITA.md)

## Limiti, rischi e avanzamento

Verifiche eseguite su Windows con Python 3.14.6. La suite controlla sintassi compatibile con 3.10 e dipendenze in libreria standard. L’esecuzione su 3.10 e altre piattaforme richiede una prova propria. Gli esempi sono documentali e fittizi. Prototipi reali, usabilità sul campo, accessibilità effettiva, prestazioni e comportamento implementativo restano da verificare in condizioni autorizzate. La possibilità di un Approver umano in conflitto resta documentata da RM-009-01. In B la proposta incompatibile rimane circoscritta al caso illustrativo con esito negativo e rimedio descritti.

Avanzamento sui sei WP v0.2.0. Consegnati per revisione 3/6 (50%), revisione indipendente conclusa 2/6 (33,3%), approvati 2/6 (33,3%). Foundation 8/8 approvata e pubblicata. Il commit del candidato è conservato nel commento dello ZIP e il digest è comunicato nella consegna locale.
