# Esecuzione illustrativa P03 — Turni personali su iOS

**Simulazione.** Tutti gli atti umani, incarichi, dati di prodotto e risultati documentali di caso sono fittizi. [TRD](TRD.md) · [Data Architecture](DATA.md) · [Fixture ETS](../FIXTURES.json)

## E1 Identità e quadro

`turni-fixture::E-P03-301`, mandato `turni-fixture::MAN-012@1`, coppia `turni-fixture::ART-005@2` e `turni-fixture::ART-006@2`. GR `turni-fixture::GR-301`, G-003 0.1.0 WP-012/P03-R1. Snapshot `turni-fixture::SNAP-301` ordine 60, premesse a giudizio. AV/RA e verifica IE assegnati. RV e AP distinti da IE quando intervengono.

## E2 Applicabilità e ingresso

AV risolve Vision, PRD @2, Flow @2 e DS @2 con atti illustrativi dei WP precedenti. RA registra TE00 e accerta AUT, LIB e AVV per TE01, poi ESE per la consegna TE02. Profilo semplice. CHK-15 e 22 sono esclusi con ragione.

## E3 Risultati dei controlli

[Metodi G-003](../../../../protocols/p03/G003-ARCHITECTURE-REVIEW.md). Le righe attive riferiscono VFY-3nn, EV-3nn e VR-3nn. L08 indica oggetti documentali e L07 criteri. L09–L13 collegano osservazione, risultato e GR.

| Check | Osservazione | Giudizio e contributo |
| --- | --- | --- |
| CHK-01 | Mandato MAN-012@1 e adozioni PRD, Flow e DS esatte risolti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-02 | I cinque requisiti adottati hanno contratti, componenti e piani. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-03 | CTR-EMPTY distingue esito vecchio e nuova lettura. CTR-EDIT conserva gli effetti di INT-SAVE. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-04 | Le condizioni AX e il feedback DS sono attribuiti a presentazione con risultati del dominio. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-05 | Tre componenti in un unico confine locale. Flussi di lettura e commit identificati. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-06 | Presentazione, dominio e custodia hanno ragioni distinte e responsabilità mappate. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-07 | CTR-EDIT conserva identità e nota. Rifiuto e ripresa preservano il record intero. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-08 | Presentazione → dominio → store. Nessuna dipendenza di prodotto remota. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-09 | DEC-501 confronta file, archivio locale e remoto con criteri del PRD. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-10 | Le soglie e condizioni originali di CA-01/03/04/05 rimangono nel PRD. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-11 | Fattibilità valutata sulla specifica. PoC e benchmark pianificati con prerequisito e limiti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-12 | ENT-TURNO e ENT-LETTURA hanno identità, significati, proprietà e relazione. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-13 | INV-01–03 hanno applicatori fuori dalla presentazione, punti di controllo e metodi. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-14 | STORE-LOCAL autorevole, contesto volatile e ripresa con record intero. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-15 | Primo schema, migrazioni pregresse escluse dalla baseline. | N · ESCLUSO |
| CHK-16 | Turni e note classificati, accesso locale e protezione progettata con limiti del profilo. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-17 | Esiti per intervallo invalido, conflitto e scrittura interrotta distinti da conferma. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-18 | Tracce da Vision e PRD a Flow/DS, contratti, DEC, invarianti e verifiche. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-19 | La coppia @2 è riferita alle revisioni adottate in WP-010/WP-011 nel caso. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-20 | Profilo semplice con tre responsabilità e due categorie di dati, senza remoto. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-21 | L08 per ispezione documentale, L27 per i piani. Nessun risultato empirico attribuito. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-22 | Nessuna precedente coppia P03 giudicata nel caso. | N · ESCLUSO |

## E4 Trattamenti eccezionali

Nessuna carenza locale da trattare. Inderogabilità G-003 applicata.

## E5 Aggregato e interfaccia

AG07 PASS, 20 sostenuti e due esclusi. La prova della coppia supporta PRO. Con REV-301-P03 indipendente e APP-301-P03 umano RA esercita TE03, TE07, TE09 e TE12 fino a E6 POSITIVO. Le prove di prodotto, PoC e benchmark pendono.

## E6 Registrazione e storia

L14 fissa mandato, baseline, riferimenti, versioni e GR sullo Snapshot. L15 lega DC-301-P03. APP-301-P03 e REV-301-P03 riferiscono la coppia con L22/L21. Il PO ha dichiarato vincoli e perimetro senza elaborare il dossier o produrre le prove.

### Traccia e piani

Da Vision `turni-fixture::ART-001@1` a PRD `turni-fixture::ART-002@2` con L27 e con fonti e criteri L01/L02 del PRD. REQ-102@1/CA-02@1 → Flow INT-SAVE → CTR-EDIT → CMP-DOMAIN e CMP-STORE → DEC-501 → ENT-TURNO → INV-01/02 → CHK-07/13 e piano VFY-362. Inversamente, rifare la traccia da prova o regola al criterio e alla fonte. VFY-360 e seguenti identificano piani con L07 e dipendenza L27. L08 si aggiunge quando l’oggetto specifico è identificabile. Nessuna prova futura è già eseguita.

### Cambi e impatto

Delta solo tecnico proposto. Sostituire il meccanismo SQLite con un file locale con sostituzione indivisibile, mantenendo contratto, note, soglie, accesso locale e condizioni di recupero. CHANGE-A-T01 coinvolge TRD, Data Architecture, DEC-501, INV-03 e VFY-360/365. Le fonti di prodotto restano pertinenti se la nuova prova conferma senza cambiare gli effetti. Valutare profili di storage, test di guasti e riuso prima dell’adozione tecnica.
