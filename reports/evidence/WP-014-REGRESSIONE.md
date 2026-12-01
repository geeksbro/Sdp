# Regressione storica

I relativi checkout sono stati ricreati in due cloni locali usa e getta con cronologia, senza ricorrere al remoto. Sono state conservate le versioni dei validatori e delle fixture ai rispettivi commit. I risultati osservati sono nel [registro esportato](WP-014-REGRESSIONE-ESITI.json). La suite li ripete dal proprio punto di ingresso. Le due esecuzioni sono Windows con Python 3.10.20 e 3.14.6.

| Snapshot | Scenari storici concordi | Inventario con SHA-256 | Mutazioni distinte / esecuzioni |
| --- | ---: | ---: | ---: |
| v0.1.0 Foundation | 152 = LC 30 + QG 41 + ETS 39 + P00 42 | 112 | 15 / 15 P00 |
| WP-009 | 28 | 134 | — |
| WP-010 | 38 | 155 | 14 / 15 |
| WP-011 | 51 | 189 | 18 / 19 |
| WP-012 | 61 | 224 | 21 / 22 |
| WP-013 | 57 | 255 | 21 / 22 |
| Totale | **387** | — | **89 / 93** |

Oltre al totale, la Foundation ripete 3 percorsi integrati, 25 scenari avversariali e 5 giudizi di autorità. Le ripetizioni ANSI dei WP-010–013 sono incluse nel numero di esecuzioni, senza duplicare i difetti. I casi WP-009–013 confrontano gli esiti con il loro registro, e il runner parametrico verifica manifest storico e adozioni. Il tag Foundation e la sua identità Git sono accertati prima di creare il clone. [Commits, decisioni e artefatti](WP-014-BASELINE.md)

Nell’albero candidato il runner usa il manifest attuale, verifica le identità adottate e confronta i digest protetti. Per controllo circoscritto `regressions` riusa le funzioni WP-009–013 e le fixture archiviate anche da ZIP. Il profilo `historical` controlla inoltre gli oggetti Git e le mutazioni dai checkout esatti. Il candidato ha un’esecuzione distinta per i 40 scenari nuovi, i cinque percorsi, il caso filtri e OBS-020–022. [Guida della suite](../../docs/VALIDAZIONE-v0.2.0-CANDIDATO.md)

L’integrità di un manifesto non assicura il merito di un documento. Allinea i byte e il perimetro del controllo; l’audit semantico affronta le interfacce che possono divergere pur avendo riferimenti formalmente corretti.
