# Ritiri coordinati — PRD correttivo illustrativo @3

**Fascicolo simulato per WP-011.** Il PRD storico `ritiri-fixture::ART-002@2` ha registrato G-001 FAIL e annullamento. Il suo stato non cambia. Questo fascicolo è distinto, in una baseline fittizia, senza modifiche alla fonte P01 adottata. [PRD storico WP-010](../../../prd/examples/CASO-B-RITIRI.md)

## Quadro e requisiti

`ritiri-fixture::ART-002@3`, titolarità PO simulato, redazione IE P01 simulato, ordine 6, custodia in questa sezione. Baseline Foundation, WP-009 e P01 adottati. Mandato fittizio `MAN-301@1` per correzione e giudizi P01, Vision `ritiri-fixture::ART-001@1` con adozione P00 simulata APP-201 WP-010. Operatore, autista assegnato e revisore. Obiettivi e attori del PRD WP-010 mantenuti. Eliminazione, pagamenti, ottimizzazione e nuovi domini esclusi.

CHANGE-301 ha permesso al PO di distinguere ricezione locale e conferma definitiva, con atti separati dalla futura adozione. Le fonti ex WP-010 permangono. La scelta sulla conferma d’invio verso il vettore è attribuita al PO in una nuova fonte simulata, a tutela dell’impegno irreversibile. SRC-301@1 indica CON-301@1. Il contratto fittizio associa ripetizioni alla stessa richiesta, sostiene consultazione dell’esito e assegna ordine ai messaggi, anche se la consegna è tardiva. Il PO ha accettato questa base per la sola fattibilità preliminare.

| REQ | CA | Condizione, fonte e obbligo adottato nel caso |
| --- | --- | --- |
| REQ-001@3 | CA-01@3 | WP-010 SRC-203@1, soglia per ricezione locale. Entro 30 s indicare ricezione locale e stato in attesa quando la ricevuta non è disponibile. La conferma finale attende il vettore. |
| REQ-002@3 | CA-02@3 | WP-010 SRC-002@1 e CON-301. Timeout o rifiuto espliciti. Ritento dopo verifica esito e stessa richiesta. Mai doppia assegnazione. |
| REQ-203@1 | CA-03@1 | WP-010 SRC-204@1. Conferma soltanto dopo ricevuta positiva verificata, anche al secondo 120. |
| REQ-204@1 | CA-04@1 | WP-010 SRC-205@1. Autista vede solo il manifesto assegnato. Revisore vede solo tracce autorizzate, senza indirizzi. |
| REQ-205@2 | CA-05@2 | Nuova base SRC-301@1, CON-301@1. Una sola assegnazione efficace e storia attribuibile con callback riordinati e ripetuti. |
| REQ-206@1 | CA-06@1 | Atto di cambio CHANGE-301 e scelta PO. Prima dell’invio irreversibile al vettore, riepilogo e conferma esplicita. Prima di confermare l’operatore può ritornare alla revisione senza inviare. |

I cinque obblighi precedenti conservano funzione e identità, con revisioni incrementate dove cambia il contenuto. REQ-206 formalizza la tutela prima dell’invio. Sono obbligatori nel perimetro, per stato affidabile, sicurezza, recupero e attribuzione. Compatibilità e disponibilità del vettore sono dipendenze, non qualità già misurate. Fonti L01 e criteri L02 risolvono gli ID esatti. Rischi e costi effettivi richiedono verifiche del responsabile vettore e dei ruoli delegati prima della realizzazione. Nessun accertamento legale o di esercizio effettuato.

| Criterio | Condizione, successo e fallimento | Metodo ed evidenza futura |
| --- | --- | --- |
| CA-01@3 | Ritardo vettore 120 s. Entro 30 s ricezione locale e attesa visibile. Fallisce se stato manca o è finale senza ricevuta. | Traccia futura di evento e orologio, profilo definito con vettore sintetico. |
| CA-02@3 | Timeout o rifiuto. Rendi leggibile e consenti ritento solo dopo verifica sicura. Fallisce se il ritento crea doppio incarico. | Sequenza e registrazioni della stessa richiesta sintetica. |
| CA-03@1 | Ricevuta positiva tardiva. Nessuna conferma finale prima della ricevuta verificata. Fallisce ogni conferma anticipata. | Sequenza eventi e stato atteso del fascicolo WP-010. |
| CA-04@1 | Due manifesti e due autisti, più revisore. Mostra solo incarico assegnato o traccia ammessa. Vieta indirizzo al revisore. | Mappa visibilità per ruolo, campi ammessi e riscontri del test futuro. |
| CA-05@2 | Ricevute duplicate e fuori ordine con stessa richiesta. Una assegnazione efficace e storia attribuibile. Fallisce con duplicati o perdita dell’ordine documentato. | Traccia delle richieste sintetiche e associazione all’evento nel profilo CON-301. |
| CA-06@1 | Riepilogo prima dell’impegno, rifiuto o conferma. L’uscita prima della conferma non invia. Una conferma invia al più una volta. | Sequenza futura delle azioni e dei relativi effetti. |

## Verifica e adozione simulata

Le osservazioni sono sulla revisione @3. Le prove attese su sistemi reali restano pianificate. Avvio TE00/TE01 e consegna TE02 su nuovo titolo P01 `MAN-301@1`. Verificatore IE P01 distinto da RV-P01. Il Gate Result `GR-P01-301` usa G-001 0.1.0, ordine 8. Riferimenti E2 e custodia in questa sezione. Ogni riga corrisponde al metodo e al riscontro documentale di G-001 e alla prova puntuale reperibile nel PRD.

| CHK G-001 | Osservato | Contributo |
| --- | --- | --- |
| CHK-01 | Titolo MAN-301 e scope di correzione fissati. | A · PASS, VALID, SOSTENUTO |
| CHK-02 | Vision ART-001@1 e atto APP-201 WP-010 risolti nel perimetro. | A · PASS, VALID, SOSTENUTO |
| CHK-03 | Sei requisiti coprono due obiettivi e l’effetto dell’invio. | A · PASS, VALID, SOSTENUTO |
| CHK-04 | Fonti precedenti confermate. Seconda fonte operativa CON-301 e atto PO per il nuovo vincolo. | A · PASS, VALID, SOSTENUTO |
| CHK-05 | Stato provvisorio, ricevuta positiva e rifiuto distinguibili. | A · PASS, VALID, SOSTENUTO |
| CHK-06 | A 31 s lo stato è in attesa. A 120 s la ricevuta può consentire conferma senza violare la soglia. | A · PASS, VALID, SOSTENUTO |
| CHK-07 | Criteri leggibili con attesi e limiti in tabella. | A · PASS, VALID, SOSTENUTO |
| CHK-08 | 30 s provengono dalla richiesta operativa del caso, conservata per la ricevuta locale. | A · PASS, VALID, SOSTENUTO |
| CHK-09 | Sicurezza, integrità, riservatezza, recupero e tempi documentati. Altri canali non attivi per l’invio. | A · PASS, VALID, SOSTENUTO |
| CHK-10 | Obblighi motivati dallo scope e dalle dipendenze. Costo ignoto. | A · PASS, VALID, SOSTENUTO |
| CHK-11 | CON-301 risolve il minimo per giudicare la fattibilità preliminare della gestione dei tentativi. | A · PASS, VALID, SOSTENUTO |
| CHK-12 | Vincolo di conferma e limiti dei dati attribuiti. | A · PASS, VALID, SOSTENUTO |
| CHK-13 | Disponibilità in campo e costi rimangono questioni assegnate, con prove previste. | A · PASS, VALID, SOSTENUTO |
| CHK-14 | Profilo O/C, revisioni, condizioni e storico reperibili. | A · PASS, VALID, SOSTENUTO |
| CHK-15 | Atti, tracce, ca, basi correnti e registro negativo precedente risolti. | A · PASS, VALID, SOSTENUTO |
| CHK-16 | Ispezione documentale fissata sulla revisione @3. Nessun collaudo di software. | A · PASS, VALID, SOSTENUTO |
| CHK-17 | CHANGE-301 preserva esiti @2. Tutti i controlli documentali sono rivalutati senza invocare riuso. | A · PASS, VALID, SOSTENUTO |

AG07 PASS. RV-P01, diverso da redattore e contributori alle prove, emette `REV-301` REVIEW PASSED all’ordine 9. L14 fissa PRD @3, fonte CON-301, GR e REV in `SNAP-301` all’ordine 10. DC-301 e APP-301 all’ordine 11 attribuiscono approvazione e adozione al PO idoneo, che ha fornito l’indirizzo senza redigere i criteri. RA simula TE03, TE07, TE09 e TE12, E6 POSITIVO. L22 lega l’atto alla sola @3. Il precedente esito FAIL rimane nella sua base. Il mandato `MAN-011@1` autorizza separatamente P02 dopo l’adozione, per questo caso fittizio. [Esecuzione P02](ESECUZIONE.md)
