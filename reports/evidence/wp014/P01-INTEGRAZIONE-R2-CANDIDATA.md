# CR-SDP-020 — Rettifica candidata della matrice P01

Identità proposta `SDP::P01-INTEGRAZIONE@WP-010/P01-R2-cand.1`. Oggetto preciso: [INTEGRAZIONE.md P01](../../../protocols/p01/INTEGRAZIONE.md#matrice-ets) nell’albero WP-010/P01-R1 `bd27e8f7eb042c34fa3ff625d14b8337f109a0a2`. Questa è una proposta **non adottata**, limitata alla sostituzione delle due righe qui sotto. Il corpo di P01 e il resto della sua matrice, G-001, criteri, applicabilità e prove storiche rimangono nel rispettivo testo adottato.

| Relazione | Significato | Applicazione proposta |
| --- | --- | --- |
| L08 | Versione oggetto → verifica | Collegare la versione specifica dell’oggetto della verifica. Per un’ispezione documentale sul PRD indicare il PRD fissato. Per una verifica futura, usare L08 solo quando l’oggetto è identificato e la verifica lo riguarda. Registrare esecuzione, evidenza ed esito esclusivamente quando accertati. |
| L27 | Versione da cui si dipende → versione o verifica dipendente | Risolvere revisioni e motivi, anche lungo i legami indiretti. Per il piano di verifica indicare con L27 la baseline documentale necessaria a costruirlo e interpretarlo. L07 mantiene il criterio pertinente. La dipendenza non identifica l’oggetto della verifica. |

Il testo attuale colloca «Per il piano fissare la baseline PRD di tracciamento» nella riga L08. Un compilatore che segue la matrice per riga può attribuire il PRD a L08 per una prova sul software futuro. Ciò darebbe poi un oggetto errato alla catena L09–L13 o produrrebbe un riferimento a software senza versione. La norma ETS superiore e l’ultima frase della riga aiutano a risolvere la lettura; lo spostamento rende la nota locale univoca.

| Controllo di impatto | Esito dell’ispezione |
| --- | --- |
| Ispezione documentale PRD@2 | Conserva L08 e le prove/verifiche documentali vigenti. |
| Piano di test su prodotto futuro con criterio PRD@2 | L07 e L27, nessun oggetto software o evidenza fabbricati. |
| Prototipo futuro già identificato come oggetto | L08 riguarda il prototipo e l’esecuzione resta separata finché non osservata. |
| Delta di baseline | L17/L27 selezionano piani e oggetti da esaminare secondo pertinenza. Giudizi storici e ponti già validi restano consultabili. |
| Compatibilità | ETS, interfacce P02–P04, esempi P01 e mutazione storica L08 esaminati. I due significati adottati stanno in ETS. Il candidato corregge allocazione e formulazione. |

Fonte competente Project Owner SDP e titolare della matrice. Classificazione proposta editoriale secondo MP-07/11 e PS-03, da confermare in revisione. Prossimi atti: assegnare revisione, fissare l’esatta nuova versione dopo il confronto integrale, riesaminare difformità di testo ed esempi, eseguire suite e mutazioni con giudizio indipendente, approvare e adottare separatamente. La release candidata usa l’interpretazione ETS già vigente, rinvia alla presente richiesta e preserva l’edizione adottata.
