# Verifiche del branch di sviluppo

Queste istruzioni conservano la configurazione revisionata di WP-009. Per il candidato corrente sul branch seguire [Validazione WP-010](VALIDAZIONE-WP-010.md), che esercita i casi storici con il registro delle identità aggiornato.

Eseguire dalla radice con Python 3.10 o successivo, libreria standard. Su macOS e Linux usare `python3` se `python` non è disponibile.

```text
python tools/validate_wp009.py
python tools/validate_wp009.py --json
python tools/validate_wp009.py --foundation
```

Il primo comando esercita i casi concettuali. Il secondo restituisce il registro strutturato per confronto con i [riscontri](../reports/evidence/WP-009-ESITI.json). Il terzo esegue l’intera suite Foundation con l’[inventario del candidato](../development/MANIFEST-WP-009.json). Lo script carica la suite originaria e seleziona il solo nome dell’inventario. Gli algoritmi, i casi e i validatori Foundation restano quelli pubblicati. L’inventario di sviluppo mantiene `release` pari alla baseline Foundation per il controllo delle adozioni, con versione e perimetro di sviluppo distinti. Esclude il proprio digest ed include il manifest originale.

Il comando originale `python tools/validate_foundation.py` usa l’inventario della release stabile. Ripetilo da un checkout pulito di `v0.1.0`. In un archivio senza storia Git la suite distingue il controllo delle identità di contenuto dal controllo degli oggetti Git effettivamente risolti. [Istruzioni Foundation](VALIDAZIONE.md) · [Metodi WP-009](../reports/evidence/WP-009-SCENARI.md)

Per ricostruire a mano un caso, segui l’autorevolezza nel [catalogo](../artifacts/CATALOGO.md), poi le dipendenze e le prove del [caso A](../artifacts/examples/CASO-A-TURNI.md) o del [caso B](../artifacts/examples/CASO-B-RITIRI.md). Il giudizio sulle fonti e gli incarichi di un prodotto reale rimane distinto dal successo delle prove simulate.
