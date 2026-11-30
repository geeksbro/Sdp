# Relazioni e copertura

Chi registra MUST conservare identità della relazione, tipo, origine e destinazione risolvibili, perimetro, fonte, momento o ordine, versione quando applicabile e responsabile. Relazioni obsolete restano leggibili per il quadro storico. Una relazione condizionale si registra quando si attiva il fatto indicato. Un riferimento a un registro autorevole può svolgere la stessa funzione di una riga aggiuntiva. [Identificazione](IDENTIFICATION.md) · [Matrice canonica](TEMPLATES.md#matrice-di-tracciabilità)

| Tipo | Origine | Destinazione | Semantica |
| --- | --- | --- | --- |
| L01 | SOURCE | REQUIREMENT | La fonte individua il requisito. |
| L02 | REQUIREMENT | CRITERION | Il criterio esplicita l’accettazione del requisito. |
| L03 | REQUIREMENT | IMPLEMENTATION | Il lavoro attua il requisito nell’ambito indicato. |
| L04 | MANDATE | IMPLEMENTATION | L’atto copre il lavoro nel perimetro e tempo dichiarati. |
| L05 | IMPLEMENTATION | ARTIFACT_VERSION | Il lavoro produce la versione indicata. |
| L06 | ARTIFACT | ARTIFACT_VERSION | La versione appartiene all’identità logica. |
| L07 | CRITERION | VERIFICATION | La verifica esercita il criterio identificato. |
| L08 | ARTIFACT_VERSION | VERIFICATION | La verifica riguarda quella specifica versione. |
| L09 | VERIFICATION | EVIDENCE | La verifica acquisisce il riscontro o ne accerta l’assenza documentata. |
| L10 | EVIDENCE | RESULT | Il riscontro sostiene il risultato nel perimetro descritto. |
| L11 | VERIFICATION | RESULT | Il risultato è quello registrato per l’esecuzione e il criterio. |
| L12 | RESULT | DECISION | La decisione usa il risultato come fondamento diretto dichiarato. |
| L13 | RESULT | GATE_RESULT | L’esito contribuisce al GR secondo il suo trattamento corrente. |
| L14 | SOURCE,MANDATE,ARTIFACT_VERSION,RESULT,GATE_RESULT,REVIEW,APPROVAL,WAIVER,RISK,IMPEDIMENT,DECISION | SNAPSHOT | Il quadro fissa il riferimento pertinente e il ruolo che svolge. |
| L15 | SNAPSHOT | DECISION | La decisione usa il quadro fissato. |
| L16 | EVIDENCE | CLAIM | La prova sostiene la pretesa secondo il giudizio documentato. |
| L17 | CHANGE | REQUIREMENT,CRITERION,ARTIFACT_VERSION,VERIFICATION,EVIDENCE,RESULT,GATE_RESULT,REVIEW,APPROVAL,WAIVER,SNAPSHOT | Il cambio avvia la valutazione d’impatto sull’elemento. |
| L18 | * | * | Il nuovo record rettifica, sostituisce o rinvia all’originale dello stesso tipo, con motivo ed effetti distinti. |
| L19 | WAIVER | RESULT | L’atto riguarda il risultato identificato entro limiti e validità. L’accettazione per il passaggio resta distinta. |
| L20 | RISK | WAIVER | La valutazione e l’atto di accettazione del rischio sostengono le condizioni di efficacia quando richiesto. |
| L21 | REVIEW | ARTIFACT_VERSION | La revisione riguarda la versione indicata. |
| L22 | APPROVAL | ARTIFACT_VERSION | L’atto identifica la versione e il suo ambito. |
| L23 | OBSERVATION | EVIDENCE | L’osservazione separatamente citabile appartiene al riscontro. |
| L24 | RESULT | IMPEDIMENT | Il risultato identifica la causa osservata nell’ambito pertinente. |
| L25 | EXCEPTION | IMPEDIMENT | La risoluzione eccezionale riguarda la causa registrata. |
| L26 | NONCONFORMITY | RESULT | Il rilievo richiama il riscontro della violazione, e quello precedente se regressione. |
| L27 | ARTIFACT_VERSION | ARTIFACT_VERSION,VERIFICATION | Il destinatario dipende dalla versione all’origine. Serve alla selezione dell’impatto. |

Il percorso di andata parte da fonte, requisito e criterio. Il requisito identifica il lavoro che produce la versione. Criterio e versione convergono sulla verifica. Verifica, evidenze e risultato conducono direttamente alla decisione oppure via GR e snapshot. Il percorso inverso segue gli stessi legami a ritroso, congiungendo versione e criterio sulla stessa verifica. Un requisito può avere più criteri, implementazioni e prove. Un riscontro può essere citato in più ambiti, con valutazione distinta di pertinenza e validità. L18 si usa tra record dello stesso tipo, con un legame motivato e ordinato tra nuovo e originale. Un retest è prima di tutto un nuovo risultato.

## Controlli di copertura

| Elemento | Riferimento obbligatorio per il giudizio | Condizione o riferimento aggiuntivo |
| --- | --- | --- |
| Requisito | Fonte e criteri applicabili | Se il requisito deve essere implementato e dichiarato pronto, lavoro con mandato, versione e verifiche. Se previsto ma mancante, registrare la lacuna |
| Implementazione e versione | Mandato, requisito e identità logica | Motivo e delta se modifica un oggetto esistente. Una versione acquisita usa il proprio riferimento di provenienza e lo scopo nel mandato, con le dipendenze L27 se applicabili |
| Verifica e prova | Criterio e versione oggetto. Prova pertinente all’oggetto, alla versione e all’esecuzione | Metodo, esecutore e dato osservato se eseguita. Per prova riservata, riferimenti e limiti di ETS-06 |
| Risultato | Verifica e riscontro quando presentato come esito di verifica | Per tentativo o mancata esecuzione indicare il fatto osservato e la fonte. Un PASS senza sostegno segnalato resta inservibile |
| Decisione | Quadro, autorità e fondamento risolvibile | Sono condizionali esiti, revisioni, approvazioni, gate e atti di deroga, secondo la transizione. Rifiuti e annullamenti conservano il fondamento appropriato |
| Cambio | Oggetto, versioni, motivazione, autorità e analisi d’impatto | Riferimenti agli elementi impattati, indeterminati o riutilizzati e alle prove di valutazione |
| Rettifica, invalidazione o uso eccezionale | Origine e destinazione identificabili e nesso con esito storico | Atti, ragione, effetto, ordine e condizioni secondo il caso |

Al controllo, il verificatore MUST individuare duplicati, riferimenti inesistenti, oggetti orfani, estremi incompatibili, prove fuori versione, collegamenti obsoleti e motivazioni mancanti. Un rilievo sul collegamento limita le affermazioni che ne dipendono. Clausole e relazioni non richieste per una decisione futura possono essere tracciate come pianificate o inapplicabili con fondamento. Note esplicative facoltative non sostituiscono riferimenti obbligatori.
