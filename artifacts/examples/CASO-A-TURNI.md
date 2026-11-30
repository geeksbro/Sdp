# Caso A · Turni personali su iOS

Esempio fittizio di applicazione personale. La persona vuole consultare i propri turni senza trasformare l’app in un sistema aziendale. Una frase di Vision e alcuni riferimenti esercitano WP-009, senza costituire un nuovo dossier P00 o documentazione completa. [Fixture strutturale](FIXTURES.json)

## Disposizione e fonti

Nella simulazione `contesto.md` è un contenitore unico con sette ancore distinte. La sezione Vision rappresenta un estratto attribuito alla versione originaria P00. Nel repository prodotto la sua adozione starebbe nel registro P00. Le versioni sono immutabili nella traccia. Identità, ancore e atti fittizi sono distinguibili indipendentemente dal file.

| Tipo e versione fittizia | Responsabilità esercitata |
| --- | --- |
| `turni-fixture::ART-001@1` Vision | Obiettivo concettuale 1. Consultare i propri turni in mobilità |
| `turni-fixture::ART-002@1` PRD | `REQ-001@1` apre il turno dalla lista e ne mostra il dettaglio entro la soglia d’esempio di 10 s in condizioni dichiarate, criterio `CA-01@1` |
| `turni-fixture::ART-003@1` Flow | `BEH-01` apre il turno. `BEH-02` gestisce il turno non più disponibile. `VIEW-01` è motivata dal primo comportamento |
| `turni-fixture::ART-004@1` DS | `CMP-01` rappresenta un riepilogo con variante errore. Le due occorrenze nel Flow condividono il componente. Il mockup può illustrarlo |
| `turni-fixture::ART-005@1` TRD | Decisione fittizia `DC-001` su lettura da memoria locale con budget dimostrativo di 8 s. I 10 s citati come obiettivo provengono dal PRD |
| `turni-fixture::ART-006@1` Data Architecture | `ENT-01` è il turno personale, con identificativo locale, conservazione pertinente e responsabilità del titolare turni. Sincronizzazione con altri ruoli fuori dal caso |
| `turni-fixture::ART-007@1` Plan | `UNIT-01` pianifica lettura, visualizzazione e verifica della risposta. Il piano rimanda a `REQ-001@1`, Flow e modello turni. Il titolo simulato riguarda definizione e consegna |

## Traccia e cambio

La Vision ha una fonte `SRC-001@1` riferita alla revisione e all’obiettivo. L01 raggiunge il requisito. L02 collega il criterio e L07 esercita la verifica `VFY-001`. L08 fissa la versione Flow. L09–L11 tengono distinti osservazione fittizia, verifica ed esito. Lo snapshot `SNAP-001` fissa premesse, prove e versioni prima di `DC-001` via L14/L15. Da `UNIT-01` si risale al requisito esatto e da quello alla Vision. Gli ID brevi sono locali al namespace. Il requisito attraversa due comportamenti ed entrambi usano lo stesso componente. L27 rappresenta dipendenze fra revisioni.

Se il DS cambia il contrasto del riepilogo, il controllo del componente e le viste pertinenti vengono rivalutati. Se cambia la risposta percepita, si esamina anche Flow. Un controllo sui tempi può essere riusato solo con prova di assenza d’impatto rispetto al riscontro originario. Se cambia la soglia PRD, serve il giudizio competente e si propaga il riesame agli artefatti dipendenti. Il vecchio snapshot resta consultabile. La lettura da un altro agente può partire da indice, baseline e soli riferimenti al turno selezionato.

Il caso riunisce file e componenti, mantenendo titolarità, condizioni e prova. Parametri di validità, gate di prodotto e atti dei ruoli sono dati fittizi.
