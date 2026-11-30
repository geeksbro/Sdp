# Dipendenze, iterazioni e conseguenze

Le frecce solide indicano fonte necessaria → documento dipendente quando il relativo perimetro è applicabile. Indicano prerequisiti per giudicare una versione, mentre una bozza può avanzare in parallelo con incertezze esplicite. Una dipendenza semantica consumata da una versione corrisponde a [L27](../evidence/RELATIONS.md) quando gli estremi sono versioni o verifiche ammesse. Le frecce tratteggiate indicano proposta di rivalutazione, non una nuova relazione ETS. [Fonti autorevoli](CATALOGO.md)

```mermaid
flowchart LR
    V[Product Vision P00] --> R[PRD]
    R --> F[Application Flow]
    R --> D[Design System]
    R --> T[TRD]
    F -->|contratti di esperienza pertinenti| D
    F -->|contratti pertinenti| T
    T --> A[Data Architecture]
    R -->|vincoli sui dati| A
    R --> P[Implementation Plan]
    F --> P
    D --> P
    T --> P
    A --> P
    T -.->|fattibilità da rivalutare| R
    T -.->|vincolo tecnico| F
    D -.->|componente modifica interazione| F
    A -.->|invariante da rivalutare| T
```

| Interfaccia necessaria | Condizione e riferimento |
| --- | --- |
| Vision → PRD | Obiettivi, destinatari o confini iniziali adottati di cui il requisito specifica una parte |
| PRD → Flow, DS e TRD | Requisiti e criteri pertinenti. Flow e DS si applicano alle superfici governate. Il TRD presuppone bisogno e vincoli di prodotto |
| Flow → DS e TRD | Il documento specifica o assume un contratto di esperienza, stati o interazioni. Una regola comune DS può essere preparata anche prima di un flusso specifico |
| PRD e TRD → Data Architecture | Si applicano vincoli o semantiche sui dati e scelte di persistenza/integrazione da accertare. Una prima bozza dei dati può esplicitare ipotesi tecniche |
| PRD, Flow, DS, TRD e Data → piano | Per ogni unità il piano fissa solo le fonti che la fondano. La Baseline completa include anche le condizioni di applicabilità degli altri tipi. La Vision è risolta tramite la Baseline e la traccia PRD |

## Iterazioni governate

Un cambio nasce dal fatto o dal vincolo che lo provoca. L’IE annota delta, ragione, fonti prima/dopo, ambito, proponente e autorità. Se un requisito cambia in seguito a fattibilità TRD, l’atto competente modifica la fonte PRD. Una modifica del comportamento sollecitata dal DS o da un vincolo tecnico aggiorna Flow dopo il riesame. Se il cambiamento tocca un requisito, il PRD rimane la fonte di quella decisione. Un risultato tecnico insoddisfacente può rimettere in discussione l’obiettivo. Il titolare della Vision e le condizioni P00 determinano se occorre riaprirne il perimetro.

Le bozze possono procedere con premesse provvisorie, esplicite e versionate dopo fissazione. L’iterazione ha un confine, un responsabile, un criterio di convergenza e condizioni di arresto. La sequenza di passaggi resta eseguibile anche se il prodotto contiene dipendenze reciproche tra rappresentazioni. Una coppia Flow/TRD può essere fissata e confrontata insieme nel candidato comune se le due revisioni sono identificate prima del giudizio, le interfacce sono verificate in entrambe le direzioni, le premesse esterne sono risolte e l’autorità può adottare l’insieme come unità. Il ciclo fra prerequisiti di adozioni separate senza un ingresso valido è un impedimento. In quel caso si separano contratti e decisioni o si prepara un candidato comune. Qualsiasi cooperazione mantiene autonome verifiche, revisione e approvazione.

## Matrice d’impatto

| Origine del delta | Raggiungibilità iniziale | Riscontro da ricontrollare e azione |
| --- | --- | --- |
| Vision · promessa o perimetro | PRD, poi flussi, tecnica, dati, piano e snapshot dipendenti | Riaccertare Vision applicabile secondo P00, requisiti e criteri. Se l’obiettivo è fuori scala, riaprire il giudizio competente |
| PRD · requisito o criterio | Flow, DS, TRD, Data e piano nel perimetro dichiarato | Eseguire L17 e analizzare L27 e le prove. Accantonare esiti impattati o indeterminati e riesaminare versioni, GR e decisioni interessati |
| Flow · stato, percorso o navigazione | Uso dei componenti, TRD, dati se cambia il consumo e piano | Verificare stati, recupero, accessibilità, contratti e test pertinenti. Proporre cambi PRD se varia il risultato richiesto |
| DS · componente o token | Flow se cambia comportamento, prodotti derivati, test di visualizzazione/accessibilità e piano | Motivare il riuso di esiti funzionali non toccati per singola prova e versione. Rieseguire i controlli visuali o d’interazione se impattati |
| TRD · limite o decisione | Data, Flow, piano e requisiti sotto verifica | Verificare compatibilità e fattibilità. Se la premessa invalida un requisito o flusso, aprire proposta formale nella fonte proprietaria |
| Data Architecture · modello o migrazione | TRD se variano contratti o integrità, Flow se cambiano stati osservabili, piano e prove dei dati | Verificare mapping, vincoli, recovery e prerequisiti di migrazione. Ripianificare le unità impattate con legami al delta |
| Implementation Plan · dipendenza o milestone | Unità successive e basi dei giudizi di readiness | Rivalutare ordine, criteri di completamento e verifiche. Un ampliamento operativo richiede l’atto applicabile |

La raggiungibilità è una selezione d’analisi, non una dichiarazione d’impatto automatico. L’IE classifica per esito e ambito secondo [ETS](../evidence/HISTORY-IMPACT.md). LC-05 e LC-06 guidano correzione, impedimento e ripresa, comprese verifiche e guardie rivalutate. Il Reviewer o l’Approver competente rivaluta giudizi impattati o incerti. I vecchi esiti e il quadro storico rimangono consultabili. [Decision Snapshot](../evidence/SNAPSHOTS.md)
