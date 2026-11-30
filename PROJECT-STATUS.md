# Stato corrente del progetto

| Voce | Stato |
| --- | --- |
| Versione | 0.1.0 (Foundation) |
| WP-001 | Approvato in revisione documentale con osservazioni non bloccanti, come comunicato nel mandato di WP-002 del 27 novembre 2026. |
| WP-002 | Approvato tramite WP-002-R1. La prima consegna aveva ricevuto **CHANGES REQUESTED**. [Rapporto storico](reports/REPORT-002-MASTER-PROTOCOL.md) |
| WP-002-R1 | **APPROVATO** dal Project Owner dopo revisione indipendente, come comunicato nel mandato WP-003. [Rapporto della revisione correttiva](reports/REPORT-002-R1-MASTER-PROTOCOL-REVISION.md) |
| Baseline | Master Protocol **0.1.0, WP-002-R1**, Protocol Standard **0.1.0, WP-003-R1**, Lifecycle **0.1.0, WP-004**, Quality Gate System **0.1.0, WP-005**, Evidence & Traceability System **0.1.0, WP-006**, P00 e G-000 **0.1.0, WP-007/P00-R1**. Adozioni DEC-019, DEC-026, DEC-031, DEC-036, DEC-042 e DEC-047. [Registro delle decisioni](DECISIONS.md) |
| WP-003 | La revisione indipendente della prima consegna ha comunicato **CHANGES REQUESTED**. [Mandato originale](work-packages/WP-003-PROTOCOL-STANDARD.md) · [Rapporto storico](reports/REPORT-003-PROTOCOL-STANDARD.md) |
| WP-003-R1 | **APPROVATO** dal Project Owner dopo revisione indipendente con esito **REVIEW PASSED**. [Rapporto storico](reports/REPORT-003-R1-PROTOCOL-STANDARD-REFINEMENT.md) |
| WP-004 | **APPROVATO** dal Project Owner dopo revisione indipendente con esito **REVIEW PASSED**. [Mandato](work-packages/WP-004-LIFECYCLE-STATE-MACHINE.md) · [Rapporto storico](reports/REPORT-004-LIFECYCLE-STATE-MACHINE.md) |
| WP-005 | **APPROVATO** dal Project Owner dopo revisione indipendente con esito **REVIEW PASSED**. [Mandato](work-packages/WP-005-QUALITY-GATE-SYSTEM.md) · [Rapporto storico](reports/REPORT-005-QUALITY-GATE-SYSTEM.md) |
| WP-006 | **APPROVATO** dal Project Owner dopo revisione indipendente con esito **REVIEW PASSED**. [Mandato](work-packages/WP-006-EVIDENCE-TRACEABILITY-SYSTEM.md) · [Rapporto](reports/REPORT-006-EVIDENCE-TRACEABILITY-SYSTEM.md) |
| WP-007 | **APPROVATO** dopo **REVIEW PASSED** indipendente. P00 e G-000 0.1.0, revisione WP-007/P00-R1, adottati in DEC-047. [Rapporto](reports/REPORT-007-PRODUCT-INITIATION.md) |
| WP-008 | **APPROVATO** dal Project Owner dopo revisione indipendente con esito **REVIEW PASSED**. DEC-054 identifica il candidato revisionato. [Mandato](work-packages/WP-008-FOUNDATION-VALIDATION.md) · [Rapporto](reports/REPORT-008-FOUNDATION-VALIDATION.md) |
| Foundation | **APPROVATA** per la release `v0.1.0`. DEC-054 autorizza la distribuzione su `geeksbro/Sdp` privato dopo le verifiche di rilascio. |
| Foundation pubblicata | **RELEASED** su GitHub, tag `v0.1.0`, commit `0373072a1fe3a911189e23bff93e6a60da3add40`. [Release ufficiale](https://github.com/geeksbro/Sdp/releases/tag/v0.1.0) |
| WP-009 | **APPROVATO** dal Project Owner dopo **REVIEW PASSED** indipendente. DEC-060 adotta l’architettura comune nella baseline locale di sviluppo. [Rapporto](reports/REPORT-009-PRODUCT-CONTEXT-ARCHITECTURE.md) · [Decisioni](DECISIONS.md) |
| WP-010 | **APPROVATO** dopo **REVIEW PASSED** indipendente. P01, standard PRD e G-001 adottati da DEC-066 per la baseline di sviluppo. [Rapporto](reports/REPORT-010-REQUIREMENTS-ENGINEERING.md) |
| WP-011 | **APPROVATO** dopo **REVIEW PASSED** indipendente. P02, standard Flow e DS e G-002 adottati in DEC-071 per la baseline di sviluppo. [Rapporto](reports/REPORT-011-EXPERIENCE-DESIGN.md) |
| WP-012 | **APPROVATO** dopo **REVIEW PASSED** indipendente. P03, standard TRD/Data e G-003 adottati in DEC-076 nello sviluppo. [Rapporto](reports/REPORT-012-TECHNICAL-ARCHITECTURE.md) |
| WP-013 | **READY FOR REVIEW** sul branch locale `development/v0.2.0`. P04, Implementation Plan Standard e G-004 sono candidati. [Mandato](work-packages/WP-013-IMPLEMENTATION-PLANNING.md) · [Rapporto](reports/REPORT-013-IMPLEMENTATION-PLANNING.md) |
| Confine del mandato | DEC-076 autorizza WP-013. WP-014, implementazione di prodotto e pubblicazione richiedono i propri mandati. |

## Disponibile

- Repository Git locale e fondazioni documentali. [Rapporto WP-001](reports/REPORT-001-REPOSITORY-INITIALIZATION.md)
- Testo normativo adottato. Il file conserva l’intestazione storica della consegna R1. DEC-019 registra l’adozione della versione identificata dal commit e dal blob. [Master Protocol](MASTER-PROTOCOL.md) · [Registro delle decisioni](DECISIONS.md)
- Standard strutturale adottato per i protocolli subordinati secondo DEC-026. Il file conserva l’intestazione della consegna sottoposta a revisione. [Standard](protocols/PROTOCOL-STANDARD.md) · [Template](protocols/PROTOCOL-TEMPLATE.md) · [Istruzioni e checklist](protocols/COMPILAZIONE-E-VALIDAZIONE.md)
- Lifecycle adottato secondo DEC-031. L’intestazione del file identifica la consegna sottoposta a revisione. [Lifecycle](lifecycle/LIFECYCLE.md)
- Quality Gate System adottato in DEC-036. L’intestazione del documento identifica la consegna sottoposta a revisione. [Quality Gate System](quality/QUALITY-GATE-SYSTEM.md)
- Evidence & Traceability System **0.1.0, testo WP-006**, adottato in DEC-042. L’intestazione identifica il testo sottoposto a revisione. [Evidence & Traceability System](evidence/EVIDENCE-TRACEABILITY-SYSTEM.md)
- P00 e G-000 adottati secondo DEC-047. [Protocollo](protocols/P00-product-initiation.md) · [Gate](protocols/p00/G0-CONCEPT-REVIEW.md)
- [Suite unificata e istruzioni](docs/VALIDAZIONE.md) · [Quick Start](docs/QUICK-START.md) · [Manifest](release/MANIFEST.json)

## Distribuzione

Il tag `v0.1.0` identifica il commit definitivo dopo la validazione GitHub Actions. L’atto e i limiti di destinazione sono registrati in DEC-053 e DEC-054. [Repository GitHub](https://github.com/geeksbro/Sdp) · [Note v0.1.0](release/NOTES-v0.1.0.md)

## Sviluppo v0.2.0

La Product Context Architecture è adottata in DEC-060. P01, P02 e P03 con standard e gate sono adottati in DEC-066, DEC-071 e DEC-076. P04, Implementation Plan Standard e G-004 sono disponibili per il giudizio indipendente. [Roadmap v0.2.0](docs/ROADMAP-v0.2.0.md) · [Architettura comune](artifacts/README.md) · [Validazione WP-013](docs/VALIDAZIONE-WP-013.md)
