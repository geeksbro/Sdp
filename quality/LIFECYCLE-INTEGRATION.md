# Integrazione tra Quality Gate e lifecycle

I risultati del gate contribuiscono alle guardie adottate. Il catalogo di WP-004 resta la fonte dei passaggi, dei ruoli e delle condizioni. Un GR identifica la guardia e la transizione o il perimetro di decisione che sostiene. Il verificatore MUST ricalcolare il risultato sul quadro corrente. [Passaggi e guardie adottati](../lifecycle/TRANSIZIONI.md) · [Norma](QUALITY-GATE-SYSTEM.md) · [Risultati](RESULTS.md)

## Regola comune di composizione

Per una guardia con più gate richiesti il decisore MUST accertare l’insieme completo, includere tutti i contributi e accertare i fatti indipendenti dalla qualità. Un PASS sostiene il solo oggetto controllato. Con PASS_WITH_EXCEPTION si applicano QG-04 e il profilo della guardia. Un FAIL o un prerequisito della guardia smentito produce F. Se nessun requisito è accertato falso e restano dati pertinenti indeterminati, la guardia vale ?. Un gate NOT_APPLICABLE può essere escluso dall’insieme solo con fondamento confermato. La guardia vale V soltanto quando è dimostrata anche la sufficienza delle altre condizioni applicabili, comprese quelle autonome dal gate. Un risultato estraneo al quadro, alla transizione o alla versione corrente non sostiene la guardia. L’assenza accertata di un requisito richiesto vale F, l’applicabilità o pertinenza indeterminata vale ?.

L’affermazione di qualità non conferisce titolarità del mandato, autorità di firma o diritto di procedere. Il decisore MUST applicare tutte le guardie e LC-03–LC-04. Compliance documentata secondo MP-12 e restrizioni del lifecycle restano distinte dal Gate Result.

## Profili delle guardie

| Guardia | Controlli e informazioni necessari | V | F | ? | Autorità e prove |
| --- | --- | --- | --- | --- | --- |
| AVV | Ingresso, perimetro, ruoli, versioni, provenienza, input, dipendenze e criteri | Controlli d’ingresso ordinari adeguati e premesse di AVV dimostrate | Input, dipendenza, ruolo o altro prerequisito accertato assente o invalido | Identità, fonte o applicabilità non determinata | Responsabile dell’avvio verifica. RA decide TE01 con mandato, baseline, assegnazioni e riscontri |
| ESE | Fatto eseguito, consegna identificata e versionata, riscontri disponibili ai verificatori. Controllo di prontezza se prescritto | Consegna e fatto eseguito documentati, controllo ordinario di prontezza se richiesto | Consegna o identificazione accertata assente, oppure prova di esecuzione insufficiente | Contenuto consegnato o perimetro indeterminabile | Esecutore produce consegna e riscontri. RA accerta. Servono riferimenti, versioni e perimetro consegnato |
| PRO | Insieme completo dei controlli richiesti, esiti e prove correnti, versioni e coperture | PASS o PASS_WITH_EXCEPTION su tutti i requisiti pertinenti, rispettando QG-04. Ogni esclusione è fondata | Almeno un requisito scoperto accertato, prova richiesta mancante, insufficiente o invalida, oppure copertura inefficace di una carenza certa | Requisiti, riscontri o applicabilità irrisolti senza un difetto già determinante | Verificatore attesta esiti. RA o AP accerta secondo la transizione. Servono CA, risultati, EV, validità, atti e controlli compensativi |
| RIV | Applicabilità della revisione, versione, idoneità e indipendenza del Reviewer, giudizio motivato | Se REV, giudizio adeguato documentato di RV idoneo. Se NREV, esclusione documentata. Gate pertinente ordinario se previsto | Giudizio inadeguato, mancante quando richiesto o inidoneità accertata | Applicabilità o indipendenza non dimostrabile, oppure riscontri in conflitto | RV emette il giudizio. RA o AP accerta secondo la transizione. Servono verbale, oggetto, versione, prove di assegnazione e indipendenza |
| APP | Applicabilità dell’approvazione, atto, autorità, oggetto, versione e ambito | Se APR, approvazione favorevole documentata da AP umano competente. Se NAPR, esclusione documentata. Gate pertinente ordinario se previsto | Atto richiesto accertato assente, rifiutato, invalido o di autorità inidonea | Applicabilità, competenza o efficacia indeterminabile | AP per l’atto, RA per TE12. Servono decisione, delega, ambito, validità e base di giudizio |
| RIP | Tutte le cause pertinenti, nuova verifica, risoluzioni, sospensioni cessate, prove attuali e ordine coerente | Presupposti RIP accertati e PASS o PASS_WITH_EXCEPTION sulle verifiche pertinenti alla ripresa. QG-04 per i controlli eccezionalmente coperti | Causa pertinente aperta, restrizione attiva, compensazione o verifica richiesta non adeguata, risoluzione inefficace | Pertinenza, ordine, versione o stato di una causa non chiariti | RA accerta e registra TE17. Servono riferimenti I, TI02 o TI03, versione corrente, compensazioni e atti di ripresa |
| POS | Intento positivo sulla versione corrente e record finale con esiti, decisioni e pendenze. Controllo di completezza se previsto | Intento e record finale identificati e completi, controllo ordinario quando richiesto | Intento negativo, versione smentita o record richiesto accertato incompleto | Intento, riferimenti o completezza non determinabili | RA accerta record e riferimenti di chiusura. PRO, RIV e APP mantengono valutazioni autonome |

Per AVV, ESE, RIV, APP e POS, un controllo con copertura eccezionale può riguardare un altro obbligo e alimentare PRO quando applicabile. Il profilo della guardia continua a richiedere la prova del fatto, della decisione o dell’autorità che le è propria. Una copertura identificata come estranea e proposta come sostituto di un riscontro richiesto è un’insufficienza accertata per quel contributo. La guardia vale F finché manca il riscontro richiesto.

## Matrice delle transizioni interessate

La riga di ciascuna coppia Transizione–Guardia applica integralmente il profilo omonimo, che fornisce informazioni, controlli, valori V/F/? e prove. La colonna «Nel passaggio» identifica il perimetro del controllo e l’eventuale condizione aggiuntiva.

| Transizione | Guardia | Nel passaggio | Competenza e prova specifica |
| --- | --- | --- | --- |
| TE01 | AVV | Controlli d’ingresso prima di E1. AUT e LIB restano autonomi | RA usa riscontri e designazione del responsabile dell’avvio |
| TE02 | ESE | Consegna identificabile alla verifica in E2. I controlli tecnici finali possono ancora essere da eseguire | RA usa consegna, versione e riscontri prodotti dall’esecutore |
| TE03 | PRO | Controlli pertinenti all’invio a revisione quando REV è dimostrata | RA usa GR correnti, riscontri di verifica e accettazioni eccezionali per il perimetro |
| TE04 | PRO | Controlli pertinenti all’invio ad AP con NREV e APR. Una futura approvazione dell’artefatto non fornisce oggi copertura | RA usa GR, base di NREV/APR e atti QG-04 già efficaci |
| TE05 | PRO | Controlli per preparare la chiusura con NREV e NAPR | RA verifica GR ed eventuale accettazione limitata del controllo da AP, senza approvazione ordinaria |
| TE07 | PRO | Prove ancora valide per il perimetro inoltrato ad AP dopo la revisione | RA usa GR correnti per la versione rivista |
| TE07 | RIV | Revisione richiesta con esito adeguato prima dell’invio | RA usa atto di RV e riscontri di indipendenza/versione |
| TE08 | PRO | Verifiche per preparare la chiusura con NAPR | RA usa GR e, per un controllo coperto, atto limitato di AP secondo QG-04 |
| TE08 | RIV | Revisione richiesta e adeguata per la versione da chiudere | RA associa verbale e versione alla base di PRO |
| TE09 | PRO | Controlli richiesti per l’approvazione, inclusi quelli coperti espressamente accettati | AP accerta GR. L’accettazione in FAV è documentata prima dell’effetto del passaggio secondo QG-04 |
| TE09 | RIV | REV con giudizio adeguato, oppure NREV documentata secondo il percorso | AP usa verbale o fonte di esclusione pertinente |
| TE12 | PRO | Verifiche di uscita ricontrollate sulla versione finale, compresa validità di ogni accettazione eccezionale | RA usa GR correnti e atti QG-04, anche con NAPR |
| TE12 | RIV | Attualità del giudizio di revisione, quando richiesto | RA usa verbale corrente o fonte NREV |
| TE12 | APP | Attualità dell’approvazione, quando richiesta | RA usa atto di AP o fonte NAPR. L’accettazione di una deroga non è approvazione della consegna |
| TE12 | POS | Intento positivo e registrazione di chiusura per lo stesso quadro | RA usa record finale completo |
| TE17 | RIP | Controlli adeguati alle sole operazioni da riprendere e tutte le cause risolte, con AUT e APER | RA associa riscontri alle cause, atti e snapshot di ripresa |

Le altre transizioni adottate non consumano queste sette guardie. Gli esiti e le evidenze possono alimentare le rispettive condizioni proprie, ad esempio CAM in TE15, ORD in TI02 ed ECC in TI03. Un PASS_WITH_EXCEPTION per PRO non rende LIB vera mentre è attiva una restrizione o manca la ripresa.
