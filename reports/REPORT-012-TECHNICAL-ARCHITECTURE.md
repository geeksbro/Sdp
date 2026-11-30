# REPORT-012 — Technical Architecture

**READY FOR REVIEW.** P03 e G-003 0.1.0, WP-012/P03-R1, su `development/v0.2.0`. La verifica interna riguarda questo candidato. L’adozione dipende dal giudizio indipendente e dall’atto competente.

## Stato iniziale e mandato

Working tree pulita al commit WP-011 `2ba92517a9a638ce0ca57715bf7e3b1e70c022fd`. Verificati 190 file nello ZIP revisionato, CRC, commento commit e SHA-256 `1ce8dc8428050b1695b7202f958fe2411a9bb9537ab1216fb72dd8e152d4b715`. Le identità di P02, Flow Standard, Design System Standard e G-002 coincidono con i blob registrati in DEC-071. Prima delle modifiche tutte le quattro modalità WP-011 hanno terminato con esito 0 su Windows, Python 3.14.6. I 189 digest, i 1.025 collegamenti interni e le 18 mutazioni WP-011 in 19 esecuzioni sono stati osservati nella nuova esecuzione. Foundation `v0.1.0` al commit `0373072a1fe3a911189e23bff93e6a60da3add40`. [Mandato](../work-packages/WP-012-TECHNICAL-ARCHITECTURE.md) · [Decisioni](../DECISIONS.md)

## Decisioni e alternative

| Decisione | Scelta | Alternativa e conseguenza |
| --- | --- | --- |
| DEC-072 | TRD titolare di meccanismi, componenti e decisioni. Data Architecture titolare di semantica, invarianti e ciclo di vita. Una sola identità ETS per ADR | Duplicare invarianti o decisioni renderebbe ambiguo l’aggiornamento. Il gate documentale lascia intatti giudizi RV/AP e autorizzazioni successive |
| DEC-073 | Studio preliminare esplicito, con materiale attribuito e separato dal giudizio ordinario. Riesame prima del riuso | Richiedere sempre la conclusione P02 bloccherebbe analisi circoscritte autorizzate. Promuovere lo studio a esito tecnico darebbe credito a premesse ancora aperte |
| DEC-074 | Semantica temporale in cinque parti per OBS-021. Distinzione L08/L27 e richiesta OBS-020 conservate | Correggere il Flow o la matrice P01 adottati direttamente altererebbe le versioni storiche. Il riscontro P03 offre una base per WP-014 |
| DEC-075 | Runner parametrico esistente e regressione WP-011 nel validatore P03, con registri e strumenti storici intatti | Un secondo runner di sviluppo duplicherebbe la gestione degli atti e dell’inventario. I controlli locali restano reversibili |

## Implementazione e criteri

| Criterio di mandato | Riscontro |
| --- | --- |
| CA-01 | [P03](../protocols/P03-technical-architecture.md), [guida e checklist](../protocols/p03/GUIDA.md), [conformità PS V01–V16](evidence/WP-012-CONFORMITA.md) |
| CA-02 | [Glossario](../artifacts/architecture/GLOSSARIO.md), [TRD](../artifacts/architecture/STANDARD-TRD.md) e [template](../artifacts/architecture/TEMPLATE-TRD.md), [Data Architecture](../artifacts/architecture/STANDARD-DATA.md) e [template](../artifacts/architecture/TEMPLATE-DATA.md), [ADR](../artifacts/architecture/TEMPLATE-ADR.md), [decomposizione](../artifacts/architecture/DECOMPOSIZIONE.md), [contratti](../artifacts/architecture/CONTRATTI.md), [entità e invarianti](../artifacts/architecture/ENTITA-INVARIANTI.md), [persistenza e migrazioni](../artifacts/architecture/PERSISTENZA-MIGRAZIONI.md), [sicurezza](../artifacts/architecture/SICUREZZA.md) e [fattibilità](../artifacts/architecture/FATTIBILITA.md) |
| CA-03 | [G-003](../protocols/p03/G003-ARCHITECTURE-REVIEW.md), [template di registrazione](../protocols/p03/TEMPLATE-GR.md), [matrici e interfaccia P04](../protocols/p03/INTEGRAZIONE.md), [OBS-020 e OBS-021](evidence/WP-012-OSSERVAZIONI.md) |
| CA-04 | [Dossier A](../artifacts/architecture/examples/turni/ESECUZIONE.md), [dossier B](../artifacts/architecture/examples/ritiri/ESECUZIONE.md), [baseline di esperienza B corretta](../artifacts/architecture/examples/ritiri/EXPERIENCE-CORRETTA.md). Nei due casi CHANGE-A-T01 è solo tecnico e CHANGE-B-P01 passa dalla fonte PRD |
| CA-05 | [61 scenari](evidence/WP-012-SCENARI.md), [esiti osservati](evidence/WP-012-ESITI.json), [mutazioni](evidence/WP-012-CONFORMITA.md#riscontri-delle-mutazioni-in-copie-temporanee), [comandi](../docs/VALIDAZIONE-WP-012.md) e [inventario](../development/MANIFEST-WP-012.json) |
| CA-06 | Registri, [stato e confine](../PROJECT-STATUS.md), commit candidato e pacchetto locale `SDP-0.2.0-WP-012-review.zip` |

## Verifiche e risultati

- P03. 12 sezioni PS, 8 clausole, 22 check G-003, 22 transizioni LC proiettate. I 61 scenari riproducono l’atteso. Caso A AG07 con 20 sostenuti e due esclusi, E6 positivo con verifiche software, PoC e benchmark pendenti. Caso B preserva il FAIL della coppia @2, supera l’ingresso con la distinta adozione illustrativa @3, registra AG02 con 18 sostenuti e quattro negativi e conclude E6 annullato per atto umano simulato. Il difetto riguarda un ritento che può duplicare l’impegno esterno.
- Mutazioni. 21 difetti rilevati in 22 esecuzioni. Il caso L08 indebito è stato ripetuto in due modalità di colorazione. Quattro scenari OBS-021 distinguono vuoto pertinente, risposta tardiva, riposo e lettura fallita. La richiesta OBS-020 rimane pendente.
- Regressioni. 28 scenari WP-009, 38 WP-010 e 51 WP-011 riprodotti. Verificati per digest 66 file storici di questi WP. Le 7 fonti adottate in sviluppo sono state risolte anche con Git. Il registro controlla otto identità operative tra adottate e candidate e due riserve. Sono 330 gli scenari cumulativi contando, come nella consegna precedente, 152 scenari Foundation più 28, 38, 51 e 61. Mutazioni ed esercizi integrati restano conteggi distinti.
- Foundation. 12 gruppi PASS nel clone, 11 nell’estrazione, con Storia Git esplicitamente NON_ESEGUITO nell’archivio. I validatori originari WP-009/010/011 e Foundation sono stati rieseguiti dai rispettivi checkout storici. Inventario di 224 digest, 1.157 collegamenti interni di cui 151 ad ancore, 13 file Python verificati per sintassi 3.10 e libreria standard. [Riscontri](evidence/WP-012-CONFORMITA.md)

## Limiti, rischi e avanzamento

Verifiche eseguite su Windows con Python 3.14.6. Il controllo della sintassi Python 3.10 e della libreria standard riguarda i file del candidato. L’effettiva esecuzione su 3.10 e su altre piattaforme richiede prove proprie. I casi illustrativi non attestano fattibilità operativa su iOS o presso vettori, sicurezza effettiva, migrazioni, ripristini o prestazioni del prodotto. I prerequisiti empirici e i rischi residui sono riportati nelle coppie e nel loro registro. RM-009-01 resta applicabile. Una modifica normativa, P04 o un mandato di realizzazione richiedono propri atti.

Su sei WP v0.2.0, consegnati per revisione 4/6 (66,7%), revisione indipendente conclusa 3/6 (50%), approvati 3/6 (50%). Foundation 8/8 approvata e pubblicata. Il commit candidato è conservato nel commento dello ZIP. Il digest è comunicato nella consegna locale.
