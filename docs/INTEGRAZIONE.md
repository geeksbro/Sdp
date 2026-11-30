# Integrare SDP in un progetto

Mantieni SDP nella revisione scelta e registra nel progetto un puntatore relativo. Un clone affiancato è sufficiente. Un submodule è un’opzione per chi vuole fissare la revisione nel Git del progetto e può garantire l’accesso dei collaboratori. La Foundation richiede solo la reperibilità delle fonti e dei riscontri applicabili.

| Dato nel registro del progetto | Contenuto da compilare |
| --- | --- |
| Baseline adottata | ID, data e decisione del Project Owner. Revisione Git o manifest immutabile di SDP, puntatore relativo, DEC adottate e variazioni documentate |
| Mandato P00 | ID, atto dell’autorità umana competente, idea originale o fonte, perimetro consentito, limiti, efficacia, incarichi e criteri |
| Assegnazioni | AV/RA/IE, Reviewer per la versione e Approver umano. Delimita il giudizio e annota i contributi materiali |
| Registri di lavoro | Identità del dossier, versione, mandato, luogo delle prove, snapshot, decisioni, pendenze e dati riservati con custode |
| Continuità | Handoff, riferimenti, nuova assegnazione, revisione del quadro e condizioni della prossima operazione |

Inizia da [P00](../protocols/P00-product-initiation.md), dal [Quick Start](QUICK-START.md) e dal [template P00](../protocols/p00/TEMPLATES.md). La [valutazione del modello individuale](../reports/evidence/WP-008-USO-INDIVIDUALE.md) aiuta a scegliere il perimetro prima di assegnare ruoli. Registra l’accettazione e le pendenze nel progetto che adotta SDP. Lavoro, registri di prova ed eventuali dati riservati del progetto rimangono nell’ambito autorizzato per quel progetto.

## Codex

Apri la radice del progetto nell’app Codex oppure avvia `codex` dalla relativa directory in un terminale configurato. Nel file `AGENTS.md` del progetto indica il riferimento relativo a SDP e al registro di adozione. Il presente [AGENTS.md](../AGENTS.md) governa gli interventi sul repository SDP. Le istruzioni native del client regolano come si apre la sessione e a quali file accede. Mandato e qualità degli atti derivano da SDP.

## Claude Code

Apri la radice e avvia `claude`. In un nuovo progetto usa `CLAUDE.md` per richiamare le istruzioni del progetto, ad esempio con un import `@AGENTS.md`, oppure usa la lettura nativa di `AGENTS.md` quando la versione e la configurazione la supportano. Se la copia SDP è affiancata e serve accedere ai file esterni, rendila disponibile secondo le autorizzazioni del client, ad esempio selezionando esplicitamente la directory ammessa con `--add-dir`. La presenza delle istruzioni nel contesto rimane distinta dal mandato. [Documentazione Claude Code](https://code.claude.com/docs/en/memory)

## Sessione successiva

Dai al ricevente l’ID del progetto, il puntatore relativo, l’atto di incarico e l’handoff. Chiedi di indicare versione, fase, fonti, restrizioni, causa aperta e passaggio successivo prima di svolgere altro lavoro. Una chat precedente o una memoria automatica può orientare la lettura. Il giudizio si fonda sul quadro documentato.
