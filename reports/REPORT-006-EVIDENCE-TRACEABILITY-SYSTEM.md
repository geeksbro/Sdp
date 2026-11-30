# REPORT-006 — Evidence & Traceability System

**SDP 0.1.0 (Foundation)** · 30 novembre 2026 · **READY FOR REVIEW**

## Stato iniziale e adozione

All’avvio la radice Git coincideva con il repository indicato nel mandato. Il ramo era `main`, la working tree era pulita, il repository aveva zero remote e HEAD era `9316c4774b827bd235fef50406851e0b35d416a8`. Il Project Owner ha comunicato **REVIEW PASSED** e approvazione di WP-005, ha adottato il Quality Gate System 0.1.0, testo WP-005, e ha autorizzato WP-006. Il commit `bead3736bcc9dccf941a4a7659bdfabd136f6455` registra DEC-036 e il tree approvato `a12b131ebf83ccf9712fb1a4ed6f096c46f5423b`. Le fonti adottate sono identificate in DEC-019, DEC-026, DEC-031 e DEC-036. Le due verifiche originarie sono state eseguite all’avvio. [Mandato](../work-packages/WP-006-EVIDENCE-TRACEABILITY-SYSTEM.md) · [Decisioni](../DECISIONS.md) · [Stato](../PROJECT-STATUS.md)

## Fonti e scelte

| Fonte riesaminata | Vincolo o struttura riusata |
| --- | --- |
| [Istruzioni del repository](../AGENTS.md), [decisori e origini](../DECISIONS.md), [mandati](../work-packages/README.md), [WP-001](REPORT-001-REPOSITORY-INITIALIZATION.md) | Perimetro locale, decisioni separate, dipendenze e conservazione. |
| [Master Protocol](../MASTER-PROTOCOL.md), [WP-002](REPORT-002-MASTER-PROTOCOL.md), [WP-002-R1](REPORT-002-R1-MASTER-PROTOCOL-REVISION.md) | Tipi MP-06, atti e competenze MP-02, MP-05, MP-08, MP-09, MP-10. Versioni e giudizi seguono MP-07, MP-11 e MP-12. |
| [Protocol Standard](../protocols/PROTOCOL-STANDARD.md), [template operativo](../protocols/PROTOCOL-TEMPLATE.md), [guida](../protocols/COMPILAZIONE-E-VALIDAZIONE.md), [WP-003](REPORT-003-PROTOCOL-STANDARD.md), [WP-003-R1](REPORT-003-R1-PROTOCOL-STANDARD-REFINEMENT.md) | ID del criterio, prove, applicabilità, storico e atti di revisione. P90 e P91 forniscono dati e perimetri ripetibili. |
| [Lifecycle](../lifecycle/LIFECYCLE.md), [transizioni](../lifecycle/TRANSIZIONI.md), [invarianti](../lifecycle/INVARIANTI.md), [WP-004](REPORT-004-LIFECYCLE-STATE-MACHINE.md) | LC-02–LC-07 determinano fatti, quadro, variazioni, sospensioni e ripresa. ETS registra riferimenti e validità. |
| [Quality Gate](../quality/QUALITY-GATE-SYSTEM.md), [standard GR](../quality/STANDARD.md), [risultati](../quality/RESULTS.md), [matrice delle guardie](../quality/LIFECYCLE-INTEGRATION.md), [WP-005](REPORT-005-QUALITY-GATE-SYSTEM.md) | QG-01–QG-07 stabiliscono insieme applicabile, prova, aggregati, effetti e condizioni di deroga. G-901/G-902 forniscono un percorso ordinario e uno con copertura limitata. |

| Decisione | Scelta e alternativa valutata |
| --- | --- |
| DEC-037 · Identità e relazione unica | Un collegamento tipizzato si percorre in due versi. Il namespace, l’ID e la revisione risolvono la fonte senza replicarla. Mantenere due indici editabili o imporre una corrispondenza uno-a-uno avrebbe introdotto divergenze e oscurato prove condivise. |
| DEC-038 · Quadro fissato e storia | La decisione ha un riferimento in ingresso al quadro. La rettifica o l’invalidazione ha un proprio record. Un puntatore alla sola versione corrente avrebbe reso non ricostruibile il fondamento storico. |
| DEC-039 · Handoff e custodia | L’handoff trasferisce riferimenti stabili, restrizioni e operazioni assegnate. Un riassunto di chat avrebbe richiesto contesto e provider originali. Copiare indiscriminatamente i reperti avrebbe esposto dati e confuso le revisioni. |
| DEC-040 · Fixture strutturate e controllo locale | Markdown resta la fonte normativa. I due file JSON sono dati tecnici delle fixture e delle mutazioni, necessari per ripetere percorsi, casi negativi e handoff nello stesso formato su più piattaforme. Un database o runtime avrebbe richiesto persistenza, accessi e integrazioni fuori mandato. |
| DEC-041 · Portabilità e pubblicazione futura | I nuovi comandi e riferimenti si risolvono dalla radice o tramite custodia. La pubblicazione GitHub è una decisione futura nel perimetro WP-008. |

## Materiale consegnato

[Norma ETS](../evidence/EVIDENCE-TRACEABILITY-SYSTEM.md) · [Glossario](../evidence/GLOSSARY.md) · [Identificazione](../evidence/IDENTIFICATION.md) · [Catalogo delle prove](../evidence/EVIDENCE-CATALOG.md) · [Relazioni](../evidence/RELATIONS.md) · [Storia e impatto](../evidence/HISTORY-IMPACT.md) · [Decision Snapshot](../evidence/SNAPSHOTS.md) · [Integrazione](../evidence/INTEGRATION.md) · [Template e checklist](../evidence/TEMPLATES.md)

Il [dossier](../evidence/examples/DOSSIER.md) attraversa P90 e G-901 dalla fonte al riscontro e alla decisione. Il [caso di handoff](../evidence/examples/HANDOFF.md) combina tre GR, revisione, deroga, due cause e un passaggio ancora negato. I [dati dei due casi](../evidence/examples/FIXTURES.json) mantengono le identità di versione. I registri del progetto collegano mandato, adozione e stato della consegna.

## Matrice di tracciabilità normativa

| Fonte adottata | Applicazione nel sistema | Riscontro |
| --- | --- | --- |
| MP-02 e MP-10 | ETS-01, ETS-05, ETS-07. Autorità distinta da pretesa, verifica e handoff | S25, S29–S30 |
| MP-05 e MP-12 | ETS-03, ETS-05. Fondamento, versioni e distinzione fra fatti, conformità e decisione | S01–S05, S25–S27, S37 |
| MP-06 | ETS-02 e catalogo. Tipo, provenienza, esecuzione, atteso, osservato, metodo e accesso | S06, S09–S13, S28–S29, S39 |
| MP-07 e MP-11 | ETS-04 e analisi d’impatto. Storia fissata, esiti correnti e riuso dimostrato | S14–S21, S26, S34–S35 |
| MP-08 e MP-09 | ETS-04–ETS-05, L19/L20/L24/L25. Conservazione di rischio, atti, esito e cause | S20, S22–S24, S27, S30 |
| PS-06–PS-09 | Riferimenti a CA, EV, uscite, impedimenti, atti di revisione e storia | P90, P91, S01–S06, S22, S29 |
| LC-02–LC-04 e INV05–INV10 | Registro dei fatti e Snapshot con quadro e autorità identificati | S02, S25–S27, S33, S37 e tabella di integrazione |
| LC-05–LC-07, INV03/04/11/12/13 | Cambio, fermo, ripresa, atto finale e conservazione | S14–S24, S26, S30 |
| QG-01–QG-03 | Insieme applicabile, metodo, riscontri, GR e guardia collegata | G-901, G-902, S27, S31–S32, S38 |
| QG-04–QG-05 | Copertura circoscritta, validità e nuova valutazione | S16–S20, S23–S24 |
| QG-06–QG-07 | Profondità motivata e interfacce documentali senza replicare criteri o ruoli | Esempi, template, mappa evidenze per gate |

## Verifiche e portabilità

Dalla radice usare Python 3.10 o successivo. Su Windows i comandi qui sotto usano `python`. Su macOS usare `python3` con interprete disponibile. Ambiente verificato Windows e Python 3.14.6, libreria standard. La compatibilità macOS deriva dall’uso di percorsi relativi, UTF-8, dati deterministici e comandi portabili. È ancora da confermare con una prova su macOS.

| Controllo | Risultato osservato |
| --- | --- |
| `python evidence/checks/validate_model.py` | 27 relazioni, 29 transizioni coperte, 7 guardie QG, 8 template e 39 scenari concordi, inclusi i 30 richiesti. Due grafi coerenti e risultati ripetuti dai dati della consegna |
| Ripetizioni separate e ricezione | Dataset dossier 2 righe e 0 divergenze con exit 0. Dataset broken 1 divergenza con SHA-256 coerente ed exit 1 atteso. HF-001 ricostruito in un nuovo processo, con fase E3, I-ARC-04 aperto e TE17 riservata a RA in presenza delle sue guardie |
| Mutazioni negative | 12 alterazioni rilevate in copie temporanee, incluse collisione, riferimento assoluto, perdita del fondamento, incompatibilità dei tipi e autorità del ricevente |
| `python lifecycle/checks/validate_model.py` | Codice 0. 13 stati, 29 transizioni, 50 archi, 34 guardie, 13 invarianti, 30 scenari e 93 passi |
| `python quality/checks/validate_model.py` | Codice 0. 7 regole AG, 25 combinazioni, 16 coppie transizione–guardia, 15 categorie, 41 scenari e 53 controlli |

I [casi](evidence/WP-006-SCENARI.md) riportano dati, motivi, limiti e risultati attesi. Il [registro osservato](evidence/WP-006-RISCONTRI.md) riporta gli esiti effettivi, gli output di confronto e handoff, la checklist e le variazioni negative ripetibili. Il validatore controlla struttura delle fixture e conseguenze sulle premesse date. L’autenticità, la sufficienza dei riscontri reali, il giudizio d’impatto e le deleghe rimangono da accertare nei progetti.

**Pacchetto.** Generare con `git -c core.autocrlf=false archive --format=zip --output=SDP-0.1.0-WP-006-review.zip HEAD` dalla radice. Il commento ZIP identifica il commit. Confrontare inventario, CRC e byte con `git ls-tree -r --name-only <commit>` e `git show <commit>:<percorso>`. Dopo l’estrazione ripetere i tre comandi precedenti. Risolvere i riferimenti dal file di origine, confrontando le ancore con i titoli e mantenendo percorsi portabili. La pubblicazione è regolata da DEC-041.

| Controllo del pacchetto | Risultato osservato |
| --- | --- |
| Integrità ed estrazione | 70 file, di cui 65 Markdown, 3 Python e 2 JSON. Inventario, CRC e contenuti corrispondenti alla copia Git |
| Collegamenti interni | 431 riferimenti risolti dall’estrazione, di cui 56 con ancora |
| Verifiche dalla copia estratta | I validatori WP-004, WP-005 e WP-006 hanno restituito codice 0 |
| Preservazione | Quattro fonti adottate con identità Git invariata. Rapporti e mandati storici identici. SHA-256 e CRC dei sei ZIP precedenti verificati |

## Accettazione, limiti e stato finale

| Criterio | Evidenza |
| --- | --- |
| Identità, sistema e relazione verificabili | ETS-01–ETS-03, 27 relazioni tipizzate, S01–S10, S33–S39 |
| Provenienza e ripetibilità | Catalogo MP-06 e registri canonici. S11–S13 e S28–S29 distinguono log, hash, correttezza, accesso e test eseguito |
| Storia, impatto e validità | S14–S24. Il retest, la rettifica o la copertura hanno record distinti, senza perdita del risultato originale |
| Decision Snapshot e integrazione | 29 transizioni, tutte le 7 guardie QG, S25–S27, S31–S32 e S38. I tre GR di ARC hanno funzioni distinte |
| Continuità tra agenti | HF-001 ricostruito da un nuovo processo sui file. Condizioni di TE17 e autorità identificate |
| Scenari, regressioni e preservazione | 39 scenari, mutazioni negative, validatori precedenti rieseguiti e identità delle quattro fonti adottate |
| Coerenza e revisione | I riscontri non mostrano divergenze residue nel perimetro verificato. Il risultato è consegnato per revisione indipendente |

Il modello rimane documentale. L’archiviazione, il controllo degli accessi, l’accertamento di identità, l’ordine di atti concorrenti e le transizioni effettive dipendono da strumenti e responsabilità configurati. Restano rischi di riferimenti incompleti, prove non consultabili o provenienza attribuita erroneamente. La ripetizione su un nuovo Mac e l’eventuale pubblicazione GitHub sono verifiche future. Il materiale pregresso conserva i riferimenti storici ai luoghi di esecuzione.

Avanzamento calcolato per conteggio non ponderato degli otto Work Package, con le revisioni nel pacchetto originario. **Implementazione 6/8 (75%)**, **revisione conclusa 5/8 (62,5%)**, **approvazione 5/8 (62,5%)**. WP-006 è READY FOR REVIEW. L’approvazione e l’adozione spettano al Project Owner. WP-007 richiede un mandato distinto.
