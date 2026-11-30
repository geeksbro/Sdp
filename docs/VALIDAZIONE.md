# Eseguire e interpretare la validazione

Dalla radice del clone usa Python 3.10+.

```text
Windows  python tools/validate_foundation.py
macOS    python3 tools/validate_foundation.py
```

I comandi non richiedono pacchetti Python esterni o credenziali. Il programma si può eseguire anche dall’archivio estratto. In quel caso i byte adottati e il manifest sono verificati, mentre il confronto con i commit richiede la storia Git. `--json` emette le stesse voci in un formato leggibile da programmi.

| Stato | Lettura |
| --- | --- |
| PASS | Riscontro riprodotto nel perimetro dichiarato |
| FAIL | Controllo fallito. La suite restituisce 1 |
| NON_ESEGUITO | Prerequisito assente o prova dipendente da un controllo fallito |
| INDETERMINATO | La prova non accerta il fatto richiesto, come identità o condizioni di una piattaforma non provata |

La suite restituisce 0 quando i controlli tecnici eseguiti passano, 1 su errori e 2 per invocazione o ambiente non supportato. Verifica manifest, link, ancore, sintassi, ID, adozioni, quattro validatori, mutazioni P00 e scenari WP-008. La suite non delibera sulla release. Le prove negative scrivono soltanto copie temporanee di lavoro.

Per l’audit generale esegui `python3 tools/audit_history.py` oppure il corrispondente comando `python` su Windows, da un clone con cronologia. Per il candidato destinato a `geeksbro/Sdp` privato usa `python3 tools/audit_history.py --private-repository geeksbro/Sdp`. L’opzione applica DEC-053 ai metadati storici approvati e verifica HEAD e i suoi antenati. L’uscita 3 indica un rilievo bloccante nel perimetro esaminato. Usa `--self-test` per la prova sintetica delle firme. Il programma produce categorie e conteggi senza valori identificativi. [Rapporto di sicurezza](../reports/evidence/WP-008-SICUREZZA.md)

La [matrice CI](../.github/workflows/foundation.yml) è configurata per avvio manuale su Windows, Ubuntu e macOS con Python 3.10 e 3.14. La disponibilità del file non costituisce una prova di esecuzione. I riferimenti delle azioni sono fissati ai commit delle rispettive versioni. [GitHub Actions per Python](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)
