# Modello delle unità, decomposizione e dipendenze

1. Ricavare dagli artefatti gli esiti e gli obblighi osservabili. Individuare candidati per funzionalità, componenti, vertical slice, prototipazione autorizzata, incrementi architetturali o migrazioni progressive. Confrontare rischio, reversibilità, costo d’integrazione e verificabilità prima di scegliere.
2. Attribuire a ogni unità ID, obiettivo e causa, ambito consentito, input e output, operazioni, fonti, responsabile, autorità, dipendenze, criteri, condizioni di arresto e rischi. Legare REQ/CA, behavior/DS dove pertinenti, CTR/CMP, ENT/INV e prove. Un’unità produce un risultato riconoscibile. Raggruppare passi che non sono utili o accettabili separatamente.
3. Dividere un’unità quando copre risultati indipendenti, confini incompatibili, rischi molto diversi o autorizzazioni distinte. Usare milestone e Work Package dove semplificano decisioni. Profilo semplice può avere poche unità e una vista unica. Profilo medio separa gruppi e integrazioni. Profilo complesso versiona gli insiemi, stabilisce custodi e isola dipendenze e rischi. Il numero deriva dai fatti.

## Grafo e ordine

I nodi sono UNIT, milestone e prerequisiti identificabili. Gli archi orientati vanno dal requisito di precedenza al dipendente. Ogni arco indica tipo, condizione di soddisfazione, prova, responsabilità, portata e incertezza. Una relazione documentale di versione può essere L27. La precedenza fra unità è parte del Plan e conserva l’identità delle sue fonti.

| Tipo | Esempio del fatto da accertare |
| --- | --- |
| Tecnica o funzionale | Contratto disponibile, risultato di un’unità necessario per l’altra, compatibilità per sito o canale |
| Documentale | Adozione o riesame della revisione da cui dipende la decisione |
| Verifica o empirica | Prova di recupero, benchmark o PoC realmente risolutiva. Il piano descrive l’arresto prima della dipendenza |
| Esterna | Disponibilità, compatibilità, titolo o evidenza di un fornitore |
| Autorità | Mandato efficace per l’operazione, revisione o atto su versioni e ambito pertinenti |

Verificare estremi, direzione, ordine topologico, condizioni future e conflitti. Confrontare i contratti e gli input per rilevare precedenze implicite. Rendere esplicita la dipendenza o la ragione dell’autonomia. Un ciclo blocca la parte coinvolta. Scomporre, introdurre un contratto di confine e verificare la nuova sequenza, oppure trattare il gruppo come lavoro coordinato con uscita verificabile e dipendenze risultanti acicliche. Propagare l’arresto a valle senza alterare la storia. Due unità possono procedere in parallelo se nessuna dipende dall’altra, write set e autorità sono compatibili e il punto di integrazione ha limiti, precedenze, risorse e prova definiti. L’assenza di archi non dimostra compatibilità.

Un percorso critico temporale richiede dipendenze e stime verificabili. In assenza di tali condizioni usare ordine, insiemi parallelizzabili e prerequisiti, senza attribuire date dalla sola topologia. [Strategie](VERIFICHE-INTEGRAZIONE.md)
