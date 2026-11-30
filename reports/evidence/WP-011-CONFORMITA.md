# Conformità documentale e mutazioni WP-011

Verifica di implementazione IE secondo PS-09. Oggetto P02/G-002 0.1.0 WP-011/P02-R1 sulla coppia di standard Flow e DS. [Protocol Standard](../../protocols/PROTOCOL-STANDARD.md) · [Checklist V01–V16](../../protocols/COMPILAZIONE-E-VALIDAZIONE.md) · [P02](../../protocols/P02-experience-design.md)

| Controllo | Metodo e atteso | Osservato | Limite |
| --- | --- | --- | --- |
| V01 | Confronta sezioni e campi del template | 12 titoli canonici, O e C motivati. Conforme | Struttura e ispezione |
| V02 | Risolvi ID, titolarità, edizione e stato | 0.1.0 WP-011/P02-R1, DEC-066, attivazione pendente. Conforme | Efficacia subordinata all’atto |
| V03 | Verifica stabilità ID e forma delle condotte | P02.1–.8 con responsabili, predicati e condizioni. Conforme | Riesame IE |
| V04 | Controlla storico e classificazione | Prima edizione con data, clausole e mandato. Conforme | Migrazione inattiva |
| V05 | Verifica obiettivo, soggetti e condizioni | P02 copre comportamento e presentazione per canali distinti da PRD vigente. Conforme | Esempi circoscritti |
| V06 | Ispeziona dipendenze e ingresso | Avvio su mandato e Vision/PRD risolti. S01–04 esercitano fatti di ingresso. Conforme | Atti simulati |
| V07 | Confronta identità, O/C/F e riscontri | IN-01–06 e ING-01–03 risolti. Conforme | Continuità condizionale |
| V08 | Attribuisci ruoli e autorità | AV, RA, IE, RV, AP, RI, PO e fonte d’assegnazione. Conforme | Idoneità reale da verificare |
| V09 | Percorri ordinario, alternative e rientro | TE00–TE12 in A. E0 negato su B storico, E2 e annullamento su @3. Correzione e ripresa esercitate in S48–51. Conforme | LC simulato |
| V10 | Ispeziona output, custodia, versioni e condizioni | OUT-01–05 includono artefatti, GR, atti e continuità. Conforme | Dossier illustrativi |
| V11 | Verifica condizioni, decisioni e autorità di conclusione | CA-01–07 e guardie. Percorso positivo e negativo esercitati. Conforme | Atti di prodotto fittizi |
| V12 | Traccia atteso e riscontro per criterio | 18 CHK, condizioni, metodi, attesi, evidenze e versioni. Conforme | Pretesa documentale |
| V13 | Percorri clausole e prove | EV-01–05, matrice e catene ETS, L08/L27 distinti. Conforme | Nessun collaudo effettivo |
| V14 | Verifica gestione cause e ripresa | TI01–04 e TE17 proiettate. Inderogabilità e rimedi delimitati. Conforme | Rami controfattuali |
| V15 | Separa giudizio di edizione da applicazione | Esito implementazione per revisione futura PO e norme indipendenza esplicite. Conforme | Revisione indipendente WP-011 pendente |
| V16 | Risolvi fonti vigenti e confronta compatibilità | Baseline Foundation, WP-009 e WP-010, matrici LC/QG/ETS. Nessun contrasto bloccante nel riesame IE | Giudizio indipendente pendente |

## Riscontri delle mutazioni in copie temporanee

Ogni difetto è introdotto singolarmente dopo una prova della copia pulita. In Windows con Python 3.14.6 sono state rilevate tutte le 18 mutazioni in 19 esecuzioni. Il caso M14 è ripetuto con colore richiesto e disattivato. Per ogni prova il subprocesso ha emesso codice nonzero e diagnostica corrispondente.

| ID | Difetto introdotto | Diagnostica osservata |
| --- | --- | --- |
| M01 | Modifica del titolo canonico | SEZIONI_PS |
| M02 | Campo di fonti normative sostituito | METADATI_PS |
| M03 | CHK duplicato | INSIEME_CHK |
| M04 | Guardia FAV rimossa | PROIEZIONE_LIFECYCLE |
| M05 | P03 compare prima del mandato | IDENTITA_RISERVATA_OCCUPATA |
| M06 | Definizione G-002 duplicata | IDENTITA_DUPLICATA |
| M07 | P99 fuori registro | IDENTITA_NON_AUTORIZZATA |
| M08 | Candidato promosso da un campo senza atto | STATO_IDENTITA_NON_AUTORIZZATO |
| M09 | Superficie scollegata dal compito | SUPERFICIE_NON_MOTIVATA |
| M10 | Transizione a stato inesistente | STATO_NON_DEFINITO |
| M11 | Alias riflessivo | CICLO_TOKEN |
| M12 | Tema scuro incompleto | TEMA_INCOMPLETO |
| M13 | Riduzione movimento rimossa | MOTION_SENZA_RIDUZIONE |
| M14 | L27 di piano sostituita da L08 | PIANO_L08_O_ESITO_INDEBITO |
| M15 | Esito G-002 difforme dall’aggregazione | AGGREGATO_DIVERGENTE |
| M16 | FAIL storico di B sovrascritto | STORICO_B_ALTERATO |
| M17 | Riscontro in Flow Markdown non concorda con la fixture | FLOW_E_FIXTURE_DIVERGENTI |
| M18 | Feedback ridotto al solo colore | SEGNALE_SOLO_COLORE |

[Comandi](../../docs/VALIDAZIONE-WP-011.md) · [Scenari](WP-011-SCENARI.md) · [OBS-020](WP-011-OBS-020.md)
