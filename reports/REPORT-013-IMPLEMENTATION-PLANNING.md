# REPORT-013 — Implementation Planning

**READY FOR REVIEW.** P04 e G-004 0.1.0, WP-013/P04-R1, su `development/v0.2.0`. La verifica interna riguarda questo candidato. L’adozione dipende dal giudizio indipendente e dall’atto competente.

## Stato iniziale e mandato

Working tree pulita al commit WP-012 `33cecd499abb18c3c6dd2f845ad346001614070c`. Verificati 225 file nello ZIP revisionato, CRC, commento commit e SHA-256 `763a6aced1ab59c0239401cc2a9508cc660eeb38143b498a96f16cdead1643ea`. Le identità di P03, TRD Standard, Data Architecture Standard e G-003 coincidono con i blob registrati in DEC-076. Prima delle modifiche tutte le quattro modalità WP-012 hanno terminato con esito 0 su Windows, Python 3.14.6. I 224 digest, i 1.157 collegamenti interni e le 21 mutazioni WP-012 in 22 esecuzioni sono stati osservati nella nuova esecuzione. Foundation `v0.1.0` al commit `0373072a1fe3a911189e23bff93e6a60da3add40`. [Mandato](../work-packages/WP-013-IMPLEMENTATION-PLANNING.md) · [Decisioni](../DECISIONS.md)

## Decisioni e alternative

| Decisione | Scelta | Alternativa e conseguenza |
| --- | --- | --- |
| DEC-077 | DoR, DoD futura, approvazione del piano e autorità distinti. G-004 giudica il piano nel perimetro | Usare un unico stato confonderebbe prontezza, esito di una prova, adozione e titolo di lavoro |
| DEC-078 | Grafo, incrementi, stop vincolanti, perimetri autonomi e studi espliciti | Integrazione soltanto finale ritarderebbe la prova dei confini. Imporre a uno studio l’intera consegna confonderebbe le attività ammesse |
| DEC-079 | OBS-022 con comparazione dei contratti e delle fonti, richiesta e arresto. Inventario per WP-014 | Colmare campi nella fonte adottata cambierebbe identità e autorità. Il piano descrive risoluzione e conseguenza |
| DEC-080 | Runner parametrico esistente e regressione WP-012 nel validatore P04 | Un nuovo runner duplicherebbe la gestione degli atti e dell’inventario. I controlli locali restano reversibili |

## Implementazione e criteri

| Criterio di mandato | Riscontro |
| --- | --- |
| CA-01 | [P04](../protocols/P04-implementation-planning.md), [guida e checklist](../protocols/p04/GUIDA.md), [conformità PS V01–V16](evidence/WP-013-CONFORMITA.md) |
| CA-02 | [Glossario](../artifacts/planning/GLOSSARIO.md), [Implementation Plan Standard](../artifacts/planning/STANDARD-PLAN.md), [template Plan](../artifacts/planning/TEMPLATE-PLAN.md), [unità, dipendenze e decomposizione](../artifacts/planning/UNITA-DIPENDENZE.md), [DoR/DoD](../artifacts/planning/READY-DONE.md), [verifiche e integrazione](../artifacts/planning/VERIFICHE-INTEGRAZIONE.md), [Context Loading e dossier](../artifacts/planning/TEMPLATE-DOSSIER.md) |
| CA-03 | [G-004](../protocols/p04/G004-IMPLEMENTATION-READINESS-REVIEW.md), [template di registrazione](../protocols/p04/TEMPLATE-GR.md), [matrici](../protocols/p04/INTEGRAZIONE.md), [OBS-020–022](evidence/WP-013-OSSERVAZIONI.md) e [inventario preliminare WP-014](evidence/WP-014-INVENTARIO-PRELIMINARE.md) |
| CA-04 | [Dossier A](../artifacts/planning/examples/turni/ESECUZIONE.md), [dossier B](../artifacts/planning/examples/ritiri/ESECUZIONE.md), [baseline tecnica correttiva B](../artifacts/planning/examples/ritiri/ARCHITETTURA-CORRETTA.md) |
| CA-05 | [57 scenari](evidence/WP-013-SCENARI.md), [esiti osservati](evidence/WP-013-ESITI.json), [mutazioni](evidence/WP-013-CONFORMITA.md#riscontri-delle-mutazioni-in-copie-temporanee), [comandi](../docs/VALIDAZIONE-WP-013.md) e [inventario](../development/MANIFEST-WP-013.json) |
| CA-06 | Registri, [stato e confine](../PROJECT-STATUS.md), commit candidato e pacchetto locale `SDP-0.2.0-WP-013-review.zip` |

## Verifiche e risultati

- P04. 12 sezioni PS, 8 clausole, 24 check G-004, 22 transizioni LC proiettate. I 57 scenari riproducono l’atteso. Caso A AG07 con 24 sostenuti, E6 positivo sul piano. UNIT-PREP documentalmente pronta, la PoC è condizionata e le unità a valle della lacuna sono ferme. Nessuna unità è autorizzata. Caso B preserva il FAIL della coppia @2, supera l’ingresso con la distinta adozione simulata @3 e registra AG02 con 20 sostenuti e quattro negativi per il bypass del prerequisito empirico. E6 annullato con atto umano simulato.
- Mutazioni. 21 difetti rilevati in 22 esecuzioni, due modi di colorazione per L08 indebito. La prova OBS-022 confronta i riferimenti dei contratti e assegna stop. OBS-021 resta nelle condizioni temporali e nelle prove pianificate. La richiesta OBS-020 è pendente.
- Regressioni. 28 scenari WP-009, 38 WP-010, 51 WP-011 e 61 WP-012 riprodotti. Verificati per digest 97 file storici di questi WP. Le 11 fonti adottate in sviluppo sono state risolte anche con Git. Il registro controlla dieci identità tra adottate e candidate. Sono 387 gli scenari cumulativi contando, come nella consegna precedente, 152 scenari Foundation più 28, 38, 51, 61 e 57. Mutazioni ed esercizi integrati restano conteggi distinti.
- Foundation. 12 gruppi PASS nel clone, 11 nell’estrazione con Storia Git esplicitamente NON_ESEGUITO nell’archivio. I validatori originari WP-009–012 e Foundation sono stati rieseguiti dai rispettivi checkout storici. Inventario di 255 digest, 1.308 collegamenti interni di cui 156 ad ancore, 14 file Python verificati per sintassi 3.10 e libreria standard. [Riscontri](evidence/WP-013-CONFORMITA.md)

## Limiti, rischi e avanzamento

Verifiche eseguite su Windows con Python 3.14.6. Il controllo della sintassi Python 3.10 e della libreria standard riguarda i file del candidato. L’effettiva esecuzione su 3.10 e su altre piattaforme richiede prove proprie. I casi illustrativi non attestano qualità del futuro software, integrazioni operative, PoC, benchmark o riscontri di recupero. OBS-022 resta una richiesta alla fonte con condizioni per unità. RM-009-01 resta applicabile. Passi di validazione integrata, realizzazione o pubblicazione richiedono propri atti.

Su sei WP v0.2.0, consegnati per revisione 5/6 (83,3%), revisione indipendente conclusa 4/6 (66,7%), approvati 4/6 (66,7%). Foundation 8/8 approvata e pubblicata. Il commit candidato è conservato nel commento dello ZIP. Il digest è comunicato nella consegna locale.
