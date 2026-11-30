# Template operativi e checklist

I campi **O** sono obbligatori per il record proposto. I campi **C** sono obbligatori alla condizione indicata. Se la condizione è falsa, motivare l’inapplicabilità nel blocco. I campi **F** possono essere omessi. Un riferimento immutabile a un registro autorevole può compilare un campo. Includere l’identità del campo a cui si riferisce e la posizione risolvibile. I template si possono integrare nei documenti operativi, GR o rapporti se conservano campi e relazioni e il riferimento rimane stabile. [Norma](EVIDENCE-TRACEABILITY-SYSTEM.md)

## Registro delle evidenze

```markdown
# EV — {{ID e revisione}} [O]

- Origine e provenienza [O] {{tipo MP-06, autore o produttore, ruolo, tempo/ordine, contesto}}
- Oggetto e versione [O] {{attività o versione fissata e perimetro}}
- Reperto [O] {{percorso relativo/versione o riferimento di custodia, limiti}}
- Controllo d’integrità [C] {{algoritmo, origine del valore atteso e risultato, se pertinente}}
- Metodo, ambiente e input [C] {{se il tipo di prova li richiede}}
- Osservato e criterio [C] {{se la prova riguarda una verifica}}
- Consultazione riservata e redazione [C] {{custode, condizioni, derivato, classe delle rimozioni e portata}}
- Collegamenti [C] {{verifica, risultati, altre prove e claim quando usata o richiamata}}
- Valutazione per uso [C] {{quadro, pertinenza, sufficienza, validità, accesso, verificatore e motivo}}
- Note di lettura [F] {{contesto non vincolante}}
```

## Registro delle verifiche

```markdown
# VFY — {{ID e riferimento}} [O]

- Criterio, fonte e versione [O] {{CA e ambito}}
- Oggetto e versione [O] {{revisione e dipendenze pertinenti}}
- Metodo e atteso [O] {{tipo di verifica, istruzioni, prerequisiti e soglia}}
- Stato e ordine [O] {{pianificato / tentato / non eseguito / eseguito e tempo}}
- Esecutore e autorità [O] {{ruolo, assegnazione e indipendenza se richiesta}}
- Esecuzione [C] {{codice/versione, comando, directory relativa, ambiente, configurazione, dipendenze, dataset e parametri}}
- Risultati e prove [C] {{esito, osservato, exit code/log pertinenti, provenienza, riscontri e versione se eseguita}}
- Motivo e limiti [O] {{errore, non riproducibilità, parti non coperte o equivalenza dimostrata}}
- Note esplicative [F] {{contesto}}
```

## Registro delle decisioni

```markdown
# DC — {{ID}} [O]

- Tipo e fonte dell’autorità [O] {{passaggio, review, approvazione, rischio o atto distinto}}
- Autore, ruolo, ordine ed efficacia [O] {{atto, delega, contesto}}
- Oggetto, versione e perimetro [O] {{ambito e riferimenti}}
- Quadro e fondamento [O] {{SNAP o premesse equivalenti e motivazione}}
- Esito [O] {{giudizio, ammesso, negato o in attesa, condizioni, limiti}}
- Effetti e riferimenti [C] {{stato prima/dopo se passaggio, GR o atti richiesti, clausole e pendenze}}
- Mandato distinto [C] {{fonte e atto quando un nuovo mandato è richiesto}}
- Note [F] {{link esplicativi}}
```

## Matrice di tracciabilità

```markdown
# Matrice — {{perimetro, edizione e provenienza}} [O]

| ID relazione [O] | Tipo Lxx [O] | Origine [O] | Destinazione [O] | Perimetro e fonte [O] | Ordine e responsabile [O] | Validità e limite [O] | Motivo aggiuntivo [C] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {{TL}} | {{tipo}} | {{riferimento esatto}} | {{riferimento esatto}} | {{mandato, versione o fonte}} | {{ordine, attore}} | {{uso corrente e/o quadro storico}} | {{impatto, rettifica o trattamento quando pertinente}} |

- Copertura [O] {{requisiti applicabili, lacune, percorso diretto e indiretto, verifica inversa}}
- Relazioni future o facoltative [C] {{motivo quando un elemento manca o è inapplicabile al giudizio}}
- Note [F] {{contesto}}
```

## Analisi d’impatto

```markdown
# Cambio — {{ID}} [O]

- Delta, oggetto e motivazione [O] {{perimetro e prima/dopo}}
- Autorità [O] {{mandato, responsabile, decisioni necessarie}}
- Relazioni di partenza [O] {{fonti, verifiche, dipendenze, risultati e quadri}}
- Classificazione per elemento [O] {{impattato, escluso con verifica o indeterminato}}
- Riuso [C] {{per ogni esito, criterio e metodo, versioni, prova di non impatto e verificatore}}
- Recupero [C] {{retest, nuovo giudizio o implicazione su gate, deroga, impedimento e ripresa}}
- Note [F] {{riferimenti di lettura}}
```

## Decision Snapshot

```markdown
# SNAP — {{ID e ordine}} [O]

- Istanza, passaggio, stato e revisione attesa [O] {{identità e perimetro}}
- Mandato, deleghe, autorità e baseline [O] {{fonte e validità}}
- Oggetto, versioni, criteri e applicabilità [O] {{riferimenti fissati}}
- Verifiche, risultati e prove [C] {{riferimenti correnti, limiti e insieme GR se richiesti}}
- Sospensioni, cause, revisioni e atti [C] {{coperture ed efficacia, con motivo di inattività}}
- Guardie e quadro [C] {{V/F/? per passaggio, motivo e riferimenti}}
- Confronto prima dell’effetto [O] {{stesso quadro, differenza o incertezza, valutatore e ordine}}
- Decisione associata [C] {{record distinto quando disponibile}}
- Note [F] {{contesto}}
```

## Registro delle invalidazioni e delle rettifiche

```markdown
# Rettifica o invalidazione — {{ID}} [O]

- Record originale, versione e quadro [O] {{riferimenti conservati}}
- Tipo, causa, autore e ordine [O] {{rettifica, sostituzione o invalidazione}}
- Effetti e motivazione [O] {{campo corretto, validità corrente e portata storica}}
- Riferimenti alla nuova prova [C] {{esito sostitutivo o riscontro della correzione}}
- Azioni su decisioni e passaggi [C] {{impatti e decisioni da rivalutare quando pertinenti}}
- Note [F] {{limiti di conservazione}}
```

## Handoff tra agenti

```markdown
# Handoff — {{ID e ordine}} [O]

- Obiettivo, esecuzione e perimetro [O] {{stato e revisione}}
- Mandato efficace e baseline [O] {{fonti, ruolo assegnato e limiti}}
- Quadro e atti precedenti [O] {{SNAP, decisioni e loro efficacia}}
- Artefatti e versioni [O] {{riferimenti relativi o custodia}}
- Verifiche, esiti e prove [O] {{reperimento, ripetizione e limiti}}
- Questioni aperte e restrizioni [O] {{cause e responsabilità o assenza verificata}}
- Operazioni già consentite [O] {{entro mandato, con prescrizioni di sospensione}}
- Prossimi passaggi e condizioni [O] {{prove, guardie e autorità richieste}}
- Dati riservati o incarico da aggiornare [C] {{accesso e decisioni ancora necessarie}}
- Ricezione e confronto [C] {{attore, discrepanze e premesse ricostruite dopo ricezione}}
- Note [F] {{contesto facoltativo}}
```

## Checklist di conformità

| ID | Riscontro verificabile |
| --- | --- |
| TV01 | Chiavi univoche, revisione esatta e fonte risolvibile |
| TV02 | Criteri, versione e mandato raggiungibili per i risultati pertinenti |
| TV03 | Catena in avanti e all’indietro percorribile e lacune registrate |
| TV04 | Provenienza e tipi corretti, prove pertinenti, sufficienti e consultate |
| TV05 | Validità e versioni correnti distinte dalle basi storiche |
| TV06 | Verifica ripetibile con ambiente e limiti, oppure equivalente motivato |
| TV07 | Rettifiche e invalidazioni collegate all’originale |
| TV08 | Impatti, prove di non impatto e riuso per singolo esito |
| TV09 | Quadro, guardie, atti, insieme dei GR e autorità accertabili |
| TV10 | Decisione fondata e separata da esito, deroga e handoff |
| TV11 | Riferimenti relativi o custoditi, dati minimizzati, accesso dichiarato |
| TV12 | Ripresa del contesto e condizioni di avanzamento ricostruibili dal destinatario |

Registrare per ogni TV controllato posizione, risultato osservato e motivo di inapplicabilità o limite, quando presenti. La checklist non conferisce autorità.
