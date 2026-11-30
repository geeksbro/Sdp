# Risultati e matrice di aggregazione

Il responsabile MUST mantenere distinti i seguenti dati e i fatti che li fondano. Le valutazioni correnti sono riferite a oggetto, versione, passaggio, fonte e quadro di decisione. La comparsa di un nuovo dato apre una rivalutazione e conserva la storia. [Norma](QUALITY-GATE-SYSTEM.md) · [Integrazione](LIFECYCLE-INTEGRATION.md)

## Livelli del risultato

| Livello e valore | Significato e condizione | Riscontro e autorità | Effetto corrente e rivalutazione |
| --- | --- | --- | --- |
| Applicabilità A | Obbligo richiesto nel perimetro | Fonte ed edizione, criterio e fatto di ingresso. Autorità di verifica per il riscontro, titolare competente per dubbi sulla fonte | Il controllo entra in aggregazione. Riesaminare se cambia la fonte o il fatto |
| Applicabilità N · NOT APPLICABLE | Fonte e fatto documentato escludono il controllo | Riferimento preciso e motivazione accertata dall’autorità di verifica | ESCLUSO. Se manca il fondamento, usare ?. Dati contrari o discordanti devono essere riconciliati |
| Applicabilità ? | Appartenenza ai requisiti non accertabile | Fonte incompleta, fatto ignoto o conflitto registrato. Risolvere secondo MP-01.3 | DUBBIO. Rivalutare dopo chiarimento |
| Esecuzione · PASS | La verifica ha riscontrato l’atteso | Valori osservati, metodo, versione e riscontri sufficienti associati all’esecutore e al verificatore | SOSTENUTO solo con validità e prova correnti. Rivalutare secondo QG-05 |
| Esecuzione · FAIL | Un riscontro dimostra che l’atteso del controllo non è soddisfatto | Dato osservato e riferimento conservati dall’esecutore e dal verificatore | NEGATIVO se utilizzabile. COPERTO soltanto per un passaggio con QG-04 dimostrata. Per il prodotto, classificare la violazione secondo MP-12 |
| Esecuzione · NOT EXECUTED | È accertato che il controllo richiesto non è stato eseguito entro il passaggio | Registro, assenza accertata o riscontro di interruzione pertinente. Verifica dell’autorità assegnata | NEGATIVO per il passaggio richiesto. Eseguire il controllo o trattare la causa secondo MP-05.2 e MP-09.2 |
| Esecuzione · INDETERMINATE | Il risultato non è ricostruibile o il metodo non consente di decidere | Fatti e limiti documentati dall’autorità di verifica. Include l’esito di esecuzione non accertato | DUBBIO, salvo una carenza probatoria obbligatoria già accertata. Acquisire o ripetere i riscontri |
| Validità · VALID | Il riferimento è utilizzabile per questo quadro | Versione, ambiente, metodo, attore, provenienza e sufficienza accertati. Un riuso richiede QG-05 | Permette di usare un esito storico per la decisione corrente. Vale nei confini accertati |
| Validità · INVALID | Una condizione necessaria di utilizzabilità è smentita | Versione non coperta, riscontro compromesso, causa di obsolescenza o altro limite dimostrato. Autorità di verifica | NEGATIVO per il passaggio anche con PASS storico. Raccogliere nuovo riscontro o validare il riuso secondo QG-05 |
| Validità · UNKNOWN o NOT EVALUATED | Per UNKNOWN l’utilizzabilità è ignota. Per NOT EVALUATED la verifica di validità non si applica a un risultato inesistente o a un controllo escluso | Mancanza o incertezza esplicitate dall’autorità di verifica | UNKNOWN lascia il contributo DUBBIO, salvo carenza già accertata. NOT EVALUATED lascia efficace la classificazione di applicabilità o mancata esecuzione |
| Prove discordanti | Riscontri correnti per la stessa decisione si contraddicono senza una nuova verifica che li riconcili | ID dei riscontri, area in disputa e ruoli. Valutazione indipendente quando richiesta | DUBBIO per il controllo in disputa. Conservare le altre carenze accertate e ripetere o chiarire |
| Trattamento · COPERTO | Una risoluzione eccezionale e l’accettazione richiesta da QG-04 sono valide per la decisione | Atti umani, evidenze compensative, rischio e TI03. RA controlla la copertura corrente | Può sostenere il passaggio come eccezione. La scadenza o un delta invalida il sostegno finché rivalutato |
| Restrizione · BLOCKED | Un fatto distinto limita la facoltà di avanzare | Impedimento I, restrizione del mandato o effetto pendente di ripresa, registrati nel lifecycle | Non è un Gate Result. Può coesistere con un gate PASS. Si applicano LIB, RIP e le altre guardie pertinenti |

L’autorità di verifica MUST distinguere una prova **mancante** o **insufficiente** accertata da un dato probatorio **ignoto**. L’assenza accertata di una prova richiesta o una mera dichiarazione come unico sostegno è un difetto certo della condizione di passaggio. Un esito di verifica non accertabile o due osservazioni attuali incompatibili richiedono invece chiarimento. Un successivo retest valido ha un proprio riscontro e può sostenere la decisione corrente quando la fonte e la cronologia lo rendono pertinente. L’esecuzione più recente in ordine dichiarato, da sola, non risolve una contraddizione.

## Contributo di ciascun controllo

Il verificatore MUST applicare le condizioni nell’ordine seguente.

| Ordine | Condizione corrente | Contributo |
| --- | --- | --- |
| CC01 | Inapplicabilità dimostrata e coerente con la fonte | ESCLUSO |
| CC02 | Applicabilità o fonte indeterminata, inapplicabilità senza fondamento, oppure risultati pertinenti discordanti e irrisolti | DUBBIO |
| CC03 | Applicabile, PASS con prova sufficiente e valida per la versione, direttamente o con riuso verificato | SOSTENUTO |
| CC04 | Applicabile, esito negativo o carenza accertata per il controllo, riconducibili a una causa registrata con tutti i requisiti di QG-04 dimostrati | COPERTO |
| CC05 | Applicabile e carenza accertata. Include FAIL dimostrato, NOT EXECUTED, prova mancante o insufficiente, INVALID e riuso senza il necessario riscontro quando tale assenza è accertata | NEGATIVO |
| CC06 | Applicabile e informazione residua insufficiente per decidere | DUBBIO |

Quando una carenza certa è già registrata, l’assenza o l’incertezza sulla deroga lascia il controllo NEGATIVO. Una fonte che vieta la deroga, un atto tardivo, la mancata accettazione del rischio, una compensazione inadeguata o la perdita di validità non forniscono copertura. Se il dato corrente di una versione cambia, il verificatore MUST rivalutare la relazione con il riscontro e la deroga, mantenendo i valori storici. Un giudizio in disputa resta DUBBIO sul requisito a cui si riferisce. L’eventuale carenza indipendente e certa di un altro requisito conserva il valore NEGATIVO.

## Matrice di aggregazione

L’autorità di verifica registra l’insieme dei controlli per gate, condizione e versione. Un gate è **N** solo con esclusione dimostrata e coerente con i requisiti applicabili. Un contrasto irrisolto fra fonti che ne condizionano l’applicabilità produce **?**. **A** indica gate applicabile.

Per la matrice **Neg** vale 1 se un controllo richiesto è NEGATIVO o se è accertata l’omissione di un controllo richiesto dall’insieme. **Dub** vale 1 se c’è un DUBBIO o l’insieme dei requisiti resta indeterminato. **Attivi** vale 1 se vi è almeno un controllo applicabile accertato. **Cop** vale 1 se almeno un controllo è COPERTO. L’asterisco indica qualunque valore. Il responsabile MUST usare la prima riga corrispondente e conservare tutti i contributi, anche quando una sola carenza determina l’aggregato.

| ID | Gate | Neg | Dub | Attivi | Cop | Gate Result |
| --- | --- | --- | --- | --- | --- | --- |
| AG01 | N | * | * | * | * | NOT_APPLICABLE |
| AG02 | * | 1 | * | * | * | FAIL |
| AG03 | ? | 0 | * | * | * | INDETERMINATE |
| AG04 | A | 0 | 1 | * | * | INDETERMINATE |
| AG05 | A | 0 | 0 | 0 | * | INDETERMINATE |
| AG06 | A | 0 | 0 | 1 | 1 | PASS_WITH_EXCEPTION |
| AG07 | A | 0 | 0 | 1 | 0 | PASS |

Un gate A senza controlli applicabili produce INDETERMINATE. Si corregge o si documenta l’inapplicabilità del gate con una fonte competente. In caso di conflitto limitato a un sottoinsieme, AG02 resta applicabile a un difetto indipendente accertato. L’aggregazione usa congiunzione di requisiti e precedenza di cause. Punteggi, percentuali e medie hanno valore descrittivo quando ammessi, senza compensare un requisito scoperto.

| Gate Result | Lettura per la decisione | Riscontro, autorità ed effetti |
| --- | --- | --- |
| PASS | Requisiti applicabili sostenuti da verifiche ordinarie | GR, contributi e prove correnti. Il verificatore attesta i risultati. Chi decide il passaggio verifica le altre condizioni |
| PASS_WITH_EXCEPTION | Tutti i requisiti applicabili sono sostenuti o eccezionalmente coperti | GR con prove e atti di QG-04, compresi esiti storici negativi. Utilizzabile per PRO o per una ripresa pertinente secondo la matrice lifecycle |
| FAIL | Almeno un requisito applicabile resta scoperto con riscontro determinato | GR con carenza e prove, registrazione da parte del verificatore e gestione del perimetro da parte di RA secondo MP-09. Il passaggio richiesto resta insoddisfatto |
| INDETERMINATE | I dati pertinenti o l’insieme dei requisiti non permettono il giudizio positivo, con nessun difetto indipendente già determinante | Registrare fonte, dubbi e fatti disponibili. RA lascia in attesa il giudizio per il perimetro colpito |
| NOT_APPLICABLE | Il gate è escluso con evidenza della condizione | Registrare fonte, oggetto e motivo. Chi valuta le guardie dimostra, separatamente, quali altri gate o obblighi restano applicabili |

Ogni Gate Result MUST essere rivalutato quando cambiano fonte, perimetro, versione, prove, applicabilità o copertura. Un mancato requisito in FAIL o INDETERMINATE si gestisce secondo MP-09 e LC-06 quando incide sul passaggio. La conformità secondo MP-12, l’efficacia del mandato e la competenza decisionale rimangono valutazioni distinte.
