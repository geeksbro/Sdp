# Avviare SDP con Codex e Claude Code

Apri la radice del prodotto e rendi leggibile la copia SDP autorizzata. Usa un percorso relativo o una copia fissata nel Git del progetto con accessi appropriati. I file agenti servono a reperire l’indice e i documenti; gli atti e le assegnazioni stabiliscono cosa è consentito.

| Client | Configurazione e controllo |
| --- | --- |
| Codex | Apri la cartella nell'app o avvia `codex` dalla radice. Nell’`AGENTS.md` del prodotto indica il suo indice e registro, la copia SDP fissata e la regola di arresto. Chiedi al client di elencare riferimenti e stato risolti. [Istruzioni AGENTS.md di Codex](https://developers.openai.com/codex/guides/agents-md/) |
| Claude Code | Avvia `claude` dalla radice. Un `CLAUDE.md` breve può importare `@AGENTS.md`. Controlla in sessione i file caricati con `/memory`. Abilita la directory della copia affiancata solo se serve e l'accesso è consentito. [Istruzioni Claude Code](https://code.claude.com/docs/en/memory) |

## Richiesta di avvio

Richiesta iniziale «Adotta SDP. Voglio sviluppare una nuova applicazione. Avvia P00.»

1. Identifica versione e commit o digest. Per v0.2.0 verifica che la baseline usi l’identità approvata richiesta dal progetto. Il [registro release](https://github.com/geeksbro/Sdp/releases/tag/v0.2.0) permette di distinguere tag e ramo di lavoro. Risolvi autorità, atto di adozione o relativa proposta e l’eventuale mandato. Se la richiesta proviene dal Project Owner, verifica comunque che scope, durata, ruoli e precondizioni siano documentati. In E0 prepara ciò che manca.
2. Leggi [Master Protocol](../MASTER-PROTOCOL.md), [P00](../protocols/P00-product-initiation.md), criteri del protocollo, [G-000](../protocols/p00/G0-CONCEPT-REVIEW.md), [template](../protocols/p00/TEMPLATES.md) e regole lifecycle/ETS per i passaggi in gioco. Chiedi problema concreto, destinatari, situazione, risultato osservabile, vincoli e alternative.
3. Con titolo efficace, esegui P00. Restituisci Vision versionata, dossier, valutazioni e rischi, con risultati G-000 documentati. Richiedi al titolare le decisioni di perimetro e direzione e al giudice assegnato la revisione. Il Project Owner o un Approver umano idoneo assume le decisioni riservate.
4. Fermati prima di avanzare con mandato, versione, prova, ruolo o impedimento pertinente non risolti. Riparti soltanto dagli atti e dal passaggio pertinenti. Nel progetto tieni i riferimenti minimi di sessione, nuovi file e riscontro.

Verifica la conformità osservando decisione d’ingresso, limite dello scope, artefatti, evidenze, giudizi e arresti. Il caricamento dei file è una verifica di navigazione. [Riscontro di utilizzo](../reports/evidence/WP-014-USO-E-CONTESTO.md)
