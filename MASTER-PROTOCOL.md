# SDP Master Protocol

**Edizione candidata 0.1.0 (Foundation)** · WP-002-R1 · Per revisione

Il Master Protocol definisce come SDP adotta, interpreta, applica e modifica le proprie regole. Si applica a persone e agenti AI in qualunque ambiente di sviluppo. Diventa una fonte normativa applicabile quando è approvato e adottato in una baseline identificata. La consegna del testo candidato avvia la revisione.

Una *baseline* è l’insieme identificabile delle versioni approvate di norme, requisiti, criteri e decisioni applicabili a un perimetro. Un *mandato* affida un’attività e specifica i suoi confini decisionali e operativi. I riferimenti MP-01–MP-12 identificano i domini normativi.

## MP-01 Authority Model

**MP-01.1 — Precedenza.** Chi applica SDP MUST rispettare la seguente precedenza. Una fonte inferiore MUST rispettare le fonti superiori e MAY precisarle dove queste lasciano margine.

1. Obblighi esterni applicabili, comprese le leggi, i vincoli contrattuali e di sicurezza vincolanti e i limiti dell’ambiente operativo.
2. Edizione del Master Protocol approvata e adottata.
3. Protocolli SDP subordinati, approvati e applicabili alla baseline.
4. Baseline di progetto approvata, inclusi requisiti, criteri di accettazione e decisioni architetturali applicabili.
5. Mandato autorizzato del Work Package, che seleziona e delimita il lavoro nel rispetto dei livelli superiori.

**MP-01.2 — Autorizzazione umana.** Il mandato operativo MUST provenire dal Project Owner o da un delegato umano autorizzato. Tramite il mandato, il Project Owner o il delegato umano MAY sospendere o restringere attività e esercitare le facoltà previste dalla baseline. Una richiesta che cambia una baseline MUST seguire MP-07. Una richiesta di deroga MUST seguire MP-08. Un’istruzione umana in conflitto MUST essere rispettata nella misura in cui sospende il lavoro o impone un limite più restrittivo. Chi esegue il mandato MUST sospendere la parte incompatibile secondo MP-01.3. Il Project Owner MAY cessare l’adozione di SDP per il progetto con una decisione documentata e prospettica, nel rispetto degli obblighi esterni. Le precedenti dichiarazioni di conformità restano riferite alla loro baseline storica. Il Project Owner del progetto che mantiene SDP è il titolare del Master Protocol e MUST assegnare la titolarità dei protocolli subordinati. L’autorità di decidere sull’adozione di SDP nel progetto spetta al relativo Project Owner.

**MP-01.3 — Conflitti.** Chi rileva un conflitto MUST registrare fonti, versioni, perimetro e conseguenze e sospendere la parte coinvolta. Il System Architect MUST proporre un’interpretazione compatibile con la precedenza o una correzione, indicando le disposizioni interessate. Il titolare umano della fonte, tramite l’autorità prevista per quella decisione, MUST risolvere gli eventuali dubbi di applicabilità. Nel risolvere fonti di pari livello, l’autorità competente MUST applicare l’eventuale precedenza specifica già approvata. In sua assenza, l’autorità MUST chiarire o aggiornare esplicitamente le fonti. L’Implementation Engineer MUST NOT riprendere la parte sospesa finché manchi una risoluzione documentata o un mandato valido per il lavoro da riprendere. Il lavoro indipendente MAY proseguire se è già autorizzato.

## MP-02 Governance Model

**MP-02.1 — Ruoli.** La tabella definisce competenze e responsabilità dei ruoli. La stessa persona o lo stesso agente MAY svolgere attività per più ruoli alle condizioni di MP-02.2. Per ogni decisione rilevante il progetto MUST poter identificare chi agisce, in quale ruolo e con quale ambito di delega.

| Ruolo | Responsabilità e autorità |
| --- | --- |
| Project Owner | Stabilisce obiettivi e perimetro, assegna le responsabilità, autorizza i Work Package e decide sulle modifiche di prodotto e sull’accettazione dei rischi di progetto entro la sua autorità. |
| System Architect | Definisce o propone l’architettura e l’interpretazione tecnica, valuta l’impatto di modifiche e conflitti e decide nei limiti della delega ricevuta. Per le modifiche alla baseline, vedere MP-07. |
| Implementation Engineer | Esegue il mandato, prepara gli artefatti, svolge e registra le verifiche, segnala gli scostamenti e consegna per la revisione. |
| Reviewer | Valuta artefatti ed evidenze rispetto alla baseline e comunica rilievi, limiti ed esito della revisione. |
| Approver | Assume la decisione documentata di accettare, respingere o rinviare una consegna entro il perimetro assegnato, sulla base della revisione e delle evidenze. |

**MP-02.2 — Cumulo e indipendenza.** Il progetto MUST dichiarare il cumulo e identificare l’artefatto o l’evidenza, la versione e la decisione da assumere prima della revisione o dell’approvazione. Reviewer e Approver MUST essere indipendenti da chi ha contribuito materialmente all’oggetto del rispettivo giudizio. Un contributo è materiale quando determina o modifica direttamente un contenuto, una scelta o un’evidenza su cui verte quel giudizio.

Definire obiettivi, requisiti o mandato è un contributo alla loro formulazione. Quando questi elementi costituiscono criteri di riferimento, tale contributo da solo è compatibile con il giudizio su un’implementazione altrui. Valutare la formulazione dei requisiti è una decisione distinta. Progettare l’architettura è un contributo alle scelte architetturali. Implementare direttamente è un contributo all’artefatto implementato. L’autoverifica produce riscontri dell’implementatore. Il Reviewer MAY ripetere un controllo per verificare i risultati altrui. Quando il giudizio riguarda un’evidenza prodotta dal soggetto stesso, si applica il criterio di indipendenza su quell’evidenza.

Il Project Owner e l’Approver MAY coincidere per la consegna di un’implementazione altrui se risultano soddisfatte le condizioni di indipendenza e la decisione si fonda sulla revisione richiesta. Il System Architect MAY svolgere la revisione dell’implementazione rispetto a un’architettura assunta come riferimento se è indipendente dalla parte implementata e dalle evidenze sottoposte al suo giudizio. Se ha contribuito materialmente alle scelte architetturali, MUST NOT presentare una valutazione di quelle scelte come revisione indipendente. Per una consegna che richiede entrambi i giudizi, il progetto MUST distinguerne perimetro ed esito.

Nel modello con una persona Project Owner e Approver, un agente AI System Architect e Reviewer e un altro agente AI Implementation Engineer, la persona MAY approvare l’implementazione dopo una revisione indipendente nel perimetro appena definito. Se è richiesta anche la valutazione indipendente dell’architettura, il progetto MUST affidare quel giudizio a un Reviewer idoneo per quell’oggetto. L’Approver che ha contribuito materialmente all’oggetto della decisione MUST astenersi. Per l’approvazione di una consegna, della baseline o di un’eccezione MUST essere rispettata la riserva umana di MP-10.2.

Reviewer e Approver MAY coincidere per un esito a rischio contenuto se restano indipendenti dall’oggetto valutato e l’assegnazione è documentata. Per decisioni ad alto rischio Reviewer e Approver MUST essere distinti anche tra loro. Se il rischio resta incerto, il progetto MUST NOT cumulare i due ruoli. Il Project Owner MUST motivare la classificazione del rischio considerando impatto, incertezza e reversibilità. Chi ha svolto il lavoro MAY effettuare autoverifiche come Implementation Engineer e MUST NOT presentarle come revisione indipendente. Se manca un soggetto idoneo, la decisione interessata MUST rimanere in sospeso.

## MP-03 Normative Language

**MP-03.1 — Parole chiave.** Nel testo prescrittivo SDP l’autore MUST esprimere obblighi, divieti, raccomandazioni e facoltà con le parole chiave in maiuscolo. Definizioni e condizioni di applicabilità determinano il significato e il perimetro delle regole. Citazioni, spiegazioni, esempi e menzioni delle parole chiave hanno funzione esplicativa. La forza normativa di un obbligo esterno si determina secondo la fonte competente.

| Termine | Significato in SDP |
| --- | --- |
| MUST | Obbligo vincolante quando la regola è applicabile. |
| MUST NOT | Divieto vincolante quando la regola è applicabile. |
| SHOULD | Condotta attesa. Uno scostamento è ammesso se il responsabile documenta perché è adeguato e valuta gli effetti nel perimetro della propria autorità. |
| SHOULD NOT | Condotta da evitare. È ammessa con motivazione e valutazione degli effetti documentate nel perimetro della propria autorità. |
| MAY | Facoltà esercitabile nel perimetro già autorizzato e nel rispetto delle altre regole applicabili. |

**MP-03.2 — Formulazione.** Una prescrizione SDP MUST rendere identificabili condotta, soggetto responsabile e condizioni di applicabilità, nel testo o nel contesto immediato. Chi rileva una formulazione SDP che appare prescrittiva ma è priva della parola chiave MUST segnalarla al titolare della fonte e MUST NOT usarla da sola per imporre, autorizzare o valutare una condotta. Le prescrizioni esplicite e le definizioni e condizioni a cui si riferiscono continuano a valere. Se l’ambiguità incide sull’attività autorizzata o sul giudizio, il responsabile MUST sospendere la parte interessata secondo MP-01.3. Il titolare della fonte MUST chiarire se il testo ha funzione esplicativa, definisce una condizione o richiede una prescrizione esplicita. Ogni variazione di significato MUST seguire MP-07 e MP-11. I termini e l’uso delle maiuscole sono ispirati a BCP 14. SDP definisce la propria semantica operativa e usa le RFC come riferimenti concettuali. [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119.html) · [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174.html)

## MP-04 Lifecycle Principles

**MP-04.1 — Avvio ed esecuzione.** Il responsabile dell’avvio MUST identificare mandato, baseline applicabile, ruoli, dipendenze necessarie e criteri di accettazione. L’Implementation Engineer MUST operare entro tali confini e registrare decisioni significative e scostamenti.

**MP-04.2 — Verifica, revisione e approvazione.** L’Implementation Engineer MUST confrontare i risultati con i criteri applicabili e consegnare gli esiti osservati. Il Reviewer MUST valutare l’adeguatezza di artefatti ed evidenze. L’Approver MUST motivare la decisione in base alla revisione, al rischio residuo e a MP-05.

**MP-04.3 — Sospensione, correzione e completamento.** Il responsabile MUST sospendere le attività coinvolte se un impedimento o un conflitto ne compromette l’esecuzione autorizzata o la verifica. Dopo una correzione, l’Implementation Engineer MUST riesaminare gli impatti e ripetere i controlli interessati. Il completamento del protocollo MUST essere registrato con perimetro, risultato, decisioni richieste e questioni residue. Chi registra un completamento con esito positivo MUST accertare che verifiche, revisione e approvazione richieste abbiano esito adeguato. In caso di chiusura per annullamento o rifiuto, MUST registrare l’esito effettivo. La sequenza concreta dipende dai protocolli applicabili.

## MP-05 Transition Control

**MP-05.1 — Significato degli esiti.** Il soggetto responsabile MUST registrare separatamente le condizioni rilevanti per la decisione.

| Condizione | Significato |
| --- | --- |
| Eseguito | Il lavoro è stato svolto e l’artefatto o l’esito operativo è identificabile. |
| Verificato | I controlli applicabili sono stati eseguiti e gli esiti osservati sono registrati, inclusi gli eventuali fallimenti. |
| Revisionato | Il Reviewer ha valutato artefatti ed evidenze e ha registrato il proprio giudizio. |
| Approvato | L’Approver competente ha accettato esplicitamente un perimetro e una versione identificabili. |

**MP-05.2 — Decisione di passaggio.** Per approvare, l’Approver MUST accertare che verifiche e revisione richieste abbiano esito adeguato, che i blocchi siano risolti e che ogni scostamento accettato abbia un fondamento applicabile. Una verifica richiesta fallita, assente o invalida MUST bloccare l’approvazione del perimetro interessato finché il responsabile non accerta una delle seguenti risoluzioni secondo MP-09.2.

- **Risoluzione ordinaria.** L’Implementation Engineer MUST correggere il problema o la causa della mancata verifica, ripetere i controlli interessati o eseguire quelli mancanti, produrre evidenze valide per la versione interessata e rivalutare l’esito. Il blocco si risolve quando gli esiti richiesti sono adeguati. La risoluzione ordinaria è disponibile senza deroga.
- **Risoluzione eccezionale.** Il responsabile MUST accertare la derogabilità della disposizione sottostante e la validità della deroga autorizzata secondo MP-08. I controlli compensativi eventualmente richiesti MUST essere eseguiti con esito adeguato e il rischio residuo MUST essere registrato secondo MP-08.2. La deroga incide solo sul blocco per il perimetro cui si applica.

In entrambe le risoluzioni, il responsabile MUST conservare il riscontro originario, inclusi fallimento, assenza o invalidità della verifica, e registrare il nuovo esito e la ragione della rimozione del blocco. Il passaggio che richiede un nuovo mandato MUST attendere l’autorizzazione esplicita del Project Owner o del delegato umano competente. Esecuzione, verifica, revisione e approvazione della consegna, anche con esito positivo, MUST NOT essere interpretate come tale autorizzazione.

## MP-06 Evidence Policy

**MP-06.1 — Tipi di evidenza.** Chi presenta un esito MUST indicare il tipo e la portata dell’evidenza su cui si basa e MUST NOT usare una mera dichiarazione, propria o altrui, come unica prova dell’esito di una verifica richiesta.

| Tipo | Cosa documenta |
| --- | --- |
| Dichiarazione | Attesta quanto sostiene una persona o un agente. |
| Osservazione | Registra un riscontro diretto e il contesto sufficiente per interpretarlo. |
| Risultato di test | Collega il controllo eseguito all’esito atteso e a quello ottenuto, inclusi errori o condizioni parziali. |
| Artefatto prodotto | Dimostra disponibilità, contenuto o versione osservabile. La correttezza dipende dai controlli pertinenti. |
| Verifica riproducibile | Consente al Reviewer di ripetere il controllo con input, ambiente e istruzioni sufficienti oppure con un metodo equivalente dichiarato. |
| Approvazione documentata | Attesta una decisione competente, il suo perimetro e le condizioni. La verifica tecnica si fonda sulle evidenze esaminate. |

**MP-06.2 — Sufficienza.** Chi sostiene un esito MUST associare evidenze pertinenti al criterio, alla versione verificata, al metodo, al risultato osservato e ai limiti significativi. Il Reviewer MUST valutarne validità e sufficienza in proporzione all’impatto, all’incertezza e alla reversibilità. Gli esiti ad alto rischio SHOULD essere verificabili da un soggetto indipendente con una ripetizione o un controllo equivalente. Se evidenza e pretesa hanno perimetri diversi, la conclusione MUST essere limitata a ciò che l’evidenza copre. Un controllo mancante MUST essere dichiarato come tale.

## MP-07 Change Control

**MP-07.1 — Iterazione interna e modifica formale.** L’Implementation Engineer MAY modificare un artefatto di lavoro, anche già verificato, entro il mandato vigente quando l’iterazione lascia intatte le norme applicabili, i requisiti approvati, le decisioni vincolanti, i criteri di accettazione, la baseline approvata e il perimetro del mandato. L’iterazione interna è coperta dall’autorizzazione vigente. L’Implementation Engineer MUST rivalutare le evidenze interessate secondo MP-07.2. L’approvazione della consegna rimane disciplinata da MP-05.

Chi propone una modifica a uno di quei vincoli, inclusa la sostituzione di una versione dell’artefatto fissata nella baseline approvata, MUST identificare la versione di partenza, la proposta, la motivazione, il perimetro, le dipendenze e gli impatti su rischi ed evidenze. Il System Architect MUST valutare gli impatti tecnici e normativi. Il Project Owner o il delegato competente MUST decidere sulle modifiche ai requisiti e al perimetro del progetto. Se la modifica aggiorna la baseline, l’Approver competente MUST approvare l’aggiornamento prima che diventi efficace. Per le norme, il titolare umano della fonte o il suo delegato MUST decidere dopo la revisione e nel rispetto di MP-02. Il Project Owner o il delegato umano autorizzato MUST autorizzare esplicitamente ogni modifica al perimetro del mandato prima di eseguirla. Quando una modifica tocca sia la baseline sia il mandato, MUST essere soddisfatte entrambe le condizioni. L’Implementation Engineer MAY esplorare una proposta se il mandato vigente lo consente e MUST NOT applicarla come vincolante o eseguirla fuori perimetro prima delle decisioni richieste.

**MP-07.2 — Rivalutazione.** Per ogni modifica, interna o formale, l’Implementation Engineer MUST identificare le evidenze, le verifiche, le revisioni e le approvazioni interessate per la versione modificata. Gli esiti precedenti MUST restare associati alla versione originale. Un esito MAY essere riutilizzato solo se l’assenza d’impatto è motivata e verificata per quel controllo. Se l’impatto sussiste o è incerto, l’Implementation Engineer MUST trattare l’esito precedente come insufficiente per la versione modificata, ripetere i controlli necessari e registrare i nuovi esiti prima di usarli per una nuova decisione. Il responsabile di ciascuna revisione o approvazione richiesta MUST riesaminare il perimetro interessato prima che l’esito sia usato per la versione modificata. La decisione risultante MUST riflettere il perimetro rivalutato.

## MP-08 Exception Handling

**MP-08.1 — Ammissibilità.** Una deviazione da un obbligo o divieto MUST essere autorizzata prima di applicarla, e solo se la fonte competente ammette la deroga e le fonti superiori la consentono. I titolari dei protocolli subordinati MAY individuare le regole derogabili dei propri protocolli entro questi limiti. Il titolare del Master Protocol MAY modificare i relativi obblighi tramite MP-07 e MP-11. Chi applica SDP MUST rispettarli durante la vigenza dell’edizione adottata e MUST trattare gli scostamenti dalle raccomandazioni secondo MP-03, salvo una condizione più restrittiva della fonte competente.

**MP-08.2 — Decisione ed effetti.** L’eccezione MUST essere documentata con disposizione e versione, motivazione, perimetro, responsabile, autorizzazione dell’Approver competente, rischio residuo, eventuali controlli compensativi, condizioni di validità e durata o condizione di riesame. Il Project Owner MUST accettare il rischio a carico del progetto entro la propria autorità. Chi riceve la richiesta del Project Owner MUST trattarla come avvio della valutazione e MUST NOT usarla come autorizzazione. Un’eccezione MUST valere solo entro i confini e i tempi approvati. Una condotta contraria a una regola, priva di eccezione valida o fuori dai suoi limiti, MUST essere registrata come violazione. Una decisione successiva MAY autorizzare una correzione o una deviazione futura senza alterare l’esito storico.

## MP-09 Failure Handling

**MP-09.1 — Registrazione e blocco.** Chi rileva una verifica fallita, regressione, incoerenza tra requisiti, evidenza insufficiente, dipendenza mancante, errore di implementazione o violazione MUST registrare condizione osservata, impatto noto, incertezze e perimetro coinvolto. MUST NOT occultare, ignorare o riclassificare arbitrariamente un fallimento come successo. Il responsabile MUST sospendere l’avanzamento interessato, preservare evidenze e lavoro esistente e coinvolgere il titolare della decisione.

**MP-09.2 — Ripristino.** L’Implementation Engineer MUST comunicare l’esito reale, i passi di correzione praticabili e le dipendenze ancora aperte. Analisi, correzione e controlli MAY proseguire durante il blocco se già autorizzati e praticabili. Se servono nuovi criteri, una nuova baseline o un nuovo perimetro, l’Implementation Engineer MUST attendere le decisioni previste da MP-07 prima di applicarli.

Per un blocco dovuto a una verifica richiesta fallita, assente o invalida, il responsabile dell’attività bloccata MUST verificare la risoluzione ordinaria o eccezionale secondo MP-05.2 e preservare il riscontro originario. Prima di riprendere l’avanzamento bloccato, il responsabile MUST accertare che l’impedimento sia risolto, che gli esiti richiesti valgano per l’attività da riprendere e che l’autorizzazione a svolgerla sia valida. L’Approver mantiene la responsabilità della decisione di passaggio prevista da MP-05.

## MP-10 AI Compliance

**MP-10.1 — Condotta.** L’agente AI MUST attenersi al mandato, mantenere le proprie decisioni entro l’autonomia delegata e rendere tracciabili le scelte che incidono sul risultato. MUST separare fatti osservati, inferenze e supposizioni, esplicitare incertezze rilevanti e segnalare conflitti e impedimenti. MUST NOT dichiarare verifiche mai eseguite o esiti che l’evidenza non sostiene. MUST NOT ampliare autonomamente il mandato o modificare criteri di accettazione per ottenere un esito favorevole. Se rileva lavoro fuori perimetro, MUST fermare le operazioni coinvolte, preservare le evidenze e chiedere una decisione sul contenimento o sulla correzione.

**MP-10.2 — Autorità e applicazione.** L’agente AI MAY svolgere attività di implementazione, analisi architetturale o revisione tecnica entro l’incarico assegnato e i requisiti di indipendenza di MP-02. L’autorizzazione del mandato, l’approvazione di consegne, baseline ed eccezioni e l’accettazione formale del rischio MUST restare in capo a persone competenti. In assenza di un controllo tecnico configurato, l’applicazione delle regole dipende dall’osservanza degli attori e dalla verifica delle evidenze. Un controllo configurato può verificare, per esempio, il rispetto di un vincolo in una pipeline o un permesso di repository. Chi descrive il controllo MUST dichiararne la portata effettiva.

## MP-11 Versioning Policy

**MP-11.1 — Identità e compatibilità.** Ogni edizione normativa approvata MUST avere un’identità di versione stabile. Ogni aggiornamento MUST indicare se è editoriale, normativo compatibile oppure incompatibile con gli obblighi, le facoltà, le evidenze o gli esiti ammessi dall’edizione precedente. Chi propone l’aggiornamento MUST esplicitare l’impatto sui protocolli subordinati e sulle baseline adottate. Un cambio editoriale lascia invariato il significato. In caso di incertezza la compatibilità MUST essere chiarita prima dell’adozione.

**MP-11.2 — Adozione, deprecazione e migrazione.** Una nuova edizione MUST essere approvata secondo MP-07. Il Project Owner MUST identificare quale edizione si applica a ogni perimetro, nel rispetto dei vincoli applicabili. Una migrazione MUST stabilire perimetro, data o condizione di efficacia, responsabilità e rivalutazione delle evidenze interessate. Una deprecazione MUST dichiarare ciò che viene deprecato, l’alternativa e le condizioni di fine validità o riesame. Versioni, decisioni ed esiti storici MUST rimanere ricostruibili rispetto alla baseline vigente al momento.

## MP-12 Compliance Model

**MP-12.1 — Unità di valutazione.** Ogni giudizio MUST riferirsi a un perimetro, a una baseline, alla versione degli artefatti, alle prescrizioni applicabili e alle evidenze disponibili. Avere seguito una sequenza documentata costituisce un elemento da valutare. Chi valuta MUST fondare la conclusione sul riscontro delle singole prescrizioni applicabili.

| Esito | Condizione |
| --- | --- |
| Conformità dimostrata | Le evidenze sono sufficienti per tutte le prescrizioni applicabili al perimetro ordinario valutato, incluse le condizioni ammesse per gli scostamenti da raccomandazioni. |
| Non conformità | L’evidenza dimostra la violazione di una prescrizione applicabile, comprese le condizioni di una deroga. |
| Conformità non determinabile | Manca una base sufficiente per concludere, per esempio per evidenza assente, ambigua o riferita a una versione diversa. |
| Eccezione autorizzata | Per una disposizione e un perimetro identificati si applica una deroga valida secondo MP-08. Le altre prescrizioni restano soggette a valutazione. |

**MP-12.2 — Esiti composti.** Chi valuta MUST indicare separatamente esiti diversi che riguardano prescrizioni o parti differenti. Una violazione accertata resta tale anche quando altre parti sono indeterminate o in deroga. Il giudizio complessivo MUST riportare ogni non conformità, limite di evidenza e deroga rilevante. Chi dichiara la conformità piena MUST disporre di evidenza sufficiente per tutte le prescrizioni applicabili e MUST NOT dichiararla in presenza di deroghe nel perimetro dichiarato. L’approvazione della consegna e il giudizio di conformità sono decisioni distinte disciplinate rispettivamente da MP-05 e da questo dominio.
