# {{ID}} — {{Titolo operativo}}

## 01 Metadati

| Campo | Valore |
| --- | --- |
| ID | {{Pnn}} |
| Titolo | {{Titolo operativo}} |
| Versione | {{MAJOR.MINOR.PATCH}} |
| Revisione della proposta [C] | {{Riferimento immutabile o revisione univoca della proposta}} |
| Stato redazionale | {{Bozza, Per revisione, Approvato o Deprecato}} |
| Titolare e assegnazione | {{Ruolo o autorità e relativo riferimento}} |
| Standard applicato | {{Riferimento ed edizione dello standard}} |
| Fonti normative applicabili | {{Master Protocol e altre fonti applicabili, con edizione o baseline risolutiva}} |
| Decisione e attivazione [C] | {{Riferimento alla decisione e data o condizione di efficacia. Motiva le parti inattive secondo PS-02}} |

## 02 Obiettivo e applicabilità

- **Obiettivo** {{Risultato operativo osservabile}}
- **Applicabilità** {{Soggetti, oggetti e condizioni}}
- **Esclusioni e limiti** {{Casi fuori perimetro}}
- **Definizioni locali [C]** {{Termini specifici, se usati}}

## 03 Prerequisiti, dipendenze e ingresso

**Prerequisiti e dipendenze [C]**

| Prerequisito o dipendenza | Fonte o fornitore | Versione o condizione di disponibilità | Ramo | Ruolo che verifica |
| --- | --- | --- | --- | --- |
| {{Prerequisito o dipendenza}} | {{Fonte}} | {{Versione o disponibilità}} | {{Applicabilità}} | {{Ruolo}} |

**Condizioni di ingresso**

| Condizione | Riscontro di ingresso | Ruolo che verifica |
| --- | --- | --- |
| {{Contesto di avvio secondo MP-04.1 e condizioni locali}} | {{Riferimenti a mandato, baseline, input richiesti e riscontri applicabili}} | {{Ruolo}} |

## 04 Input

| ID e nome | Categoria e condizione | Provenienza | Contenuto minimo o formato | Validità e ruolo che verifica | Controllo d’ingresso |
| --- | --- | --- | --- | --- | --- |
| {{IN-01 Nome}} | {{O, C con condizione, o F}} | {{Fonte}} | {{Contenuto}} | {{Regola e ruolo}} | {{Controllo per O o C attivo}} |

**Input condizionali** {{Solo se la tabella non contiene voci C, scrivi Non applicabile — motivo. Altrimenti elimina questa riga di compilazione}}

## 05 Ruoli e responsabilità

| Ruolo | Compiti, controlli o decisioni | Riferimento di assegnazione |
| --- | --- | --- |
| {{Ruolo}} | {{Ambito, attività e giudizio quando richiesto}} | {{Mandato o altra fonte competente}} |

**Ruoli aggiuntivi [C]** {{Condizione, ruolo e responsabilità se applicabili}}

## 06 Procedura operativa

### {{Pnn.1}} — {{Azione}}

{{Quando applicabile, ruolo MUST, MUST NOT, SHOULD, SHOULD NOT o MAY compiere una condotta osservabile. Indicare input, output e decisioni pertinenti.}}

**Sequenza** {{ID delle clausole in ordine e punto di conclusione}}

**Rami alternativi [C]** {{Per ciascuno, condizione di scelta, ruolo che la verifica, prosecuzione o termine}}

## 07 Output e artefatti

| ID e nome | Categoria e condizione | Ruolo produttore | Contenuto minimo | Identificazione | Destinatario o destinazione |
| --- | --- | --- | --- | --- | --- |
| {{OUT-01 Nome}} | {{O, C con condizione, o F}} | {{Ruolo}} | {{Contenuto}} | {{Riferimento a versione o identificativo dell’esito}} | {{Destinazione}} |

**Output condizionali** {{Solo se la tabella non contiene voci C, scrivi Non applicabile — motivo. Altrimenti elimina questa riga di compilazione}}

## 08 Uscita e accettazione

| Conclusione | Condizioni, output e criteri applicabili | Decisioni richieste | Chi accerta e registra |
| --- | --- | --- | --- |
| Positiva | {{OUT, CA, esito, blocchi e limiti locali}} | {{Decisioni del ramo, se attive}} | {{Ruolo}} |
| Alternativa [C] | {{Condizione, OUT e CA del ramo o Non applicabile — motivo}} | {{Decisioni del ramo, se attive}} | {{Ruolo del ramo, se attivo}} |

**Decisioni aggiuntive [C]** {{Riferimenti alle decisioni per l’esecuzione e ai rami interessati, oppure Non applicabile — motivo}}

| ID | Applicabilità | Oggetto e versione | Metodo o confronto | Esito atteso osservabile | Ruolo che verifica | Evidenze |
| --- | --- | --- | --- | --- | --- | --- |
| {{CA-01}} | {{Condizione}} | {{Artefatto o esito identificabile}} | {{Metodo}} | {{Esito}} | {{Ruolo}} | {{EV-01}} |

## 09 Evidenze e tracciabilità

| ID e tipo MP-06.1 | Categoria e condizione | Criterio o controllo | Contenuto minimo | Ruolo produttore | Reperimento |
| --- | --- | --- | --- | --- | --- |
| {{EV-01 Tipo}} | {{O oppure C con condizione}} | {{CA-01 o altro controllo}} | {{Dati e risultato da registrare}} | {{Ruolo}} | {{Archivio o riferimento}} |

**Evidenze condizionali** {{Solo se la tabella non contiene voci C, scrivi Non applicabile — motivo. Altrimenti elimina questa riga di compilazione}}

| Clausola locale | Criterio o verifica | Evidenza richiesta |
| --- | --- | --- |
| {{Pnn.1}} | {{CA-01 o metodo e condizione}} | {{EV-01 o riferimenti applicabili}} |

**Registrazione per esecuzione** {{Dove e come registrare versione effettiva, metodo, esito osservato, limiti, riferimenti ai riscontri e motivi di inapplicabilità dei rami}}

## 10 Impedimenti ed eccezioni

- **Impedimenti** {{Destinatario della segnalazione, responsabile dell’avanzamento, registro per blocco e ripresa e riscontri locali da associare. Richiamare MP-09 e MP-01.3 per i conflitti}}
- **Impedimenti specifici [C]** {{Fatto osservabile, perimetro, responsabile e condizione di ripresa con riscontri, oppure Non applicabile — motivo}}
- **Derogabilità** {{Dichiarazione esplicita sulle prescrizioni locali derogabili}}
- **Deroga locale [C]** {{Se ammessa, clausola, base di ammissibilità, perimetro, condizioni, eventuali controlli compensativi e richiamo alle decisioni previste da MP-08, MP-09.2 e MP-10.2}}

## 11 Revisione e approvazione

- **Perimetro e titolare** {{Edizione o revisione, oggetto della revisione e riferimento alla titolarità}}
- **Controlli e decisioni sul documento** {{Chi verifica la struttura, chi revisiona e chi approva secondo il Master Protocol e la fonte di assegnazione}}
- **Mantenimento e registrazione** {{Responsabile del mantenimento e luogo di registrazione di revisione, approvazione e adozione}}
- **Riscontro [C]** {{Riferimenti alle decisioni disponibili}}

## 12 Storico delle modifiche

| Versione e data | Classificazione | Sintesi e clausole | Atti, edizione precedente e impatti [C] |
| --- | --- | --- | --- |
| {{Edizione e data}} | {{Prima edizione, editoriale, normativa compatibile o incompatibile}} | {{Sintesi e ID coinvolti}} | {{Riscontri disponibili, edizione sostituita, impatti, ID ritirati, adozione, migrazione e deprecazione secondo applicabilità}} |
