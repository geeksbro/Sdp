# Validazione di P01 e G-001

Eseguire dalla radice del candidato, usando Python 3.10 o successivo e la libreria standard. La configurazione locale ha usato `python` su Windows. Se l’ambiente espone l’interprete come `python3`, usare quel comando. I quattro controlli operano su file locali.

```text
python tools/validate_wp010.py --json
python tools/validate_wp010.py --wp009 --json
python tools/validate_wp010.py --foundation --json
python tools/validate_wp010.py --negative --json
```

| Modalità | Metodo e misura |
| --- | --- |
| P01 | Verifica struttura, identità, rami, riferimenti, revisioni, campi, copertura dei criteri, versioni, grafo ETS, G-001 e percorsi LC. Confronta il [registro osservato](../reports/evidence/WP-010-ESITI.json) con i casi ripetuti. |
| WP-009 | Riesegue le funzioni storiche dei 28 scenari e confronta l’output. Accerta i digest delle fonti e degli artefatti storici protetti. Sostituisce il presupposto storico «tutti P01–P04 riservati» con il [registro del candidato](../development/IDENTITA-WP-010.json). Da un clone con storia verifica l’albero esatto della consegna WP-009 adottata. |
| Foundation | Esegue il validatore pubblicato con l’[inventario WP-010](../development/MANIFEST-WP-010.json). Il manifest separa Foundation, adozione WP-009 e candidato WP-010. Il wrapper imposta PYTHON_COLORS=0 e NO_COLOR per i subprocessi della suite storica. |
| Mutazioni | Crea una copia temporanea minima, esegue una base pulita, introduce un solo difetto alla volta e verifica esito nonzero e diagnostica specifica. Forza entrambi i modi di colorazione e confronta il traceback del subprocesso dopo normalizzazione. Su un interprete che non emette ANSI aggiunge un controllo sintetico del normalizzatore e lo dichiara nell’output. |

Il candidato usa il registro solo per disponibilità e attribuzione delle identità normative di sviluppo. Non assegna ID di prodotto, non promuove definizioni a fonti adottate. DEC-047 e DEC-060 e i testi esatti rimangono le fonti delle decisioni. Le definizioni operative trovate fuori registro, duplicate o ancora riservate sono errori. Gli esempi storici P90, P91, G-901 e G-902 e l’indice P00 sono supporti riconosciuti per posizione esatta, con le loro identità fissate dall’inventario. [Mandato](../work-packages/WP-010-REQUIREMENTS-ENGINEERING.md)

Una copia esportata senza Git permette di verificare digest, riferimenti, strumenti e fixture. Per la storia e le adozioni occorre il clone con gli oggetti Git pertinenti. Per riprodurre gli strumenti originali senza adattamento, eseguire da checkout puliti separati il WP-009 a `953ec9645b2a9bcfb042c6acfc41bae62a4dada6` e la Foundation dal tag `v0.1.0`. [Istruzioni storiche WP-009](VALIDAZIONE-v0.2.0.md) · [Istruzioni Foundation](VALIDAZIONE.md)

Per ricostruire le decisioni documentali leggere i due PRD, i criteri e la sezione G-001, poi seguire gli ID nelle fixture. Un riscontro strutturale conferma la coerenza delle rappresentazioni. Qualità semantica, idoneità reale, efficacia degli atti e fattibilità tecnica richiedono osservazioni specifiche e persone competenti. [Scenari e limiti](../reports/evidence/WP-010-SCENARI.md)
