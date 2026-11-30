# Stati, transizioni e feedback

Definire le condizioni di prodotto osservabili e il loro rappresentante per superficie e contesto. Ogni ramo contiene evento, provenienza, stato iniziale, condizioni, priorità tra eventi in conflitto, esito, effetto di prodotto, feedback e stato finale riutilizzabile o terminale motivato. Una transizione può rimanere sulla stessa superficie. Esplicitare l’uscita, anche da stati transitori o dopo un’interruzione. Le condizioni del contratto osservabile appartengono al Flow. [Flow](STANDARD-FLOW.md)

| Stato o condizione | Quando considerarlo e che cosa specificare |
| --- | --- |
| Caricamento, elaborazione, ripetizione | Attesa percepibile o irreversibilità del doppio comando. Specificare percezione immediata, eventuale annullamento, azioni ammesse, risultato asincrono, esito tardivo e salvaguardia dell’effetto singolo |
| Vuoto, incompleto, non aggiornato | Assenza accertata, copertura parziale o scadenza diversa. Specificare differenza, provenienza/freschezza, lettura permessa, aggiornamento o uscita |
| Errore, interruzione e ripristino | Fallimento, abbandono o ripresa. Illustrare le informazioni preservate, dove rientrare, possibili recuperi, cause note e previsione del risultato. Esplicitare quando il comando può essere ritentato senza effetti inattesi |
| Connessione assente o degradata | Dove modo offline e rete cambiano risultato. Esplicitare cosa funziona, cosa rimane in attesa, quali dati sono leggibili e come riconciliare il ritorno |
| Permesso negato o sessione scaduta | Quando ruolo o sessione regolano l’accesso. Indicare informazioni protette, motivo comunicabile, stato sicuro e via di rientro |
| Azione indisponibile o conferma | Dove una condizione impedisce l’azione o l’effetto ha costo elevato o irreversibile. Mostrare motivo e opzioni. Prevedere conferma, riepilogo o protezione idonea, alternativa, possibilità di correggere prima e limiti dopo |
| Successo | Quando serve rendere riconoscibile un effetto o documentare un esito. Indicare stato confermato, azione successiva e cosa succede se l’esito arriva dopo che l’utente ha cambiato contesto |

Riconciliare input ripetuti, annullamento, conflitto fra eventi e recupero senza imporre un algoritmo tecnico. Se il comportamento dipende da un contratto esterno sconosciuto, attribuire il quesito e sospendere la parte del giudizio che ne dipende.

## Feedback per canale

| Modalità | Uso e fallback |
| --- | --- |
| Visivo | Gerarchia, icone, bordi e colore per differenziare stati. Legare la resa a una regola DS e a un segnale percepibile senza colore |
| Testuale o letto | Stato, significato, eventuale motivo e prossima azione. Non ripetere comunicazioni già percepibili quando il canale introdurrebbe rumore |
| Sonoro | Utile se l’attenzione visiva è occupata. Derivare impiego dal contesto. Definire alternativa in silenzioso o se non percepibile |
| Aptico | Valutare per conferme o avvisi brevi sul dispositivo pertinente. Documentare alternativa e condizioni di inattività |

Stimare gravità dell’errore, reversibilità e costo della conferma. Usare il riscontro più semplice che renda chiaro l’esito. Controllare che il focus e il messaggio consentano recupero. [Motion](MOTION.md) · [Accessibilità](ACCESSIBILITA.md)
