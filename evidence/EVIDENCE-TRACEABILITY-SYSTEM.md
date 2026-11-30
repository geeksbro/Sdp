# SDP Evidence & Traceability System

**Proposta 0.1.0** · WP-006 · Per revisione

La norma disciplina il modo in cui si ricostruiscono fatti, verifiche e decisioni per un perimetro. Si applica dalla sua adozione. Autorità, passaggi, calcolo degli esiti, eccezioni e conformità derivano dalle rispettive fonti. [Master Protocol](../MASTER-PROTOCOL.md) · [Protocol Standard](../protocols/PROTOCOL-STANDARD.md) · [Lifecycle](../lifecycle/LIFECYCLE.md) · [Quality Gate System](../quality/QUALITY-GATE-SYSTEM.md)

[Glossario](GLOSSARY.md) · [Identità](IDENTIFICATION.md) · [Catalogo probatorio](EVIDENCE-CATALOG.md) · [Relazioni](RELATIONS.md) · [Storia e impatto](HISTORY-IMPACT.md) · [Quadro decisionale](SNAPSHOTS.md) · [Integrazione](INTEGRATION.md) · [Template e checklist](TEMPLATES.md)

## ETS-01 — Pretesa e origine

Chi afferma un esito rilevante MUST identificare affermazione, fatto o inferenza, autore e ruolo, mandato, oggetto e versione, perimetro, criterio e riscontri pertinenti. Una dichiarazione personale conserva il valore definito da MP-06.1. Un fatto osservato e una conclusione di conformità hanno funzioni distinte. Il responsabile MUST rendere risolvibile la fonte applicata e dichiarare le parti non determinate. MP-02 e MP-10 disciplinano l’autorità degli attori.

## ETS-02 — Provenienza e ripetizione

Chi produce una prova MUST registrarne tipo, provenienza, riferimento, metodo e limiti secondo il [catalogo](EVIDENCE-CATALOG.md). Prima di usare il risultato chi valuta MUST verificare integrità relativa al reperto, pertinenza, sufficienza e validità corrente separatamente. Il risultato dichiarato, il tentativo, l’esecuzione e l’esito osservato sono fatti distinti. Il responsabile MUST registrare esecuzioni mancate, fallimenti e riproduzioni non possibili con quanto effettivamente osservato. Si applicano MP-06 e QG-02.

## ETS-03 — Percorso di tracciabilità

Il responsabile MUST mantenere i riferimenti obbligatori del [modello delle relazioni](RELATIONS.md). Una catena di decisione si può percorrere da ogni prescrizione applicabile a implementazione, prove e decisione e dal record decisionale ai presupposti. Per un elemento pianificato la traccia indica ciò che manca e perché. L’assenza di un collegamento richiesto è un riscontro incompleto. Riferimenti multipli sono ammessi quando l’ambito di ogni legame è determinato.

## ETS-04 — Storia, impatto e riuso

Chi registra MUST conservare l’originale e creare un record collegato per rettifica, sostituzione o invalidazione, secondo [storia e impatto](HISTORY-IMPACT.md). La disponibilità storica e l’utilizzabilità corrente sono valutazioni distinte. Per un cambio, l’Implementation Engineer MUST delimitare la propagazione degli effetti e documentare ogni riuso proposto. L’autorità competente verifica il riuso. Un esito impattato o incerto resta inservibile per quel nuovo giudizio fino alla rivalutazione di MP-07.2, LC-05, LC-06 e QG-05.

## ETS-05 — Base della decisione

Chi accerta un passaggio MUST fissare un [Decision Snapshot](SNAPSHOTS.md) con premesse, riferimenti, ruoli e perimetro, e collegare l’esito decisionale senza alterare il quadro usato. Prima dell’effetto il decisore MUST rivalutare la revisione attesa, l’efficacia degli atti e i cambiamenti pertinenti secondo LC-04. Un mutamento rilevante richiede un quadro sostitutivo. Un ordine indeterminabile mantiene il passaggio in attesa secondo LC-03 e LC-04.

## ETS-06 — Riferimenti riservati

Il produttore MUST raccogliere il minimo necessario e controllare che log, sorgenti, configurazioni, percorsi, nomi di file e metadati dei reperti destinati al repository non espongano segreti, dati personali o informazioni proprietarie. Credenziali, token e chiavi API restano fuori dal repository e dagli archivi di revisione. Il responsabile MUST usare riferimenti relativi o identificativi opachi e autorizzazioni di accesso appropriate. Un identificativo opaco rinvia a un reperto custodito dal soggetto competente ed è accompagnato da ambito, revisione, custode e condizioni di consultazione.

Per la redazione, chi produce MUST fissare un derivato distinto, collegare il riferimento riservato all’originale, registrare classe delle rimozioni, motivo, revisione e ciò che il derivato consente di verificare. I dati riservati rimossi restano fuori dal derivato, dai comandi pubblicati e dai log. Il produttore MUST NOT pubblicare digest di credenziali o di dati riservati facilmente indovinabili. Il Reviewer MUST dichiarare se ha potuto consultare originale o derivato e quali proprietà ha verificato. Se è necessaria una prova non consultabile, il decisore MUST trattare la corrispondente condizione come mancante o indeterminata secondo la fonte. Il responsabile MUST ottenere l’accesso dall’autorità di custodia. Un riferimento inaccessibile conserva la storia ma non costituisce un accertamento.

## ETS-07 — Continuità tra agenti

Chi consegna MUST compilare l’handoff con riferimenti stabili allo stato e alle prove correnti, limiti, sospensioni, operazioni consentite e condizioni per proseguire. Chi riceve MUST ricostruire il quadro dai record, accertare l’autorità per le proprie operazioni e dichiarare discrepanze e dati mancanti. Una nuova assegnazione o delega segue le fonti del mandato. L’handoff trasferisce contesto e riferimenti. Un agente può riprodurre le verifiche usando la consegna e le risorse a cui è autorizzato, indipendentemente da chat, provider o dispositivo. [Template di handoff](TEMPLATES.md#handoff-tra-agenti)

## ETS-08 — Controllo e portabilità

Il verificatore MUST tenere distinti esecuzione del controllo strutturale, ripetizione di un metodo e valutazione umana della prova. Le istruzioni operative usano UTF-8, percorsi relativi alla radice e comandi con prerequisiti espliciti. I controlli locali usano Python 3.10 o successivo e libreria standard. Dalla radice usare `python evidence/checks/validate_model.py` su Windows o `python3 evidence/checks/validate_model.py` su macOS, con interprete disponibile. I controlli non applicano transizioni. L’eventuale condivisione remota segue l’autorizzazione prevista per WP-008. [Scenari e dati](../reports/evidence/WP-006-SCENARI.md)
