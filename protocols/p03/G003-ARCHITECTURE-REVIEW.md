# G-003 — Architecture Review

## D1 Identità e fonte

**Edizione e stato** 0.1.0 · WP-012/P03-R1 · Per revisione. **Titolare** Project Owner SDP. **Fonti** DEC-071, [P03](../P03-technical-architecture.md), [Quality Gate System](../../quality/QUALITY-GATE-SYSTEM.md) 0.1.0 WP-005 e baselines adottate. **Obiettivo** accertare se TRD e Data Architecture costituiscono una definizione tecnica compatibile, motivata e verificabile nel perimetro.

## D2 Perimetro e prerequisiti

G-003 è richiesto per il percorso positivo ordinario di P03. Il verificatore assegnato riceve la coppia fissata in E2, la baseline prodotto, edizioni, mandato, scope, verifiche e profilo. Le righe condizionali indicano fonte e fatto di applicabilità. Registrare N per esclusione accertata, ? per fatto indeterminabile. Lo studio preliminare non fornisce un GR per un passaggio ordinario. AV e RA accertano ingresso, attività e cause secondo le autorità LC. [Standard QG](../../quality/STANDARD.md)

## D3 Controlli

| ID | CAT | CA P03-R1 | Condizione | Metodo | Atteso | Prova minima | Verificatore |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CHK-01 | CAT-01 | CA-01 | Tutti | Confronta mandato, scope e atti | Baseline di ingresso adottata e vigente | Mandato, atti e fonti | IE assegnato |
| CHK-02 | CAT-02 | CA-02 | Tutti | Segue REQ e CA verso proprietà tecniche | Requisiti pertinenti con responsabilità e verifica | Mappa delle responsabilità | IE assegnato |
| CHK-03 | CAT-11 | CA-02 | Con Flow applicabile | Confronta esiti, tempi, guardie e dati con il Flow | Contratti preservano gli esiti e recuperi adottati | Versioni e confronto in andata e ritorno | IE assegnato |
| CHK-04 | CAT-12 | CA-02 | Con Design System applicabile | Confronta vincoli pertinenti alla realizzazione | La tecnica sostiene le regole di resa e accessibilità | Riferimenti DS esatti e limiti | IE assegnato |
| CHK-05 | CAT-03 | CA-02 | Tutti | Percorre responsabilità, confini e flussi | Decomposizione motivata e perimetro leggibile | Viste o catalogo dei componenti | IE assegnato |
| CHK-06 | CAT-03 | CA-02 | Tutti | Confronta scopo, responsabilità e titolarità | Componenti con ragione e responsabilità non ambigue | Relazioni tra componenti, contratti e fonti | IE assegnato |
| CHK-07 | CAT-02 | CA-02 | Tutti | Esercita rami dei contratti sulla carta | Responsabilità, esiti, semantica temporale e errori | Schede CTR e casi rilevanti | IE assegnato |
| CHK-08 | CAT-03 | CA-02 | Con dipendenze operative | Risolve verso, versioni, confini e cicli | Cicli gestiti, versioni e dipendenze compatibili | Grafo e fatti di compatibilità | IE assegnato |
| CHK-09 | CAT-03 | CA-02 | Tutti | Confronta alternative, criteri, costo e vincoli | Scelte motivate, autorità e conseguenze registrate | ADR o sezione e Snapshot | IE assegnato |
| CHK-10 | CAT-09 | CA-02 | Con qualità non funzionali applicabili | Percorre NFR e soglie verso meccanismi e metodi | Copertura coerente con PRD e condizioni | Mappa NFR e prove previste | IE assegnato |
| CHK-11 | CAT-14 | CA-02 | Tutti | Accerta grado di fattibilità, fonte e impatto del dubbio | Esiti documentati o questioni delimitate | Fonti, prova effettiva o metodo futuro | IE assegnato |
| CHK-12 | CAT-08 | CA-03 | Tutti | Confronta significati, dati, titolari e relazioni | Identità, valori e cardinalità coerenti | Modello concettuale e logico | IE assegnato |
| CHK-13 | CAT-08 | CA-03 | Con invarianti applicabili | Segue giustificazione, applicatori e casi guasto | Integrità preservabile e verificabile fuori dalla UI | Mappa INV, contratti e casi limite | IE assegnato |
| CHK-14 | CAT-08 | CA-03 | Tutti | Valuta fonti, durate, commit e recupero | Strategia coerente con PRD, inclusi dati temporanei | Catalogo persistenza e modalità di errore | IE assegnato |
| CHK-15 | CAT-12 | CA-03 | Con dati pregressi o contratti da evolvere | Confronta versioni, trasformazioni, rientro e perdite | Piano verificabile che protegge i dati pertinenti | Scheda di migrazione e prove distinte | IE assegnato |
| CHK-16 | CAT-07 | CA-03 | Tutti | Segue accessi, confini e dati nei diversi stati | Privilegi, classificazione, mitigazioni e limiti documentati | Profilo e riscontri con stato probatorio | IE assegnato |
| CHK-17 | CAT-08 | CA-02 | Tutti | Percorre errore, interruzione, scrittura e conflitto | Esiti, rifiuto e recupero espliciti | Contratti e invarianti tracciati | IE assegnato |
| CHK-18 | CAT-13 | CA-04 | Tutti | Segue Vision, PRD, esperienza, decisioni, dati e prove | Collegamenti e autorità risolvibili nei due versi | Riferimenti di contenuto, ETS e Snapshot | IE assegnato |
| CHK-19 | CAT-12 | CA-04 | Tutti | Risolvi compatibilità relativa di revisioni e atti | Quadro corrente e coppia compatibile | Product Baseline, L27 e fonti | IE assegnato |
| CHK-20 | CAT-13 | CA-04 | Tutti | Valuta profondità rispetto a rischio e perimetro | Minimi O e rami C attivi risolti | Motivo del profilo e controesempi | IE assegnato |
| CHK-21 | CAT-14 | CA-04 | Tutti | Confronta oggetti, metodi, validità e contesto | Prove pertinenti e piani privi di risultati impropri | L07–L13 e limiti | IE assegnato |
| CHK-22 | CAT-06 | CA-06 | Con cambio, ripresa o handoff | Percorre impatti, cause, storia e retest | Esiti storici conservati e riuso verificato | Riscontri L17/L27 e nuove verifiche | IE assegnato |

Il profilo valuta gravità, complessità, rischio, dipendenze, reversibilità e incertezze. Tutti i criteri applicabili devono essere coperti. Le evidenze qualitative identificano le versioni e il riscontro verificabile.

## D4 Aggregazione e passaggio

Applicare [CC e AG](../../quality/RESULTS.md). Un difetto accertato conduce a FAIL (AG02). Una necessaria base indeterminata, senza carenze accertate, conduce a INDETERMINATE. PASS ordinario AG07 e prove valide per la stessa coppia contribuiscono a PRO in TE03, TE07, TE09 e TE12. Una rivalutazione può contribuire a RIP per TE17. I check locali applicabili sono inderogabili. PASS_WITH_EXCEPTION e NOT_APPLICABLE sono inutilizzabili per la conclusione positiva. Applicare separatamente tutte le guardie, REV, APR, giudizio RV e atto AP umano. Il mandato d’implementazione è distinto.

La pretesa del gate riguarda la progettazione. PoC e benchmark effettivi sostengono solo l’oggetto e le condizioni accertati. Il software futuro richiederà le proprie prove funzionali, prestazionali, di sicurezza e di correttezza. [Integrazione](INTEGRAZIONE.md)

## D5 Rivalutazione e storico

Cambi a fonti, tecnologie, contratti, entità, versioni, perimetro, evidenze o applicabilità richiedono impatto e rivalutazione secondo QG-05 ed ETS-04. Conservare esiti e motivi. Accertare separatamente validità del riuso. Prima proposta WP-012/P03-R1, 2026-11-30, IE su DEC-071.
