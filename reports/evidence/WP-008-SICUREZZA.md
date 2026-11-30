# Audit di sicurezza e pubblicabilità

**Esito.** AN-008-01 è chiuso per il solo candidato diretto a `geeksbro/Sdp` privato. Il mandato di pubblicazione resta da acquisire. [Registro anomalie](WP-008-ANOMALIE.md)

## Metodo e osservazioni

L’audit generale `python tools/audit_history.py` esamina lo snapshot locale, le ref, HEAD e i reflog disponibili. Confronta nomi, blob unici, tipi, messaggi, tag e metadati d’autore. L’opzione `--self-test` verifica su input sintetici firme di token, assegnazioni, contatti e percorsi. L’audit mirato `python tools/audit_history.py --private-repository geeksbro/Sdp` esamina HEAD e i suoi antenati da una cronologia completa e applica DEC-053 al sottoinsieme immutabile revisionato.

| Controllo | Osservazione |
| --- | --- |
| Metadati Git | Un contatto d’autore o committer non pseudonimizzato. L’audit generale lo rileva in 17 commit del clone pulito e in 18 commit nel repository locale includendo il reflog. L’audit mirato accerta 17 commit coperti e zero contatti fuori perimetro. Nessun valore esposto |
| Percorsi | Otto file correnti riportano locazioni storiche del workspace, nove nomi ricorrono contando i blob storici. L’ispezione li ha ricondotti a vecchi ambienti di prova. Gli script correnti non li utilizzano |
| Credenziali e segreti | Nessun riscontro delle firme usate per chiavi private, token, password assegnate, URL autenticati e percorsi di profilo personale. Nessun file con nomi di configurazione sensibile o log è stato individuato nel materiale tracciato |
| Materiali distribuiti | Fonte, report, template, dati sintetici e configurazione di convalida. Gli ZIP storici sono locali ed esclusi. La storia non mostra binari distribuiti nel perimetro ispezionato |
| Fonti e diritti | Ispezionati inventario e riferimenti. Le dipendenze del programma appartengono alla libreria standard. I riferimenti esterni nelle guide sono collegamenti. Nessuna licenza è stata assegnata durante WP-008 |

L’audit automatico valuta i riscontri osservabili dalle firme e dagli oggetti verificati. L’opzione mirata identifica la destinazione autorizzata ai fini del controllo locale. La visibilità corrente si accerta su GitHub. Il riesame ha considerato gli esempi sintetici, i documenti e i percorsi dei rapporti storici. L’audit generale continua a restituire 3 per il contatto storico. Il controllo mirato restituisce 0 per il candidato esaminato.

## RM-008-02 · Esito e condizioni di pubblicazione

1. Il Project Owner ha confermato l’inclusione del contatto storico nei commit già verificati per `geeksbro/Sdp` privato. Permessi e visibilità sono stati consultati in lettura e il repository risultava privato e senza branch. DEC-053 conserva il perimetro e l’audit lo applica ai soli commit raggiungibili dall’identità revisionata.
2. Un commit sintetico con contatto aggiunto dopo il perimetro approvato ha restituito 3 anche in modalità mirata. L’opzione con una destinazione diversa ha restituito 2. Per variazioni della visibilità, della destinazione o del materiale pertinente serve una nuova valutazione.
3. Prima del trasferimento ripetere audit e suite sul candidato effettivo e ricontrollare la visibilità. Verificare anche le ref e gli eventuali tag oggetto del mandato. Documentare esito, licenza, destinazione, visibilità, ruoli e decisione competente. Se emergesse un segreto attivo, la priorità sarebbe revocarlo o ruotarlo. [Gestione GitHub delle informazioni sensibili](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

Per la licenza il Project Owner può mantenere l’uso riservato con diritti gestiti esplicitamente, scegliere in futuro una licenza permissiva o adottare condizioni più restrittive compatibili con gli obiettivi. La scelta dipende dai diritti disponibili e da chi dovrà usare o ridistribuire il materiale. [Licenze su GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
