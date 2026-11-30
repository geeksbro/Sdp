# Esempio complesso — consegna a un altro agente

Caso fittizio derivato dalle strutture di G-902, con un impedimento aggiuntivo e più gate per mostrare come ricostruire il lavoro. I record ARC non determinano le premesse di P91. In P91 valgono le condizioni e la derogabilità dichiarate nel suo §10. [G-902](../../quality/examples/G-902-ARCHIVIO.md) · [P91](../../protocols/examples/P91-verifica-pacchetto.md) · [Dati del caso](FIXTURES.json)

## Identità, relazioni e prove

| Record | Provenienza, oggetto e limiti |
| --- | --- |
| F-ARC@1.0.0, REQ-ARCHIVE@r1, CA-01 e CA-02 | Fonte illustrativa descritta da G-902. Confronto inventario e lingua del manifesto |
| M-ARC-01@r1 e WORK-ARCHIVE | Mandato e implementazione simulati. La r2 di ART-ARCHIVE è A-17/r2. Riferimenti M17/r2 e K17/r1. La r1 resta identificata a fini di impatto |
| VFY-ARC-01 ed EV-ARC-01 | Confronto documentale dei nomi. Due corrispondenze su due, manuale.txt e nota.md. Provenienza IE-ARC, dato osservato nell’esempio G-902 |
| VFY-ARC-02 ed EV-ARC-02 | Confronto della lingua. T2 priva di lingua nel manifesto. Provenienza IE-ARC e confronto di RV-ARC nell’esempio, A-17/r2 |
| VR-ARC-01 e R-ARC-02 | PASS inventario e FAIL lingua, riferiti ad A-17/r2. Le prove coprono solo i campi documentali dell’esempio |
| GR-902-01, GR-903-01 e GR-904-01 | Insieme illustrativo per PRO. Copertura eccezionale G-902, verifica favorevole dell’inventario e inapplicabilità della condizione immagini attestata dal ramo TESTI |
| W-ARC-02, RISK-ARC-1, I-ARC-02, ACC-ARC-08 | Atti fittizi nella storia di G-902. Titolo preventivo, rischio accettato dal PO, compensazione EV-COMP-02, risoluzione e accettazione AP per TE08. Il FAIL resta storico. La copertura termina all’ordine 9 |
| I-ARC-04 e RV-ARC-17 | Una seconda causa resta aperta per l’identità della dipendenza di consegna. La revisione di A-17/r2 è documentata nel caso |

Il file dati conserva le relazioni L01–L15 per entrambe le verifiche, L19–L20 per la copertura, L21 e L24 per giudizio e cause, L27 per la dipendenza condivisa. Una prova di nome e una prova di lingua convergono sullo stesso artefatto. Lo snapshot conserva tutti i GR attesi, compreso quello escluso. Dal record DC-ARC-08 si ritrovano anche i due rami via SNAP-902-01. La copertura della prima causa non risolve la seconda.

## Cambi, quadro e decisione

**CH-001.** La nuova confezione testuale passa da r1 a r2. La ragione è il manifesto versionato. Il cambio è nel perimetro simulato M-ARC-01. Si valuta la relazione con le due verifiche e i riferimenti di G-902. Una modifica al solo metodo della lingua raggiunge VFY-ARC-02, il suo risultato, GR e quadro. K17/r1 come dipendenza condivisa rende invece candidati entrambi i risultati. La ricerca di impatto seleziona gli elementi da riesaminare. S16–S19 esercitano i casi di riuso e invalidazione. S21 aggiunge una rettifica collegata a OBS-ARC-01 e lascia leggibile l’originale.

**SNAP-902-01.** Ordine 6, stato E3, revisione attesa sq-902-1, ambito E-ARC-17 e oggetto A-17/r2. Riferimenti di baseline DEC-019/026/031/036 e M-ARC-01 efficace nel caso. REV e RIV sono dimostrate dai riferimenti di G-902 e RV-ARC-17. NAPR è documentata dalla fonte fittizia. PRO = V con i tre contributi identificati. AUT = V nel solo ruolo assegnato. LIB = F per I-ARC-04. L’accettazione limitata AP di CHK-02 si riferisce alla copertura di TE08, non all’apertura di altri passaggi. Il quadro corrente del caso coincide con i riferimenti fissati, a eccezione dei casi di mutazione dichiarati.

**DC-ARC-08.** RA-ARC registra TE08 negato in simulazione. I-ARC-04 resta aperto e la fase resta E3. L’eventuale TE17 dipende da un accertamento distinto di ripresa. Il solo quadro non conferisce alcuna autorità.

## HF-001 · Consegna e ricezione

| Campo | Dato consegnato |
| --- | --- |
| Obiettivo e stato | Verificare la dipendenza di consegna e preparare l’eventuale ripresa di E-ARC-17, fase E3 |
| Mandato e baseline | M-ARC-01, assegnazione IE del caso e fonti DEC-019/026/031/036 |
| Versione e atti precedenti | A-17/r2, SNAP-902-01, DC-ARC-08, RV-ARC-17, W-ARC-02 |
| Verifiche e riscontri | VFY-ARC-01 e VFY-ARC-02, EV-ARC-01/02, GR-902/903/904 e compensazione del caso |
| Questione aperta e limiti | I-ARC-04 aperto. I dati sono fittizi e il controllo è documentale. Un custode o un’autorizzazione reale è fuori dal caso |
| Operazione consentita nel caso | IE può fare una verifica correttiva della dipendenza nel perimetro già assegnato, con le restrizioni in vigore |
| Condizione di avanzamento | RA accerta AUT, RIP, APER in TE17 con tutte le cause pertinenti risolte e le prove attuali. Poi accerta di nuovo le guardie di TE08 |
| Ricezione | S30 avvia un nuovo processo sui soli documenti e dati della consegna. Ricostruisce le premesse e il fermo, senza memorizzare la conversazione. L’effettivo incarico del destinatario richiede verifica propria |

Dalla radice usare `python evidence/checks/validate_model.py --handoff` su Windows o `python3 evidence/checks/validate_model.py --handoff` su macOS con Python 3.10 o successivo. L’esercizio verifica la ricostruzione del contesto attraverso record disponibili. Il comando non effettua scritture, invii o transizioni. [Riscontro](../../reports/evidence/WP-006-RISCONTRI.md)
