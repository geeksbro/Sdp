# G-002 — Design Review

## D1 Identità e fonte

**Edizione e stato** 0.1.0 · WP-011/P02-R1 · Per revisione. **Titolare** Project Owner SDP. **Fonti** DEC-066, [P02](../P02-experience-design.md), [Quality Gate System](../../quality/QUALITY-GATE-SYSTEM.md) 0.1.0 WP-005 e profili WP-009. **Obiettivo** accertare se la coppia Flow/DS definisce contratti e regole verificabili rispetto alla baseline di requisiti applicabile.

## D2 Perimetro e prerequisiti

G-002 è richiesto per il percorso positivo di P02. Il verificatore assegnato riceve le due revisioni in E2, il PRD adottato, incarico e quadro con scope, canali, profilo, condizioni e metodi. Per le righe condizionali, attribuisce fatto e fonte. Registra le esclusioni accertate come N. Un fatto non accertabile resta ?. Le condizioni di ingresso e l’impedimento sono valutati dalle autorità LC competenti. [Standard QG](../../quality/STANDARD.md)

## D3 Controlli

| ID | CAT | CA P02-R1 | Condizione | Metodo | Atteso | Prova minima | Verificatore |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CAT-01 | CA-01 | Tutti | Confronta mandato, scope, atti e PRD | Base adottata, vigente e coerente | Mandato, fonte, atto e confronto | IE assegnato |
| CHK-02 | CAT-02 | CA-02 | Tutti | Segue REQ/CA, compiti e contratti nei due versi | Copertura pertinente ed esclusioni motivate | Mappa dei requisiti e loro punti d’uso | IE assegnato |
| CHK-03 | CAT-11 | CA-02 | Tutti | Percorre normale, alternativo e ritorni | Ingresso, obiettivi e uscite praticabili | Percorsi con input e rientro | IE assegnato |
| CHK-04 | CAT-13 | CA-02 | Tutti | Risale dalla superficie ai compiti, attori e fonte | Responsabilità e limiti per ciascuna VIEW | Catalogo e riferimento esatto | IE assegnato |
| CHK-05 | CAT-02 | CA-02 | Tutti | Confronta condizioni applicabili con stati e rami | Stati pertinenti ed esiti specificati | Matrice delle condizioni | IE assegnato |
| CHK-06 | CAT-11 | CA-02 | Tutti | Percorre errore, interruzione e recupero pertinenti | Utente può identificare esito e rientro usabile | Traccia nominale e controesempi | IE assegnato |
| CHK-07 | CAT-02 | CA-02 | Tutti | Confronta azioni, annunci ed effetti con PRD | Guardie e risultati compatibili, compresi permessi e ripetizione | Contratti con evidenze documentali | IE assegnato |
| CHK-08 | CAT-11 | CA-02 | Tutti | Mappa gerarchia e accesso per attore e compito | Informazione pertinente e provenienza risolvibile | Journey e responsabilità | IE assegnato |
| CHK-09 | CAT-13 | CA-03 | Tutti | Confronta principi, profili e regole di resa | Coerenza documentale del canale e delle varianti | Catalogo DS e confronti | IE assegnato |
| CHK-10 | CAT-13 | CA-03 | Con componenti, token o temi | Risolve usi, tipi e alias per tema e cerca doppi | Componenti motivati, temi completi e dipendenze acicliche | Matrice di componenti e token | IE assegnato |
| CHK-11 | CAT-11 | CA-04 | Con movimento applicato o condizioni di transizione temporale | Segue scopo, trigger, interruzione e modalità ridotta | Esito e durata di presentazione coerenti con Flow | MOT, check interruzione e alternativa | IE assegnato |
| CHK-12 | CAT-10 | CA-04 | Tutti | Percorre i compiti con il profilo applicabile | Condizioni e metodi accessibili attribuiti | Regole, criteri, limiti e prove future | IE assegnato |
| CHK-13 | CAT-13 | CA-04 | Tutti | Valuta proporzionalità e canale sul perimetro | Minimi O e rami C attivi risolti | Motivo del profilo e mappa scope | IE assegnato |
| CHK-14 | CAT-13 | CA-04 | Tutti | Segue la traccia da Vision e PRD fino ai metodi | Versioni, responsabilità e rinvii risolvibili | L01/L02 del PRD, riferimenti locali e ETS | IE assegnato |
| CHK-15 | CAT-12 | CA-04 | Tutti | Confronta revisioni PRD, Flow, DS, prove e premesse | Versioni compatibili per giudizio corrente | Product Baseline, L27 e Snapshot | IE assegnato |
| CHK-16 | CAT-14 | CA-04 | Tutti | Controlla oggetto, metodo e riscontri delle verifiche | Evidenze idonee per pretesa delimitata, piani senza risultati impropri | L07–L13, registro documentale e tipi | IE assegnato |
| CHK-17 | CAT-06 | CA-06 | Con cambio, ripresa o handoff | Percorre impatti, correzioni e basi di riuso | Storia conservata e rivalutazioni pertinenti | Riferimenti L17/L27 e nuove prove | IE assegnato |
| CHK-18 | CAT-07 | CA-02 | Con ruoli, dati protetti o impegni irreversibili | Esercita accesso negato, conferma e dati pertinenti | Fermo sicuro, limiti e alternative spiegati | Mappa permessi e effetti osservabili | IE assegnato |

Il profilo valuta gravità, complessità, dipendenze, rischio, reversibilità e incertezze. Tutti i criteri applicabili devono essere coperti. Campioni e walkthrough appartengono alla verifica della definizione quando documentati per tale natura.

## D4 Aggregazione e passaggio

Applicare [CC e AG](../../quality/RESULTS.md). Un difetto accertato e non coperto conduce a AG02. Un’incertezza rilevante senza difetto accertato conduce a INDETERMINATE. PASS ordinario AG07 e prove valide per la stessa coppia contribuiscono a PRO in TE03, TE07, TE09 e TE12. Una rivalutazione pertinente può contribuire a RIP per TE17. I check applicabili non sono derogabili nel profilo P02. PASS_WITH_EXCEPTION e NOT_APPLICABLE sono quindi inutilizzabili per la conclusione positiva. Applicare separatamente tutte le guardie, i giudizi RV indipendente e AP umano e l’esito LC.

G-002 esprime adeguatezza documentale del design nel perimetro dichiarato. Il registro conserva l’oggetto e l’ambito di eventuali prove su prototipi esistenti, con utenti, tecnologie assistive o software effettivo. Dimostrazioni empiriche di usabilità, prestazioni, accessibilità in uso, soddisfazione e qualità implementativa richiedono riscontri propri. [Integrazione](INTEGRAZIONE.md)

## D5 Rivalutazione e storico

Cambi a PRD, Flow, DS, mandato, evidenze, canale, applicabilità e versioni richiedono impatto e rivalutazione secondo QG-05. Conservare esiti e ragioni nel quadro storico. L’uso di prove precedenti va motivato e accertato nel nuovo quadro. La definizione resta alla prima proposta WP-011/P02-R1, 2026-11-30, redatta da IE su mandato DEC-066.
