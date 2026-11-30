# Guida operativa P00

La sequenza applicabile e le condizioni restano nel [protocollo](../P00-product-initiation.md). Compila i [template](TEMPLATES.md) in un percorso del progetto autorizzato. Usa una fonte per dato e link a ogni riuso. Conserva i record precedenti e la provenienza secondo [ETS](../../evidence/EVIDENCE-TRACEABILITY-SYSTEM.md).

## Dalla frase al dossier

- Conserva idea e contesto ricevuti nel loro ordine. Se una frase mescola scelta e ipotesi, attribuisci le parti separatamente. Ad esempio «un’app iOS» può essere una soluzione proposta, un vincolo esplicito di indagine oppure una scelta di piattaforma già motivata. Chiudi l’ambiguità con il PO se incide sul perimetro.
- Prima raccogli le risposte che rendono intelligibili decisione, utente e bisogno. «Come riceve oggi la variazione del turno?» verifica una premessa rilevante. L’autorità della risposta esprime il suo valore, per esempio testimonianza del proponente, osservazione verificabile o decisione. In una nuova sessione rileggi i registri, riprendi dall’ultima risposta attribuita e usa domande condizionali solo dove servono.
- Specifica come osservare un risultato prima di nominare una funzionalità. «In un esempio di cambio turno, la persona individua quale turno è valido e l’ultimo aggiornamento» è esercitabile su una descrizione. L’eventuale soglia di prodotto va approvata come obiettivo e misurata nel successivo lavoro autorizzato.
- Confronta il valore con la migliore alternativa credibile, incluse una procedura esistente, un prodotto già disponibile o il rinvio. Valuta desiderabilità, fattibilità preliminare e sostenibilità con premesse separate. Registra quale requisito verrebbe compromesso dall’aggiunta di una funzione e chi decide l’indirizzo.
- Decidi quali dati cambierebbero davvero il giudizio. Una metrica empirica ancora da misurare può restare in registro con checkpoint e responsabile se la decisione è limitata alla definizione della visione. Destinatari contraddittori al punto da rendere impossibile verificare il problema costituiscono un impedimento. Documenta riscontri e perimetro del fermo.

## Proporzione e giudizi

Per un prodotto semplice usa un dossier Markdown con sezioni citabili, più registrazioni identificabili di G0, giudizi e lifecycle. I record possono condividere il file quando identità e ordine restano distinguibili. Per un prodotto complesso dividi per gruppi, perimetri o custodia delle prove e usa un indice versionato. Rischio, dipendenze, riservatezza e costo della revisione determinano la profondità. Chiedi il minimo dato utile e applica ETS-07 a riferimenti riservati. La profondità può variare mantenendo le condizioni di accettazione.

Usa [G0](G0-CONCEPT-REVIEW.md) sul candidato consegnato. Collega ogni giudizio alla versione. Fissa il quadro prima del passaggio e controlla eventuali variazioni al momento dell’effetto. In presenza di correzioni, firma di autorità incerta o cambio di mandato, consulta la [matrice](INTEGRATION.md). Un dato o un documento nuovo aggiorna il quadro con un record distinto. Per chi riceve un handoff, ricostruisci lo stato da fonti leggibili e confronta competenze e restrizioni prima di continuare.

Per ripetere gli esercizi dal repository usa `python protocols/p00/checks/validate_p00.py` su Windows oppure `python3 protocols/p00/checks/validate_p00.py` su macOS, con Python 3.10 o successivo. Le verifiche automatiche operano su registri fittizi e fonti documentali. Il giudizio di prodotto richiede lettura dei contenuti e riscontri nel progetto.
