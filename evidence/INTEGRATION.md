# Integrazione con lifecycle e Quality Gate

Il modello ETS identifica e conserva i riscontri. Transizioni, competenze, valori delle guardie e aggregazione rimangono quelli adottati. Per ogni transizione, il responsabile richiama quadro, guardie, autorità, esito e riferimenti prima/dopo previsti da LC-03–LC-04. Si applicano inoltre le registrazioni specifiche della riga. [Catalogo lifecycle](../lifecycle/TRANSIZIONI.md) · [Catalogo Quality Gate](../quality/LIFECYCLE-INTEGRATION.md)

## Lifecycle

| Transizione | Registrazioni e riferimenti specifici |
| --- | --- |
| TM00 | Proposta identificata, ruolo PO, ambito e ID nuovo. |
| TM01 | Proposta, atto umano di concessione, condizioni, deleghe e data o condizione d’efficacia. |
| TM02 | Atto restrittivo, decorrenza, mandato e istanze o perimetri interessati. |
| TM03 | Atto di riattivazione, cessazione della causa, efficacia del medesimo mandato e fermo storico. |
| TM04 | Atto di cessazione, decorrenza, mandato e lavoro interessato. |
| TM05 | Ritiro o rifiuto della proposta, origine, autorità e motivo. |
| TM06 | Termine o condizione accertata, fonte del mandato e riscontro temporale. |
| TE00 | Nuova identità, designazione e perimetro amministrativo. |
| TE01 | AUT e LIB, baseline, assegnazioni, input, dipendenze, criteri e attestazione AVV. |
| TE02 | AUT e LIB, consegna versionata, fatto eseguito, criteri e riscontri di ESE. |
| TE03 | AUT e LIB, riscontri di PRO sulla versione candidata e base della revisione richiesta. |
| TE04 | AUT e LIB, PRO, fonte di NREV e APR e competenza AP per il seguito. |
| TE05 | AUT e LIB, PRO e fonti di NREV e NAPR. Eventuali atti limitati al controllo coperto. |
| TE06 | AUT, giudizio motivato di RV, piano correttivo nel perimetro e mappa d’impatto. |
| TE07 | AUT e LIB, PRO, revisione vigente e idonea, applicabilità APR e versione trasmessa. |
| TE08 | AUT e LIB, PRO, giudizio corrente e fonte NAPR. Copertura esplicitamente accettata se invocata. |
| TE09 | AUT e LIB, PRO, revisione se richiesta, autorità AP, atto favorevole, limiti e coperture accettate. |
| TE10 | Atto motivato di rinvio, autorità AP, versione e ambito. |
| TE11 | Atto motivato di rifiuto, autorità AP e versione rifiutata. |
| TE12 | AUT e LIB, PRO, RIV, APP, POS, attualità della versione, decisioni richieste e pendenze. |
| TE13 | Atto di rifiuto o annullamento, ambito, versioni, esiti storici e cause aperte residue. |
| TE14 | Annullamento con atto umano, ambito, autorità e fermo. Storia dei fatti già registrati. |
| TE15 | AUT e COR, delta o non conformità, prove precedenti, basi prima e dopo e analisi d’impatto. |
| TE16 | Nuovo atto sul medesimo perimetro, riferimenti di collegamento e decisioni sugli impatti. |
| TE17 | AUT, tutte le cause pertinenti, risoluzioni, atti e prove correnti per la ripresa del perimetro. |
| TI01 | Causa, riscontro originario, segnalante, perimetro e incertezze. Nuovo ID di occorrenza. |
| TI02 | Causa, evidenze di rimozione e nuovo controllo adeguato, relazione con l’originale. |
| TI03 | Causa, titolo preventivo, rischio, compensazioni, condizioni, valore dell’atto e riscontro originario. |
| TI04 | Nuovi dati con effetto sul perimetro, riferimenti storici e causa che permane aperta. |

La tracciabilità comprende tentativi negati o in attesa e motivi, senza registrarli come transizioni ammesse. La presenza di una riga di prova non attribuisce competenza o autorizzazione. Leggere INV01–INV13 per i vincoli sulla decisione e sulla storia. [Invarianti](../lifecycle/INVARIANTI.md)

## Quality Gate

| Oggetto | Riferimenti documentali e autorità |
| --- | --- |
| Definizione G e controllo CHK | Edizione, fonte, criterio, metodo, atteso, applicabilità, ambito e autorità. Il riferimento alla definizione concatena QG e PS senza duplicare il criterio |
| Esecuzione GR | Quadro e versione dell’oggetto. Per ogni controllo, verifica, osservato, riscontri, autorità, validità, applicabilità, esito storico e contributo. L11 e L13 mantengono il nesso con esecuzione e aggregato |
| Copertura eccezionale | Riferimenti al risultato originale, atto preventivo, compensazioni, rischio, risoluzione, accettazione AP per passaggio e validità. L19 e L20 conservano gli oggetti degli atti. QG-04 continua a governarli con NAPR |
| Insieme dei gate per guardia | Fonte ed edizione che individuano tutti i G/GR applicabili allo specifico passaggio, versione e perimetro. Il responsabile accerta l’inventario atteso e quello disponibile. Ogni esclusione ha un fondamento. Omissioni o applicabilità incerte restano visibili |
| Uso nello snapshot | Ogni GR e ogni riscontro autonomo sono collegati alla guardia e al quadro. L14 fissa la base e L15 associa la decisione. Si conserva anche un GR non favorevole o in parte coperto |
| Cambi e scadenze | Il responsabile conserva attività, esito e condizioni originali, valuta l’impatto sui GR, sulle guardie e sul passaggio, e registra il nuovo quadro |

Per più gate il decisore MUST registrare importanza e portata di ciascun contributo nel perimetro richiesto. Un gate favorevole non compensa una carenza accertata in un altro gate obbligatorio. Dati indeterminati restano tali, se nessuna carenza già determina il valore. Un gate escluso ha fondamento, la copertura eccezionale resta limitata al controllo accettato e controlli indipendenti si accertano a parte. Calcolo di V/F/? e autorità seguono QG-03, QG-04 e la matrice adottata.

| Guardia | Quadro ed evidenze da fissare |
| --- | --- |
| AVV | Mandato, ruoli, dipendenze, criteri, ingresso e GR richiesti |
| ESE | Artefatto identificato, fatto osservato, ambito e prontezza se pertinente |
| PRO | Criteri applicabili, GR attesi e rilevati, metodi, versioni, riscontri e atti di copertura |
| RIV | Fonte di applicabilità, verbale, versione, ruolo e indipendenza |
| APP | Fonte di applicabilità, atto umano, autorità e validità. Accettazioni limitate rimangono distinte |
| RIP | Cause pertinenti, verifiche e decisioni di risoluzione, prove correnti, condizioni e atto di ripresa |
| POS | Intento, versione finale, esiti, decisioni necessarie e pendenze |

P90 e G-901 forniscono il percorso semplice da CA-01 al confronto sui titoli e al contributo PRO. P91 espone una dipendenza da G2 e una ripresa per la singola causa. G-902 consente di distinguere esito storico negativo, compensazione, AP e accettazioni per TE17 e TE08. Le regole e i perimetri di ciascun esempio restano quelli della sua fonte. [P90](../protocols/examples/P90-dossier-documentale.md) · [P91](../protocols/examples/P91-verifica-pacchetto.md) · [G-901](../quality/examples/G-901-DOSSIER.md) · [G-902](../quality/examples/G-902-ARCHIVIO.md)
