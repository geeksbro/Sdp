# Validazione di Implementation Planning

Con Python 3.10 o successivo e libreria standard, dalla radice eseguire le modalità seguenti. In un ambiente che espone `python3` usare quel nome.

```text
python tools/validate_wp013.py --json
python tools/validate_wp013.py --negative --json
python tools/validate_wp013.py --regressions --json
python tools/validate_development.py --manifest development/MANIFEST-WP-013.json --foundation --json
```

| Modalità | Copertura |
| --- | --- |
| WP-013 | PS, identificativi, G-004, LC, adozioni, due dossier, unità, contesti, grafo, copertura, DoR/DoD, prove, relazioni ETS, OBS-022 e scenari. Confronta il [registro osservato](../reports/evidence/WP-013-ESITI.json) |
| Mutazioni | Copia minima temporanea con controllo pulito e un difetto alla volta. Un difetto è rilevato con codice nonzero e diagnostica pertinente. L08 indebito è esercitato con colore abilitato e disattivato |
| Regressioni | Riusa le procedure storiche e confronta i registri WP-009/010/011/012. Accerta le fonti e usa il registro di identità corrente |
| Foundation | Riusa il runner parametrico di DEC-070 con inventario WP-013 e integrazione esistente sulla colorazione dei traceback. La suite pubblicata rimane invariata |

Il [manifest](../development/MANIFEST-WP-013.json) separa Foundation, adozioni di sviluppo e candidato. Il [registro identità](../development/IDENTITA-WP-013.json) indica P00–P03 e G-000–G-003 adottati, P04 e G-004 candidati. L’autorità rimane nel [registro decisioni](../DECISIONS.md). Il validatore P04 aggiunge il confronto dei casi WP-012 alla procedura storica di regressione e riusa il runner di sviluppo per inventario, adozioni e Foundation.

Riprodurre integralmente WP-012 dal commit `33cecd499abb18c3c6dd2f845ad346001614070c` con le [istruzioni di consegna](VALIDAZIONE-WP-012.md). WP-011 dal commit `2ba92517a9a638ce0ca57715bf7e3b1e70c022fd`, WP-010 dal commit `bd27e8f7eb042c34fa3ff625d14b8337f109a0a2` e WP-009 da `953ec9645b2a9bcfb042c6acfc41bae62a4dada6`. La Foundation è riproducibile da `v0.1.0`. L’estrazione ZIP verifica i byte e gli esiti locali. Per gli oggetti Git e i riscontri storici usare anche un clone con cronologia pertinente.

I controlli si limitano alla coerenza strutturale, ai fatti dei dossier e ai giudizi simulati. Qualità semantica, disponibilità empirica o effettiva autorità richiedono riscontri propri. [Scenari](../reports/evidence/WP-013-SCENARI.md) · [Conformità](../reports/evidence/WP-013-CONFORMITA.md)
