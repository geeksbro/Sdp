# Audit di sicurezza e pubblicabilità

**Esito sulla pubblicazione** BLOCCATA. Il rilievo riguarda la storia Git. Nessun valore identificativo è riportato nel dossier. [Registro anomalie](WP-008-ANOMALIE.md)

## Metodo e osservazioni

`python tools/audit_history.py` esamina lo snapshot locale e la storia raggiungibile dalle ref, da HEAD e dai reflog disponibili. Confronta nomi, blob unici, tipi, messaggi, tag e metadati d’autore. L’opzione `--self-test` verifica su input sintetici firme di token, assegnazioni, contatti e percorsi. Il riscontro iniziale è legato alla base di adozione locale di WP-008. Nel clone finale si ripete l’audit per verificare l’eventuale aggiunta di nuovi rilievi.

| Controllo | Osservazione |
| --- | --- |
| Metadati Git | Identificato un contatto d’autore o committer non pseudonimizzato. Nella ricognizione alla base di adozione compare in 18 commit su 19 contando anche il reflog. La storia raggiungibile da HEAD contiene lo stesso rilievo |
| Percorsi | Otto file correnti riportano locazioni storiche del workspace, nove nomi ricorrono contando i blob storici. L’ispezione li ha ricondotti a vecchi ambienti di prova. Gli script correnti non li utilizzano |
| Credenziali e segreti | Nessun riscontro delle firme usate per chiavi private, token, password assegnate, URL autenticati e percorsi di profilo personale. Nessun file con nomi di configurazione sensibile o log è stato individuato nel materiale tracciato |
| Materiali distribuiti | Fonte, report, template, dati sintetici e configurazione di convalida. Gli ZIP storici sono locali ed esclusi. La storia non mostra binari distribuiti nel perimetro ispezionato |
| Fonti e diritti | Ispezionati inventario e riferimenti. Le dipendenze del programma appartengono alla libreria standard. I riferimenti esterni nelle guide sono collegamenti. Nessuna licenza è stata assegnata durante WP-008 |

L’audit automatico non attribuisce lo stato pubblico o privato di un contatto e non riconosce tutti i possibili segreti. Il riesame ha considerato gli esempi dichiaratamente sintetici, i documenti e i percorsi dei rapporti storici. Il blocco deriva dall’assenza di una base che consenta di trasferire il dato identificativo. .gitignore previene alcune nuove inclusioni e non modifica gli oggetti Git esistenti.

## Condizioni di risoluzione

1. Il Project Owner accerta provenienza, titolarità e possibilità di distribuzione dell’identità storica senza copiarla in comunicazioni o note. Se il dato va protetto, il trasferimento della storia corrente resta bloccato.
2. Se occorre sanitizzare, serve un mandato separato. Alternative da deliberare sono una copia di pubblicazione con storia sanificata oppure una nuova storia di distribuzione redatta, con la storia originale conservata separatamente in custodia. Qualsiasi cambio di commit compromette i riferimenti di adozione se manca una mappatura verificabile tra blob e atti originali. Verificare anche i rapporti con locazioni storiche e mantenerne la traccia autorizzata.
3. Prima del trasferimento ripetere audit e suite sul candidato effettivo. Documentare esito, evidenze, licenza, destinazione, visibilità, ruoli e decisione competente. Se emergesse un segreto attivo, la priorità sarebbe revocarlo o ruotarlo. [Gestione GitHub delle informazioni sensibili](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

Il repository privato è la proposta iniziale. Per la licenza il Project Owner può mantenere l’uso riservato con diritti gestiti esplicitamente, scegliere in futuro una licenza permissiva o adottare condizioni più restrittive compatibili con gli obiettivi. La scelta dipende dai diritti disponibili e da chi dovrà usare o ridistribuire il materiale. [Licenze su GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
