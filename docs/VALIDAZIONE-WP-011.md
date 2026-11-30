# Validazione di Experience Design

Con Python 3.10 o successivo e libreria standard, dalla radice eseguire le modalità seguenti. In un ambiente che espone `python3` usare quel nome.

```text
python tools/validate_wp011.py --json
python tools/validate_wp011.py --negative --json
python tools/validate_development.py --manifest development/MANIFEST-WP-011.json --regressions --json
python tools/validate_development.py --manifest development/MANIFEST-WP-011.json --foundation --json
```

| Modalità | Copertura |
| --- | --- |
| WP-011 | PS, identificativi, G-002, proiezione LC, adozioni, due dossier, interazioni con rientri, compiti, superfici, componenti, token e alias, profili, grafo ETS e piani. Confronta gli esiti con il [registro osservato](../reports/evidence/WP-011-ESITI.json) |
| Mutazioni | Copia minima temporanea con un controllo pulito e un difetto alla volta. Conserva codice nonzero e diagnostica attesa. Per OBS-020 esercita con e senza colorazione |
| Regressioni | Riusa le funzioni storiche di WP-009 e WP-010, confronta i registri effettivi e preserva le fonti storiche. Sostituisce solamente la verifica delle identità con il registro corrente |
| Foundation | Seleziona l’inventario di sviluppo ed esegue la suite pubblicata senza modifiche, con un ambiente che neutralizza la colorazione dei traceback nei subprocessi |

Il [manifest](../development/MANIFEST-WP-011.json) separa l’adozione Foundation, quella di WP-009, le adozioni WP-010 e il candidato attuale. Il [registro identità](../development/IDENTITA-WP-011.json) indica P00/G-000 e P01/G-001 adottati, P02/G-002 candidati, P03/P04 e G-003/G-004 riservati. Gli atti restano nel [registro decisioni](../DECISIONS.md). Il validatore di sviluppo riceve il manifest per argomento, così una futura assegnazione può cambiare inventario e autorità senza duplicare il meccanismo. La suite Foundation e gli strumenti di WP-009/010 mantengono le proprie identità.

Riprodurre integralmente WP-010, incluse le mutazioni storiche, dalla sua revisione `bd27e8f7eb042c34fa3ff625d14b8337f109a0a2` con le [istruzioni di consegna](VALIDAZIONE-WP-010.md). WP-009 è riproducibile nel suo checkout `953ec9645b2a9bcfb042c6acfc41bae62a4dada6`. La Foundation è riproducibile da `v0.1.0`. L’estrazione ZIP verifica i byte e gli esiti locali. Per gli oggetti di storia e di adozione usare anche un clone con cronologia pertinente.

Il controllo rileva difetti della descrizione e coerenza di esiti documentali dichiarati. Le prove su utenti, prototipi, accessibilità effettiva, resa, dispositivi e prestazioni richiedono oggetti e metodi propri. [Scenari](../reports/evidence/WP-011-SCENARI.md) · [Conformità](../reports/evidence/WP-011-CONFORMITA.md)
