# Esempio semplice — dal dossier alla decisione

Fatti, ruoli e atti operativi sono illustrativi. Il confronto dei dati locali è ripetibile. Sono usati i dati di P90, non un’istanza operativa reale. [P90](../../protocols/examples/P90-dossier-documentale.md) · [G-901](../../quality/examples/G-901-DOSSIER.md) · [Dati del caso](FIXTURES.json)

## Identità, lavoro e verifica

| Record | Fonte e fatto osservabile |
| --- | --- |
| dossier::P90@P90-ILL-2 | Scheda P90 0.1.0, sezioni 08–09 |
| dossier::REQ-CORR@r1 e dossier::P90/CA-01@P90-ILL-2 | Il dossier segue gli ID della richiesta nell’ordine dichiarato e riproduce titolo e versione da R1 |
| dossier::M-ILL@r1 e dossier::WORK-DOSSIER | Mandato sintetico per il confronto. L’IE del caso produce la versione. I limiti restano quelli di P90 |
| dossier::ART-DOSSIER@r1 | E-01/dossier/r1, dati fissati nella sezione datasets/dossier del file dei dati. L’identità logica è dossier::ART-DOSSIER |
| dossier::VFY-001 | Verifica automatizzata dimostrativa, attesi D-02 poi D-01 e zero divergenze per ID, titolo e versione. La provenienza dei dati viene confrontata con le due righe di P90 |
| dossier::EV-01 | Risultato di test, prodotto nel controllo locale di WP-006. Input REQ-01/r1, R1 e dossier r1. Osservati due valori coincidenti con zero divergenze nel dataset dossier |
| dossier::VR-001 e dossier::GR-901-01 | Risultato PASS su r1, GR di G-901 0.1.0. Le decisioni e l’autorità del caso restano fittizie |

Il comando di ripetizione è `python evidence/checks/validate_model.py --demo dossier` da Windows, oppure `python3 evidence/checks/validate_model.py --demo dossier` da macOS con Python 3.10 o successivo. Il codice applicato è il file del commit identificato dallo ZIP di WP-006. Dalla radice il metodo legge JSON UTF-8, usa la libreria standard, confronta le liste nell’ordine dichiarato e accerta SHA-256 sui byte canonici descritti nel controllo. Configurazione e dipendenze ulteriori sono inapplicabili. Input, parametro e versione sono identificati. Per log ed exit code osservati vedere [riscontri](../../reports/evidence/WP-006-RISCONTRI.md). Il limite sono i campi del dataset. Il sottocaso `--demo broken` usa un diverso output fissato con hash valido, ma la versione osservata per D-01 è errata. Il risultato del controllo segnala la divergenza nonostante l’integrità dei byte.

## Matrice, quadro e decisione

L01 da P90 fissa il requisito, L02 il criterio e L03 il lavoro. L04 fissa il mandato e L05 la versione prodotta. L07 e L08 convergono su VFY-001. L09 acquisisce EV-01, L10 e L11 giustificano VR-001, L13 sostiene GR-901-01. L14 fissa i riferimenti per SNAP-001, L15 collega DC-001. Per il percorso inverso partire da DC-001, passare per quadro, GR, risultato ed evidenza e ritrovare verifica, versione, requisito, criterio e fonte. I dati contengono gli ID delle relazioni. La revisione r2 illustra un’altra versione nota, priva di eredità automatica di VR-001.

**SNAP-001.** Quadro sintetico ordinato 3, stato E2, revisione attesa sq-01. La baseline è quella di DEC-019/026/031/036. Oggetto r1, mandato M-ILL, CA-01 e GR-901-01 applicabili. Il caso assume AUT e LIB dimostrate e la fonte P90 fornisce NREV e NAPR per l’esecuzione. PRO si fonda sul GR. La versione corrente osservata nel caso coincide. Deroghe e nuovi atti sono inattivi nel perimetro.

**DC-001.** RA-ILL ha ruolo RA nel caso. TE05 ammesso in simulazione, a partire da E2, con base SNAP-001. L’effetto previsto dal modello è preparare la chiusura. L’atto riguarda solo r1 e il mandato indicato.

**Impatto e storia.** S16–S19 esercitano assenza di certezza, riuso dimostrato, riuso senza riscontro di verifica e invalidazione con mantenimento del PASS originale. Il caso base non invoca rettifiche, deroghe o prove riservate.
