# Strategie di verifica e integrazione

Per verifica indicare categoria, applicabilità, oggetto futuro o versione effettiva, metodo, ambiente, condizioni, input, atteso, evidenza richiesta, limiti e responsabilità. Un criterio PRD conserva la sua fonte. Un piano può prevedere prove unitarie, d’integrazione, funzionali, End-to-End, di regressione, accessibilità, prestazioni, sicurezza, persistenza, migrazione, recupero e compatibilità in base al rischio e alle premesse. Motivare esclusioni pertinenti.

L07 lega il criterio. L27 registra dipendenza dalla baseline documentale. L08 indica la versione specifica che è l’oggetto di verifica. L09–L11 distinguono acquisizione della prova, esito e fondamento. Il giudizio competente interpreta le prove con limite e ordine. Una verifica pianificata resta priva di riscontri di esecuzione. [ETS](../../evidence/RELATIONS.md)

## Incertezze e stime

Individuare PoC, benchmark, API, compatibilità, fornitori, recupero o migrazione da verificare. Attraversare la fattibilità P03. Un prerequisito empirico esplicita domanda, scope del test, assunzioni, autorizzazione distinta, evidenza, soglia o decisione, owner e stop per ogni dipendenza. Non usare una stima per attestare l’esito di certo.

Per stime indicare oggetto, ipotesi e metodi, capacità, competenze, risorse, dipendenze, costi noti e incerti e fonti. Un intervallo documenta margini e dati. Senza base, rappresentare come indeterminato con condizione di riesame. Stima, obiettivo, impegno e risultato effettivo restano distinti. In assenza di una necessità di calendario, ordinare per prerequisiti e priorità senza assegnare date.

## Integrazioni e regressioni

Fissare confini di modifica, snapshot comune, ordine, owner, stabilità dei contratti e prove prima/dopo ogni integrazione rilevante. Un risultato isolato può essere accettabile come prerequisito. Il primo attraversamento significativo del contratto va verificato prima di accumulare dipendenze. Se l’integrazione finale è l’unica praticabile, motivare, mitigare e delimitare il rischio. Al conflitto sospendere porzioni interessate, preservare base stabile e tracce, risolvere fonte e autorità. Definire rollback o recupero condizionale e relativo costo.

La concorrenza fra persone o agenti richiede risoluzione di write set, risorse, custodia, precedenze e handoff. Se i confini sono contesi, sequenziare o coordinare. Non attribuire indipendenza al provider. Per regressione attraversare REQ condivisi, componenti, contratti, dati persistenti, migrazioni, token, navigazione, dipendenze e invarianti. Scegliere set di verifiche in base all’impatto ed esiti prima/dopo. La sola compilazione non copre il comportamento.
