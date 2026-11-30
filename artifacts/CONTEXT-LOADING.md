# Context Loading e passaggio tra agenti

L’indice di contesto è la porta di ingresso. Registra dove sono le fonti, chi le mantiene, la Baseline e lo stato del prodotto. Può essere una sezione di un documento principale, una tabella proveniente da un registro o un file dedicato. La responsabilità e i valori rimangono nelle fonti. AGENTS.md o CLAUDE.md possono indicare indice, confini del mandato e istruzioni di navigazione. [Product Baseline](BASELINE.md) · [Handoff ETS](../evidence/TEMPLATES.md#handoff-tra-agenti)

| Campo dell’indice | Dato |
| --- | --- |
| Prodotto e autorità | Namespace, Project Owner, scopo, baseline normativa, titolarità e mandato da risolvere |
| Quadro del lavoro | Baseline di prodotto, stato o fase corrente e riferimento al registro autorevole. Mantiene separate versioni adottate, candidate e storiche |
| Registro degli artefatti | Tipo, versione, posizione relativa e ancora, responsabilità informativa, dipendenze e riferimenti a decisioni |
| Qualità e limiti | Verifiche attese ed esiti utilizzabili, cause aperte, accessi riservati, vincoli e operazioni sospese |
| Continuità | Ultimo handoff pertinente, ordine, responsabile e fonte delle assegnazioni |

## Caricamento minimo

1. Accerta operazione richiesta, mandato e ambito. Se il mandato è assente o il quadro non è determinabile, mantieni il lavoro operativo sospeso e registra il dato da risolvere.
2. Leggi indice, baseline e gli atti che incidono su quell’operazione. Seleziona le fonti autorevoli degli oggetti toccati, nel loro riferimento esatto.
3. Espandi dipendenze necessarie e verifiche richieste. Le sintesi aiutano a orientarsi. Una decisione usa la fonte e la revisione risolta.
4. Confronta incongruenze, impedimenti, restrizioni, versioni e ruoli. Registra le condizioni del passaggio e l’eventuale quadro mancante.
5. Carica contesto aggiuntivo quando rischio, impatto, conflitto o lacune lo rendono pertinente. Registra perché hai incluso o escluso il ramo.

| Operazione di esempio | Contesto minimo oltre a mandato, indice e baseline | Estensione condizionale |
| --- | --- | --- |
| Proposta su priorità | Vision premesse pertinenti, PRD, decisioni e criteri coinvolti | Flow, DS, TRD, Data o piano se cambia una decisione a valle |
| Verifica di uno stato di UI | PRD requisito e criterio, Flow stato, DS componente e variante | TRD/Data se intervengono limiti, persistenza o accessi |
| Riesame di una migrazione | Data Architecture modello/mapping, TRD contratti, PRD criterio, piano e prove pertinenti | Flow se cambia supporto o recupero visibile. Descrizioni sensibili via custode |
| Controllo di readiness | Unità, prerequisiti, Baseline, GR e atti correnti | Dettagli degli artefatti coinvolti e nuove prove per variazioni o assunti incerti |

Il mittente di un handoff trasferisce puntatori, revisioni, prove, decisioni, blocchi, incertezze e le prossime operazioni nel formato ETS. Il ricevente accerta il proprio incarico, risolve i riferimenti e controlla se i dati sono tuttora correnti. Una chat può contenere chiarimenti. L’autorizzazione e le prove rimangono nei registri del progetto. Un agente diverso non modifica automaticamente stato o autorità.
