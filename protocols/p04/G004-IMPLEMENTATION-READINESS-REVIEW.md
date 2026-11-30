# G-004 — Implementation Readiness Review

## D1 Identità e fonte

**Edizione e stato** 0.1.0 · WP-013/P04-R1 · Per revisione. **Titolare** Project Owner SDP. **Fonti** DEC-076, [P04](../P04-implementation-planning.md), [Quality Gate System](../../quality/QUALITY-GATE-SYSTEM.md) 0.1.0 WP-005 e baseline adottate. **Obiettivo** accertare se l’Implementation Plan è adeguato nel proprio perimetro.

## D2 Perimetro e prerequisiti

G-004 è richiesto per il percorso positivo ordinario di P04. Il verificatore riceve piano esatto, mandato di pianificazione, Product Baseline adottata, criteri, scope, fatti e limiti. Per ogni controllo condizionale registrare fonte e fatto d’applicabilità. N indica esclusione accertata, ? indica fatto indeterminabile. Lo studio preliminare non sostiene il giudizio ordinario. AV e RA accertano ingresso e cause secondo le autorità LC. [Standard QG](../../quality/STANDARD.md)

## D3 Controlli

| ID | CAT | CA P04-R1 | Condizione | Metodo | Atteso | Prova minima | Verificatore |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CAT-01 | CA-01 | Tutti | Confronta mandato, scope e atti | Titolo efficace e delimitato | Mandato, atti e nomine | IE assegnato |
| CHK-02 | CAT-13 | CA-01 | Tutti | Risolve la baseline vigente | Adozioni esatte e applicabilità motivata | Indice e fonti | IE assegnato |
| CHK-03 | CAT-12 | CA-01 | Tutti | Confronta versioni e dipendenze documentali | Compatibilità per lo stesso perimetro | Baseline, atti e versioni | IE assegnato |
| CHK-04 | CAT-01 | CA-02 | Tutti | Confronta obiettivi e inclusioni con PRD | Confini ed esclusioni espliciti | Mappa dello scope | IE assegnato |
| CHK-05 | CAT-02 | CA-02 | Tutti | Segue REQ e CA verso unità e piani | Copertura del perimetro applicabile | Responsabilità e relazioni di copertura | IE assegnato |
| CHK-06 | CAT-03 | CA-02 | Tutti | Controlla risultato, responsabilità e motivazione | Unità verificabili e giustificate | Schede e riferimenti | IE assegnato |
| CHK-07 | CAT-13 | CA-02 | Tutti | Valuta dimensioni, confini e reversibilità | Granularità adeguata a rischio e obiettivi | Motivo del raggruppamento e alternative | IE assegnato |
| CHK-08 | CAT-03 | CA-02 | Con dipendenze | Risolve estremi, tipo, precedenze e cicli | Dipendenze pertinenti e senza cicli irrisolti | Grafo e fatti | IE assegnato |
| CHK-09 | CAT-15 | CA-02 | Tutti | Confronta sequenza con dipendenze e readiness | Nessuna operazione prima della sua condizione | Ordine e casi limite | IE assegnato |
| CHK-10 | CAT-14 | CA-03 | Con prerequisiti futuri | Esamina prerequisiti, responsabilità e prove | Arresti vincolanti fino a risoluzione | Piano e stop | IE assegnato |
| CHK-11 | CAT-15 | CA-03 | Tutti | Accerta criteri DoR e quadro | Prontezza e autorizzazione separate | Casi di readiness | IE assegnato |
| CHK-12 | CAT-15 | CA-03 | Tutti | Controlla criteri DoD e risultati attesi | Completamento definito e futuro | Unità, prove e criteri | IE assegnato |
| CHK-13 | CAT-15 | CA-02 | Tutti | Confronta incrementi e integrazioni anticipate | Incremento con verifica e ambito | Strategia e milestone | IE assegnato |
| CHK-14 | CAT-03 | CA-02 | Tutti | Esamina confini, concorrenza e ritorno | Integra con verifiche prima/dopo e recupero pertinente | Punti di integrazione e responsabilità | IE assegnato |
| CHK-15 | CAT-14 | CA-03 | Tutti | Segue metodi, condizioni e prova pianificata | Strategie verificabili senza pretesa indebita | VFY, CA, L07/L27 | IE assegnato |
| CHK-16 | CAT-06 | CA-03 | Tutti | Percorre delta e impatti condivisi | Regressioni proporzionate all’impatto | Matrice e casi pertinenti | IE assegnato |
| CHK-17 | CAT-14 | CA-03 | Tutti | Confronta rischi, stime e risorse | Incertezze e rischio residuo attribuiti | Registro rischi, criteri e fonti | IE assegnato |
| CHK-18 | CAT-14 | CA-03 | Tutti | Esamina fattibilità e autorità | Operazioni dipendenti ferme fino alla prova | Riscontri P03, piani e condizioni | IE assegnato |
| CHK-19 | CAT-13 | CA-04 | Tutti | Segue catena di artefatti, unità e prove | Versioni, responsabilità e rinvii risolvibili | ETS e Context Loading | IE assegnato |
| CHK-20 | CAT-01 | CA-02 | Tutti | Controlla assegnazioni, poteri e separazione | Ruoli e titoli distinti | Nomine, unità, mandati | IE assegnato |
| CHK-21 | CAT-15 | CA-03 | Tutti | Applica condizioni di arresto e risoluzione | Rischi e prerequisiti bloccano le azioni pertinenti | Stop, fatti e ripresa | IE assegnato |
| CHK-22 | CAT-13 | CA-04 | Tutti | Valuta profondità per complessità | Minimi O e rami attivi risolti | Profilo e motivazioni | IE assegnato |
| CHK-23 | CAT-08 | CA-03 | Tutti | Confronta dati di contratti, entità, semantica temporale e unità | Lacune attribuite con arresto dove necessario | Mappa, verifiche e proposte alla fonte | IE assegnato |
| CHK-24 | CAT-06 | CA-06 | Con ripianificazione o handoff | Percorre trigger, versioni, impatti e ricevuta | Storia e validità del riuso accertate | L17/L27 e dossier | IE assegnato |

Il profilo valuta gravità, complessità, rischio, dipendenze, reversibilità e incertezze. Tutti i criteri applicabili devono essere coperti. Le evidenze qualitative identificano versioni, metodo e riscontro verificabile.

## D4 Aggregazione e passaggio

Applicare [CC e AG](../../quality/RESULTS.md). Un difetto accertato conduce a FAIL (AG02). Una base necessaria indeterminata, senza carenze accertate, conduce a INDETERMINATE. PASS ordinario AG07 e prove valide per lo stesso piano contribuiscono a PRO in TE03, TE07, TE09 e TE12. Una rivalutazione può contribuire a RIP per TE17. I check locali applicabili sono inderogabili. PASS_WITH_EXCEPTION e NOT_APPLICABLE sono inutilizzabili per la conclusione positiva. Applicare separatamente tutte le guardie, REV, APR, giudizio RV e atto AP umano.

Il gate riguarda esclusivamente l’adeguatezza documentale del piano nel suo perimetro. Una unità condizionata o bloccata può coesistere con PASS se prerequisiti e stop sono delimitati e vincolanti. Un FAIL è appropriato quando il piano consente un’operazione che tali fatti impediscono. Nessun esito attesta la qualità del futuro software o conferisce AUT per svilupparlo. [Integrazione](INTEGRAZIONE.md)

## D5 Rivalutazione e storico

Cambi a fonti, unità, prove, prerequisiti, stime, rischi, perimetro o applicabilità impongono riesame secondo QG-05 ed ETS-04. Conservare esiti storici. Accertare validità e limiti prima del riuso. Prima proposta WP-013/P04-R1, 2026-11-30, IE su DEC-076.
