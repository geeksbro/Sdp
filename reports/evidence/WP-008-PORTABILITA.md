# Validazione di portabilità

| Aspetto | Metodo | Classificazione |
| --- | --- | --- |
| Ambiente locale | Windows, Python 3.14.6, Git 2.55.0.windows.3. Prova da repository, clone locale pulito e ZIP estratto | Esecuzione Windows |
| Python 3.10+ | Compilazione sintattica con grammatica 3.10 e ispezione degli import contro la libreria standard | Prova statica. Esecuzione locale su Python 3.14.6 |
| Percorsi e codifica | Percorsi POSIX nel manifest, risoluzione con pathlib, nomi portabili e case non ambiguo, testo LF e UTF-8. I reperti storici con percorsi macchina sono distinti dagli script | Prova automatizzata e lettura dei precedenti |
| Markdown | Collegamenti interni e ancore risolti sulla grafia esatta. Le URL esterne delle guide sono fonti informative | Prova automatizzata sui link interni |
| Installazione | Python senza dipendenze esterne, Git per clone e storia, GitHub CLI opzionale per l’accesso. Xcode riguarda i progetti Apple | Requisiti documentati |
| macOS e Ubuntu | Runner definiti nella matrice GitHub Actions e guida Mac. Nessun host macOS o Ubuntu disponibile nella sessione | Non eseguiti |
| GitHub Actions | Workflow di avvio manuale con Windows, Ubuntu e macOS, Python 3.10 e 3.14. Azioni fissate ai commit delle versioni | Configurato. Nessun run remoto |

[Guida MacBook](../../docs/MACBOOK.md) · [Suite](../../docs/VALIDAZIONE.md) · [Workflow](../../.github/workflows/foundation.yml)

La portabilità progettata riguarda codice e documenti. Il riscontro sulla macchina del Project Owner richiede una prova da clone privato quando il mandato di pubblicazione sarà efficace.
