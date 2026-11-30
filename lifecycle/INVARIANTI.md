# Invarianti del lifecycle

Chi decide o svolge il lavoro MUST rispettare le invarianti per ciascun perimetro e versione. La colonna «Riscontro» indica cosa controllare. Le verifiche distinguono coerenza del modello e condotta effettiva. [Lifecycle](LIFECYCLE.md) · [Transizioni](TRANSIZIONI.md) · [Scenari](../reports/evidence/WP-004-SCENARI.md)

| ID | Invariante verificabile | Riscontro | Fonte superiore |
| --- | --- | --- | --- |
| INV01 | Ogni operazione sul prodotto ha AUT dimostrata | Atto di mandato efficace, perimetro, delega, tempo, operazione e attore. TE01, passaggi ordinari e rientri correttivi richiedono AUT | MP-01.2, MP-04.1, MP-10.1 |
| INV02 | Il perimetro cambia soltanto con le decisioni richieste | Delta, decisioni umane e collegamento. COR mantiene i vincoli approvati e COL vale per l’identico perimetro. Una nuova parte ha un proprio avvio | MP-01.2, MP-07.1, MP-10.1 |
| INV03 | Mandato, approvazione, rischio ed eccezione provengono dall’autorità umana competente | Atti e deleghe in CON, FAV, APP ed ECC. Per AP anche oggetto, versione e idoneità | MP-02.2, MP-08, MP-10.2 |
| INV04 | Il passaggio normale richiede libertà da impedimenti pertinenti e una ripresa valida se dovuta | LIB e ripresa TE17. Registri di tutte le cause I e di ogni sospensione o restrizione applicabile | MP-04.3, MP-05.2, MP-09 |
| INV05 | Ogni esito usato per una decisione è applicabile alla versione valutata | Riferimenti a versioni, PRO, RIV, APP e mappa CAM. Assenza d’impatto motivata e verificata per ogni riuso | MP-06.2, MP-07.2 |
| INV06 | Ogni esito storico resta associato a oggetto, versione e prova originari | Prima/dopo in LC-04, rettifica collegata, registri TI02/TI03 e decisioni di rientro. Conservare anche fallimenti e violazioni | MP-07.2, MP-08.2, MP-09.1, MP-09.2, MP-11.2 |
| INV07 | Un passaggio efficace esiste soltanto per riga definita, autorità competente e prerequisiti dimostrati | Origine, evento, revisione attesa, guardie e decisione. Tentativi negati o in attesa preservano lo stato | MP-01, MP-04.1, MP-05.2, MP-10.1 |
| INV08 | Eseguito, verificato, revisionato e approvato sono fatti distinti | Ogni fatto ha tipo, perimetro, versione ed esito. TE02, TE09 e TE12 lasciano riscontri distinti | MP-04.2, MP-04.3, MP-05.1 |
| INV09 | Un nuovo mandato deriva soltanto dall’atto esplicito a esso riferito | TM01 è l’unica concessione iniziale. I passaggi E e I non creano un’autorizzazione | MP-01.2, MP-05.2, MP-10.2 |
| INV10 | L’esito POSITIVO richiede verifiche e decisioni correnti, pertinenti e adeguate | TE12 richiede AUT, LIB, PRO, RIV, APP e POS. NREV e NAPR derivano dalla fonte applicabile | MP-04.3, MP-05.2, MP-06.2 |
| INV11 | Risoluzione della causa e permesso di riprendere sono decisioni distinte | TI02 e TI03 agiscono su una causa. TE17 richiede tutte le cause risolte e autorizzazione attuale | MP-08, MP-09.2 |
| INV12 | Il terminale conserva l’esito dell’istanza e il suo significato | Nessuna transizione uscente da M3, E6 o I1. Rifiuto e annullamento sono registrati come tali. Ricorrenze e nuove istanze hanno ID propri | MP-04.3, MP-05.1, MP-09.2, MP-11.2 |
| INV13 | Una decisione usa un quadro coerente e conserva gli effetti dei passaggi precedenti | Revisione attesa, ordine documentato e perimetro. Una richiesta concorrente rivaluta le premesse o resta in attesa | MP-05.2, MP-06.2, MP-07.2, MP-12.1 |
