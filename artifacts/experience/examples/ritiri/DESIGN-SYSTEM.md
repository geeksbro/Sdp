# Ritiri coordinati — Design System

**Simulazione documentale.** Ruoli, fonti del caso, decisioni e prove qui dichiarate sono fittizi. Nessun dispositivo, utente o sistema esterno è stato esercitato. [Registro di esecuzione](ESECUZIONE.md)

## Identità e principi

`ritiri-fixture::ART-004@2`, candidato, IE e custode simulati come nel Flow. Ordine 20, prima specifica P02 attuale, con `ritiri-fixture::ART-003@2`, PRD `ritiri-fixture::ART-002@3` e mandato `MAN-011@1`. Profili complesso, portale Web e app per autista. Titolarità di regole di resa e componenti. [Application Flow](FLOW.md)

Le regole distinguono stato in attesa, definitivo, rifiuto e condizioni di accesso. I componenti si riusano tra ruoli con i dati ammessi per ciascuno. Campi ammessi di fonte PRD. La resa non risolve il conflitto della variante in audit.

## Foundations e profili

| Famiglia | Regola di resa | Condizioni e limiti |
| --- | --- | --- |
| Colore e temi | Token di testo, superficie e segnale con etichetta | Operativo e notturno, su Web e app |
| Tipografia | Titolo di compito, orario/stato enfatizzati e nota o dettaglio in posizione più bassa | Scala adattabile e ordine semantico preservato al ridimensionamento |
| Layout e densità | Colonna principale e raggruppamento per compito. Dati di contesto prima dell’azione | Variazione a spazio ristretto senza perdita di dati e gerarchia |
| Spaziatura, forma e dimensione | Separare gruppi e azioni con spazio stabile e bordo leggibile. Area d’azione conforme al profilo del prodotto | Verifica prevista con input e scala supportati. Valore non prescritto qui dove la convenzione di canale basta |
| Iconografia e materiali | Simboli di stato con etichetta. Fondo opaco con ruolo semantico. Illustrazioni escluse nel profilo | Forma, bordo ed elevazione segnalano raggruppamento. Ombre o materiali decorativi fuori perimetro |

## Token

Unità e profilo nella tabella. Valori sRGB d’esempio o alias risolti nello stesso tema. Revisioni correnti @1 nell’autorità del DS. Nessun token deprecato, storico prima emissione.

| TOK | Strato | Tipo | Unità | Ruolo | Valori e alias per tema |
| --- | --- | --- | --- | --- | --- |
| TOK-INK | primitive | color | sRGB | Testo ad alta leggibilità | operativo #20252D, notturno #F9FAFC |
| TOK-BG | primitive | color | sRGB | Fondo neutro | operativo #F9FAFC, notturno #161C26 |
| TOK-SIGNAL | primitive | color | sRGB | Segnale coerente di attenzione | operativo #6E3700, notturno #FFD2A0 |
| TOK-TEXT | semantic | color | sRGB | Testo di stato e dato | operativo TOK-INK, notturno TOK-INK |
| TOK-SURFACE | semantic | color | sRGB | Sfondo portale e app | operativo TOK-BG, notturno TOK-BG |
| TOK-STATUS | semantic | color | sRGB | Attenzione, sempre con etichetta | operativo TOK-SIGNAL, notturno TOK-SIGNAL |
| TOK-STATUSBOX | component | color | sRGB | Titolo del segnale di stato | operativo TOK-STATUS, notturno TOK-STATUS |

## Componenti, pattern e layout

I contratti di interazione sono nell’Application Flow. Varianti nominabili per stato, con proprietà testuali e colore semantico. Il pattern riprende la gerarchia con stato, dati e azione nell’ordine. Le varianti si applicano ai punti d’uso indicati nella tabella delle interazioni, entro i ruoli e i contratti Flow. Stato applicabile può essere quello di origine del controllo, della transizione o quello di resa all’arrivo.

| CMP@1 | Responsabilità | Anatomia e proprietà | Token | Contesti o stati ammessi | Riuso e accessibilità | Uso coerente | Uso incoerente |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CMP-01 | Riepilogo attribuito al ruolo | titolo, identificativo e dati ammessi | TOK-TEXT, TOK-SURFACE | ready, empty, success | Riuso in coda, manifesti e audit. Semantica controllata dal Flow. | Ordine e ruolo costanti | Includere dati personali per comodità |
| CMP-02 | Stato e tentativo | testo, stato e azione di recupero se presente | TOK-TEXT, TOK-STATUSBOX | ready, loading, error, success, permission | Stati comuni portale e app, con testo. | Distingue Attesa, Confermato e Rifiutato | Conferma finale mentre la ricevuta è assente |
| CMP-03 | Riepilogo di conferma | dati pertinenti, azione primaria e annullamento | TOK-TEXT, TOK-SURFACE | ready, confirmation, loading | Uso operatore. Non duplica l’invio in corso. | Impegno e conseguenze comprensibili prima di inviare | Mostrare la conferma su azione inerte senza ragione |

## Motion e accessibilità

Motion inattivo in questo profilo. I cambi di stato sono immediati e i riscontri persistono in testo. Attese di dominio non sono animazioni.

| Regola | Compiti | Criterio progettuale | Metodo e limite |
| --- | --- | --- | --- |
| AX-01 | TASK-01, TASK-02 | Tastiera e focus preservati. Interazione e stato espressi con testo e ruolo, campo o riquadro di origine con ritorno. Stato provvisorio leggibile senza colore. | Piano di prova Web, passaggi da riepilogo a stato e navigazione senza mouse. |
| AX-02 | TASK-03, TASK-04 | Nome, ordine, ruolo e ragione di permesso negato chiari. Layout ricomposto a testo grande. Variante Audit mantiene sequenza prima dei dati. | Piano app/portale. Misurazione effettiva non svolta. |

## Decisioni e storia

@2, prima specifica. Custodia insieme alle decisioni e agli esiti E2. [Registro G-002](ESECUZIONE.md) · [Standard DS](../../STANDARD-DESIGN-SYSTEM.md)
