# Standard Application Flow

Proposta WP-011/P02-R1. Segue il [profilo strutturale WP-009](../STANDARD.md). Il Flow è la fonte del comportamento osservabile e rinvia ai requisiti del PRD senza ridefinirli. Usa identità versionate e dati pertinenti al canale. O richiesto. C richiesto quando la condizione è attiva. F facoltativo. Motivare con un fatto le parti C pertinenti ma inattive. [Template](TEMPLATE-FLOW.md)

| Sezione | Classe e minimo |
| --- | --- |
| Identità e controllo | O · ART, revisione, prodotto, assegnazioni, scope, custodia, ordine, baseline, stato redazionale e storico. C · adozione, evidenze, delta e atti quando esistenti |
| Attori, compiti e contesto | O · obiettivo, attori, situazione e stato iniziale, informazioni disponibili, intenzione, azioni, decisioni, aspettative, difficoltà e condizioni finali. Attribuire ricerca, ipotesi e scelte |
| Architettura informativa | O · gruppi, priorità di informazioni e percorsi ricorrenti. Destinazioni principali e secondarie, entrate, ritorni, uscite e accesso contestuale. C · ragioni e limiti di collegamenti diretti, autorizzazioni e contesti multipli |
| Catalogo superfici | O · identità, nome, responsabilità motivata da compito o fonte, attore, condizioni d’accesso, informazioni e gerarchia, azioni primarie, stati, feedback ed uscita. C · azioni secondarie, condizioni di errore, dipendenze, eccezioni, regole di accessibilità, prove quando applicabili |
| Contratti e stati | O · eventi, guardie, stato iniziale e risultante, feedback ed effetti. C · casi asincroni, alternative, condizioni di interruzione, permessi, conferma e ripristino secondo applicabilità |
| Tracce e decisioni | O · PRD/requisiti/criteri, compiti, superficie, interazione, presentazione DS e verifica pertinente, revisioni e scelte. C · prove e risultati quando esistono |
| Viste | F · mappa testuale, matrice o diagramma tracciato. Riferire origine e versione, dichiarare semplificazioni |

## Istruzioni di compilazione

1. Dal PRD estrarre attori, obblighi, esclusioni, risultati e limiti. Specificare per quali compiti una soglia o aspettativa vale e rimandare alla fonte. Annotare esigenze ipotizzate e verifiche future.
2. Elencare compiti con attacco e fine osservabili. Stimare scelte, deviazioni, memoria richiesta, ripetizioni, costo del recupero e qualità dell’informazione disponibile. Qualificare stime come analisi progettuale. Scegliere una struttura che mostri al punto giusto solo le informazioni pertinenti e renda ritrovabili i percorsi.
3. Assegnare responsabilità alle superfici e seguire ordinario, alternative e rientro. Redigere una riga di transizione per ogni ramo rilevante. Confrontare percorsi e componenti con le autorità appropriate.
4. Per un’interfaccia testuale o vocale, usare come superficie un comando, risposta, turno di dialogo o prompt pertinente. Esporre istruzioni, output, errori, conferma e rientro. Per un servizio senza GUI, usare richieste e risposte osservabili per l’attore o il sistema, con regole testuali o machine-readable a livello di contratto, senza definire i dettagli tecnici futuri.
5. Fissare fonte autorevole e versione. Il catalogo delle transizioni, in tabella o testo strutturato, governa la descrizione. Un diagramma Mermaid o una mappa illustrativa dichiara origine e revisione. A ogni delta ricostruire la vista e confrontare condizioni, nodi, stato ed effetti. Una differenza apre una correzione della fonte competente.

[Stati e interazioni](STATI-INTERAZIONI.md) · [Matrice di integrazione](../../protocols/p02/INTEGRAZIONE.md)
