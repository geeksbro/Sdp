# Proporzionalità per tipo, rischio e perimetro

La responsabilità informativa, l’identità della versione e i giudizi restano espliciti in ogni profilo. Il profilo determina forma e profondità. Si sceglie considerando superfici d’uso, ruoli, persistenza, integrazioni, criticità, cambi attesi, accesso alle prove e persone che mantengono i documenti. Il mandato registra perimetro, ragione e condizioni di riesame. [QG-06](../quality/QUALITY-GATE-SYSTEM.md#qg-06--proporzionalità) · [Standard comune](STANDARD.md)

| Profilo | Disposizione | Condizioni e riscontro |
| --- | --- | --- |
| Applicazione personale semplice | Documento consolidato con sezioni per responsabilità, Vision P00 referenziata nella sua fonte, indice e poche prove attribuite. Sezioni condizionali motivano fatti inattivi | Gli ID e le versioni delle sezioni sono risolvibili. Una modifica a una porzione cambia la revisione pertinente e avvia il riesame di porzioni condivise |
| Prodotto di media complessità | Documenti distinti per ragioni di proprietà o ritmo di cambiamento. Per esempio PRD e piano separati, Flow/DS accorpati e TRD/Data Architecture accorpati se condividono custodia e revisione | Versionamento per sezione o file, interfacce esplicite, prove per componenti e cambi, allegati su requisiti specialistici |
| Più componenti e dipendenze | Documenti separati, indice stabile, allegati specialistici per versione, custodia distinta e viste per i ruoli. I riferimenti esterni indicano versione, confine, autore/custode, accessibilità e fallback | Dipendenze e giurisdizioni di modifica accertabili, baseline e snapshot con tutte le versioni applicabili, traccia che segue più livelli. Allegati citati dalla fonte responsabile |

Una sezione condizionale può essere inapplicabile se il suo fatto di attivazione è falso e motivato, ad esempio un DS per un servizio senza superficie visiva. Un artefatto logico necessario può essere piccolo. Le informazioni obbligatorie del suo perimetro restano esplicite. Separare i file aiuta quando proprietari, accesso, frequenza o rischio divergono. Consolidare riduce navigazione e duplice scrittura quando la fonte e il mantenimento sono comuni.

I [turni personali](examples/CASO-A-TURNI.md) e i [ritiri coordinati](examples/CASO-B-RITIRI.md) esercitano gli estremi. Il profilo intermedio adotta lo stesso involucro. Per i documenti condivisi mantenere comunque identità logiche, ancore, riferimenti d’esito e controllo d’impatto per sezione.
