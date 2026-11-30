# Esecuzione illustrativa P02 — Turni personali su iOS

**Simulazione.** Tutti gli atti e gli incarichi di prodotto sono fittizi. Le osservazioni riguardano il contenuto dei dossier. [Application Flow](FLOW.md) · [Design System](DESIGN-SYSTEM.md) · [Registro strutturato](../FIXTURES.json)

## E1 Identità e quadro

Istanza `turni-fixture::E-P02-201`, mandato `turni-fixture::MAN-011@1`, coppia `turni-fixture::ART-003@2` e `turni-fixture::ART-004@2`. GR `turni-fixture::GR-201`, G-002 0.1.0 WP-011/P02-R1. Snapshot `turni-fixture::SNAP-201` ordine 60, premesse a giudizio. Assistenza AV/RA e verifica IE assegnata. RV e AP distinti da IE quando intervengono.

## E2 Applicabilità e ingresso

AV risolve la Vision P00, PRD @2 e APP-001 simulato WP-010. RA registra TE00 e accerta AUT, LIB e AVV per TE01, poi ESE per la consegna TE02. Profilo semplice. CHK-17 e CHK-18 sono esclusi con ragione in tabella.

## E3 Risultati dei controlli

Metodi nella [definizione G-002](../../../../protocols/p02/G002-DESIGN-REVIEW.md). Per le righe attive la verifica documentale è VFY-2nn, con riscontro EV-2nn e risultato VR-2nn. Il riscontro è il confronto citato in tabella per gli oggetti fissati nelle relazioni L08. L07 riferisce il CA P02, L09–L13 collegano osservazione, esito e GR.

| Check | Osservazione | Giudizio e contributo |
| --- | --- | --- |
| CHK-01 | Mandato MAN-011@1 e adozione APP-001 di ART-002@2 risolti per il lavoratore singolo. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-02 | Mappa copre i cinque requisiti adottati, incluse assenza, orari, offline, VoiceOver e recupero. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-03 | FLOW-01 apre e torna, FLOW-02 modifica, FLOW-03 rientra da interruzione. Il ramo assente torna all’elenco. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-04 | Elenco, dettaglio e modifica hanno compito, dati, attori e uscita propri. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-05 | Rappresentati vuoto, attesa, errore, conferma, interruzione e ripristino. Rete assente conserva i compiti. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-06 | BAD conserva input e FIX riporta al campo. Dopo interruzione RESUME preserva una versione intera. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-07 | Salva valido conserva ID e nota. Ripetizione singola e fallback coerenti con il perimetro. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-08 | Data, stato e fascia precedono nota o correzione. Gli intenti sono attribuiti come ipotesi progettuali. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-09 | Due temi e gerarchia di ruoli, segnale sempre associato a testo o annuncio. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-10 | Tre componenti hanno responsabilità e uso. Gli alias dei due temi terminano alle primitive. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-11 | MOT-01 evidenzia una conferma già disponibile. LEAVE interrompe e il profilo ridotto conserva annuncio e focus. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-12 | AX-01 e AX-02 percorrono lettura, modifica e recupero con VoiceOver previsto, senza dichiarazione di prova sul dispositivo. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-13 | Profilo semplice con tre superfici, componenti minimi e condizioni attive coperte. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-14 | Trace Vision → PRD → REQ/CA → compiti e contratti → componenti e prove. Gli esiti software restano futuri. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-15 | La coppia @2 è fissata sulla stessa revisione ART-002@2 e mappata nello Snapshot. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-16 | Ispezioni documentali sulla coppia con L08. Il piano VFY-260 usa L27 e non ha esito. | A · PASS, VALID, sufficiente, SOSTENUTO |
| CHK-17 | Prima definizione P02 su PRD @2. Nessun giudizio P02 precedente invocato. | N · ESCLUSO |
| CHK-18 | Nessuna sessione, dato condiviso tra ruoli o azione irreversibile in perimetro. La riservatezza locale resta in CHK-07/12. | N · ESCLUSO |

## E4 Trattamenti eccezionali

Nessuna carenza locale da trattare. Inderogabilità G-002 applicata.

## E5 Aggregato e interfaccia

AG07 PASS, 16 sostenuti e due esclusi. La prova della coppia supporta PRO. Con REV, RV indipendente e APP umano competente vengono esercitate TE03, TE07, TE09 e TE12 fino a E6 POSITIVO. Le verifiche software sono pendenti.

## E6 Registrazione e storia

L14 fissa mandato, baseline, PRD adottato, revisioni e GR sullo Snapshot. L15 lega DC-201. REV-201 REVIEW PASSED e APP-201 simulati riferiscono la coppia con L21/L22. Il PO ha espresso il bisogno senza redigere oggetto o prove del giudizio P02. RA registra passaggio e limiti.

### Prove pianificate e tracciabilità

Da Vision `turni-fixture::ART-001@1`, L27 lega la base PRD e da questa Flow e DS. L01/L02 e REQ/CA del PRD legano le fonti e i criteri. Il [catalogo Flow](FLOW.md) collega il compito a percorso, superficie, interazione e componenti DS. Il [catalogo DS](DESIGN-SYSTEM.md) risolve regole, token, MOT e AX. VFY-260 e seguenti identificano piani di prova software in cui L07 lega il criterio di prodotto pertinente e L27 i riferimenti documentali PRD/Flow/DS. L08 sarà associata alla specifica versione oggetto quando questa sarà identificabile. Nessun risultato o evidenza futura è registrato. A titolo di esempio, REQ-102@1/CA-02@1 → TASK-02 → FLOW-02 → VIEW-03 → INT-SAVE → CMP-02/TOK-FEEDBACK e AX-01 → verifica documentale CHK-07 e piano CA-02.

### Cambi e impatto

Un cambio del token condiviso TOK-STATUS impatta l’alias TOK-FEEDBACK, CMP-02 e CMP-03 e gli usi nei tre compiti. Riesaminare resa, modi di stato, contrasto, annunci e test pianificati. Un eventuale cambio del vincolo relativo al turno è un CHANGE di competenza PRD e seleziona Flow, DS, verifiche e contratti a valle. I giudizi @2 rimangono riferiti alle revisioni attuali.
