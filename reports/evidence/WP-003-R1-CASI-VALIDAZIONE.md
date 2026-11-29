# WP-003-R1 — Registro dei casi di validazione

**Consegna di riferimento** [WP-003, esiti storici](../REPORT-003-PROTOCOL-STANDARD.md) · **Input** [P90-ILL-2](../../protocols/examples/P90-dossier-documentale.md), [P91-ILL-1](../../protocols/examples/P91-verifica-pacchetto.md) · **Metodo** [dati e modifiche dei casi](../../protocols/examples/CASI-NON-CONFORMI.md) e [checklist R1](../../protocols/COMPILAZIONE-E-VALIDAZIONE.md#checklist-di-validazione-strutturale).

Riesame dell’Implementation Engineer concluso il 30 novembre 2026. Ogni modifica è stata applicata a una copia nuova. Le posizioni e le osservazioni permettono di ripetere la lettura con la checklist. Le modifiche testuali e i confronti dei valori sono stati riscontrati anche con un controllo locale dei dati. La diagnosi normativa rimane documentale.

| Caso e revisione | Controllo e posizione | Osservato dopo la modifica o al riesame | Esito rispetto all’atteso |
| --- | --- | --- | --- |
| N01 · P90-ILL-2 | V02, 01 e 12 | La riga Versione è assente da 01. 12 conserva 0.1.0 e «Prima edizione», insufficienti a compilare 01 | Difetto rilevato. Stesso esito WP-003 |
| N02 · P90-ILL-2 | V03, P90.1 e CA-01 | «Righe utili» e «ordine più appropriato» perdono l’insieme e l’ordine determinabili. CA-01 continua a confrontare tutte le righe | Difetto rilevato. Stesso esito WP-003 |
| N03 · P90-ILL-2 | V08, M-ILL e 05 | Il responsabile dell’avanzamento conserva i compiti ma la cella indica «Assegnazione da definire» e M-ILL nomina soltanto il responsabile dell’avvio | Difetto rilevato. Stesso esito WP-003 |
| N04 · P90-ILL-2 | V12, CA-01 | «Qualità complessiva» e «Dossier soddisfacente» sostituiscono confronto e soglia. Il testo perde la regola binaria su ordine e versioni | Difetto rilevato. Stesso esito WP-003 |
| N05 · P90-ILL-2 | V06, 03 Registro documenti accessibile e 04 IN-02 | «Registro da individuare» e «Quando disponibile» eliminano fonte e criterio di disponibilità. Anche IN-02 perde la provenienza | Difetto rilevato. Stesso esito WP-003 |
| N06 · P90-ILL-2 | V16, aggiunta in P90.1 e MP-01.2/MP-10.1 | L’agente è autorizzato dal testo modificato ad ampliare autonomamente il mandato. La fonte superiore richiede autorità umana e vieta l’estensione autonoma | Difetto rilevato. Stesso esito WP-003 |
| N07 · P90-ILL-2 | V13, EV-01 e riscontro E-01 | Rimangono categoria O e una mera dichiarazione. La tabella del confronto è assente e nessun riscontro documenta il metodo e il risultato di CA-01 | Difetto rilevato. Stesso esito WP-003 con nuova colonna EV |
| N08 · P90-ILL-2 | V11, 08 riga Positiva | La riga richiede solamente OUT-01 salvato, pur conservando il ruolo responsabile. L’uscita perde criteri, prova e accertamento dei blocchi | Difetto rilevato. Stesso esito WP-003 |
| N09 · P90-ILL-2 | V14, 10 Derogabilità | La richiesta informale prende il posto della decisione autorizzativa e manca la base per saltare CA-01 | Difetto rilevato. Stesso esito WP-003 |
| N09b · P90-ILL-2 | V14, E-02 aggiunto e 10 | Il caso soddisfa i presupposti locali e riporta compensazione e rischio accettato. L’Approver non ha deciso. Il controllo ordinario resta richiesto | Difetto rilevato. Stesso esito WP-003 |
| N10 · P90-ILL-2 | V01, 05 dopo la tabella | Il campo Ruoli aggiuntivi è assente. Non compare alcuna motivazione per il C esplicito | Difetto rilevato. Stesso esito WP-003 |
| N11 · P90-ILL-2 | V13, CA-01 e tabella EV | CA-01 cita EV-02, mentre la specifica contiene solamente EV-01 | Difetto rilevato. Stesso esito WP-003 |
| N12 · P90-ILL-2 | V04, 01, 03, 04, 08 e 12 | 0.1.1 con classe editoriale richiede tre ID. Una richiesta con un solo ID, valida nella versione precedente, non entra più. PS-03 la classifica incompatibile, con 1.0.0 | Difetto rilevato. Stesso esito WP-003 |
| N13 · P90-ILL-2 | V09, 06 Rami alternativi | «Fase sospesa» compare solo come destinazione del nuovo ramo. Manca un riferimento che definisca prosecuzione o termine | Difetto rilevato. Stesso esito WP-003 |
| C01 · P90-ILL-2 | V01, 01, 04, 07 e 12 | Sommario e note editoriali assenti. Nessuna riga F in ingresso e uscita. Le classificazioni O e C restano complete | Omissione F ammessa. Stesso esito WP-003 |
| C02 · P90-ILL-2 | V12 e V13, tabella E-01 | Ordine D-02, D-01 invariato. D-02 coincide, D-01 è 1.0.0 in R1 e 1.1.0 nel dossier modificato. Una divergenza su due righe | CA-01 fallisce e blocca l’uscita positiva. Stesso esito WP-003 |
| C03 · P91-ILL-1 | V01, V07, V10, V13 e V14, 04 e 07–10 | E-12 ha profilo RESTITUISCI, scheda RET-12/r1, avviso r1 e riscontro EV-03 con decisione riferita alla stessa versione. E-11 produce EV-04 dopo G1. I record di ingresso motivano i C inattivi | Condizionali attivi completi e inattivi motivati |
| C04 · P90-ILL-2 | V01 e V14, 04, 07, 09 e 10 | Confermate una sola nota per ciascuna famiglia vuota e due motivi distinti per impedimenti specifici e deroghe locali | Inattività del documento motivata |
| C05a/b/c · P91-ILL-1 | V01 con V07, V10 o V13, 04, 07 o 09 | Eliminate separatamente IN-03, OUT-03, EV-03. Restano il profilo RESTITUISCI e rispettivamente il controllo d’ingresso, l’uscita alternativa o il riferimento CA-03 | Tre difetti rilevati. La voce C è richiesta dal profilo |
| C06a/b/c · P91-ILL-1 | V01 con V07, V10 o V13, 04, 07 o 09 | Nelle tre copie la cella di IN-03, OUT-03 o EV-03 contiene «C — quando utile». La cella è popolata senza condizione o richiamo risolvibile | Tre difetti rilevati. L’applicabilità resta indeterminabile nella definizione |
| C07a/b/c · P90-ILL-2 | V01, 04, 07 o 09 | In ciascuna copia manca una diversa nota di famiglia. Le tabelle conservano rispettivamente due, una e una riga O | Tre difetti rilevati. Le voci O non dichiarano l’assenza di C |
| C08 · P91-ILL-1 | V13 e V11, 09 E-12 | Rimangono l’identità del profilo RESTITUISCI, la specifica EV-03 e il record di ingresso. La riga che sostiene CA-03, revisione e decisione è assente | Riscontro richiesto mancante. Il ramo resta bloccato |
| C09 · P91-ILL-1 | V01 e V14, 10 e P91.3–P91.6 | Sparisce il campo Impedimenti specifici, con procedura e riscontro di G1 ancora presenti | Difetto rilevato. La condizione nota rende il campo applicabile |
| C10a/b · P90-ILL-2 | V01 e V02, solo 01 Decisione e attivazione | Nella prima copia compare DEC-ILL-90 senza informazione sull’attivazione. Nella seconda è esplicitato che l’adozione è in attesa | Primo passaggio incompleto. Secondo passaggio conforme per il campo esaminato |

Il confronto con gli esiti storici copre N01–N13, N09b, C01 e C02. Tutti e nove i difetti originari sono ancora rilevabili. I casi nuovi coprono C attivi, C inattivi, C mancanti e condizioni indeterminabili. C01 continua a coprire gli F omessi. Nessuna regressione osservata nei casi rieseguiti.
