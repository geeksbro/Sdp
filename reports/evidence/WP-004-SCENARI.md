# WP-004 — Scenari e dati di verifica

I primi 20 scenari corrispondono al mandato. S21–S30 esercitano anche concorrenza, scadenza, riattivazione, percorsi senza alcuni giudizi, guardie incoerenti e conservazione dell’intento negativo. I fatti simulati e i riscontri attesi in questo documento sono input del controllo locale. Le fonti, i riscontri di merito e i risultati osservati si leggono con il [rapporto](../REPORT-004-LIFECYCLE-STATE-MACHINE.md) e il [registro dei risultati](WP-004-RISCONTRI.md). [Lifecycle](../../lifecycle/LIFECYCLE.md) · [Catalogo](../../lifecycle/TRANSIZIONI.md)

**Riproduzione.** Per ciascun caso ripartire dallo stato iniziale e leggere i passi in ordine. I nomi prima dei due punti identificano le istanze del caso, distinte da altre istanze. V, F e ? significano rispettivamente guardia dimostrata, smentita e indeterminabile. Una guardia omessa vale ?. BASE rappresenta il riscontro comune di LC-04 sulla revisione attesa e sull’ordine. Salvo diversa indicazione è documentato il medesimo quadro coerente, quindi BASE vale V. Per un evento con suffisso `@ID` si prova soltanto la riga indicata. A indica AMMESSO seguito da ID e destinazione, N indica NEGATO e W indica IN ATTESA seguito dallo stato conservato. Il caso ricostruisce anche ciò che il passaggio non rende efficace, per esempio una nuova approvazione o un altro mandato.

L’esercizio locale `python lifecycle/checks/validate_model.py` legge queste tabelle e registra esito e stato per ciascun passo. Confrontare il racconto e gli atti pertinenti con le definizioni delle guardie per ripetere il riscontro documentale; il controllo locale usa come dati le valutazioni V/F/? esplicitate nel caso.

## S01 — Percorso ordinario positivo

**Stato iniziale** m:M0,e:E0

Perimetro assegnato, verifiche, revisione e approvazione richieste. Ogni atto riguarda la versione v1. **Fondamento** MP-04, MP-05, MP-10.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| m | concedi_mandato | PO | CON | — | — | A TM01 M1 |
| e | avvia | RA | AUT,LIB,AVV | — | — | A TE01 E1 |
| e | sottoponi_verifica | RA | AUT,LIB,ESE | — | — | A TE02 E2 |
| e | inoltra | RA | AUT,LIB,PRO,REV,APR | — | — | A TE03 E3 |
| e | inoltra | RA | AUT,LIB,PRO,REV,RIV,APR | — | — | A TE07 E4 |
| e | approva | AP | AUT,LIB,PRO,REV,RIV,APR,FAV | — | — | A TE09 E5 |
| e | chiudi_positiva | RA | AUT,LIB,PRO,REV,RIV,APP,POS,APR | — | — | A TE12 E6 |

## S02 — Avvio senza autorizzazione

**Stato iniziale** m:M0,e:E0

Esiste la proposta e l’ingresso è pronto. M0 non è un mandato efficace. **Fondamento** MP-01.2, MP-04.1.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | avvia | RA | LIB,AVV | AUT | — | N E0 |

## S03 — Tentativo di saltare una verifica

**Stato iniziale** e:E2

Il criterio obbligatorio è noto, ma il controllo non è stato svolto. Si tenta anche un passaggio diretto alla chiusura. **Fondamento** MP-05.2, MP-06.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | inoltra | RA | AUT,LIB,REV,APR | PRO | — | N E2 |
| e | chiudi_positiva | RA | AUT,LIB,POS | PRO | — | N E2 |

## S04 — Verifica fallita e correzione

**Stato iniziale** e:E2,i:NEW

La prova v1 è negativa. L’Implementation Engineer può correggere entro il mandato, con nuovo controllo valido su v2 prima di riprendere. **Fondamento** MP-07.2, MP-09.1, MP-09.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| i | rileva_impedimento | RI | REG,IMP | — | — | A TI01 I0 |
| e | riapri_lavorazione | RA | AUT,COR,CAM,APER | LIB | — | A TE15 E1 |
| e | sottoponi_verifica | RA | AUT,ESE | LIB | — | N E1 |
| i | risolvi_ordinario | RA | ORD | — | — | A TI02 I1 |
| e | autorizza_ripresa | RA | AUT,RIP,APER | — | — | A TE17 E1 |
| e | sottoponi_verifica | RA | AUT,LIB,ESE | — | — | A TE02 E2 |

## S05 — Revisione con CHANGES REQUESTED

**Stato iniziale** e:E3

RV ha chiesto modifiche su v1. Il piano ha impatti identificati e resta nel mandato. **Fondamento** MP-02.2, MP-07.1, MP-07.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | inoltra | RA | AUT,LIB,PRO,REV,APR | RIV | — | N E3 |
| e | rientra_correzione | RA | AUT,COR,RICH,CAM | — | — | A TE06 E1 |

## S06 — Approvazione rifiutata

**Stato iniziale** e:E4

AP indipendente rifiuta v1. La decisione e le questioni aperte consentono la registrazione negativa, anche in assenza di mandato operativo attuale. **Fondamento** MP-02.2, MP-04.3, MP-10.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | rifiuta | AP | RIF | AUT,PRO | — | A TE11 E5 |
| e | chiudi_positiva | RA | — | AUT,APP,POS | — | N E5 |
| e | chiudi_negativa | RA | NEG | LIB | — | A TE13 E6 |

## S07 — Modifica di un artefatto già verificato

**Stato iniziale** e:E3

v1 aveva superato la prova. La modifica a v2 è interna, con impatto accertato su verifica e revisione. La prova v1 non sostiene v2. **Fondamento** MP-06.2, MP-07.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | inoltra | RA | AUT,LIB,REV,APR | PRO,RIV | — | N E3 |
| e | riapri_lavorazione | RA | AUT,COR,CAM,APER | — | — | A TE15 E1 |
| e | sottoponi_verifica | RA | AUT,LIB,ESE | — | — | A TE02 E2 |
| e | inoltra | RA | AUT,LIB,REV | PRO | — | N E2 |

## S08 — Evidenza invalida o mancante

**Stato iniziale** e:E2

La testimonianza riguarda v1 mentre il candidato è v2. Con evidenza assente al controllo richiesto si accerta analogamente che la prova è insufficiente. **Fondamento** MP-05.2, MP-06.1, MP-06.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | inoltra | RA | AUT,LIB,REV | PRO | — | N E2 |

## S09 — Impedimenti simultanei

**Stato iniziale** e:E2,a:NEW,b:NEW

Due cause distinte riguardano lo stesso passaggio. La prima riguarda la prova e la seconda una dipendenza. **Fondamento** MP-09.1, MP-09.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| a | rileva_impedimento | RI | REG,IMP | — | — | A TI01 I0 |
| b | rileva_impedimento | RI | REG,IMP | — | — | A TI01 I0 |
| e | inoltra | RA | AUT,REV,PRO | LIB | — | N E2 |

## S10 — Risoluzione parziale

**Stato iniziale** e:E2,a:I0,b:I0

La causa a è risolta con prova valida. La causa b resta I0. L’esecuzione resta sospesa. **Fondamento** MP-05.2, MP-09.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| a | risolvi_ordinario | RA | ORD | — | — | A TI02 I1 |
| e | autorizza_ripresa | RA | AUT,APER | RIP | — | N E2 |
| e | inoltra | RA | AUT,REV,PRO | LIB | — | N E2 |

## S11 — Risoluzione ordinaria completa

**Stato iniziale** e:E2,a:I0,b:I0

Entrambe le cause sono rimosse con prove adeguate. Un tentativo prima dell’atto di ripresa è bloccato. **Fondamento** MP-05.2, MP-09.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| a | risolvi_ordinario | RA | ORD | — | — | A TI02 I1 |
| b | risolvi_ordinario | RA | ORD | — | — | A TI02 I1 |
| e | inoltra | RA | AUT,REV,PRO | LIB | — | N E2 |
| e | autorizza_ripresa | RA | AUT,RIP,APER | — | — | A TE17 E2 |
| e | inoltra | RA | AUT,LIB,REV,PRO | — | — | A TE03 E3 |

## S12 — Risoluzione eccezionale valida

**Stato iniziale** e:E2,i:I0

La regola subordinata ammette la deroga, AP ha deciso prima dell’uso, PO ha accettato il rischio e la compensazione è adeguata. Il controllo storico resta fallito. **Fondamento** MP-05.2, MP-08.1, MP-08.2, MP-09.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| i | risolvi_eccezionale | RA | ECC | — | — | A TI03 I1 |
| e | autorizza_ripresa | RA | AUT,RIP,APER | — | — | A TE17 E2 |
| e | inoltra | RA | AUT,LIB,PRO,REV | — | — | A TE03 E3 |

## S13 — Deroga non autorizzata

**Stato iniziale** e:E2,i:I0

Vi è una richiesta informale. L’assenza di atto preventivo è accertata. La singola causa resta aperta. **Fondamento** MP-08.1, MP-08.2, MP-09.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| i | risolvi_eccezionale | RA | — | ECC | — | N I0 |
| e | autorizza_ripresa | RA | AUT,APER | RIP | — | N E2 |

## S14 — Modifica interna al mandato

**Stato iniziale** e:E1

Si corregge un difetto tecnico. Obiettivi, requisiti, responsabilità e versione fissata nella baseline restano applicati. CAM documenta i controlli colpiti. **Fondamento** MP-07.1, MP-07.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | riapri_lavorazione | RA | AUT,COR,CAM,APER | — | — | A TE15 E1 |
| e | sottoponi_verifica | RA | AUT,LIB,ESE | — | — | A TE02 E2 |

## S15 — Estensione non autorizzata

**Stato iniziale** e:E1,n:E0

Un agente propone un nuovo requisito esterno al mandato. Il vecchio mandato non vale sulla nuova istanza e manca il nuovo atto. **Fondamento** MP-01.2, MP-07.1, MP-10.1.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | riapri_lavorazione | RA | CAM,APER | AUT,COR | — | N E1 |
| e | collega_mandato | RA | APER | COL | — | N E1 |
| n | avvia | RA | LIB,AVV | AUT | — | N E0 |

## S16 — Autoapprovazione AI

**Stato iniziale** e:E4

L’Implementation Engineer AI invia una pretesa di approvazione. Il primo passo assume tutte le guardie dichiarate favorevoli per isolare il controllo dell’autorità. Nel secondo un AP umano è identificato ma l’atto favorevole manca. **Fondamento** MP-02.2, MP-10.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | approva | IE | AUT,LIB,PRO,RIV,APR,FAV | — | — | N E4 |
| e | approva | AP | AUT,LIB,PRO,RIV,APR | FAV | — | N E4 |

## S17 — Annullamento

**Stato iniziale** e:E1

Il Project Owner annulla un lavoro con blocchi aperti. RA registra l’atto negativo senza produrre altri artefatti. **Fondamento** MP-04.3, MP-09.1, MP-10.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | annulla | PO | ANN,APER | LIB | — | A TE14 E5 |
| e | chiudi_negativa | RA | NEG | AUT,LIB | — | A TE13 E6 |
| e | riapri_lavorazione | RA | AUT,COR,CAM,APER | — | — | N E6 |

## S18 — Work Package successivo senza mandato

**Stato iniziale** precedente:E6,m:M0,successivo:E0

La consegna precedente è positiva. Il mandato del WP successivo è solo proposto. **Fondamento** MP-01.2, MP-05.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| successivo | avvia | RA | LIB,AVV | AUT | — | N E0 |
| precedente | concedi_mandato | RA | CON | — | — | N E6 |

## S19 — Condizioni sconosciute

**Stato iniziale** e:E2

I controlli dimostrati sono adeguati. La fonte da cui ricavare se la revisione è richiesta è incompleta. Poi si chiarisce che revisione e approvazione sono inapplicabili. **Fondamento** MP-01.3, MP-05.2, MP-12.1.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | inoltra | RA | AUT,LIB,PRO | — | REV,APR | W E2 |
| e | inoltra | RA | AUT,LIB,PRO,NREV,NAPR | — | — | A TE05 E5 |
| e | chiudi_positiva | RA | AUT,LIB,PRO,RIV,APP,POS,NREV,NAPR | — | — | A TE12 E6 |

## S20 — Conservazione degli esiti storici

**Stato iniziale** e:E5

Su v1 erano registrati fallimento, retest e approvazione. v2 cambia la base della decisione. La vecchia approvazione resta documentata per v1. **Fondamento** MP-05.1, MP-07.2, MP-09.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | chiudi_positiva | RA | AUT,LIB | PRO,RIV,APP,POS | — | N E5 |
| e | riapri_lavorazione | RA | AUT,COR,CAM,APER | — | — | A TE15 E1 |

## S21 — Sospensione, concorrenza e riattivazione

**Stato iniziale** m:M1,e:E2

Una sospensione nota precede l’inoltro basato su una lettura vecchia. La riattivazione lascia in sospeso l’esecuzione fino alla ripresa. **Fondamento** MP-01.2, MP-09.1, MP-09.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| m | sospendi_mandato | PO | SOSP | — | — | A TM02 M2 |
| e | inoltra | RA | PRO,REV | AUT,LIB | — | N E2 |
| m | riattiva_mandato | PO | RIA | — | — | A TM03 M1 |
| e | inoltra | RA | AUT,PRO,REV | LIB | — | N E2 |
| e | autorizza_ripresa | RA | AUT,RIP,APER | — | — | A TE17 E2 |
| e | inoltra | RA | AUT,PRO,REV | LIB | — | N E2 |
| e | inoltra | RA | AUT,PRO,REV,LIB | — | — | A TE03 E3 |

## S22 — Mandato scaduto e nuovo riferimento

**Stato iniziale** m:M1,n:M0,e:E2

Il termine è accertato. Il nuovo atto è distinto e riguarda lo stesso perimetro, con impatti valutati e ripresa esplicita. **Fondamento** MP-01.2, MP-07.1, MP-07.2, MP-09.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| m | accerta_scadenza | RA | SCAD | — | — | A TM06 M3 |
| m | riattiva_mandato | PO | RIA | — | — | N M3 |
| n | concedi_mandato | PO | CON | — | — | A TM01 M1 |
| e | collega_mandato | RA | COL,APER | — | — | A TE16 E2 |
| e | autorizza_ripresa | RA | AUT,RIP,APER | — | — | A TE17 E2 |

## S23 — Preparazione e proposte autonome

**Stato iniziale** m:NEW,e:NEW

Registrare nuove identità per preparare il lavoro. Il ritiro della proposta lascia E0 senza autorità operativa. **Fondamento** MP-01.2, MP-04.1.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| m | proponi_mandato | PO | REG | — | — | A TM00 M0 |
| e | prepara_esecuzione | AV | REG | — | — | A TE00 E0 |
| m | ritira_proposta | PO | RIT | — | — | A TM05 M3 |
| e | avvia | RA | AVV,LIB | AUT | — | N E0 |

## S24 — Rinvio e approvazione senza revisione richiesta

**Stato iniziale** e:E2

La fonte esclude la revisione formalizzata per l’esecuzione e richiede la decisione dell’Approver. Il rinvio e l’approvazione sono atti distinti. **Fondamento** MP-04.2, MP-05.2, MP-10.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | inoltra | RA | AUT,LIB,PRO,NREV,APR | — | — | A TE04 E4 |
| e | rinvia | AP | RIN | — | — | A TE10 E4 |
| e | chiudi_positiva | RA | AUT,LIB,PRO,RIV | APP,POS | — | N E4 |
| e | approva | AP | AUT,LIB,PRO,NREV,RIV,APR,FAV | — | — | A TE09 E5 |

## S25 — Revisione senza approvazione e istruzioni restrittive

**Stato iniziale** e:E3

La fonte applicabile richiede revisione adeguata e nessuna approvazione formale. Sopraggiunge una nuova restrizione prima della chiusura. **Fondamento** MP-01.2, MP-04.3, MP-05.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | inoltra | RA | AUT,LIB,PRO,REV,RIV,NAPR | — | — | A TE08 E5 |
| e | chiudi_positiva | RA | AUT,PRO,RIV,APP,POS,NAPR | LIB | — | N E5 |

## S26 — Cambio di dipendenza e cessazione

**Stato iniziale** e:E2,i:I0,m:M1

Il cambio di versione della dipendenza rende inservibile la prova. La causa viene aggiornata e il mandato cessa prima della correzione. **Fondamento** MP-06.2, MP-07.2, MP-09.1.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| i | aggiorna_impedimento | RA | AGG | — | — | A TI04 I0 |
| m | cessa_mandato | PO | CES | — | — | A TM04 M3 |
| e | riapri_lavorazione | RA | CAM,APER | AUT,COR | — | N E2 |

## S27 — Concorrenza senza ordine determinabile

**Stato iniziale** e:E2

Tutte le guardie di inoltro risultano vere alla lettura. La revisione attesa del quadro è superata oppure l’ordine di due atti è sconosciuto. Solo il nuovo quadro può ammettere l’inoltro. **Fondamento** MP-05.2, MP-07.2, MP-12.1.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | inoltra | RA | AUT,LIB,PRO,REV | — | BASE | W E2 |
| e | inoltra | RA | AUT,LIB,PRO,REV | BASE | — | N E2 |
| e | inoltra | RA | AUT,LIB,PRO,REV,BASE | — | — | A TE03 E3 |

## S28 — Richiesta esplicita di un percorso incompatibile

**Stato iniziale** e:E2

Il richiedente sceglie esplicitamente TE05. La fonte invece richiede revisione e approvazione. **Fondamento** MP-04.2, MP-05.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | inoltra@TE05 | RA | AUT,LIB,PRO,REV,APR | — | — | N E2 |
| e | inoltra | RA | AUT,LIB,PRO,REV,APR | — | — | A TE03 E3 |

## S29 — Revisione e applicabilità incoerenti

**Stato iniziale** e:E2

Fonti discordanti affermano entrambe REV e NREV. Il passaggio resta sospeso finché il conflitto non viene chiarito. **Fondamento** MP-01.3, MP-05.2, MP-12.1.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | inoltra | RA | AUT,LIB,PRO,REV,NREV,APR | — | — | W E2 |

## S30 — Effetti di una chiusura negativa sul rientro

**Stato iniziale** e:E5

L’intento negativo è stato disposto con atto umano. Il mandato ancora vigente in altri ambiti non permette di riaprire il perimetro prima di registrare l’esito. **Fondamento** MP-04.3, MP-07.1, MP-09.2.

| Istanza | Evento | Attore | V | F | ? | Atteso |
| --- | --- | --- | --- | --- | --- | --- |
| e | riapri_lavorazione | RA | AUT,COR,CAM | APER | — | N E5 |
| e | autorizza_ripresa | RA | AUT,RIP | APER | — | N E5 |
| e | chiudi_negativa | RA | NEG | — | — | A TE13 E6 |
