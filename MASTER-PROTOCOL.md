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

**MP-02.2 — Cumulo e indipendenza.** Il responsabile dell’avvio MUST registrare, per ciascun giudizio richiesto, l’assegnazione dei ruoli, gli eventuali cumuli e il perimetro della decisione attesa. Prima di procedere, Reviewer e Approver MUST identificare la versione valutata e accertare e documentare, per il rispettivo giudizio, la provenienza dell’artefatto e delle evidenze valutate e la propria indipendenza da chi vi ha contribuito materialmente. Un contributo è materiale quando determina o modifica direttamente un contenuto, una scelta o un’evidenza su cui verte quel giudizio, anche attraverso istruzioni che ne determinano la soluzione o modifiche integrate da un altro soggetto. Se ha contribuito materialmente all’oggetto del giudizio, il soggetto assegnato MUST astenersi da quel giudizio.

Definire il mandato delimita il lavoro autorizzato. Definire i requisiti stabilisce ciò che il risultato deve soddisfare. Progettare l’architettura determina scelte strutturali. Implementare determina il contenuto dell’artefatto. Quando mandato, requisiti o architettura sono criteri di riferimento, averli definiti è compatibile con il giudizio sulla loro applicazione da parte altrui. Una revisione valuta l’oggetto rispetto ai criteri e formula un giudizio. L’approvazione è la decisione documentata sulla consegna, sulla baseline o sull’eccezione assegnata.

Domande, chiarimenti sui criteri e rilievi che lasciano all’Implementation Engineer la scelta della soluzione sono compatibili con l’indipendenza. Il Reviewer MAY produrre riscontri nell’ambito della revisione, per esempio ripetendo un controllo sulle evidenze altrui. Se il suo riscontro diventa esso stesso oggetto di una verifica indipendente, il progetto MUST assegnare quella verifica a un altro soggetto idoneo.

Il Project Owner e l’Approver MAY coincidere per la consegna di un’implementazione altrui se risultano soddisfatte le condizioni di indipendenza e la decisione si fonda sulla revisione richiesta. Il System Architect MAY svolgere la revisione dell’implementazione rispetto a un’architettura assunta come riferimento se è indipendente dalla parte implementata e dalle evidenze sottoposte al suo giudizio. Se ha contribuito materialmente alle scelte architetturali, MUST NOT presentare una valutazione di quelle scelte come revisione indipendente. Per una consegna che richiede entrambi i giudizi, il progetto MUST distinguerne perimetro ed esito.

Nel modello con una persona Project Owner e Approver, un agente AI System Architect e Reviewer e un altro agente AI Implementation Engineer, la persona autorizza il mandato e può approvare l’implementazione alle condizioni di questa clausola. La revisione delle scelte architetturali, quando richiesta, ha un proprio giudizio di indipendenza. La riserva umana per consegne, baseline ed eccezioni è disciplinata da MP-10.2.

Reviewer e Approver MAY coincidere per un esito a rischio contenuto se restano indipendenti dall’oggetto valutato e l’assegnazione è documentata. Il Project Owner MUST motivare la classificazione del rischio considerando impatto, incertezza e reversibilità. Per decisioni ad alto rischio o a rischio incerto, il Project Owner MUST assegnare Reviewer e Approver distinti. Chi ha svolto il lavoro MAY effettuare autoverifiche come Implementation Engineer e MUST NOT presentarle come revisione indipendente. Se manca un soggetto idoneo o la provenienza dei contributi è incerta e impedisce di accertare l’indipendenza, il responsabile dell’avanzamento MUST mantenere in sospeso il giudizio interessato. Se i giudizi richiesti sono inseparabili, la sospensione riguarda la decisione congiunta.

## MP-03 Normative Language

**MP-03.1 — Parole chiave.** Nel testo prescrittivo SDP l’autore MUST esprimere obblighi, divieti, raccomandazioni e facoltà con le parole chiave in maiuscolo. Definizioni e condizioni di applicabilità determinano il significato e il perimetro delle regole. Citazioni, spiegazioni, esempi e menzioni delle parole chiave hanno funzione esplicativa. La forza normativa di un obbligo esterno si determina secondo la fonte competente.

| Termine | Significato in SDP |
| --- | --- |
| MUST | Obbligo vincolante quando la regola è applicabile. |
| MUST NOT | Divieto vincolante quando la regola è applicabile. |
| SHOULD | Condotta raccomandata. |
| SHOULD NOT | Condotta sconsigliata. |
| MAY | Facoltà esercitabile nel perimetro già autorizzato e nel rispetto delle altre regole applicabili. |

Chi si discosta da una raccomandazione MUST agire entro la propria autorità e documentare la motivazione e la valutazione degli effetti rilevanti dello scostamento.

**MP-03.2 — Formulazione.** Una prescrizione SDP MUST rendere identificabili condotta, soggetto responsabile e condizioni di applicabilità, nel testo o nel contesto immediato. Chi rileva una formulazione SDP che appare prescrittiva ma è priva della parola chiave MUST segnalarla al titolare della fonte e MUST NOT usarla da sola per imporre, autorizzare o valutare una condotta. Le prescrizioni esplicite e le definizioni e condizioni a cui si riferiscono continuano a valere. Se l’ambiguità incide sull’attività autorizzata o sul giudizio, il responsabile MUST sospendere la parte interessata secondo MP-01.3. Il titolare della fonte MUST chiarire se il testo ha funzione esplicativa, definisce una condizione o richiede una prescrizione esplicita. Ogni variazione di significato MUST seguire MP-07 e MP-11. I termini e l’uso delle maiuscole sono ispirati a BCP 14. SDP definisce la propria semantica operativa e usa le RFC come riferimenti concettuali. [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119.html) · [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174.html)

## MP-04 Lifecycle Principles

**MP-04.1 — Avvio ed esecuzione.** Il Project Owner o il suo delegato umano MUST designare il responsabile dell’avvio. Il responsabile dell’avvio MUST identificare mandato, baseline applicabile, ruoli, dipendenze necessarie, criteri di accettazione e responsabili dell’avanzamento e delle decisioni richieste nei rispettivi perimetri. L’Implementation Engineer MUST operare entro tali confini e registrare decisioni significative e scostamenti.

**MP-04.2 — Verifica, revisione e approvazione.** L’Implementation Engineer MUST confrontare i risultati con i criteri applicabili e consegnare gli esiti osservati. Il Reviewer MUST valutare l’adeguatezza di artefatti ed evidenze. L’Approver MUST motivare la decisione in base alla revisione, al rischio residuo e a MP-05.

**MP-04.3 — Sospensione, correzione e completamento.** MP-09 disciplina i blocchi e la ripresa. MP-07.2 disciplina la rivalutazione degli esiti dopo una correzione. Il responsabile dell’avanzamento MUST registrare il completamento con perimetro, risultato, decisioni richieste e questioni residue. Prima di registrare un completamento positivo, il responsabile MUST accertare che verifiche e revisione richieste abbiano esito adeguato secondo MP-05.2 e che l’eventuale approvazione richiesta sia stata concessa. In caso di chiusura per annullamento o rifiuto, il responsabile MUST registrare l’esito effettivo. La sequenza concreta dipende dai protocolli applicabili.

## MP-05 Transition Control

**MP-05.1 — Significato degli esiti.** Il soggetto responsabile MUST registrare separatamente le condizioni rilevanti per la decisione.

| Condizione | Significato |
| --- | --- |
| Eseguito | Il lavoro è stato svolto e l’artefatto o l’esito operativo è identificabile. |
| Verificato | I controlli applicabili sono stati eseguiti e gli esiti osservati sono registrati, inclusi gli eventuali fallimenti. |
| Revisionato | Il Reviewer ha valutato artefatti ed evidenze e ha registrato il proprio giudizio. |
| Approvato | L’Approver competente ha accettato esplicitamente un perimetro e una versione identificabili. |

**MP-05.2 — Decisione di passaggio.** Prima di approvare, l’Approver MUST accertare che le revisioni richieste abbiano esito adeguato, che i blocchi siano risolti secondo MP-09.2 e che ogni scostamento accettato abbia un fondamento applicabile. Una verifica richiesta fallita, assente o invalida è causa di blocco per il perimetro interessato. Ai fini del passaggio, l’Approver MAY accettare un controllo coperto da una risoluzione eccezionale valida secondo MP-09.2. Per gli altri controlli richiesti, l’Approver MUST disporre di evidenze valide con esito adeguato. Il responsabile del passaggio MUST attendere l’autorizzazione esplicita del Project Owner o del delegato umano competente quando serve un nuovo mandato. Esecuzione, verifica, revisione e approvazione della consegna, anche con esito positivo, MUST NOT essere interpretate come tale autorizzazione.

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

**MP-07.1 — Iterazione interna e modifica formale.** L’Implementation Engineer MAY modificare un artefatto di lavoro, anche già verificato, con l’autorizzazione vigente quando l’iterazione resta nei limiti operativi e decisionali del mandato e conserva obiettivi, requisiti, norme, criteri di accettazione, decisioni vincolanti, versioni fissate nella baseline e responsabilità assegnate. MP-07.2 disciplina la rivalutazione e MP-05 l’approvazione dell’eventuale nuova consegna.

Chi propone una modifica a uno di quei vincoli, o al perimetro del mandato, MUST identificare la versione di partenza, la proposta, la motivazione, il perimetro, le dipendenze e gli impatti su rischi ed evidenze. Il System Architect MUST valutare gli impatti tecnici e normativi. Il Project Owner o il delegato umano competente MUST decidere sulle modifiche a obiettivi, requisiti, responsabilità e perimetro del progetto. Se la modifica aggiorna la baseline, l’Approver competente MUST approvare l’aggiornamento prima che diventi efficace. Per le norme, il titolare umano della fonte o il suo delegato MUST decidere dopo la revisione e nel rispetto di MP-02. Il Project Owner o il delegato umano autorizzato MUST autorizzare esplicitamente ogni modifica ai vincoli del mandato, compresi obiettivi, responsabilità, deleghe e perimetro, prima che sia applicata. L’Implementation Engineer MUST attendere tutte le decisioni applicabili prima di applicare la modifica e MAY esplorare la proposta nel perimetro consentito dal mandato vigente.

**MP-07.2 — Rivalutazione.** Per ogni modifica, interna o formale, l’Implementation Engineer MUST identificare le evidenze, le verifiche, le revisioni e le approvazioni interessate per la versione modificata. Gli esiti precedenti MUST restare associati alla versione originale. Chi usa un esito precedente per una nuova versione MUST documentare e verificare l’assenza d’impatto per quello specifico esito. Se l’impatto su una verifica sussiste o è incerto, l’Implementation Engineer MUST ripetere i controlli necessari e registrare i nuovi esiti prima che siano usati per una nuova decisione. Per le revisioni e approvazioni richieste sulle quali l’impatto sussiste o è incerto, il Reviewer o l’Approver competente MUST rivalutare il perimetro interessato e registrare un nuovo esito riferito alla versione modificata prima del passaggio.

## MP-08 Exception Handling

**MP-08.1 — Ammissibilità.** Una deviazione da un obbligo o divieto MUST essere autorizzata prima di applicarla, e solo se la fonte competente ammette la deroga e le fonti superiori la consentono. I titolari dei protocolli subordinati MAY individuare le regole derogabili dei propri protocolli entro questi limiti. Il titolare del Master Protocol MAY modificare i relativi obblighi tramite MP-07 e MP-11. Chi applica SDP MUST rispettarli durante la vigenza dell’edizione adottata e MUST trattare gli scostamenti dalle raccomandazioni secondo MP-03, salvo una condizione più restrittiva della fonte competente.

**MP-08.2 — Decisione ed effetti.** L’Approver competente MUST documentare la decisione con disposizione e versione, motivazione, perimetro, rischio residuo, responsabile dell’eccezione, eventuali controlli compensativi e i relativi responsabili, condizioni di validità e durata o condizione di riesame. Prima che una deroga a carico del progetto abbia effetto, il Project Owner MUST documentare l’accettazione del rischio residuo entro la propria autorità. Chi riceve la richiesta del Project Owner MUST trattarla come avvio della valutazione e MUST NOT usarla come autorizzazione. Chi applica una deroga MUST rispettarne i limiti e le condizioni. Chi rileva una condotta contraria a una regola, priva di eccezione valida o fuori dai suoi limiti, MUST registrarla come violazione. Una decisione successiva MAY autorizzare una correzione o una deviazione futura, entro la competenza del decisore. MP-09.2 disciplina la conservazione dell’esito storico.

## MP-09 Failure Handling

**MP-09.1 — Registrazione e blocco.** Chi rileva una verifica fallita, assente o invalida, una regressione, un conflitto tra requisiti, un’evidenza insufficiente, una dipendenza mancante, un errore di implementazione, una violazione o un altro impedimento MUST registrare condizione osservata, impatto noto, incertezze e perimetro coinvolto e segnalarli al responsabile dell’avanzamento. Chi rileva l’impedimento MUST NOT occultare, ignorare o riclassificare arbitrariamente un fallimento come successo. Il responsabile dell’avanzamento MUST preservare evidenze e lavoro esistente. Se la condizione compromette l’esecuzione autorizzata, la verifica o il giudizio richiesto, il responsabile dell’avanzamento MUST sospendere l’avanzamento interessato e coinvolgere il titolare della decisione.

**MP-09.2 — Ripristino.** L’Implementation Engineer MUST comunicare l’esito reale, i passi di correzione praticabili e le dipendenze ancora aperte e MAY proseguire con analisi, correzione e controlli già autorizzati durante il blocco. Il responsabile dell’avanzamento MUST accertare, per ciascuna causa del blocco, una delle seguenti risoluzioni prima di riprendere l’attività.

- **Risoluzione ordinaria.** L’Implementation Engineer o il soggetto competente MUST rimuovere la causa, documentare la correzione con evidenze pertinenti ed eseguire con esito adeguato i controlli mancanti o interessati. MP-01.3 disciplina i conflitti tra fonti e MP-07 le modifiche che richiedono decisioni formali. Una verifica mancante si risolve procurandosi un metodo applicabile ed eseguendo il controllo richiesto.
- **Risoluzione eccezionale.** Il responsabile dell’avanzamento MUST accertare che una deroga valida secondo MP-08 copra il requisito o il controllo da cui deriva il blocco e che tutte le condizioni per il passaggio siano soddisfatte. Chi è incaricato dei controlli compensativi MUST eseguirli e documentarne gli esiti. Il responsabile dell’avanzamento MUST verificare che tali esiti siano adeguati. Gli altri requisiti, controlli e blocchi restano soggetti alle proprie regole.

Per entrambe le risoluzioni, il responsabile dell’avanzamento MUST conservare il riscontro originario con la relativa versione e registrare il percorso seguito, il nuovo esito, le evidenze e il fondamento della ripresa. Prima di riprendere l’attività, il responsabile dell’avanzamento MUST accertare che tutte le cause del blocco siano risolte per il perimetro da riprendere e che l’autorizzazione a svolgerla sia valida. L’Approver mantiene la responsabilità della decisione di passaggio prevista da MP-05.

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
