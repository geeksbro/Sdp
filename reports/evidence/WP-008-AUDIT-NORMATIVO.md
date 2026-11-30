# Audit normativo integrato

Riesame IE della baseline Foundation 0.1.0 e degli esempi, con identità nel [manifest](../../release/MANIFEST.json). L’audit considera prescrizioni, autorità, ingressi, esiti, letture concorrenti e limiti semantici. [Fonti e decisioni](../../DECISIONS.md) · [Matrice delle invarianti](WP-008-INVARIANTI.md) · [Esiti](WP-008-ESITI.md)

## Ricostruzione della baseline

| Lavoro | Atto, esito e reperto |
| --- | --- |
| WP-001 | Repository locale e struttura. Approvazione comunicata nel mandato WP-002. DEC-001–005 e [rapporto](../REPORT-001-REPOSITORY-INITIALIZATION.md) |
| WP-002 | Prima consegna con CHANGES REQUESTED. Correzione R1, approvazione e adozione DEC-019. DEC-006–019 e [rapporto R1](../REPORT-002-R1-MASTER-PROTOCOL-REVISION.md) |
| WP-003 | Prima consegna con CHANGES REQUESTED. Revisione R1, REVIEW PASSED e adozione DEC-026. DEC-020–026 e [rapporto R1](../REPORT-003-R1-PROTOCOL-STANDARD-REFINEMENT.md) |
| WP-004 | Lifecycle con REVIEW PASSED e adozione DEC-031. DEC-027–031 e [rapporto](../REPORT-004-LIFECYCLE-STATE-MACHINE.md) |
| WP-005 | QG con REVIEW PASSED e adozione DEC-036. DEC-032–036 e [rapporto](../REPORT-005-QUALITY-GATE-SYSTEM.md) |
| WP-006 | ETS con REVIEW PASSED e adozione DEC-042. DEC-037–042 e [rapporto](../REPORT-006-EVIDENCE-TRACEABILITY-SYSTEM.md) |
| WP-007 | P00 e G-000 con REVIEW PASSED e adozione DEC-047. DEC-043–047 e [rapporto](../REPORT-007-PRODUCT-INITIATION.md) |
| WP-008 | Convalida, matrice di compatibilità, eccezioni e materiali locali. [Mandato](../../work-packages/WP-008-FOUNDATION-VALIDATION.md) · [Rapporto](../REPORT-008-FOUNDATION-VALIDATION.md) |

Le revisioni R1 sostituiscono le rispettive proposte ai fini della baseline. I 152 scenari, le 15 mutazioni e gli 88 file di WP-007 sono i riscontri storici comunicati nel mandato. La nuova prova controlla contenuti correnti e prove d’integrazione distinte. Il commento degli ZIP di consegna identifica il commit nelle edizioni che adottano tale formato.

## Domini e letture incrociate

| Fonte riesaminata | Compatibilità semantica e controllo |
| --- | --- |
| MP-01 | La fonte superiore e la decisione di adozione stabiliscono l’edizione. LC tratta REG/CON/AUT. ETS rende la provenienza ricostruibile. P00.1 mantiene ricezione e avvio separati |
| MP-02 | RV/AP giudicano versione e provenienza con indipendenza sul merito. QG può essere verificato dall’IE. Un GR IE non esercita le funzioni RV/AP. Uso individuale e ADV-07 |
| MP-03 | PS conserva le parole chiave e la forma delle prescrizioni. Le guide descrivono modalità d’uso. In caso d’incertezza la fonte competente chiarisce e LC lascia il giudizio in attesa |
| MP-04 | Consegna, verifica, review e atto sono registrati separatamente. LC indica E0–E6 e P00 il dossier. E2E-001 accerta confini e chiusura |
| MP-05 | QG produce PRO, il catalogo richiede anche AUT, LIB, giudizi e atti sui passaggi pertinenti. Un gate non concede mandato. ADV-17/18/25 |
| MP-06 | Verifica, prova, versioni e nessuna deduzione da una mera dichiarazione. QG usa sufficienza e validità, ETS consente prove riservate con limiti. ADV-09–12 |
| MP-07 | Modifica entro mandato, cambio formale quando necessario, invalidazione per l’uso e conservazione degli esiti. TE06/15/16 hanno fini distinti. E2E-002 e ADV-19 |
| MP-08 | Fonte competente, titolo preventivo, AP umano e rischio accettato da PO. QG/ETS conservano copertura distinta dall’esito. P00 dichiara G0 non derogabile. ADV-14–16 usano fonte fittizia che ammette la deroga |
| MP-09 | Causa, trattamento, ripresa e registrazione distinti. LC TI02/TI03 trattano una causa. TE17 verifica tutte le cause pertinenti. E2E-002 e ADV-21/22 |
| MP-10 | L’agente opera nel mandato e segnala impedimenti. L’autorità umana resta separata dalla pratica. P00.7 e ADV-05/06 |
| MP-11 | PS identità ed edizione, ETS versione e ordine, LC giudizi per versione. Adozioni tramite registri senza riscrivere la storia. ADV-13 e DEC-047 |
| MP-12 | Conformità distinta da atto di approvazione, limiti e parti indeterminate visibili. QG AG02 conserva il difetto certo anche con altri dubbi. ADV-17/18 |
| PS-01–PS-03 | Fonte, O/C/F, 12 sezioni e clausole stabili verificati su P00. P90 e P91 mostrano forme e rami, con validazioni storiche rintracciabili |
| PS-04–PS-06 | Dall’ingresso ai criteri P00, con verifica delle condizioni attive. Mandato vigente, responsabilità per campo e scopo del dossier. TE01 e G-000 |
| PS-07–PS-09 | Legame clausola/criterio/prova, gestione impedimenti, storia e atti distinti. Validatore P00 e due reti bidirezionali. Handoff e atti E2E-002/003 |
| LC-01–LC-04, INV01–INV03, INV07–INV09 e INV13 | Tre cicli distinti, evento applicabile, revisione attesa e autorità. ADV-01–07, ADV-20 e ADV-24 esercitano premesse mancanti o mutate |
| LC-05–LC-07, INV04–INV06 e INV10–INV12 | Correzione, ripresa, chiusura e nuovo mandato. E2E-001/002 e ADV-13/19/21/22/25 |
| QG-01–QG-03 | Gate definito e GR distinto. Insieme completo, esito e guardia distinti. G-901 e G-902 risolvono casi semplici e composti. ADV-08/17/18 |
| QG-04–QG-07 | Copertura come trattamento, impatto, proporzionalità e interfacce. E2E-002, ADV-14–16, template D1–D5 ed E1–E6 |
| ETS-01–ETS-04 | Origine, metodi, tracciabilità, storia e riuso. E2E-001/002 e ADV-09–13/19 |
| ETS-05–ETS-08 | Quadro, riservatezza, recezione e portabilità. HF-001 ed E2E-003, ADV-12/20/23 e controllo dei percorsi |
| P00.1–P00.4 | Ingresso, domanda mirata, distinzione persone/problema/soluzione, critica. E2E-001 e dossier di riferimento |
| P00.5–P00.8 e G-000 | Perimetro, PRO circoscritto, giudizi umani, rientro e handoff. E2E-002/003 e ADV-06/08/25 |
| Template, esempi e agenti | Istruzioni di redazione PS, template QG/ETS/P00, esempi P90/P91/G-901/G-902/HF-001. AGENTS e CLAUDE indirizzano alle fonti e ai limiti, senza attribuire autorità |

## Matrice di compatibilità e integrazioni

| Origine → destinazione | Responsabilità e prerequisiti | Condizione ed esito verificati | Prova e modalità di fallimento |
| --- | --- | --- | --- |
| MP → PS | PO adotta MP. IE redige, RV valuta artefatto e riscontri | Fonte, ID, uso delle parole chiave, condizioni e criteri osservabili. PS non può aggiungere una delega implicita | V01–V16 WP-007, ID correnti e riesame. Conflitto di fonte lascia sospeso il giudizio |
| PS → P00 | Titolare assegnato, revisione e adozione riferite al testo | 12 sezioni, O/C, input/output/CA/EV, procedimento e condizioni di uscita. E2E passa da frase incompleta al dossier | Suite e G0. Omissioni causano difetto. Una descrizione strutturata può fallire semanticamente |
| LC ↔ QG | IE registra GR, RA/AP accertano guardia e versione secondo passaggio | 16 coppie adottate. PRO, RIV, APP, RIP, AVV, ESE e POS mantengono condizioni distinte | Validatori, ADV-17/18 e TE09 simulata. Insieme incompleto lascia attesa, difetto certo impedisce passaggio |
| LC ↔ ETS | RA/AP/RV nelle rispettive operazioni fissano versione, delega e revisione attesa | Snapshot prima dell’effetto, atti e cause storici, LIB e RIP autonome | E2E-002/003, ADV-20/22/24. Base obsoleta o causa aperta ferma il relativo passaggio |
| QG ↔ ETS | IE collega CHK, verifica e prova. RV/AP risolvono provenienza e attualità secondo competenza | Distinti GR, prova, stato storico, validità e trattamento. G-902 esercita copertura | ADV-09–18. Evidenza inaccessibile o scaduta non sostiene PASS |
| P00 ↔ LC | Mandato attivo, AV verifica ING, RA accerta passaggi, RV/AP richiesti | E2E-001 chiude E6, E2E-002 rientra via TE06 e riparte solo dopo TE17. REV/APR impediscono percorsi di omissione | 29 righe proiettate, scenari E2E. Bug isolato fuori perimetro secondo P00; TE01 successiva negata |
| P00 ↔ G-000 | Versione OUT-01 consegnata in E2, IE esegue il gate e RA/AP ricontrollano | Dodici CHK correnti per PRO in TE03/07/09/12. Il merito empirico resta fuori dal giudizio documentale | E2E-001/002 e ADV-08/19. Controllo omesso o r1 riusata su r2 impediscono esito corrente favorevole |
| P00 ↔ ETS | IE produce fonte, obiettivi, premesse e versioni. Decisioni hanno autorità e quadro | Due cammini ripercorribili, r1 conservata nella correzione, E2E-003 con incarico separato | L01–L15, cambio, prove e handoff. Riferimenti inaccessibili o ricevente fuori mandato fermano avanzamento |

Rilievi di compatibilità. Le ripetizioni sulle autorità operano come rimandi a fonti superiori. La registrazione dell’invalidazione da RA e il giudizio di competenza sulla prova sono operazioni separabili. Le funzioni nel validatore ETS coprono solo i ruoli scelti nelle fixture. REV e APR non dipendono da G0. G0 viene valutato dopo la consegna E2 e concorre ai passaggi successivi, quindi non si è rilevato un ciclo d’ingresso. L’esame ha distinto inapplicabilità provata, assenza certa e fatto non determinabile. La forma a un dossier rimane utilizzabile per problemi semplici.

Restano rischi legati all’attribuzione umana, alle prove con accesso limitato, al confronto di atti concorrenti e alla verifica sul Mac. I controlli osservati non dimostrano l’assenza generale di aggiramenti. [Registro delle anomalie](WP-008-ANOMALIE.md)
