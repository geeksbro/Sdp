# Guida operativa e checklist P03

1. Risolvi mandato, Vision, PRD e coppia di esperienza applicabile. Usa E0 per preparazione amministrativa. Con mandato preliminare esplicito, avvia lo studio circoscritto e indica nel registro che le premesse di esperienza non sono ancora complete. Qualsiasi consegna ordinaria richiede ingresso pertinente separato.
2. Segui i contratti osservabili. Assegna componenti, responsabilità, dati e confini. Fissa condizioni prima e dopo l’evento e a ridosso dell’effetto. Verifica rientri, fallimenti ed effetti incompatibili.
3. Valuta alternative, prove, limiti e decisioni. Usa i documenti o gli esperimenti esistenti solo per il perimetro coperto. Se un dubbio decide la fattibilità del PRD, attribuiscilo e ferma il giudizio pertinente. Un rischio circoscritto può passare a P04 con condizioni e prerequisito di verifica.
4. Redigi Data Architecture come autorità di identità, significati, invarianti, fonti e ciclo di vita. Riferisci le regole nel TRD con applicatori, commit e metodi. Includi accesso, riservatezza e recupero secondo rischio.
5. Consegna a E2 con coppia esatta e applica G-003. Evidenze documentali, prove tecniche eseguite e piani restano distinti. RV e AP accertano indipendenza per oggetto e prove.

## Proporzionalità e autorità

Un prodotto personale può riunire contesto, responsabilità, entità e contratti in poche tabelle con revisioni distinte. Un prodotto medio aggiunge viste per domini e cataloghi di contratti. Più ruoli, runtime e integrazioni richiedono viste per confini, compatibilità, gestione dei rischi e custodia. I dati O e i rami C attivi restano richiesti. [WP-009](../../artifacts/PROPORZIONALITA.md)

Il PO può dichiarare un vincolo con autorità e ambito. L’IE propone e documenta alternative. La provenienza del vincolo non prova da sola conflitto o indipendenza. Verificare contributi effettivi a oggetto, prove o giudizio. Un RV che ha scritto la scelta o prodotto la prova in giudizio deve essere sostituito per quell’oggetto. Un provider diverso non risolve il conflitto. Un AP idoneo è umano, competente e indipendente. Se manca un ruolo idoneo, RA conserva la fase o registra fermo. [RM-009-01](../../reports/evidence/WP-009-INDIPENDENZA.md)

## Modifiche e ripresa

| Evento | Prima valutazione |
| --- | --- |
| PRD, Flow o DS | Risolvere fonte e atto. Riesaminare copertura, contratti, varianti tecniche, dati e criteri. Se un obbligo richiede modifica proporre delta motivato alla fonte competente |
| Tecnologia, integrazione o dipendenza | Riesaminare confini, contratti, compatibilità, prove, costi, rischi e migrazioni. Fissare nuova decisione o documentare sospensione |
| Contratto o componente | Individuare consumatori, effetti, versione, incompatibilità, invarianti e test. Se l’effetto osservabile cambia, tornare anche a PRD/Flow |
| Modello dati, invariante o persistenza | Riesaminare fonti, identità, applicatori, relazioni, migrazioni, sicurezza, recupero e prove |

Registrare CHANGE, revisioni, autorità, impatto L17/L27 e prove secondo MP-07 ed ETS-04. Un delta tecnico che preserva effetti e soglie rimane nell’autorità tecnica. Conservare decisioni ed esiti storici. Accertare riuso e nuova validità con QG-05. Correzione, impedimento e ripresa seguono la [matrice LC](INTEGRAZIONE.md).

## Checklist di conformità

- [ ] Mandato, fonti vigenti, compatibilità, scope e ruoli risolti per il ramo.
- [ ] Requisiti e contratti coperti, responsabilità e dati motivati, semantica temporale esplicita.
- [ ] Tecnologie, alternative, vincoli, prove e grado di fattibilità attribuiti.
- [ ] Modello, invarianti, persistenza, accessi, errori, recupero e migrazioni risolti per applicabilità.
- [ ] Versioni, piani ed esiti separati. L08/L27, Snapshot, GR e decisioni coerenti.
- [ ] Cambi, passaggi e pendenze ripercorribili. Interfaccia P04 con versioni, prerequisiti e rischi.
- [ ] Revisione e approvazione umana applicabili con prove di indipendenza.
