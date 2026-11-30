# Turni personali su iOS — Design System

**Simulazione documentale.** Ruoli, fonti del caso, decisioni e prove qui dichiarate sono fittizi. Nessun dispositivo, utente o sistema esterno è stato esercitato. [Registro di esecuzione](ESECUZIONE.md)

## Identità e principi

`turni-fixture::ART-004@2`, candidato, IE e custode simulati come nel Flow. Ordine 20, prima specifica P02 attuale, con `turni-fixture::ART-003@2`, PRD `turni-fixture::ART-002@2` e mandato `MAN-011@1`. Profili semplice, iOS, profilo fittizio di WP-010. Titolarità di regole di resa e componenti. [Application Flow](FLOW.md)

Le regole di resa rendono riconoscibili stato, orario e rettifica indipendentemente dalla connettività. Il compito rimane riconoscibile anche con testo grande, senza movimento o senza segnale visivo.

## Foundations e profili

| Famiglia | Regola di resa | Condizioni e limiti |
| --- | --- | --- |
| Colore e temi | Token di testo, superficie e segnale con etichetta | Chiaro e scuro, contesto iOS del progetto |
| Tipografia | Titolo di compito, orario/stato enfatizzati e nota o dettaglio in posizione più bassa | Scala adattabile e ordine semantico preservato al ridimensionamento |
| Layout e densità | Colonna principale e raggruppamento per compito. Dati di contesto prima dell’azione | Variazione a spazio ristretto senza perdita di dati e gerarchia |
| Spaziatura, forma e dimensione | Separare gruppi e azioni con spazio stabile e bordo leggibile. Area d’azione conforme al profilo del prodotto | Verifica prevista con input e scala supportati. Valore non prescritto qui dove la convenzione di canale basta |
| Iconografia e materiali | Simboli di stato con etichetta. Fondo opaco con ruolo semantico. Illustrazioni escluse nel profilo | Forma, bordo ed elevazione segnalano raggruppamento. Ombre o materiali decorativi fuori perimetro |

## Token

Unità e profilo nella tabella. Valori sRGB d’esempio o alias risolti nello stesso tema. Revisioni correnti @1 nell’autorità del DS. Nessun token deprecato, storico prima emissione.

| TOK | Strato | Tipo | Unità | Ruolo | Valori e alias per tema |
| --- | --- | --- | --- | --- | --- |
| TOK-INK | primitive | color | sRGB | Inchiostro a contrasto | chiaro #172339, scuro #EEF4FF |
| TOK-PAPER | primitive | color | sRGB | Superficie | chiaro #FFFFFF, scuro #101828 |
| TOK-WARN | primitive | color | sRGB | Tinta di segnalazione | chiaro #8A2C0D, scuro #FFC6A7 |
| TOK-TEXT | semantic | color | sRGB | Testo principale | chiaro TOK-INK, scuro TOK-INK |
| TOK-SURFACE | semantic | color | sRGB | Sfondo leggibile | chiaro TOK-PAPER, scuro TOK-PAPER |
| TOK-STATUS | semantic | color | sRGB | Segnale di attenzione con etichetta | chiaro TOK-WARN, scuro TOK-WARN |
| TOK-FEEDBACK | component | color | sRGB | Segnale del componente Messaggio | chiaro TOK-STATUS, scuro TOK-STATUS |

## Componenti, pattern e layout

I contratti di interazione sono nell’Application Flow. Varianti nominabili per stato, con proprietà testuali e colore semantico. Il pattern riprende la gerarchia con stato, dati e azione nell’ordine. Le varianti si applicano ai punti d’uso indicati nella tabella delle interazioni, entro i ruoli e i contratti Flow. Stato applicabile può essere quello di origine del controllo, della transizione o quello di resa all’arrivo.

| CMP@1 | Responsabilità | Anatomia e proprietà | Token | Contesti o stati ammessi | Riuso e accessibilità | Uso coerente | Uso incoerente |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CMP-01 | Dati turno | date, stato, fascia, nota facoltativa | TOK-TEXT, TOK-SURFACE | ready, empty, loading, recovery | Riepilogo e dettaglio coerenti | Una riga Data e Orari con stato letto | Usare vuoto per un riposo esplicito |
| CMP-02 | Messaggio di esito | titolo, testo e prossimo passo opzionale | TOK-TEXT, TOK-FEEDBACK | error, success, interrupted, recovery | Esito testuale anche con segnale visivo | Annunciare Turno salvato dopo conferma | Segnalare errore solo col colore |
| CMP-03 | Dati modificabili del turno | etichetta, inizio, fine, valore e azione | TOK-TEXT, TOK-STATUS | ready, error, success | Campi nominati, rientro e segnalazione | Indicare errore presso il campo fine | Form senza etichette |

## Motion e accessibilità

| MOT@1 | INT | Scopo | Stati | Tempi | Interruzione | Ridotto | Prestazioni e prova |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MOT-01 | SAVE | Conferma la relazione tra azione ed esito del turno salvato | SAVED già attivo, evidenziazione intenzionale del messaggio. Stato finale invariato | 160 ms, 0 ms di ritardo, ease-out | Torna interrompe senza invertire il salvataggio. Focus al turno in elenco. La nuova azione ha precedenza. | 0 ms. Conserva testo, annuncio e focus. | Nessun ritardo all’annuncio. Verifica resa prevista e prova futura. |

| Regola | Compiti | Criterio progettuale | Metodo e limite |
| --- | --- | --- | --- |
| AX-01 | TASK-01, TASK-02, TASK-03 | Con VoiceOver, azioni nominate e ordine giorno, fascia, nota. Dopo errore associare rimedio al campo. Dopo ritorno mantenere focus in elenco. Etichetta e segnale non cromatico per ogni esito. | Esercitare i compiti in WP-010 CA-04, ridimensionamento e lettura dei dati osservabili. |
| AX-02 | TASK-01, TASK-02 | Riduzione movimento mantiene annuncio e focus. Ingrandire testo lasciando visibili valore, stato e azioni nel flusso di lettura. | Ispezione documentale e prova futura su dispositivo del profilo fissato. |

## Decisioni e storia

@2, prima specifica. Custodia insieme alle decisioni e agli esiti E2. [Registro G-002](ESECUZIONE.md) · [Standard DS](../../STANDARD-DESIGN-SYSTEM.md)
