# E2E-004 — ricezione effettiva del dossier

In aggiunta al processo automatico da stdin, un ricevente Codex distinto ha ricevuto un incarico circoscritto di lettura senza la conversazione di origine. Ha consultato le tre fonti assegnate da [HANDOFF.json](HANDOFF.json), senza modificare il fascicolo. La titolarità e le firme del caso sono simulate. Il riscontro del ricevente è effettivo come osservazione sulla leggibilità del dossier.

| Parte | Riscontro |
| --- | --- |
| Fonte e revisione | Identificate le sette revisioni correnti e `turni-fixture::BASE-A3@1` nella fonte di autorità. Il lettore riconosce Foundation 0.1.0, DEC-060/066/071/076/081 e il ruolo storico del Plan @2. |
| Mandato e giudizi | Individuati MAN-A3-PLAN, G-004-A3, REV/APP e SNAP sulla versione @3. MAN-A3-ARCH e APP-A3-ARCH circoscrivono il delta che risolve P-DATI-A nel dossier. P-COMMIT-A resta empirico. |
| Operazione, requisiti e prove | ASG-A3-RCV ammette sola lettura e segnalazione per UNIT-READ. Individuati REQ-001@2/CA-01@2, REQ-104@1/CA-04@1 e VFY-474/475. Fonte PRD risolve soglia 8 s, la suite futura di misura è VFY-477. |
| Arresto | UNIT-STORE, prova P-COMMIT-A e mandato operativo restano pendenti. Nessuna autorizzazione dedotta da approvazione del piano né dalla consegna al ricevente. |
| Discrepanza effettiva | Prima stesura A3 indicava MAN-010 nel ponte P01. Il PRD dice MAN-001@1. Dopo l’allineamento e l'esplicitazione di BASE-A3 e APP-201 nel P02, una seconda ricezione ha confermato il quadro. |
| Limite residuo | Il PRD storico chiama APP-101 atto P00 simulato. La fonte A3 esplicita che è iscrizione derivata e identifica APP-A-001 come prova. La verifica diretta di alcuni atti integrali, inclusa l'adozione P02, richiederebbe aprire ulteriori file. L’incarico di lettura non li richiedeva. |

Fonti del riscontro: [A3](TURNI-R3.md), [PRD](../../../artifacts/prd/examples/CASO-A-TURNI.md) e [piano precedente](../../../artifacts/planning/examples/turni/PLAN.md). I rami positivo/negativo del processo automatico sono nel [registro](../WP-014-ESITI.json). La ricezione effettiva non è una revisione indipendente del metodo e non misura aderenza di altri modelli.
