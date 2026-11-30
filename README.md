# Software Development Protocol

**SDP v0.1.0 Foundation** è un insieme di regole e registri per governare il lavoro di sviluppo software con persone e agenti AI. Collega mandati, versioni, prove e decisioni. Il primo protocollo operativo adottato è **P00 — Product Initiation**, dall’idea a una visione documentata e a un giudizio umano.

## Inizia qui

- [Quick Start Foundation](docs/QUICK-START.md) · [Installazione e uso su MacBook](docs/MACBOOK.md)
- [Integrazione in un progetto con Codex o Claude](docs/INTEGRAZIONE.md) · [Controlli locali](docs/VALIDAZIONE.md)
- [Protocollo P00](protocols/P00-product-initiation.md) · [G-000 Concept Review](protocols/p00/G0-CONCEPT-REVIEW.md) · [Template ed esempi](protocols/p00/INDEX.md)

Per verificare una copia locale usa Python 3.10+ dalla radice, senza pacchetti esterni.

```text
Windows  python tools/validate_foundation.py
macOS    python3 tools/validate_foundation.py
```

## Baseline adottata

- [Master Protocol](MASTER-PROTOCOL.md)
- [Protocol Standard adottato](protocols/PROTOCOL-STANDARD.md) e [Template](protocols/PROTOCOL-TEMPLATE.md)
- [Istruzioni di compilazione e validazione](protocols/COMPILAZIONE-E-VALIDAZIONE.md)
- [Lifecycle & State Machine adottato](lifecycle/LIFECYCLE.md)
- [Quality Gate System adottato](quality/QUALITY-GATE-SYSTEM.md)
- [Evidence & Traceability System adottato](evidence/EVIDENCE-TRACEABILITY-SYSTEM.md)
- [P00 e G-000 adottati in DEC-047](DECISIONS.md). I testi mantengono le intestazioni storiche della revisione WP-007/P00-R1

L’adozione in un progetto richiede un proprio atto del Project Owner e ogni attività operativa ha il suo mandato. P00 conclude la definizione della visione. Architettura, implementazione e rilascio sono fuori dal perimetro del protocollo e i relativi protocolli restano da progettare. [Roadmap e limiti](docs/ROADMAP.md)

## Stato e consegna

[Stato del progetto](PROJECT-STATUS.md) · [Mandati](work-packages/README.md) · [Modifiche](CHANGELOG.md) · [Istruzioni per agenti](AGENTS.md) · [Manifest](release/MANIFEST.json) · [Note v0.1.0](release/NOTES-v0.1.0.md)

WP-008 ha superato la revisione indipendente e la Foundation è stata approvata. DEC-054 autorizza la distribuzione `v0.1.0` nel repository privato `geeksbro/Sdp` alle condizioni di DEC-053. Tutti i diritti sono riservati. [Rapporto WP-008](reports/REPORT-008-FOUNDATION-VALIDATION.md)

## Sviluppo v0.2.0

Sul branch `development/v0.2.0`, DEC-060 adotta l’architettura comune. DEC-066, DEC-071 e DEC-076 adottano P01, P02 e P03 con i rispettivi standard e gate. WP-013 consegna per revisione P04, Implementation Plan Standard e G-004. [Roadmap](docs/ROADMAP-v0.2.0.md) · [P01](protocols/P01-requirements-engineering.md) · [P02](protocols/P02-experience-design.md) · [P03](protocols/P03-technical-architecture.md) · [P04](protocols/P04-implementation-planning.md) · [Validazione WP-013](docs/VALIDAZIONE-WP-013.md)
