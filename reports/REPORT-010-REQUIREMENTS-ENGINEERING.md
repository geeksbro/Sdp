# REPORT-010 — Requirements Engineering

**Esito della consegna** READY FOR REVIEW. **Candidate edition** P01 e G-001 0.1.0, WP-010/P01-R1. **Branch** `development/v0.2.0`. Il mandato DEC-060 riguarda il WP-010. L’efficacia normativa di P01, dello standard PRD e di G-001 attende revisione indipendente e atto del Project Owner.

## Stato iniziale

Working tree pulita sul commit WP-009 `953ec9645b2a9bcfb042c6acfc41bae62a4dada6`. Adozione registrata in DEC-060. L’albero `artifacts/` della consegna ha identità `e783ef98a2264b94d825242ce947a7fba7be08da`. Il pacchetto revisionato, 135 file con CRC coerenti, ha SHA-256 `6958c8225c345033459d68c310b8cf1e49c727223f66877bf5d6a5c8e977498a`. Il commento del pacchetto identifica il commit. La Foundation pubblicata al tag `v0.1.0` risolve a `0373072a1fe3a911189e23bff93e6a60da3add40`. Prima delle modifiche, validatore storico WP-009 e sua modalità Foundation sono stati eseguiti con esito 0 su Windows, Python 3.14.6. WP-009 ha riprodotto 28 scenari. Il suo inventario riconosceva 134 digest e 782 collegamenti interni, di cui 141 ad ancore. [Mandato](../work-packages/WP-010-REQUIREMENTS-ENGINEERING.md) · [Decisioni](../DECISIONS.md)

## Decisioni e alternative

| Decisione | Scelta adottata nella proposta | Alternativa valutata ed effetto |
| --- | --- | --- |
| DEC-061 | G-001 ordinario sul documento, revisione e approvazione separate. Nessuna deroga locale per il passaggio | Un gate medio ponderato o sostitutivo del giudizio umano potrebbe occultare un conflitto certo. Richiedere oggi prove software sposterebbe il gate fuori dal perimetro di definizione |
| DEC-062 | Riutilizzo del profilo WP-009 e delle relazioni ETS. Criteri di prodotto in PRD e fonti di Vision richiamate | Uno schema con ID di prodotto separati o copie della Vision aumenterebbe ambiguità e necessità di sincronizzazione. La struttura Markdown resta modificabile con revisioni tracciate |
| DEC-063 | Registro sviluppo per identità e wrapper compatibile WP-009 | Allentare il controllo storico avrebbe ridotto la riproducibilità e la copertura delle collisioni. Scelta tecnica reversibile, con promozione subordinata ad atto |
| DEC-064 | Configurazione locale della suite storica e normalizzazione per i nuovi controlli | Correggere direttamente il runner Foundation avrebbe cambiato la fonte pubblicata. Lo strato locale è reversibile e non richiede dipendenze nuove |
| DEC-065 | Tracciamento separato per piano di prodotto e prova documentale. RM-009-01 conservata | Marcare un piano come già eseguito introdurrebbe una pretesa priva di riscontro. Deroghe ai giudizi individuali richiederebbero nuova direzione normativa e mandato |

## Consegna e criteri di mandato

| Criterio | Riscontro della consegna |
| --- | --- |
| CA-01 Protocollo, ingresso e procedura | [P01](../protocols/P01-requirements-engineering.md) con dodici sezioni PS, otto clausole locali, input e output, percorsi, ruoli, impedimenti e condizioni. [Riscontro PS V01–V16](evidence/WP-010-CONFORMITA.md) |
| CA-02 Modello e PRD | [Standard](../artifacts/prd/STANDARD.md), [template](../artifacts/prd/TEMPLATE.md), [modello e glossario](../artifacts/prd/MODELLO.md), [guida e priorità](../protocols/p01/GUIDA.md) |
| CA-03 G-001 e Lifecycle | [Definizione](../protocols/p01/G001-REQUIREMENTS-REVIEW.md), [template di definizione](../protocols/p01/TEMPLATE-DEFINIZIONE-G001.md), [registro di esecuzione](../protocols/p01/TEMPLATE-GR.md) e [proiezione LC](../protocols/p01/INTEGRAZIONE.md) |
| CA-04 ETS, impatti e interfacce | [Matrice normativa e relazioni](../protocols/p01/INTEGRAZIONE.md), casi A/B, tracce di modifica, REQ e CA versionati. Le interfacce definiscono dati di rinvio e criticità da riportare alla fonte, nei limiti WP-009 |
| CA-05 Utilizzo individuale | [Limiti di indipendenza](../protocols/p01/GUIDA.md#indipendenza-e-uso-individuale) e scenari S29, S32–S35. RM-009-01 resta tracciata |
| CA-06 Esempi, scenari e osservazioni | [Turni](../artifacts/prd/examples/CASO-A-TURNI.md), [ritiri](../artifacts/prd/examples/CASO-B-RITIRI.md), [38 scenari](evidence/WP-010-SCENARI.md) e [registro osservato](evidence/WP-010-ESITI.json) |
| CA-07 Regressioni e consegna | [Metodi di validazione](../docs/VALIDAZIONE-WP-010.md), [inventario](../development/MANIFEST-WP-010.json), mutazioni, storico e pacchetto locale `SDP-0.2.0-WP-010-review.zip` |

## Riscontri e osservazioni

- P01. Dodici sezioni, otto clausole, 17 controlli G-001, 22 transizioni LC confrontate con il catalogo. Tutti i 38 scenari riproducono il registro. Caso A chiude E6 positivo, G-001 AG07 con 17 controlli sostenuti. Caso B registra AG02 e chiude E6 annullato dopo atto simulato. Un controllo negativo, uno dubbio, uno escluso e 14 sostenuti.
- OBS-017. Il profilo compatibile esercita 28 scenari WP-009 originali, quattro definizioni operative valide e le sei prenotazioni restanti. Verifica con digest 19 file storici protetti. Le mutazioni di P02 riservato, G-001 duplicato, P99 estraneo e promozione senza base vengono intercettate. Il validatore e l’inventario WP-009 conservano la configurazione storica.
- OBS-018. Il controllo in copia temporanea include M11 nelle configurazioni con e senza colore. Un traceback forzato viene confrontato dopo rimozione ANSI. Il wrapper Foundation si comporta allo stesso modo indipendentemente dalle impostazioni iniziali del processo chiamante.
- OBS-019. Le cinque verifiche di prodotto del caso A conservano metodo, criterio e prova attesa, con stato PLANNED. Rimangono distinte dagli esiti documentali validi. S36 raggiunge E6 con l’intera sequenza, S16 intercetta l’attribuzione impropria di un PASS a un piano. La conclusione documentale non contiene una pretesa di prodotto soddisfatto.
- Regressione. Suite Foundation con 12 gruppi PASS nel clone con storia e 11 nell’estrazione ZIP, dove il gruppo Storia Git è dichiarato NON_ESEGUITO. Inventario WP-010 di 155 digest e 891 riferimenti interni, di cui 144 ad ancore. Eseguite anche le modalità storiche dal commit WP-009 e dal tag Foundation. Le 7 identità adottate Foundation e l’albero storico WP-009 sono stati confrontati con Git.
- Mutazioni. Rilevati 14 difetti isolati di WP-010 in 15 esecuzioni negative, comprese le due configurazioni di M11. Il traceback Python forzato ha emesso realmente sequenze ANSI. Sono stati riprodotti anche i 15 difetti isolati della suite P00. [Riscontri di verifica](evidence/WP-010-CONFORMITA.md)

## Limiti, rischi residui e andamento

Le verifiche del candidato sono state eseguite con Python 3.14.6 su Windows. La suite verifica la sintassi 3.10 e l’uso della libreria standard. Le versioni di Python e le piattaforme senza esecuzione propria rimangono da verificare. I casi di turni e ritiri sono simulazioni documentali, senza prove su dispositivo, utenti reali, vettore o servizi. L’efficacia degli atti reali, la qualità semantica dei futuri requisiti, i vincoli esterni e la possibilità di collaudare il software richiedono riscontri propri. RM-009-01 resta il rischio di indisponibilità di un Approver indipendente quando l’unica persona disponibile è coinvolta materialmente nel giudizio. Le riserve di futuro design e la pubblicazione dipendono dai rispettivi mandati.

Sui sei WP pianificati per v0.2.0, consegnati per revisione 2/6 (33,3%), revisione indipendente conclusa 1/6 (16,7%), approvati 1/6 (16,7%). Foundation v0.1.0 approvata 8/8 e pubblicata. Il pacchetto di WP-010 è una consegna locale per revisione. Commit del candidato nel commento dello ZIP, digest comunicato alla consegna.
