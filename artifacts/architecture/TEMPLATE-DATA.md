# {{Prodotto}} — Data Architecture

## Identità, ambito e fonti

{{ART@rev, ambito, perimetro, ordine, ruoli, custodia, mandato, norme, baseline e decisioni}}
{{PRD, Flow, DS pertinente, TRD e criteri esatti. Fonti e responsabilità}}

## Modello concettuale e logico

| ENT@rev | Definizione e fonte | Identità, proprietà e provenienza | Attributi e condizioni | Relazioni, min/max e vincoli |
| --- | --- | --- | --- | --- |
| {{chiave}} | {{significato}} | {{ID, custode e provenienza}} | {{tipo, unità, precisione, default, nullabilità, semantica e classificazione}} | {{riferimenti, cardinalità e limiti}} |

{{Mapping fra modello concettuale, logico e rappresentazioni fisiche se previste}}

## Integrità e operazioni

| INV@rev | Regola e pretesa | Entità, fonte e responsabilità | Situazione, effetto e recupero | Metodo e riscontro |
| --- | --- | --- | --- | --- |
| {{ID}} | {{proposizione verificabile}} | {{fonti, applicatore e verificatore}} | {{rami, concorrenza e atomicità}} | {{piano o prova effettiva}} |

## Persistenza, sicurezza e migrazioni

{{Categorie, STORE, fonti, derivate, accessi, ruoli, durata, protezione, backup, verifica e recupero}}
{{Schema da>a, regole, trasformazioni, rischi, precondizioni, fallimenti e criteri, oppure inapplicabilità motivata}}

## Verifiche, decisioni e storico

{{Piani e prove, atti, revisioni, delta, risultati correnti e riferimenti P04}}
