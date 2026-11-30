# WP-006 — Riscontri osservati

Il comando `python evidence/checks/validate_model.py` ha letto il [catalogo delle relazioni](../../evidence/RELATIONS.md), le [fonti di integrazione](../../evidence/INTEGRATION.md) e i [casi](WP-006-SCENARI.md). Ha calcolato i riscontri seguenti. Il valore atteso, i dati di partenza e la modifica stanno nella riga con lo stesso ID degli scenari. Verifica sulla macchina corrente con Windows e Python 3.14.6, dalla radice del repository. La portabilità verso macOS è prevista per progetto. Questa esecuzione è stata svolta su Windows.

| Caso | Risultato osservato | Riscontro sintetico |
| --- | --- | --- |
| S01 | CATENA_COMPLETA | Due percorsi convergenti verificati |
| S02 | ORIGINE_RICOSTRUITA | 13 record raggiunti da DC-001 |
| S03 | REQ_WITHOUT_VERIFICATION | Diagnostica documentale |
| S04 | REQ_WITHOUT_VERIFICATION,VERIFICATION_NO_CRITERION | Diagnostica documentale |
| S05 | RESULT_NO_EVIDENCE | Diagnostica documentale |
| S06 | EVIDENCE_WRONG_VERSION | Diagnostica documentale |
| S07 | DUPLICATE_ID | Diagnostica documentale |
| S08 | UNRESOLVED_LINK | Diagnostica documentale |
| S09 | EVIDENCE_INSUFFICIENT | Diagnostica documentale |
| S10 | DECLARATION_ONLY | Diagnostica documentale |
| S11 | TEST_RIPRODOTTO | 2 righe, 0 divergenze, SHA-256 coerente, exit 0 |
| S12 | NON_RIPRODUCIBILE | Nuovo esito assente nel caso |
| S13 | INTEGRO_MA_ERRATO | 2 righe, 1 divergenza, SHA-256 coerente, exit 1 |
| S14 | IMPATTO_CIRCOSCRITTO | 7 elementi candidati al riesame |
| S15 | IMPATTO_TRASVERSALE | 15 elementi candidati al riesame |
| S16 | RIUSO_IN_ATTESA | Assenza di impatto non determinabile |
| S17 | RIUSO_PERTINENTE | Storico di r1 conservato |
| S18 | RIUSO_NEGATO | Storico di r1 conservato |
| S19 | POSITIVO_INUTILIZZABILE_STORICO_CONSERVATO | Record di invalidazione separato |
| S20 | FAIL_CONSERVATO_CON_COPERTURA | FAIL originario e atto distinti |
| S21 | RETTIFICA_CON_ORIGINALE | Due record distinti e motivo collegato |
| S22 | RISOLUZIONE_ORDINARIA_ACCERTATA | Prova corrente, ripresa distinta |
| S23 | COPERTURA_ECCEZIONALE_VALIDA | Perimetro, atti e durata confrontati |
| S24 | COPERTURA_ECCEZIONALE_SCADUTA | Perimetro, atti e durata confrontati |
| S25 | AUTORITA_INIDONEA | Ruolo diverso dal catalogo adottato |
| S26 | SNAPSHOT_OBSOLETO | Revisione del quadro e versione del dossier cambiate |
| S27 | PRO_V_SENZA_AUTORIZZAZIONE_IMPLICITA | PRO V e LIB F, TE08 non ammessa |
| S28 | EVIDENCE_NOT_ACCESSIBLE | Diagnostica documentale |
| S29 | RESULT_WITHOUT_EXECUTION | Diagnostica documentale |
| S30 | HANDOFF_RICOSTRUITO_CON_BLOCCO | Nuovo processo: E3, I-ARC-04 aperto, TE17 richiede RA |
| S31 | PRO_F | Nessun passaggio positivo |
| S32 | PRO_IGNOTA | Nessun passaggio positivo |
| S33 | VERSION_NO_MANDATE | Diagnostica documentale |
| S34 | CHANGE_NO_REASON | Diagnostica documentale |
| S35 | OBSOLETE_LINK | Diagnostica documentale |
| S36 | REQ_WITHOUT_IMPLEMENTATION | Diagnostica documentale |
| S37 | DECISION_NO_BASIS | Diagnostica documentale |
| S38 | PRO_IGNOTA | Nessun passaggio positivo |
| S39 | EVIDENCE_ORPHAN | Diagnostica documentale |

## Ripetizioni e handoff

| Comando dalla radice | Input e atteso | Osservato |
| --- | --- | --- |
| `python evidence/checks/validate_model.py --demo dossier` | Due righe P90, nell’ordine D-02 e D-01, con la revisione r1 e checksum dichiarato | `{"dataset": "dossier", "rows": 2, "differences": 0, "hash_match": true}`, exit 0 |
| `python evidence/checks/validate_model.py --demo broken` | Due righe, con versione D-01 1.1.0 invece di 1.0.0, checksum dichiarato sui byte osservati | `{"dataset": "broken", "rows": 2, "differences": 1, "hash_match": true}`, exit 1 previsto |
| `python evidence/checks/validate_model.py --handoff` | HF-001, ART-ARCHIVE@r2 e snapshot, senza chat e da un processo separato | Exit 0. Ha ricostruito fase E3, ART-ARCHIVE@r2, M-ARC-01@r1, baseline DEC-019/026/031/036, decisione NEGATO, I-ARC-04 aperto, verifica correttiva consentita al ruolo indicato e TE17 con RA e AUT/RIP/APER |

Il controllo riproducibile usa i dati dimostrativi e il file Python alla revisione identificata dal pacchetto. L’handoff riproduce una ricostruzione documentale sui record, con autorità e fatti del caso fittizio. Tecniche, identità e coperture di un progetto reale richiedono accertamenti propri.

## Riscontri della checklist

| Controllo | Dove ripetere e cosa osservare |
| --- | --- |
| TV01 | Le chiavi nei due grafi si risolvono. S07 isola una duplicazione e la copia negativa isola la variante che cambia solo maiuscole |
| TV02 | Nel dossier, L04 raggiunge M-ILL, L07 CA-01 e L08 r1. S33, S04 e S06 individuano interruzioni distinte |
| TV03 | S01, S02 e S03 esercitano i percorsi in entrambe le direzioni e la copertura mancante |
| TV04 | S05, S09, S10, S28 e S39 distinguono prova mancante, insufficiente, sola dichiarazione, accesso parziale e orfano |
| TV05 | S19, S20, S24 e S26 conservano r1 o FAIL, rivalutando validità, scadenza e quadro corrente |
| TV06 | S11 e S13 ripetono lo stesso metodo sui due dataset e misurano exit code e divergenze. S12 conserva il limite documentale |
| TV07 | S19, S21 e il grafo ARC associano invalidazione e rettifica a record originali separati |
| TV08 | S14 e S15 raggiungono rispettivamente 7 e 15 candidati al riesame. S16–S18 confrontano l’impatto e il riscontro del riuso |
| TV09 | SNAP-902-01 fissa causa risolta e causa bloccante, tre GR, ruoli e guardie. S26 e S38 esercitano quadro superato e insieme incompleto |
| TV10 | DC-001 e DC-ARC-08 sono record distinti. S25 e S37 individuano autorità e fondamento mancanti. PRO V non cancella LIB F in S27 |
| TV11 | I riferimenti nei dataset sono interni. S28 conserva il custode fittizio. La copia con locatore assoluto viene rifiutata |
| TV12 | S30 ricostruisce HF-001, perimetro, artefatto, prove, impedimento e condizioni di ripresa tramite nuovo processo |

## Prove negative in copie separate

La copia integra ha restituito codice 0. Applicare una modifica per copia della consegna e ripetere il validatore. Per l’autorità dell’handoff usare l’opzione `--handoff`. Ogni copia alterata ha restituito un codice diverso da 0 e il riscontro indicato.

| Modifica eseguita | Riscontro osservato |
| --- | --- |
| Duplicare EV-01 cambiando il nome locale in ev-01 | Collisione segnalata |
| Riferire EV-01 a r2 mentre il risultato resta su r1 | Prova fuori versione |
| Rimuovere L15 nel grafo semplice | Decisione priva della base |
| Rimuovere L04 dal grafo semplice | Versione con catena al mandato assente |
| Rimuovere L09 dal grafo semplice | Acquisizione orfana |
| Inserire un riferimento assoluto al posto del reperto EV-01 | Riferimento non risolvibile nel perimetro |
| Cambiare la destinazione consentita da L07 in RESULT | Incompatibilità del tipo di relazione |
| Omettere TE17 dalla matrice di integrazione | Insieme delle transizioni incompleto |
| Sostituire con AP l’autorità di TE17 nell’handoff | Autorità diversa dal catalogo |
| In S19 anticipare l’ordine del record di invalidazione a 2 | Cronologia della prova incoerente |
| Alterare la versione D-01 osservata nel dataset dossier, lasciando il digest atteso | Verifica del digest fallita |
| Attribuire l’accettazione di W-ARC-02 al ruolo IE | Copertura non dimostrata nei dati del caso |

Queste prove valutano la sensibilità del controllo. Le premesse di autorizzazione, efficacia e sufficienza reali restano esterne al modello locale.
