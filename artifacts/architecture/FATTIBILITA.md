# Selezione delle tecnologie e fattibilità

1. Fissare problema, REQ e CA, profilo, vincoli, alternative e condizioni che rendono necessaria una decisione adesso. Quando l’alternativa è differire, indicare ciò che resta verificabile oggi e chi potrà decidere.
2. Confrontare linguaggi, framework, librerie, toolchain, runtime, versioni minime, sistemi operativi, compatibilità con dipendenze e prodotti adottati, infrastrutture locali o cloud. Valutare licenze con fonti applicabili, manutenibilità, disponibilità di competenze, costi e rischio di lock-in. Se una fonte richiede giudizio specialistico, identificare responsabile e portata.
3. Per le alternative pertinenti registrare requisiti decisivi, costi noti e incerti, minimi supportati, condizioni di prova, conseguenze e reversibilità. Popolarità e familiarità possono informare il costo operativo documentato.
4. Fissare decisione proposta, rischio, prova e responsabile. Se un test o benchmark manca, dichiararlo. Un piano esplicita oggetto probabile, contesto, metodo, atteso, arresto, evidenza e autorizzazione necessaria. Non attribuire a un piano risultati o versioni inesistenti. [ADR](TEMPLATE-ADR.md)

| Stato di fattibilità | Verifica e uso |
| --- | --- |
| Ipotizzata | Assunzione attribuita, prerequisiti e prova prevista. Può orientare confronto o studio |
| Documentata da fonti | Specifiche versionate o impegni pertinenti. Limitare la conclusione a quanto dichiarato dalla fonte |
| Dimostrata da prova | PoC, benchmark o compatibilità realmente esercitati con oggetto, metodo, condizioni, osservazioni e limiti. Trasferibilità da accertare separatamente |
| Indeterminata | Mancano fatti che decidono la scelta o un requisito. Elaborare metodo e responsabile. Il giudizio G-003 resta sospeso quando l’incertezza è determinante |
| Incompatibilità dimostrata | Riscontro dimostra incompatibilità nel perimetro. Conservare il FAIL, aprire correzione, alternativa o proposta di revisione alla fonte |

PoC, benchmark, limiti hardware e dipendenze devono risolvere domande verificabili. Un dubbio può passare a P04 con prerequisito, prova, responsabilità, limiti e arresto prima dell’operazione dipendente se la coppia è giudicabile entro una soluzione compatibile descritta. Se da quel fatto dipendono possibilità di soddisfare un obbligo, scelta sostanziale o rischio non trattato, l’esito ordinario non avanza. [G-003](../../protocols/p03/G003-ARCHITECTURE-REVIEW.md)
