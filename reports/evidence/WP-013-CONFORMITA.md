# Conformità documentale e mutazioni WP-013

Verifica di implementazione IE secondo PS-09 sul candidato P04/G-004 0.1.0 WP-013/P04-R1 e Implementation Plan. [Protocol Standard](../../protocols/PROTOCOL-STANDARD.md) · [Checklist V01–V16](../../protocols/COMPILAZIONE-E-VALIDAZIONE.md) · [P04](../../protocols/P04-implementation-planning.md)

| Controllo | Metodo e atteso | Osservato | Limite |
| --- | --- | --- | --- |
| V01 | Confronta sezioni e campi del template | 12 titoli canonici, O e C motivati. Conforme | Struttura e ispezione |
| V02 | Risolvi ID, titolarità, edizione e stato | 0.1.0 WP-013/P04-R1, DEC-076, attivazione pendente. Conforme | Efficacia subordinata all’atto |
| V03 | Verifica stabilità ID e forma delle condotte | P04.1–.8 con soggetti e condizioni. Conforme | Riesame IE |
| V04 | Controlla storico e classificazione | Prima edizione con data, clausole e mandato. Conforme | Migrazione normativa inattiva |
| V05 | Verifica obiettivo, soggetti e condizioni | P04 governa il piano, autorità e limiti. Percorsi espliciti. Conforme | Esempi circoscritti |
| V06 | Ispeziona dipendenze e ingresso | Vision e sei artefatti secondo applicabilità, adozioni e compatibilità. S01–06 e S51. Conforme | Atti simulati |
| V07 | Confronta identità, O/C/F e riscontri | IN-01–06 e ING-01–03 risolti. Conforme | Continuità condizionale |
| V08 | Attribuisci ruoli e autorità | AV, RA, IE, RV, AP, RI, PO e fonte d’assegnazione. Conforme | Idoneità reale da verificare |
| V09 | Percorri ordinario e alternative | E6 positivo A, E0 negato su B storico, E2 e annullamento su @3. Studio ricondotto al titolo. Conforme | LC simulato |
| V10 | Ispeziona output, custodia, versioni e condizioni | OUT-01–06 per Plan, GR, atti, continuità, studio e dossier. Conforme | Dossier illustrativi |
| V11 | Verifica condizioni, decisioni e autorità di conclusione | CA-01–08, guardie e percorsi esercitati. Conforme | Atti fittizi |
| V12 | Traccia atteso e riscontro per criterio | 24 CHK con applicabilità, metodo, atteso, evidenza e oggetto. Conforme | Pretesa documentale |
| V13 | Percorri clausole e prove | EV-01–06, matrice e catene ETS, L08/L27 distinti. Conforme | Nessun collaudo effettivo |
| V14 | Verifica cause e ripresa | TI01–04 e TE17 proiettate. Inderogabilità e rimedi delimitati. Conforme | Fermo in B |
| V15 | Separa giudizio di edizione da applicazione | Esito IE per revisione futura PO, indipendenza, approvazione e titolo distinti. Conforme | Revisione indipendente WP-013 pendente |
| V16 | Risolvi fonti vigenti e compatibilità | Baseline Foundation, WP-009–012, matrici LC/QG/ETS. Nessun contrasto bloccante nel riesame IE | Giudizio indipendente pendente |

## Riscontri delle mutazioni in copie temporanee

Ogni difetto è introdotto singolarmente dopo una prova della copia pulita. Su Windows e Python 3.14.6 sono state rilevate tutte le 21 mutazioni in 22 esecuzioni. Il caso M16 è stato ripetuto con colore richiesto e disattivato. Per ogni prova il subprocesso ha emesso codice nonzero e diagnostica corrispondente.

| ID | Difetto introdotto | Diagnostica osservata |
| --- | --- | --- |
| M01 | Modifica del titolo canonico | SEZIONI_PS |
| M02 | Campo di fonti normative sostituito | METADATI_PS |
| M03 | CHK duplicato | INSIEME_CHK |
| M04 | Guardia FAV rimossa | PROIEZIONE_LIFECYCLE |
| M05 | Identità di protocollo estranea al mandato | IDENTITA_NON_AUTORIZZATA |
| M06 | Definizione G-004 duplicata | IDENTITA_DUPLICATA |
| M07 | Candidato promosso da un campo senza atto | STATO_IDENTITA_NON_AUTORIZZATO |
| M08 | Deliverable rimosso | DELIVERABLE_NON_IDENTIFICATO |
| M09 | DoD rimossa | CRITERIO_COMPLETAMENTO_MANCANTE |
| M10 | Ciclo fra unità | DIPENDENZA_CICLICA |
| M11 | Ordine invertito | ORDINE_INCOMPATIBILE |
| M12 | Parallelo con scritture incompatibili | PARALLELISMO_INCOMPATIBILE |
| M13 | Arresto della lacuna in CTR-READ scollegato | LACUNA_DATI_SENZA_STOP |
| M14 | Regressione su invariante omessa | REGRESSIONE_NON_CONSIDERATA |
| M15 | Stima priva di base | STIMA_ARBITRARIA |
| M16 | L27 di piano sostituita da L08 | PIANO_L08_O_ESITO_INDEBITO |
| M17 | Esito G-004 difforme dall’aggregazione | AGGREGATO_DIVERGENTE |
| M18 | FAIL storico di B sovrascritto | STORICO_G003_B_ALTERATO |
| M19 | Piano Markdown discordante dalla fixture | PLAN_E_FIXTURE_DIVERGENTI |
| M20 | Ricevuta di handoff rimossa | HANDOFF_NON_RISOLTO |
| M21 | Evidenza riferita alla versione sbagliata | PROVA_FUORI_VERSIONE |

[Comandi](../../docs/VALIDAZIONE-WP-013.md) · [Scenari](WP-013-SCENARI.md) · [Osservazioni](WP-013-OSSERVAZIONI.md)
