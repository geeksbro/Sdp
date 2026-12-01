# Portabilità del candidato

Ambiente osservato: Windows, Python 3.10.20 e 3.14.6. I validatori richiedono la libreria standard; un clone con storia richiede anche Git. I comandi sono relativi alla copia verificata. Non occorre l’installazione di SDP come pacchetto Python. I casi non dipendono da disponibilità di rete, account, dati di prodotto o toolchain del prodotto.

| Verifica | Prova e limite |
| --- | --- |
| Python 3.10 e 3.14 | Esecuzione reale su Windows e controllo statico di sintassi 3.10 e import di libreria standard. [Suite](../../docs/VALIDAZIONE-v0.2.0-CANDIDATO.md) · [Regressione](WP-014-REGRESSIONE.md) |
| Percorsi, Unicode, UTF-8 e LF | Clone storico in directory temporanea con spazio e accento, digest su byte. Il manifest verifica nomi NFC, nomi riservati, collisioni casefold, path relativi, UTF-8 e LF esplicito, incluse estrazione e working tree. |
| Maiuscole e collegamenti | Lookup sul nome esatto a prescindere dal file system, digest e fingerprint delle fonti. Le ancore sono confrontate sugli heading locali. I link web di avvio sono indicazioni esterne, non prerequisiti dei validatori. |
| Archivio ZIP | Controllo di commento, file, CRC e digest con confronto all’albero Git. Suite sui documenti estratti. Le attività che richiedono storia risultano NON_ESEGUITO, con aggregato Foundation PARZIALE. |
| Clone e rete | Clone locale pulito e non shallow, lavoro da altra directory con file valutati dalla radice. Il clone usato per la prova ha soltanto origine locale; i processi storici clonano dalla copia verificata. |
| Piattaforme non accessibili | Nessun runner nativo Ubuntu, WSL o Mac disponibile in sessione. Le prove locali attestano Windows e proprietà statiche dei file. |

## Matrice GitHub Actions

| Runner | Python 3.10 | Python 3.14 |
| --- | --- | --- |
| Windows | Configurato, esecuzione remota pendente | Configurato, esecuzione remota pendente |
| Ubuntu | Configurato, esecuzione remota pendente | Configurato, esecuzione remota pendente |
| macOS | Configurato, esecuzione remota pendente | Configurato, esecuzione remota pendente |

La [configurazione](../../.github/workflows/sdp-v020.yml) usa checkout completo, azioni fissate, credenziali checkout non persistite e permesso di lettura. Il workflow è manuale e non è stato eseguito. Un futuro accesso da GitHub e la [verifica sul MacBook](../../docs/MACBOOK.md) hanno riscontri propri. La Foundation pubblicata ha [storia di portabilità separata](WP-008-PORTABILITA.md).
