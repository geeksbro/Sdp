# Adottare SDP in un progetto

Mantieni una copia SDP alla revisione scelta. Un clone affiancato con riferimento relativo è sufficiente; un submodule può fissare l'identità quando tutti gli incaricati hanno accesso. I file e le prove del prodotto rimangono nel suo perimetro. Il [Quick Start](QUICK-START.md) distingue baseline stabile e candidata.

## Atto e indice del progetto

| Registro | Minimo da risolvere |
| --- | --- |
| Adozione SDP | ID, decisore umano e data, versione e commit o digest del manifest, posizione relativa, discipline applicabili e atti. Dichiarare se si usa il candidato in una prova. |
| Mandato | ID, autorità umana competente, idea fonte, scopo, confini, limiti, assegnazioni, durata e condizioni di arresto. Per un progetto nuovo inizia con P00. |
| Ruoli | AV/RA e IE, Reviewer idoneo e Approver umano. Per ciascun giudizio annota assegnazione, versione, contributi materiali e rischio. |
| Indice | Product Baseline, Vision e sei versioni logiche con custode/ancora, stato, priorità, impedimenti, piani ed esiti per operazione. |
| Giudizi e atti | GR, EV/VR, revisione, decisione, snapshot, riscontri accessibili a chi giudica e cronologia. |

Esempio per il registro: `SDP-AD-01` registra revisione, posizione `../Sdp` e decisione umana. `MAN-P00-01` autorizza sola definizione, con persone, termine, descrizione originale, criteri P00 e confini. L’autorità compila e conferma i campi. L’agente può proporre la registrazione, esplicitare ciò che manca e chiedere la decisione pertinente.

## Passaggi e prove

P00/G-000 consegna Vision e scelta, P01/G-001 requisiti, P02/G-002 comportamento e resa, P03/G-003 meccanismi e dati, P04/G-004 piano e condizioni. Giudica versione e perimetro esatti; fissa i prerequisiti adottati prima di ogni ingresso. Il passaggio include prove pertinenti, revisione e approvazione umana. Il mandato successivo è un atto distinto.

Per un’ispezione su un documento usa L08 verso la verifica sulla revisione realmente osservata. Per un piano su software senza oggetto esatto, collega criterio con L07 e premesse documentali con L27. Registra esecuzione ed esito solo quando osservati. [Relazioni ETS](../evidence/RELATIONS.md) · [OBS-020](../reports/evidence/WP-014-OSSERVAZIONI.md#obs-020)

## Cambi e handoff

Fissa per ogni decisione le premesse già esistenti, scope, ruoli, versioni, esiti e pendenze. Una proposta di modifica usa L17/L27 per esaminare effetti; l'atto competente aggiorna la baseline. Conserva esiti originari con il loro oggetto e documenta qualsiasi riuso puntuale. In presenza di più cause ricalcola tutte quelle pertinenti e registra la ripresa solo quando ne ricorrono le condizioni.

Per trasferire una singola operazione consegna indice, versioni, atti, ruolo del destinatario, unità, dipendenze, CA, prove previste e arresti. Il ricevente ricostruisce quadro e autorità prima di agire. [Context Loading](../artifacts/CONTEXT-LOADING.md) · [Modello dossier](../artifacts/planning/TEMPLATE-DOSSIER.md) · [Guida Codex e Claude](AGENTI.md)
