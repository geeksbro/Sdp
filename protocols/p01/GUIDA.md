# Guida operativa e checklist P01

## Dalla richiesta al requisito

1. Apri la baseline e fissa Vision adottata, mandato, decisioni, assegnazioni e limiti. Se manca una condizione di ingresso, registra quanto consentito in E0 e indica il prossimo atto necessario.
2. Fai esplicitare attore, bisogno, conseguenze, contesto e risultato. Conserva l’originale, l’autore e la data. Chiedi chi ha osservato la condizione, con quale metodo. Se manca evidenza, indica l’ipotesi o la fonte non disponibile e chi può chiarirla. Se due fonti divergono, conserva entrambe e registra quale decisione resta sospesa.
3. Scomponi le formulazioni dove cambiano attore, risultato, ragione o metodo di verifica. Prova a identificare un controesempio per ciascuna prescrizione importante. Se il risultato non cambia, valuta se il dettaglio debba essere deciso da Flow, Design System, TRD o Data Architecture.
4. Prova il criterio su un caso nominale e almeno un limite pertinente. Esplicita esito atteso, effetto osservabile ed eventuale recupero. Per una soglia chiedi che cosa decide il valore e per chi. Per giudizi qualitativi predefinisci procedura e rubriche. Distingui criterio di qualità del testo, criterio di prodotto, piano, esecuzione e osservazione.
5. Confronta obiettivi e fonti con inclusioni, esclusioni e casi limite. Contesta costi e capacità prive di valore attribuibile. Se emergono duplicati, considera consolidamento con conservazione degli ID storici. Se due obblighi confliggono, esamina distinzione delle condizioni, riduzione del perimetro o decisione umana sui compromessi. Segna i limiti della fattibilità preliminare e i giudizi specialistici ancora necessari.
6. Fissa revisione e prove. Reperisci il GR documentale, i limiti e l’esito. Se la verifica è favorevole, inoltra a RV, quindi ad AP idoneo quando le guardie sono complete. Registra adozione, chiusura e pendenze nell’autorità corretta. [Protocollo](../P01-requirements-engineering.md) · [Gate](G001-REQUIREMENTS-REVIEW.md) · [Template PRD](../../artifacts/prd/TEMPLATE.md)

## Prioritizzazione

| Classe per revisione | Regola operativa |
| --- | --- |
| Obbligatorio | L’esclusione renderebbe irraggiungibile un risultato incluso o violerebbe un vincolo efficace. Il controllo di copertura risolve causa e dipendenze |
| Desiderabile | Valore attribuito, con rilascio possibile in sua assenza. Se incluso nel perimetro adottato, i criteri applicabili restano richiesti |
| Differibile | La versione tale consente rinvio. Documentare effetto, condizione di rientro e conseguenza sulle dipendenze |
| Escluso | Fuori dal perimetro della versione. Conservare ragione e decisione. Controllare che nessun incluso lo presupponga implicitamente |
| Condizionato | Inclusione dipendente da decisione, riscontro o prerequisito identificato. Esplicitare comportamento se la condizione non si avvera e verifica richiesta |

Ordina per valore e obblighi, confronta dipendenze, rischio, complessità o costo ignoti e tempi. Quando il confronto è incerto, registra l’unità decisionale e chi può scioglierla. Nessun punteggio è richiesto. MUST, SHOULD e MAY conservano la forza normativa stabilita dalla fonte che li usa. La priorità orienta il perimetro e l’ordine della versione. La deroga segue la norma applicabile.

## Modifiche e impatto

| Evento | Prima risposta e analisi |
| --- | --- |
| Aggiunta | Aprire CHANGE, legare SOURCE e obiettivo, assegnare REQ, stabilire criteri e controllare copertura e dipendenze |
| Modifica | Conservare REQ, fissare nuova revisione, dichiarare delta semantico e rivalutare perimetro e prove |
| Ritiro | Riservare ID, giustificare esclusione e verificare copertura residua, priorità e utilizzatori |
| Priorità o perimetro | Verificare prerequisiti, obblighi e soggetti competenti. Registrare nuova base. Seguire MP-07.1 se cambia il vincolo formale |
| Criterio o soglia | Conservare origine e revisione precedenti, nuova motivazione e regola di giudizio. Rivalutare piano, prove, GR, giudizi e artefatti dipendenti |
| Ipotesi confutata | Preservare fatto e prova, collegare L17 alle pretese dipendenti e riaprire il giudizio esposto |
| Limite tecnico nuovo | Registrare prova e condizioni, proporre alternativa o cambio del PRD. Tenere fermo il requisito vigente finché l’autorità decide |
| Vision cambiata | Verificare nuova versione e adozione tramite P00, copertura, autorità e compatibilità della baseline. Sospendere il giudizio dipendente se manca nuova premessa |

Prima di attuare un cambio formale fissare autorità, atto, limiti ed efficacia. Per ciascun cambio attraversare la [matrice d’impatto WP-009](../../artifacts/DIPENDENZE.md), L17 e L27 e indicare elementi impattati, incerti o con riuso verificato. Conservare decisioni, identificativi ed esiti storici. Testare la correzione e accertare separatamente la validità residua per ogni passaggio. Se è necessario un nuovo mandato, applicare LC e MP-07. [Matrice normative e guardie](INTEGRAZIONE.md)

## Indipendenza e uso individuale

Verificare il contributo materiale e il potere effettivo per oggetto, versione e pretesa. Un PO che ha espresso il bisogno può essere idoneo ad approvare quando è umano, competente, designato e indipendente rispetto alle attività e prove giudicate. Un PO che ha formulato direttamente il requisito o il suo criterio è coinvolto nella redazione pertinente. Conservare i contributi e designare un giudice idoneo se disponibile. Un RV che ha redatto l’oggetto o contribuito alla prova in giudizio è in conflitto nel perimetro coinvolto. Distinguere apporto di indirizzo e redazione rilevante usando il riscontro delle attività effettive. Con il solo essere umano in conflitto, mantenere sospese approvazione e chiusura positiva. Un agente non può sostituire il giudizio umano. Le condizioni adottate rimangono in vigore e una revisione normativa richiede mandato separato. [MP-02.2 e MP-10.2](../../MASTER-PROTOCOL.md) · [RM-009-01](../../reports/evidence/WP-009-INDIPENDENZA.md)

## Checklist di conformità

- [ ] Mandato, Vision adottata, baseline, ingresso e ruoli risolti per revisione e perimetro.
- [ ] Fonti, ipotesi e proposte attribuite. Scope e copertura degli obiettivi leggibili in entrambe le direzioni.
- [ ] Requisiti, vincoli, regole e priorità distinti. Qualità, NFR applicabili, conflitti, fattibilità preliminare, limiti e doppi controllati.
- [ ] Ogni requisito applicabile ha criterio con metodo, input, riscontro, successo, fallimento e prova attesa.
- [ ] Esiti documentali, verifiche software pianificate o eseguite e soddisfacimento restano distinti.
- [ ] Versione, tracce ETS, Snapshot, GR, autorità e limiti risolti. Verifiche ripetute ove necessario.
- [ ] Cambi, impatti, impedimenti, correzioni, riprese e consegne risolti o registrati per il perimetro pertinente.
- [ ] Revisione indipendente, atto umano ed esito di chiusura effettivo registrati quando intervenuti. I mandati futuri sono accertati separatamente.
