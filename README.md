# Software Development Protocol

**SDP v0.2.0 — Product & Engineering Definition** accompagna persone e agenti AI dall’idea iniziale a una Vision adottata, alla definizione di prodotto e a un piano di implementazione verificato. Il percorso usa mandati, versioni, prove, giudizi e decisioni. La v0.2.0 copre la definizione e la pianificazione; l'esecuzione di un prodotto, il suo collaudo e la distribuzione richiedono processi e autorizzazioni propri.

## Inizia qui

- [Quick Start](docs/QUICK-START.md) · [Integrazione](docs/INTEGRAZIONE.md) · [Codex e Claude](docs/AGENTI.md) · [MacBook](docs/MACBOOK.md)
- [Protocolli e gate](docs/PROTOCOLLI-v0.2.0.md) · [Matrice dei sei artefatti](docs/ARTEFATTI-v0.2.0.md) · [Caso filtri](reports/evidence/wp014/FILTRI-DEFINIZIONE.md)
- [Validazione](docs/VALIDAZIONE-v0.2.0-CANDIDATO.md) · [Manifest v0.2.0](release/MANIFEST-v0.2.0.json) · [Note v0.2.0](release/NOTES-v0.2.0.md)

Con Python 3.10+ e la libreria standard, da un clone con cronologia esegui `python tools/validate_v020.py --require-git --json` oppure `python3` su macOS e Linux. Le verifiche da ZIP dichiarano le sezioni che richiedono Git.

## Baseline e stato

Le regole Foundation adottate riguardano [autorità](MASTER-PROTOCOL.md), [standard](protocols/PROTOCOL-STANDARD.md), [lifecycle](lifecycle/LIFECYCLE.md), [qualità](quality/QUALITY-GATE-SYSTEM.md), [evidenze](evidence/EVIDENCE-TRACEABILITY-SYSTEM.md), P00 e G-000. La baseline di sviluppo adotta Product Context e P01–P04 con standard e gate in DEC-060, DEC-066, DEC-071, DEC-076 e DEC-081. [Decisioni](DECISIONS.md) · [Stato](PROJECT-STATUS.md) · [Mandati](work-packages/README.md) · [Changelog](CHANGELOG.md)

DEC-086 approva la v0.2.0 dopo la revisione indipendente di WP-014. La [release ufficiale v0.2.0](https://github.com/geeksbro/Sdp/releases/tag/v0.2.0) nel repository privato registra il tag, il commit validato e gli esiti della CI. [SDP v0.1.0 Foundation](release/NOTES-v0.1.0.md) mantiene il proprio tag e la propria release. Il Project Owner del progetto che usa SDP adotta una baseline identificata e autorizza i lavori nel proprio registro. Tutti i diritti sono riservati.
