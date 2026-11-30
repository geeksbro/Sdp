# Caso B · Ritiri coordinati

Esempio fittizio con operatore, autista e revisore dei dati. Esistono un portale e un’app operativa, un’integrazione con un vettore, stati asincroni e persistenza di richieste e manifesti. Le interfacce ed esecuzioni sono illustrative. [Fixture strutturale](FIXTURES.json)

## Disposizione e fonti

Ogni riga identifica un documento distinto nel repository immaginario del prodotto. Gli indirizzi sono concettuali. L’indice del progetto risolve revisioni, custode e atti. Allegati sulle migrazioni e contratti del vettore potrebbero avere accessi distinti e riferimenti a versioni.

| Tipo e fonte concettuale | Contenuto indicativo nel namespace `ritiri-fixture` |
| --- | --- |
| Vision · `vision.md`, `ART-001@1` | Obiettivi 1 e 2. Coordinare le richieste dei ritiri fra ruoli e tracciare i passaggi verificabili |
| PRD · `prd.md`, `ART-002@1` | `REQ-001@1` rende visibile la conferma entro 30 s nel contesto fittizio. `REQ-002@1` rende osservabile l’eccezione e il recupero. Criteri separati e fonti P00 |
| Flow · `flow.md`, `ART-003@1` | `BEH-01` inoltra richieste e presenta uno stato tempestivo. `BEH-02` tratta il rifiuto con recupero controllato. `VIEW-01` rende visibile lo stato per il ruolo pertinente |
| DS · `design-system.md`, `ART-004@1` | `CMP-01` con varianti di stato e indicazione accessibile. Il Flow ne cita l’uso in entrambe le risposte |
| TRD · `trd.md`, `ART-005@1` | `DC-001` descrive una consegna asincrona con budget di 25 s e integrazione vettore. Il contratto resta conciliato con l’obiettivo PRD di 30 s nel caso |
| Data · `data-architecture.md`, `ART-006@1` | `ENT-01` preserva identità e integrità del manifesto. Il responsabile manifesti regola retention, audit e mapping di migrazione nell’esercizio |
| Plan · `implementation-plan.md`, `ART-007@1` | `UNIT-01` pianifica contratto, dati e prova integrata. Dipendenze multiple risolvono le versioni pertinenti. Le operazioni simulate hanno mandato limitato a definizione e handoff |

## Traccia e cambio

Le fonti `SRC-001@1` e `SRC-002@1` risolvono obiettivi della Vision. L01/L02 collegano requisiti e criteri distinti. Il primo comportamento risponde a due requisiti. La prova d’esempio e il quadro che fonda la decisione tecnica collegano le versioni pertinenti via L07–L15. Il componente condiviso può apparire in stati diversi. Le proiezioni del piano e del TRD citano le fonti autorevoli e mantengono la propria responsabilità.

Quando cambia l’identità del manifesto, il piano e le verifiche che lo usano diventano candidati al riesame. L’IE identifica se l’effetto raggiunge l’interfaccia vettore e gli stati di recupero, poi confronta prova e versioni. La Data Architecture conserva l’autorità sul modello. Se il vettore permette risposta solo dopo 120 s, il TRD apre una proposta di variazione della soglia PRD o dell’esperienza in attesa. La soglia corrente resta quella adottata finché il soggetto competente decide. Un Flow che cambia il recupero attiva verifiche su DS, TRD e, per effetti indiretti, Data e piano. Le premesse attive e quelle in attesa sono fissate in Baseline e Snapshot distinti.

Per l’handoff l’uscente trasferisce Baseline `ART-100@1`, `SNAP-001`, mandato fittizio `MAN-001@1`, le versioni e il fatto che le operazioni sono limitate a definizione e handoff. Un ricevente indipendente dal contesto conversazionale accerta ruolo, mandato e condizioni dai riferimenti. Il caso complesso mantiene documenti separati a causa di custodia e frequenza degli aggiornamenti.
