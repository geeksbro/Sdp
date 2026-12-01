# Validare SDP v0.2.0

Dalla radice del clone, selezionato il tag ufficiale per riprodurre una release, con Python 3.10+ e libreria standard. Su macOS/Linux usa `python3` se necessario. Per le verifiche di storia locale serve Git e un clone completo. Non occorre accedere alla rete dopo aver ottenuto i file Git.

```text
python tools/validate_v020.py --require-git --json
python tools/validate_v020.py --section integrated --section foundation
python tools/validate_v020.py --section regressions
python tools/validate_v020.py --section historical --historical-wp WP-013 --require-git
```

| Sezione | Metodo e copertura |
| --- | --- |
| `integrated` | Dati WP-014, matrice QG/LC, proiezione ETS, flussi E2E, osservazioni, 40 avversariali, caso filtri e handoff. |
| `foundation` | Runner parametrico e manifest v0.2.0, identità, adozioni, inventario, link con spelling esatto, sintassi/libreria standard e harness LC/QG/ETS/P00. |
| `regressions` | Ripete procedure WP-009–013 sugli esempi invariati e i digest storici applicabili dalla copia corrente. |
| `historical` | Tag esatto, cloni locali e checkout originali, manifest dei WP precedenti, regressioni dei 387 scenari e mutazioni con i programmi storici. Ripetendo `--historical-wp` selezioni una parte. |
| `security` | Audit mirato sulla storia locale e snapshot, applica DEC-053 soltanto per la destinazione autorizzata. La visibilità del remoto è una verifica separata in sola lettura. |

Default tutte le sezioni, selezionabili ripetendo `--section`. In un archivio estratto usa la modalità di default senza `--require-git`: storia, mutazioni dei WP storici e audit della storia risultano NON_ESEGUITO, mentre i modelli, gli esiti e i digest restano esercitabili. `--require-git` rende l'assenza di clone completo un errore 2. Uscita 1 per controlli falliti, 0 per il profilo eseguito senza FAIL. Le voci saltate e gli indeterminati rimangono nel report. Per la sola release stabile usa la [guida Foundation](VALIDAZIONE.md) dal tag corretto.

Il [manifest candidato](../release/MANIFEST-v0.2.0.json) dichiara lo scope della v0.2.0 in `development`. Il campo `release` conserva il valore Foundation richiesto dal runner storico riusato. SHA-256 copre i file tracciati senza il digest autoreferenziale del manifest. Gli atti e blob delle adozioni restano verifiche distinte. Scarica o copia il pacchetto esatto e confrontalo con il digest della consegna. Per confrontare i file usa un’estrazione in una directory vuota.

Il workflow della v0.2.0 è manuale e richiede storia completa. La disponibilità di `workflow_dispatch` richiede che il file risulti sul ramo predefinito. Per verificare la CI, confronta l’HEAD della run e i sei job con il commit del tag riportato nelle [note ufficiali](https://github.com/geeksbro/Sdp/releases/tag/v0.2.0). Usa il workflow Foundation sul tag v0.1.0. [Portabilità e matrice](../reports/evidence/WP-014-PORTABILITA.md) · [Sintassi GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

La suite offre prove locali sui modelli, i documenti e i casi fittizi. DEC-086 registra l’approvazione dopo revisione indipendente. La suite e la CI verificano il materiale del rilascio; le capacità di un prodotto reale richiedono riscontri propri. [Rapporto](../reports/REPORT-014-INTEGRATED-VALIDATION.md)
