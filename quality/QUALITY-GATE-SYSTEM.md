# SDP Quality Gate System

**Proposta 0.1.0** · WP-005 · Per revisione

Il sistema accerta se un insieme di requisiti applicabili ha riscontri adeguati per un perimetro, una versione e una decisione del lifecycle. Si applica dopo approvazione e adozione. Le fonti superiori determinano autorità, prescrizioni e validità. [Master Protocol](../MASTER-PROTOCOL.md) · [Protocol Standard](../protocols/PROTOCOL-STANDARD.md) · [Lifecycle adottato](../lifecycle/LIFECYCLE.md)

[Glossario](GLOSSARY.md) · [Standard e checklist](STANDARD.md) · [Risultati e aggregazione](RESULTS.md) · [Integrazione con il lifecycle](LIFECYCLE-INTEGRATION.md) · [Catalogo](CONTROL-CATALOG.md)

## QG-01 — Determinazione del gate

Prima della decisione, il responsabile dell’avanzamento (RA) MUST identificare fonte ed edizione applicabili, mandato, perimetro, oggetto e versione, passaggio richiesto, insieme completo dei requisiti e relativi controlli. L’autorità di verifica MUST accertare le condizioni e registrare i risultati secondo lo [standard](STANDARD.md). Un controllo richiesto resta visibile anche quando non è stato eseguito, risulta indeterminabile o ha cessato di essere utilizzabile. L’ambiguità fra fonti segue MP-01.3. Si applicano MP-03 e PS-06–PS-09 per formulazione, criteri, evidenze e responsabilità.

## QG-02 — Evidenze e giudizi

Per ciascun controllo applicabile, chi registra l’esito MUST identificare criterio, metodo, risultato atteso, risultato osservato, versione, riscontri, provenienza, autorità e limiti. Un PASS MUST avere riscontri pertinenti e sufficienti secondo MP-06.1–MP-06.2. Una dichiarazione di successo dell’agente o di un’altra persona ha soltanto il valore probatorio previsto da MP-06.1. Chi valuta MUST registrare l’assenza o insufficienza dei riscontri secondo il [modello dei risultati](RESULTS.md). Ruoli, indipendenza e riserve umane seguono MP-02 e MP-10.2. Un esecutore può produrre misure e ripetizioni verificabili nel proprio incarico. L’autorità incaricata del giudizio accerta l’adeguatezza per la propria decisione.

## QG-03 — Aggregazione e passaggio

Il responsabile del gate MUST applicare la matrice del [modello dei risultati](RESULTS.md) all’intero insieme dei controlli richiesti. Un singolo requisito applicabile scoperto impedisce un risultato favorevole, indipendentemente da quanti altri controlli passino. Un risultato del gate è un dato per le guardie. RA, Approver (AP) e altri decisori MUST verificare le condizioni e le competenze della singola transizione secondo LC-03–LC-04. L’esito tecnico, il giudizio di conformità secondo MP-12, gli atti autorizzativi e la decisione di passaggio restano registrazioni distinte.

## QG-04 — Deroga, copertura e scadenza

Il responsabile MUST conservare il risultato originario e tenere separati l’ammissibilità della deviazione e il suo effetto attuale. Una copertura eccezionale per il passaggio richiede tutti i seguenti elementi, riferiti allo stesso requisito, controllo, perimetro, versione e finestra di validità.

1. Fonte competente che ammette la deroga e compatibilità con le fonti superiori.
2. Atto preventivo dell’AP umano competente, con motivazione, condizioni, responsabili e durata o riesame secondo MP-08.
3. Accettazione documentata del rischio a carico del progetto da parte del Project Owner entro la propria autorità e prima dell’efficacia della deroga.
4. Evidenze ed esiti adeguati di tutti i controlli compensativi richiesti.
5. Accertamento di risoluzione della causa da parte di RA secondo MP-09.2 e TI03, con riscontro originario conservato.
6. Accettazione esplicita dell’AP umano competente che identifica il controllo coperto e il passaggio per cui viene accettato secondo MP-05.2.

L’autorizzazione della deroga e l’accettazione del controllo per il passaggio sono atti con oggetti distinti. Possono avere lo stesso supporto documentale quando sono identificati separatamente e si rispetta l’ordine delle condizioni. Per TE09 l’accettazione espressa può essere parte della motivazione FAV documentata dall’AP, con controlli coperti espliciti e acquisiti nel quadro coerente prima che il passaggio produca effetti. Una decisione futura o soltanto attesa lascia la copertura non dimostrata. Quando vale NAPR, l’AP competente MUST registrare un’accettazione limitata ai controlli e al passaggio. Tale atto non approva la consegna. RA MUST verificare la copertura prima di usare PRO o gli esiti di ripresa pertinenti. Quando scadenza, condizioni o perimetro fanno cessare la copertura, il controllo originario resta storico e il successivo passaggio richiede nuovi riscontri. LC-06 disciplina la nuova causa e l’eventuale ripresa. AUT, indipendenza, prerequisiti esterni e obblighi del Master seguono le rispettive fonti.

## QG-05 — Rivalutazione e regressioni

Per ogni cambiamento di codice, requisiti, architettura, dipendenze, configurazioni, dati, ambiente, metodo, criterio o versione, l’Implementation Engineer MUST identificare il delta e ogni esito, evidenza, decisione e copertura potenzialmente interessati. Chi propone il riuso MUST registrare versione di partenza e destinazione, differenze esaminate, nesso con criterio e metodo, riscontro dell’assenza d’impatto e valutatore. Il valutatore MUST verificare quell’assenza per ciascun esito. Quando l’impatto è reale o incerto, chi verifica MUST eseguire e registrare il controllo pertinente prima del riuso. Gli esiti originari restano legati alla versione originaria. Un nuovo riferimento di applicabilità non modifica il record storico.

Un riscontro che dimostra la perdita di un requisito prima soddisfatto è una regressione. Il responsabile MUST registrarla come non conformità sulla versione corrente, delimitarne il perimetro e applicare MP-07, MP-09, LC-05–LC-06, TE06 o TE15 quando pertinenti e TE17 se occorre ripresa. Per cambi formali aspettano le decisioni di MP-07.1. Un cambiamento di versione può richiedere nuova revisione, nuova approvazione o nuova decisione sulla copertura eccezionale. Si applicano INV04–INV06, INV10 e INV11.

## QG-06 — Proporzionalità

L’autorità che definisce il controllo MUST registrare un profilo motivato rispetto a impatto, complessità, rischio, reversibilità, incertezza, dipendenze e natura dell’artefatto. La profondità riguarda metodo, campione quando ammesso dal criterio, ambiente, diversità dei casi e capacità di ripetizione. I requisiti applicabili restano quelli della fonte competente. Se perimetro o applicabilità sono incerti, chi decide MUST ottenere il chiarimento o registrare il limite. I regimi di revisione, indipendenza e scostamento sono quelli delle fonti applicabili.

Per selezionare la profondità, il responsabile MUST identificare prima i criteri vincolanti e il delta. Il responsabile MUST valutare i sette fattori e usare il profilo più esigente reso necessario da uno di essi. Il profilo alto si applica con impatto o rischio alto, oppure difficile reversibilità. In loro assenza, dipendenze trasversali, complessità elevata o incertezza significativa richiedono il profilo intermedio. Il profilo circoscritto richiede confini e reversibilità dimostrabili. Se l’incertezza impedisce di escludere un profilo più esigente, il responsabile MUST chiarirla oppure mantenere la profondità richiesta dal caso plausibile e registrare il limite residuo. Il responsabile MUST collegare la scelta a metodo, copertura e prove, evitando medie tra fattori che nascondono un rischio determinante.

| Profilo descrittivo | Selezione e riscontri |
| --- | --- |
| Impatto circoscritto e reversibile, dipendenze stabili | Confronto mirato e prova identificabile del delta. Per una correzione tipografica può bastare il diff con verifica del testo o del riferimento interessato |
| Impatto trasversale o incertezza significativa | Controlli sui comportamenti interessati e sulle dipendenze, dati rappresentativi e casi negativi pertinenti |
| Alto impatto, rischio o irreversibilità | Controlli ripetibili in condizioni rappresentative e riscontri sui percorsi critici e di ripristino. Per modifiche all’autenticazione, verificare i requisiti di accesso applicabili e i casi di autorizzazione o diniego. Indipendenza e scostamenti seguono MP-02, MP-03 e MP-06 |

I profili descrivono la scelta del metodo. Le condizioni di ammissibilità e l’insieme dei requisiti derivano dai documenti di progetto e dalle fonti SDP.

## QG-07 — Interfacce future

| Work Package | Informazioni richieste |
| --- | --- |
| WP-006 | Identità di gate, controllo, criterio, metodo, artefatto e versione, fonte e ordine dei record. Riferimenti ai riscontri, provenienza e attori, atteso e osservato, validità corrente, ragioni di riuso, decisioni di deroga, copertura, rischi, collegamenti e limiti. Il modello stabilisce i riferimenti necessari alla decisione |
| WP-007 | P00 indicherà per fonte e perimetro quali gate adottati sono richiesti per le proprie transizioni, condizioni e versioni. Richiamerà i risultati, verificherà le guardie di competenza e conserverà l’evidenza della decisione secondo il lifecycle |

Il controllo locale verifica documenti e dati astratti. L’accertamento di fatti, identità e prove operative richiede le verifiche effettive e i controlli configurati nel contesto di applicazione.
