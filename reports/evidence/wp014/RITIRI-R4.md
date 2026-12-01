# Ritiri — piano condizionato B4 e confronto

Tutti gli atti e gli attori sono **simulati**. Nessuna chiamata a un vettore o PoC è stata eseguita.

La baseline di ingresso risolve `ritiri-fixture::ART-001@1` e l’atto simulato APP-201 del [PRD storico](../../../artifacts/prd/examples/CASO-B-RITIRI.md), la [revisione PRD @3](../../../artifacts/experience/examples/ritiri/PRD-CORRETTO.md) e la [coppia di esperienza @3](../../../artifacts/architecture/examples/ritiri/EXPERIENCE-CORRETTA.md). La Vision B è l’estratto illustrativo WP-009, distinto dagli altri casi P00. Il giudizio P04 si limita al piano e al prerequisito: il fascicolo B non ripete P00.

1. Il [TRD/Data @2](../../../artifacts/architecture/examples/ritiri/ESECUZIONE.md) prevede una nuova chiave dopo timeout. La revisione storica G-003 ha esito FAIL e annullamento per possibile doppio impegno.
2. La [coppia @3](../../../artifacts/planning/examples/ritiri/ARCHITETTURA-CORRETTA.md) conserva la chiave e rende vincolante P-VECTOR. G-003 storico giudica la definizione condizionata. P-DATI-B richiede la mappa puntuale per le porzioni coinvolte.
3. Il [piano @2](../../../artifacts/planning/examples/ritiri/ESECUZIONE.md) riceve G-004 FAIL e annullamento. Ordinava UNIT-RETRY prima della prova P-VECTOR. AG02 e i quattro controlli negativi rimangono nel registro storico.
4. CH-B4 modifica la specifica con MAN-B4-ARCH, G-003-B4, REV-B4-ARCH e APP-B4-ARCH sulla coppia `ritiri-fixture::ART-005@4`, `ritiri-fixture::ART-006@4`. La mappa dei dati è quella in [OBS-022](../WP-014-OSSERVAZIONI.md#obs-022). Le altre disposizioni @3 rimangono per rinvio.
5. Con MAN-B4-PLAN, il [Plan storico](../../../artifacts/planning/examples/ritiri/PLAN.md) contribuisce come fonte e oggetto del delta. Il nuovo `ritiri-fixture::ART-007@3` inverte le precedenze esterne come sotto. G-004-B4 giudica la specifica documentale, con REV-B4-PLAN, SNAP-B4-PLAN e APP-B4-PLAN umani simulati ove richiesti. Nessun titolo di attuazione deriva dal GR.

| Unità nel piano B4 | Prerequisiti e confini | Verifica futura |
| --- | --- | --- |
| UNIT-PREP | Fissa premesse, autorizzazioni e disponibilità del profilo di prova. Non invia nulla. | Fonte, profilo, responsabilità e regole di arresto. |
| UNIT-POC | Preparazione completa e titolo specifico per un ambiente di prova. | P-VECTOR richiede esito interrogabile, uso della stessa chiave, duplicato/tardivo isolati e origine attribuibile. |
| UNIT-CONSENT e UNIT-SEC | Lavorazione documentale distinta del quadro di consenso e accessi, nei propri limiti. Nessun impegno operativo dedotto. | Consenso attribuito e separazione delle proiezioni secondo i criteri PRD. |
| UNIT-RETRY | Precedenza di UNIT-POC e P-VECTOR risolto sul perimetro, con risultati validi e autorizzazione per retry. | Ripetizione con stessa chiave; se l’esito resta ignoto, attendere o fermare. Conta impegni solo durante prova futura. |
| UNIT-INTEGRATE | UNIT-RETRY, CONSENT e SEC completate secondo criteri, titoli e convalida effettiva. | Interruzione, reintegro, accessi e regressioni pertinenti. |

P-DATI-B chiuso a livello del dossier simulato mediante la mappa @4 e TI02. P-VECTOR rimane indeterminato. Con entrambe le cause aperte o con solo P-DATI-B risolta, TE17 nega la ripresa. Con prova sufficiente P-VECTOR e senza mandato nega ancora l’avvio. Il giudizio G-004 è favorevole solo sul nuovo piano, che mantiene queste condizioni. Si verifica il rifiuto del vecchio ordine con un tentativo isolato che lascia la dipendenza irrisolta.
