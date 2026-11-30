# Guida operativa e checklist P02

1. Verifica gate di ingresso, risolvi PRD adottato e limiti, fissa quale coppia Flow/DS sarà giudicata. E0 consente le attività amministrative ammesse. Se manca un titolo, registra la causa nel perimetro pertinente.
2. Ricostruisci compiti e contesto. Spiega perché una superficie esiste, quali informazioni devono precedere l’azione, cosa succede dopo. Percorri input ordinari, eccezioni, rientro e condizioni contemporanee. Qualifica la provenienza delle affermazioni sul comportamento degli utenti.
3. Definisci stati e interazioni che realizzano i requisiti. Cita il DS per la resa. Mantieni possibilità di annullamento, ripetizione o recupero dove applicabili. Se il design richiede un requisito diverso, presenta proposta alla sua autorità.
4. Redigi regole di presentazione, elementi riutilizzabili, profilo accessibile e comportamento temporale. Usa il livello di profondità giustificato. Accerta token, temi, proprietà e associazioni alle superfici e agli stati.
5. Consegna a E2 con riferimenti fissati. Usa G-002 per il giudizio documentale. Registra prove ulteriori per oggetto e metodo. RV e AP accertano indipendenza. Autore materiale dell’oggetto o delle prove e giudice competente devono essere distinti per la pretesa giudicata. [RM-009-01](../../reports/evidence/WP-009-INDIPENDENZA.md)

## Proporzionalità

| Profilo | Assetto |
| --- | --- |
| Semplice | Pochi compiti e superfici, catalogo compatto, ruoli e poche regole di presentazione. Formato a sezioni con identità distinte ammesso |
| Medio | Cataloghi per superfici, stati e componenti. Temi, piattaforme e casi limite con proprietà e prove pertinenti |
| Complesso | Separazione per domini, canali e custodia. Librerie riusabili, compatibilità e autorità per dipendenze, viste per ruolo e scenari di integrazione |

O e rami C pertinenti sono richiesti per tutti i profili. La profondità segue rischio, impatto, vincoli e incertezza. [Proporzionalità WP-009](../../artifacts/PROPORZIONALITA.md)

Nel profilo semplice dei turni bastano tre superfici, un catalogo di stati e tre componenti. Con due canali e più gruppi di compiti, un profilo medio può separare la matrice delle superfici dal catalogo dei componenti e registrare il mapping fra canali in un'unica vista derivata. Nel profilo complesso dei ritiri, ruoli e permessi hanno percorsi distinti e il contratto vettore ha fonte e revisione proprie. Applicabilità e giudizio si attestano nelle tre configurazioni con gli stessi criteri.

## Cambi, conflitti e ripresa

| Evento | Prima valutazione |
| --- | --- |
| Requisito PRD | Tornare all’autorità PRD, accertare atto obbligatorio per il cambio, rivedere compiti, Flow/DS, piani e contratti dipendenti |
| Flusso o superficie | Valutare compiti, ingressi, gerarchia, stati, punti d’uso DS, accessibilità e documenti a valle |
| Interazione o transizione | Riesaminare risultati, permessi, ordine degli eventi, feedback, rientri, verifiche e specifiche di fattibilità |
| Componente | Rintracciare usi, varianti, layout, stati e criteri, quindi contesti dipendenti |
| Token | Attraversare alias, temi, componenti e punti d’uso. Verificare contrasto, visibilità, versioni, compatibilità, motivo di migrazione |
| Regola accessibile | Riesaminare i compiti, gli input, i feedback e le prove interessate in ogni profilo |
| Motion | Controllare scopo, interruzione, resa ridotta, effetto e dipendenze dell’esperienza |

Fissare CHANGE, revisioni e atto pertinente. Usare [impatto WP-009](../../artifacts/DIPENDENZE.md), L17/L27 e QG-05. Conservare gli esiti storici, accertando separatamente il riuso. In caso di impedimento segnalare causa con riscontro, ambito e responsabile. Con contrasto di requisito proporre delta motivato e conservare la baseline. Dopo rimedio e prove, RA accerta TI02 e TE17 secondo il modello. Se il PO cessa l’attività, l’annullamento necessita atto. [Lifecycle](../../lifecycle/LIFECYCLE.md)

## Checklist di conformità

- [ ] Mandato, PRD adottato, canali, competenze e revisioni esatte risolti.
- [ ] Ogni requisito pertinente coperto, ogni superficie motivata, tutti gli stati e i rientri applicabili descritti.
- [ ] Effetti, permessi, dati, comunicazioni e conflitti verificati contro il PRD.
- [ ] Componenti e token coerenti, alias aciclici, temi e ruoli delle regole motivati.
- [ ] Accessibilità e motion trattati per profilo e verifiche attribuite.
- [ ] Versioni, L08/L27, piani ed esiti distinti, prove ed esito G-002 ripercorribili.
- [ ] Cambi, impedimenti, pendenze e interfacce documentate nella fonte competente.
- [ ] Revisione, approvazione umana e chiusura LC risolte quando applicabili.
