# Uso individuale, costo e Context Loading

## Riesame RM-009-01

Sono stati percorsi casi distinti rispetto a [MP-02.2 e MP-10.2](../../MASTER-PROTOCOL.md). Il ruolo effettivo e l’oggetto del giudizio determinano l’indipendenza. Claude, Codex e ChatGPT possono ricoprire incarichi tecnici separati con contenuti e log di attribuzione chiari. Un provider diverso da solo non prova l’indipendenza. Nessun agente assume mandato, approvazione umana o accettazione formale del rischio.

| Azione del PO unico umano | Giudizio in gioco | Esito dell’esercizio e condizione |
| --- | --- | --- |
| Definisce obiettivi, vincoli e mandato | Adozione o consegna redatta e provata da altri | Può autorizzare il mandato e assumere AP se vincoli e obiettivi sono criteri di riferimento e la provenienza conferma indipendenza. Il Reviewer deve essere idoneo. |
| Seleziona un orientamento fra proposte | Merito della scelta oppure applicazione della scelta | Se è indirizzo assunto come criterio, può approvare la realizzazione altrui sulla base della revisione. Se determina una scelta materiale dell’artefatto che va giudicata, si astiene dal relativo giudizio. |
| Scrive una parte del PRD, interazione o ADR | Merito di parte materialmente determinata | AP umano indipendente necessario per quella parte o per l'intero giudizio inseparabile. Assegnare la redazione materiale a chi ha autorità permette solo autoverifica. |
| Produce il riscontro determinante per il dossier | Giudizio sulla prova | L’attore si astiene dalla decisione che usa un suo contributo materiale. Farlo leggere da un altro agente può fornire una nuova prova indipendente con metodo proprio. Si riesamina l’indipendenza effettiva del giudizio sull’insieme. |
| Approva un dossier redatto e verificato da altri | Versione, revisione e pendenze | AP umano può decidere e adottare la versione esatta. Può cumulare RV con AP a basso rischio documentato se resta indipendente. A rischio alto o incerto servono ruoli distinti, con RV anche AI se idoneo. |
| Unico umano in conflitto con il giudizio inseparabile | Adozione o consegna pendente | Manca un AP umano idoneo. Un secondo essere umano competente e assegnato è necessario. La revisione AI o l'uso di più provider non colmano questa condizione. |

Nel caso personale, modello praticabile: PO autorizza e definisce vincoli, Codex elabora, Claude o ChatGPT con incarico distinto controlla la specifica e documenta indipendenza, PO idoneo decide. Se il PO contribuisce materialmente al PRD che deve poi adottare, quel passaggio rimane in attesa. L’esercizio AV-06/07 e le prove storiche sulle nomine replicano il diniego. Il caso filtri ha ruoli dichiarati fittizi, e il ricevente reale del dossier turni esegue sola lettura.

Alternativa operativa già consentita: predisporre un AP umano di riserva, oppure separare in anticipo giudizi realmente autonomi mantenendo sospesa la parte esposta. Alternativa normativa da valutare separatamente: un profilo individuale con accettazione per basso rischio esplicitamente ammessa anche a fronte di contributo, tracciata e soggetta a controllo di terzi prima di effetti rilevanti. Impatterebbe MP, PS, REV/APP e tutti i gate. Aumenta il rischio di autoapprovazione e richiede mandato, nuova norma, verifica avversariale e adozione. Nessun cambio proposto entra in vigore qui.

## Audit del carico e della navigazione

Misura riproducibile con elenco di file effettivamente aperti e `Path.read_bytes()`. I byte sono testo UTF-8 integrale dei file selezionati; le parole sono unità separate da spazio. Il conteggio è un limite superiore per le porzioni rilevanti in una sessione. Varia con testi e profili, senza stime di token, durata o costo economico.

| Operazione esercitata | File | Byte | Parole |
| --- | ---: | ---: | ---: |
| Avvio P00 senza mandato | 10 | 86.299 | 12.597 |
| Definizione personale. fase P04 | 8 | 72.858 | 10.724 |
| Delta prodotto medio. riesame A4 | 14 | 122.826 | 18.293 |
| Ritiri. confine vettore e readiness | 17 | 147.367 | 22.095 |
| Ricevente UNIT-READ | 4 | 39.410 | 5.755 |

- **Personale.** Filtri tiene Vision e sei tipi in un unico dossier, più registro di giudizi; il mandante prende una decisione sulla metodologia e decide i titoli e le approvazioni delle cinque discipline. Gli atti possono essere registrati nella stessa fonte con ambiti distinti; ogni attivazione si verifica al suo ordine. Una PoC aggiunge un titolo solo se sarà eseguita. Il costo principale è la prima lettura e l’attribuzione per giudizio. Ha evitato sette copie di copertina e lockstep fra file.
- **Media complessità.** Il delta turni A4 usa quattro istanze, quattro titoli e quattro atti di adozione, più decisione di cambio iniziale. Il cambio attraversa sei artefatti ma il riscontro di nota resta puntuale. Il custode delle due coppie tiene compatibilità e rinvii senza duplicare soglie. Il lavoro extra è il riesame delle interfacce già in uso.
- **Complessa.** Ritiri ha domini, attori, proiezioni separate, dipendenza esterna, incidenti da risolvere e permessi distinti. Sul confine P03/P04 servono due titoli di correzione, due giudizi umani di adozione e una decisione esplicita sul rischio/prerequisito. Il numero totale cresce con cambi e rischio; separare custodie/permessi riduce accesso inutile e facilita aggiornamenti indipendenti. La prova vettore non è parte del riesame documentale.

Consulta integralmente il protocollo/gate attivo, l’atto e i documenti o sezioni su cui si giudica. Consulta su richiesta i profili, le norme comuni e i controlli trasversali pertinenti, e approfondisci interfacce se l’impatto percorre più fonti. I rapporti di vecchi WP, matrici inattive e casi negativi sono materiale storico/revisione, raggiungibili dal registro. L’operazione ordinaria non richiede caricare l’intero repository. Il primo percorso di avvio è stato seguito dall’autore fino a E0, da cui si identificano i campi mancanti. Il passaggio con titolo usa la [prova filtri](wp014/FILTRI-ESECUZIONE.md).

L’ambiguità più costosa è un rinvio con ID errato: il ricevente A3 ha trovato il nome errato del mandato P01, e l’allineamento ha richiesto un secondo passaggio. Duplicare il testo di un atto in più documenti amplifica questo rischio. La correzione è un indice di ruoli e versioni con rinvii, e uno script che verifica inventario, spelling e tipi. Si mantiene la verifica semantica quando due fonti si riferiscono agli stessi fatti con definizioni diverse.

## Riscontro del caricamento

Bootstrap documentale effettuato con la guida corrente: versione v0.2.0 candidata risolta, domanda senza titolo restituibile come E0, P00 e G-000 individuati, autorità e scelte umane esplicite. I client locali riportano Codex CLI 0.166.0 e Claude Code 2.1.302. Non è stato osservato il comportamento autonomo di Claude durante un P00 reale. Il [processo di ricezione e il ricevente distinto](wp014/HANDOFF-RISCONTRO.md) dimostrano la ricostruzione del pacchetto in sola lettura. Non misurano il comportamento di tutti i client né l’autonomia su dati riservati.

[Inventario della misura](WP-014-CONTEXT-MISURA.json) · [Guida di avvio](../../docs/AGENTI.md) · [Context Loading adottato](../../artifacts/CONTEXT-LOADING.md)
