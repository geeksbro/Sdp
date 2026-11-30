# Conformità documentale e mutazioni WP-012

Verifica di implementazione IE secondo PS-09 sul candidato P03/G-003 0.1.0 WP-012/P03-R1 con TRD e Data Architecture. [Protocol Standard](../../protocols/PROTOCOL-STANDARD.md) · [Checklist V01–V16](../../protocols/COMPILAZIONE-E-VALIDAZIONE.md) · [P03](../../protocols/P03-technical-architecture.md)

| Controllo | Metodo e atteso | Osservato | Limite |
| --- | --- | --- | --- |
| V01 | Confronta sezioni e campi del template | 12 titoli canonici, O e C motivati. Conforme | Struttura e ispezione |
| V02 | Risolvi ID, titolarità, edizione e stato | 0.1.0 WP-012/P03-R1, DEC-071, attivazione pendente. Conforme | Efficacia subordinata all’atto |
| V03 | Verifica stabilità ID e forma delle condotte | P03.1–.8 con soggetti, condotte e condizioni. Conforme | Riesame IE |
| V04 | Controlla storico e classificazione | Prima edizione con data, clausole e mandato. Conforme | Migrazione normativa inattiva |
| V05 | Verifica obiettivo, soggetti e condizioni | P03 copre architettura e dati. Perimetri ordinario e preliminare espliciti. Conforme | Esempi circoscritti |
| V06 | Ispeziona dipendenze e ingresso | Vision e PRD adottati, Flow/DS applicabili risolti. S01–05 e S51. Conforme | Atti simulati |
| V07 | Confronta identità, O/C/F e riscontri | IN-01–06 e ING-01–03 risolti. Conforme | Continuità condizionale |
| V08 | Attribuisci ruoli e autorità | AV, RA, IE, RV, AP, RI, PO e fonte d’assegnazione. Conforme | Idoneità reale da verificare |
| V09 | Percorri ordinario e alternative | E6 positivo A, E0 negato su B storico, E2 e annullamento su @3. Studio ricondotto al titolo. Conforme | LC simulato |
| V10 | Ispeziona output, custodia, versioni e condizioni | OUT-01–06 includono artefatti, GR, atti, continuità e studio. Conforme | Dossier illustrativi |
| V11 | Verifica condizioni, decisioni e autorità di conclusione | CA-01–08, guardie e percorsi esercitati. Conforme | Atti fittizi |
| V12 | Traccia atteso e riscontro per criterio | 22 CHK con applicabilità, metodo, atteso, evidenza e oggetto. Conforme | Pretesa documentale |
| V13 | Percorri clausole e prove | EV-01–06, matrice e catene ETS, L08/L27 distinti. Conforme | Nessun collaudo effettivo |
| V14 | Verifica cause e ripresa | TI01–04 e TE17 proiettate. Inderogabilità e rimedi delimitati. Conforme | Percorso negativo in B |
| V15 | Separa giudizio di edizione da applicazione | Esito IE per revisione futura PO, indipendenza esplicita. Conforme | Revisione indipendente WP-012 pendente |
| V16 | Risolvi fonti vigenti e compatibilità | Baseline Foundation, WP-009/010/011, matrici LC/QG/ETS. Nessun contrasto bloccante nel riesame IE | Giudizio indipendente pendente |

## Riscontri delle mutazioni in copie temporanee

Ogni difetto è introdotto singolarmente dopo una prova della copia pulita. Su Windows e Python 3.14.6 sono state rilevate tutte le 21 mutazioni in 22 esecuzioni. Il caso M17 è stato ripetuto con colore richiesto e disattivato. Per ogni prova il subprocesso ha emesso codice nonzero e diagnostica corrispondente.

| ID | Difetto introdotto | Diagnostica osservata |
| --- | --- | --- |
| M01 | Modifica del titolo canonico | SEZIONI_PS |
| M02 | Campo di fonti normative sostituito | METADATI_PS |
| M03 | CHK duplicato | INSIEME_CHK |
| M04 | Guardia FAV rimossa | PROIEZIONE_LIFECYCLE |
| M05 | P04 compare prima del mandato | IDENTITA_RISERVATA_OCCUPATA |
| M06 | Definizione G-003 duplicata | IDENTITA_DUPLICATA |
| M07 | Candidato promosso da un campo senza atto | STATO_IDENTITA_NON_AUTORIZZATO |
| M08 | Requisito con contratto inesistente | REQUISITO_SENZA_RESPONSABILITA |
| M09 | Condizione rivalutata del contratto rimossa | CONTRATTO_INCOMPLETO |
| M10 | Ciclo non gestito fra componenti | DIPENDENZA_CICLICA |
| M11 | Semantica dell’attributo rimossa | ATTRIBUTO_AMBIGUO |
| M12 | Cardinalità mancante | CARDINALITA_NON_DEFINITA |
| M13 | Invariante assegnata alla sola UI | INVARIANTE_SENZA_RESPONSABILE |
| M14 | Fonte locale spostata in un confine remoto | PERSISTENZA_INCOMPATIBILE_CON_PRD |
| M15 | Recupero associato a migrazione rimosso | PERDITA_DATI_NON_GESTITA |
| M16 | Policy di segreto in configurazione non protetta | SEGRETO_IN_CONFIGURAZIONE_NON_PROTETTA |
| M17 | L27 di piano sostituita da L08 | PIANO_L08_O_ESITO_INDEBITO |
| M18 | Esito G-003 difforme dall’aggregazione | AGGREGATO_DIVERGENTE |
| M19 | FAIL storico di B sovrascritto | STORICO_G002_B_ALTERATO |
| M20 | CTR Markdown discordante dalla fixture | TRD_E_FIXTURE_DIVERGENTI |
| M21 | Evidenza riferita alla versione sbagliata | PROVA_FUORI_VERSIONE |

[Comandi](../../docs/VALIDAZIONE-WP-012.md) · [Scenari](WP-012-SCENARI.md) · [Osservazioni](WP-012-OSSERVAZIONI.md)
