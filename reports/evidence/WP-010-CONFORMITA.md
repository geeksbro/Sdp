# Riscontro di conformità del candidato WP-010

Oggetto `P01 0.1.0 · WP-010/P01-R1` con gate G-001 e profilo PRD. Verifica di implementazione IE secondo PS-09. [Protocol Standard](../../protocols/PROTOCOL-STANDARD.md) · [Checklist di base](../../protocols/COMPILAZIONE-E-VALIDAZIONE.md) · [Protocollo P01](../../protocols/P01-requirements-engineering.md)

| Prova | Metodo e atteso | Osservato e giudizio | Limite |
| --- | --- | --- | --- |
| V01 | Confronto con template canonico e campi | Dodici H2 in ordine, famiglie IN/OUT/EV con O e C attivi quando indicato, nessun segnaposto. Conforme | Controllo visivo e strutturale |
| V02 | Risolvere metadati e autorità | P01, prima 0.1.0, WP-010/P01-R1, Per revisione, DEC-060 e fonti identificati. Conforme | Adozione ed efficacia ancora inattive |
| V03 | Unicità delle clausole e lettura della condotta | P01.1–.8 in ordine, soggetti individuati e condotte obbligatorie espresse. Conforme | Giudizio editoriale IE |
| V04 | Verificare la riga di storia e la classificazione | Prima edizione senza predecessore, data, revisione, clausole e mandato. Conforme | Migrazione inattiva |
| V05 | Applicare il filtro di perimetro | Prima definizione o cambio con Vision vigente. P02–P04 e sviluppo esclusi. Conforme | Mandati dei casi fittizi |
| V06 | Trovare premessa, fonte, ruolo ed effetto | §03 e S01–S03 fanno risolvere mandato, baseline, Vision, scope, continuità e passaggio. Conforme | Efficacia simulata |
| V07 | Controllare ID e condizioni IN | IN-01–06 ordinati, C per delta e continuità e verificatori determinati. Conforme | Prove reali dipendono dai custodi |
| V08 | Attribuire controlli e giudizi | §05 e proiezione LC distinguono AV, RA, IE, RI, RV, AP, PO. Conforme | Competenza effettiva da accertare |
| V09 | Leggere le alternative e percorrerle | A raggiunge TE12, B ferma TE03 e usa TE14/13. Correzione e ripresa usano passaggi adottati. Conforme | Correzione, rinvio e ripresa governati dalla matrice, non da atti reali |
| V10 | Verificare uscite e custodia | OUT-01–05 indicano produttore, output tracciabile e custodia. Cambio e handoff condizionali. Conforme | Esiti di tipo simulato |
| V11 | Confrontare esiti e decisioni | §08 lega esiti a CA, registrazioni, atti e guardie. A e B distinguono sospensione e chiusura. Conforme | RV, AP, PO dei casi simulati |
| V12 | Risolvere oggetto, atteso, metodo e prove | CA-01–07 tracciano versione, atteso, responsabilità ed EV. G-001 collega CHK e CA. Conforme | Testabilità di prodotto solo documentale |
| V13 | Percorrere clausole, prove e risultati | EV-01–05 e matrice normativa risolvono criteri, metodi, acquisizione e custodia. Piani software privi di prova pretesa. Conforme | Evidenze fittizie attribuite e ispezionabili |
| V14 | Ripercorrere fermo, eccezioni e ripresa | §10 e matrice attribuiscono TI01–04 e TE17, con non derogabilità locale e cause. Conforme | Fermo B esercitato |
| V15 | Separare giudizi di edizione e di esecuzione | §11 indica titolarità, verifica, revisione, atto, manutenzione e registrazione. Conforme | Revisione indipendente WP-010 pendente |
| V16 | Controllare coerenza delle fonti adottate | Catena PS, MP, LC, QG, ETS e WP-009 risolvibile. Passaggi e aggregazione proiettano fonti adottate. Conforme nel riesame IE | Giudizio indipendente pendente |

## Mutazioni in copie temporanee

| ID | Modifica isolata | Riscontro richiesto |
| --- | --- | --- |
| M01 | Titolo canonico §03 modificato | SEZIONI_PS_DIVERGENTI |
| M02 | Campo Fonti normative sostituito | METADATO_OBBLIGATORIO |
| M03 | CHK-06 sostituito da una seconda CHK-05 | INSIEME_CHK |
| M04 | CHK rinvia a CA-99 | RIFERIMENTO_CHK_CA |
| M05 | FAV rimossa dalla proiezione TE09 | PROIEZIONE_LIFECYCLE |
| M06 | Appare una definizione P02 | IDENTITA_RISERVATA_OCCUPATA |
| M07 | Seconda definizione G-001 | IDENTITA_DUPLICATA |
| M08 | Appare una definizione P99 | IDENTITA_NON_AUTORIZZATA |
| M09 | P01 dichiarato adottato con il solo DEC-060 | STATO_IDENTITA_NON_AUTORIZZATO |
| M10 | L01 riferisce un oggetto assente | UNRESOLVED_LINK |
| M11 | VFY-201 pianificata riceve un risultato PASS | PIANO_CON_ESITO_INDEBITO, in entrambi i modi ANSI |
| M12 | GR-001 registrato con aggregato errato | AGGREGATO_GR_DIVERGENTE |
| M13 | Osservazione documentale attribuita a PRD obsoleto | RISCONTRO_DOCUMENTALE_FUORI_VERSIONE |
| M14 | Decision Snapshot fissato dopo la decisione | QUADRO_NON_ANTERIORE |

Su Windows con Python 3.14.6, la copia pulita ha superato il controllo e tutte le 14 mutazioni hanno prodotto la diagnostica attesa, con codice nonzero. M11 è stata eseguita due volte. Il confronto dei traceback ha osservato sequenze ANSI reali solo con colore abilitato. Dopo normalizzazione i testi sono risultati identici. Le mutazioni si riproducono con il [validatore locale](../../tools/validate_wp010.py).
