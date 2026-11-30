# Guida operativa e checklist P04

1. Reperire titolo, indice, Product Vision, PRD e versioni esatte di Flow, DS, TRD e Data Architecture. Verificare autorità, vigenza, compatibilità, accessibilità e scope. Distinguere E0 da studio esplicitamente autorizzato e percorso ordinario. Se il giudizio è parziale, fissare confine e motivazione senza generalizzarlo.
2. Scegliere incrementi, decomporre risultati verificabili, associare owner, unità, dipendenze e criteri. Rilevare prerequisiti impliciti e conflitti materiali. Motivare parallelismo e reti d’integrazione rispetto a custodia e rischio.
3. Separare DoR, DoD futura, verifica ed esecuzione. Un prerequisito empirico resta con domanda, metodo, atteso, owner e stop. Conservare vincoli, stime ignote, rischi e pendenze.
4. Ispezionare ogni contratto pertinente in cinque parti temporali. Seguire i campi di input, output, stato, effetto e control plane fino ai significati e alle classificazioni. Un fatto non risolto può richiedere chiarimento o impedimento operativo. L’autorità del dato o contratto decide il delta.
5. Congelare Plan, versioni, fatti e prove. Applicare G-004. RA accerta passaggi, RV e AP accertano indipendenza. Registrare limiti e condizioni. Un eventuale titolo di lavoro è un atto distinto.

## Ripianificazione e handoff

| Evento | Prima valutazione |
| --- | --- |
| Requisito o Flow | Identificare unità, integrazioni, criteri e sequenza esposti. Proporre alla fonte qualsiasi cambio di effetti o obblighi |
| DS o tecnologia | Identificare punti d’uso, compatibilità, risorse, integrazioni e regressioni condivise |
| Contratto, modello dati o invariante | Seguire proprietari, consumatori, effetti, persistenza, migrazioni, recupero, verifiche e rischio |
| Dipendenza, fattibilità, stima o rischio | Riesaminare stop, owner, parallelismo, precedenze e condizioni. Se non più sostenibile, registrare causa e possibile percorso alternativo |

Fissare CHANGE, revisioni, autorità, impatto L17/L27 e prove secondo MP-07, ETS-04 e QG-05. Conservare risultati dei piani precedenti e rivalutare prima del riuso. Preparare [contesto per unità](../../artifacts/planning/TEMPLATE-DOSSIER.md) e ricevuta. RM-009-01 rimane applicabile. Una persona o agente autore del piano o delle prove deve essere valutato per conflitto. Il provider non determina indipendenza. [RM-009-01](../../reports/evidence/WP-009-INDIPENDENZA.md)

## Decisioni da risolvere con l’autorità competente

| Fattispecie | Decisione o intervento umano |
| --- | --- |
| Nuova operazione, PoC o implementazione | Il PO o un delegato competente fissa mandato, limiti, durata e assegnazione |
| Cambio a fonti adottate, priorità o confine | Il titolare competente giudica la proposta con impatto e prove. Se necessario il PO modifica il perimetro con un atto distinto |
| Adozione, rinvio, rifiuto o annullamento | AP indipendente giudica piano e limiti. L’annullamento compete al PO. RA registra causa e passaggi |
| Evidenza o fattibilità determinante irrisolta | Il responsabile della fonte attribuisce il chiarimento. RA mantiene lo stop fino ai riscontri e alle autorità richiesti |

L’IE può proporre ordine, confini e prove compatibili con le fonti. Una soluzione locale che cambia un requisito, un contratto o una decisione adottata torna all’autorità della fonte.

## Checklist di conformità

- [ ] Mandato, fonti esatte, applicabilità, compatibilità, scope e ruoli risolti.
- [ ] Requisiti coperti e unità motivate con output, responsabilità, DoR e DoD.
- [ ] Dipendenze, incrementi, integrazione, regressioni, stime, rischi e stop risolti.
- [ ] Incognite, prove empiriche previste, condizioni temporali e riferimenti ai dati delimitati.
- [ ] L08/L27, verifiche pianificate ed esiti separati. Snapshot, GR e decisioni coerenti.
- [ ] Cambi, passaggi, dossier, pendenze e interfaccia per titolo futuro documentati.
- [ ] Revisione, approvazione umana e chiusura accertate quando applicabili.
