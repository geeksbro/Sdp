# WP-014 — Integrated Validation & Release Readiness

**READY FOR REVIEW** · SDP v0.2.0 — Product & Engineering Definition. Il candidato è consegnato per revisione indipendente e decisione del Project Owner. La versione stabile pubblicata è v0.1.0 Foundation. Il lavoro adotta le tre fonti WP-013 nella baseline di sviluppo secondo DEC-081. [Mandato](../work-packages/WP-014-INTEGRATED-VALIDATION.md) · [Decisioni](../DECISIONS.md) · [Manifest](../release/MANIFEST-v0.2.0.json)

## Risultati per criterio

| Criterio del mandato | Riscontro e risultato |
| --- | --- |
| Baseline ricostruibile e identità esatte | Ricostruiti 14 WP e revisioni correttive, 7 identità Foundation, Product Context e 14 fonti di sviluppo. Identità e byte WP-013 verificati su ZIP e Git, precedenti conservati. [Ricostruzione](evidence/WP-014-BASELINE.md) |
| Coerenza P00–P04, Quality Gate, Lifecycle ed ETS | Percorsi e guardie esercitati su basi esatte. Matrice di compatibilità e invarianti, differenze di applicabilità e dipendenze documentate. [Audit](evidence/WP-014-AUDIT-NORMATIVO.md) · [Invarianti](evidence/WP-014-INVARIANTI.md) |
| Integrazione dei sei artefatti e Product Vision | Titolarità, standard, template, ingressi/uscite, versioni, giudizi e impatti verificati. Il delta dei turni modifica sei versioni, seleziona le prove pertinenti e conserva un riuso puntuale motivato. [Matrice](../docs/ARTEFATTI-v0.2.0.md) · [Delta A4](evidence/wp014/TURNI-R4.md) |
| Cinque esercitazioni End-to-End | Percorso positivo condizionato dei turni, modifica a monte, ritiri con e senza bypass, processo di handoff e arresto senza titolo. Ricevente Codex distinto ha identificato un ID incoerente; seconda ricezione verifica il rimedio. [Esercizi](evidence/wp014/WP-014-E2E.md) · [Ricezione](evidence/wp014/HANDOFF-RISCONTRO.md) |
| Nuovo caso fittizio | Filtri parte da una domanda incompleta. Sette artefatti logici in un fascicolo contenuto, con cinque giudizi simulati e 93 controlli documentali registrati, incluse le esclusioni motivate. [Definizione](evidence/wp014/FILTRI-DEFINIZIONE.md) · [Esecuzione](evidence/wp014/FILTRI-ESECUZIONE.md) · [Controlli](evidence/wp014/FILTRI-CONTROLLI.md) |
| Almeno 40 prove avversariali | Tutti i 40 difetti mirati rilevati nella simulazione con precondizioni, diagnostica e conseguenze. [Registro](evidence/WP-014-AVVERSARIALI.md) · [Esiti riproducibili](evidence/WP-014-ESITI.json) |
| Disposizione OBS-020–022 | CR-SDP-020 candidata e separata. Provati sei rami temporali. Confrontati dieci contratti con Data, revisioni A3/B4 e prerequisiti empirici conservati. [Osservazioni](evidence/WP-014-OSSERVAZIONI.md) |
| RM-009-01, Context Loading e proporzionalità | Esercitati diversi contributi del PO, tre profili di complessità e ricezione circoscritta; volume misurato e attribuito ai file aperti. Se l’unico umano è in conflitto con un giudizio inseparabile occorre un Approver umano idoneo. [Uso e contesto](evidence/WP-014-USO-E-CONTESTO.md) |
| Suite riproducibile, regressioni, mutazioni e integrità | 387 scenari cumulativi storici concordi, 89 difetti storici rilevati in 93 esecuzioni per interprete. Nuovi modelli ed esiti confrontati. [Suite](../docs/VALIDAZIONE-v0.2.0-CANDIDATO.md) · [Regressione](evidence/WP-014-REGRESSIONE.md) |
| Portabilità, sicurezza e trasferimento | Esecuzione Windows con 3.10.20 e 3.14.6, ZIP e clone, audit mirato compatibile con la sola destinazione privata verificata. Matrice CI predisposta e non eseguita. [Portabilità](evidence/WP-014-PORTABILITA.md) · [Sicurezza](evidence/WP-014-SICUREZZA.md) |
| Documentazione e candidato per decisione | [Quick Start](../docs/QUICK-START.md), [Claude e Codex](../docs/AGENTI.md), [MacBook](../docs/MACBOOK.md), [integrazione](../docs/INTEGRAZIONE.md), [note](../release/NOTES-v0.2.0.md) e [roadmap successiva](../docs/ROADMAP-DOPO-v0.2.0.md). Candidato locale e pacchetto `SDP-0.2.0-WP-014-review.zip`. |
| Limiti espliciti e assenza di blocchi nella consegna | Le condizioni operative P-COMMIT-A, P-VECTOR e P-F-COMMIT rimangono aperte nei casi. Impediscono lavoro dipendente nei casi; non sono necessarie a giudicare il metodo documentato. Le piattaforme remote e l’applicazione a un prodotto reale richiedono riscontri propri. |

## Scelte, alternative e rischi residui

DEC-082 usa proiezioni sulla stessa QG/LC/ETS e fonti documentali esplicite: rieseguire soltanto i test separati avrebbe lasciato fuori propagazione, oggetto e autorità attraverso le interfacce. DEC-083 conserva le fonti e rende i cambi ai casi rintracciabili con atti simulati. La correzione di testo P01 ha identità distinta e attende un eventuale mandato. DEC-084 lascia invariati i runner storici e prepara una CI manuale con due versioni per piattaforma. DEC-085 consolida il caso personale e attribuisce i costi senza conteggi di token o risparmi stimati.

La verifica usa una proiezione eseguibile su casi finiti. Le ispezioni semanticamente pertinenti sono nel fascicolo. Le scelte, revisioni e approvazioni dei prodotti fittizi non sono atti reali, e il caso originale è stato redatto e ispezionato dall’autore. Il ricevente distinto aggiunge evidenza di leggibilità e arresto. Servono ancora prove operative, uso autonomo di altri modelli e una revisione umana indipendente del candidato. La [misurazione futura](evidence/WP-014-PIANO-EFFICACIA.md) definisce confronto a coppie e metriche, senza risultati inventati o pretese di riduzione di bug.

## Avanzamento e confine

Foundation 8/8 Work Package approvati e pubblicati (100%). Linea v0.2.0 6/6 consegnati per revisione (100%), 5/6 verificati indipendentemente e approvati dal Project Owner (83,3%). Il sopravvenire di un difetto bloccante in revisione riapre il perimetro pertinente. Revisione WP-014, approvazione della v0.2.0, matrice remota e mandato di pubblicazione sono distinti; `main`, tag Foundation e destinazione remota restano invariati. [Stato](../PROJECT-STATUS.md)
