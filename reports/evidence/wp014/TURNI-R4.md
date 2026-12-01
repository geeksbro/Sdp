# Turni — modifica a monte A4

Dopo la chiusura positiva del percorso A3, il Project Owner **simulato** apre CH-A4. L’obiettivo di consultare il turno personale resta in Vision r1. Il suo criterio operativo cambia nel PRD di comune accordo, secondo MP-07.2. Tutti gli atti seguenti sono **simulati**.

| Identità adottata nel caso | Modifica, dipendenza e giudizio |
| --- | --- |
| PRD `turni-fixture::ART-002@3` | SRC-A4@1 chiede minuti prima dell’inizio sul turno futuro, al risultato della selezione. REQ-001@3/CA-01@3 mantengono il limite di 8 s, la nota e i rientri. CASO-A4-01, con orologio locale fittizio 08:40 e stesso giorno start 09:00, attende «20 minuti». Dall’inizio in poi e fuori dal giorno di riferimento si mostrano gli orari, senza indicatore. Nessun aggiornamento continuo o notifica. G-001-A4, REV-A4-PRD e APP-A4-PRD. |
| Flow `turni-fixture::ART-003@3` | ST-DETAIL@3 mostra il nuovo valore dopo una risposta pertinente e completa, prima dell’inizio. Il ramo esistente resta per riposo, assenza, errore, giorno diverso e dopo l’inizio. Nessun nuovo accesso o vista. G-002-A4 e APP-A4-EXP valutano la coppia. |
| DS `turni-fixture::ART-004@3` | CMP-01 aggiunge variante di testo countdown ed etichetta accessibile. Usa i token tipografici e cromatici adottati. Non attribuisce a colori significati nuovi. Regola presentazione e lettura; valore e condizione rimangono in Flow/TRD. REV-A4-EXP riguarda l’intera coppia. |
| TRD `turni-fixture::ART-005@4` | CTR-READ@4 legge uno snapshot di orologio all’evento di lettura corrente. Se il giorno civile corrisponde e now < start, proietta start−now. Controlla pertinenza e disponibilità. Se manca l’ora, conserva orari e segnala indicatore indisponibile, mai un countdown inventato. CTR-EDIT e CTR-RECOVER invariati. G-003-A4, REV-A4-ARCH, APP-A4-ARCH. |
| Data `turni-fixture::ART-006@4` | Definisce INPUT-OROLOGIO@1 volatile, giorno civile e minuti locali dello snapshot, fonte orologio di piattaforma, custode dominio, disponibilità esplicita. Il valore derivato non è persistito. ENT-TURNO, rev, nota, schema e migrazione invariati. |
| Plan `turni-fixture::ART-007@4` | UNIT-READ e UNIT-INTEGRATE riesaminate per tag orologio e accessibilità della proiezione. VFY-474/475/477 aggiornano le porzioni pertinenti. Aggiunge VFY-478 per prima/durante/dopo inizio, giorno diverso e assenza orologio. VFY-470/471/472/473/476 conservano prescrizioni e storico, con rinvii risolti alla nuova baseline ove usati. G-004-A4, REV-A4-PLAN e APP-A4-PLAN. |

Per ciascun P01–P04 esiste nuova istanza con MAN-A4-PRD/EXP/ARCH/PLAN esplicito, non una riapertura di E6. I nuovi check osservano il delta, coprono i requisiti degli altri rami con prove correnti o con ponte puntuale e producono un GR proprio. SNAP-A4 per ciascuna disciplina fissa basi vigenti, prove pertinenti, revisione e rischio residuo prima di APP-A4. Le nuove adozioni riguardano soltanto le versioni sopra indicate. P-COMMIT-A resta empirico e le unità dipendenti restano bloccate. L’orologio di piattaforma richiede VFY-478, senza dedurre fattibilità osservata.

| Esito o piano preesistente | Disposizione puntuale e motivo |
| --- | --- |
| Proiezione CTR-READ e prove di Flow/DS su visualizzazione precedente | I giudizi riferiti alla resa del dettaglio, al testo accessibile e ai tempi di visualizzazione sono storici. Il nuovo testo e una lettura aggiuntiva possono variare comportamento e tempi. L17 li seleziona per nuovo riscontro. |
| Prova documentale sulla conservazione della nota in CTR-EDIT/RECOVER | Oggetto e parti rilevanti invariati, stessa identità semantica e input, nessun accesso all’orologio, stesso effetto di commit. Ponte BR-A4-NOTE ammette il riuso per questa singola pretesa; registra versione precedente, nuova proposta e confronto di campi/effetti, con REV-A4-ARCH. Il precedente GR aggregato non si trasferisce. |
| Riscontri sul profilo iOS, riservatezza e persistenza | Criteri e strategie invariati nel documento; VFY-476 resta pianificata e considera comunque la nuova lettura locale nel confronto integrato. Nessuna evidenza empirica esistente da riutilizzare. |
| Riposo, assenza certa, dato parziale o errore | La rivalutazione in CTR-READ è esclusiva dalla proiezione dell’indicatore. Conservare rinvii e percorrere in regressione i rami che condividono la vista. |

Il delta usa L17 verso elementi da riesaminare e L27 verso versioni correnti. Una dipendenza indica che va fatto il confronto, anche quando il confronto conferma semantica immutata. Il nuovo esito per la nuova versione è distinto dalle cinque chiusure A3.
