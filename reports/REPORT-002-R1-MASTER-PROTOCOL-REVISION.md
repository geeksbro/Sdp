# REPORT-002-R1 — Master Protocol Revision

**SDP 0.1.0 (Foundation)** · 29 novembre 2026 · **READY FOR REVIEW**

## Stato iniziale e perimetro

All’avvio della consegna corrente `git rev-parse --show-toplevel` indicava `D:/Brain/04-Experiments/ex`. Il ramo `main` aveva working tree pulita, zero remote e HEAD `319266d44c6ba69899d33337035c29471f6e4642`. Erano presenti 12 documenti tracciati e due archivi locali esclusi dall’indice. Era già disponibile un candidato R1, con 16 scenari di verifica registrati nella prima consegna e in attesa di revisione. Il suo rapporto resta nel commit iniziale citato.

Il riferimento originale del WP-002 è `2244b3c7788da35166a9c3a7e7c88bea3c3605d1`. Il Reviewer della prima consegna aveva registrato **CHANGES REQUESTED** su OBS-010–OBS-013. Il mandato corrente completa R1 a partire dal candidato esistente. Il [rapporto storico WP-002](REPORT-002-MASTER-PROTOCOL.md) e lo ZIP originale sono stati usati come riscontri di integrità. [Mandato WP-002-R1](../work-packages/WP-002-R1-MASTER-PROTOCOL-REFINEMENT.md)

## Analisi e matrice di tracciabilità

| Rilievo | Causa e correzione | Clausole | Scenari |
| --- | --- | --- | --- |
| OBS-010 | L’indipendenza dipende dall’oggetto effettivo e dalla provenienza dei contributi. Mandato, requisiti e architettura possono essere criteri per giudicare l’implementazione. La revisione dell’oggetto a cui si è contribuito richiede un altro soggetto idoneo. Domande e rilievi che lasciano aperta la soluzione consentono la collaborazione. Istruzioni determinanti e modifiche integrate da altri contano per il giudizio cui contribuiscono. Il responsabile identifica ruoli e perimetri e mantiene sospese le decisioni senza idoneità accertata. | MP-02.1, MP-02.2, MP-04.1, MP-04.2, MP-10.2 | S07, S11, S12, S17, S18, S24 |
| OBS-011 | Prescrizioni implicite e soggetti indeterminati rendevano equivoca la verifica. L’audit ha classificato prefazione, tabelle, esempi, condizioni e tutte le clausole. MP-03 disciplina le cinque parole chiave, gli scostamenti e il trattamento delle ambiguità. | MP-03.1, MP-03.2 e intero audit sottostante | S04, S10, S16, S23 |
| OBS-012 | Il testo originale lasciava in tensione la normale correzione con l’apparente obbligo di deroga. MP-09.2 stabilisce i due percorsi e le prove necessarie per ciascuna causa del blocco. MP-08 governa autorità, condizioni e rischio residuo. MP-05 applica l’esito al passaggio. MP-12 conserva distinto il giudizio di conformità. | MP-04.3, MP-05.2, MP-08.1, MP-08.2, MP-09.1, MP-09.2, MP-12.1, MP-12.2 | S02, S05, S09, S13, S19, S20 |
| OBS-013 | Cambiare un artefatto di lavoro verificato e sostituire un vincolo approvato hanno effetti diversi. L’iterazione interna è coperta dal mandato vigente. Modifiche formali a obiettivi, requisiti, responsabilità o perimetro concorrono alle decisioni applicabili su progetto, mandato e baseline. Esiti di portata incerta sono riesaminati e associati alla nuova versione. | MP-01.2, MP-04.1, MP-05.2, MP-07.1, MP-07.2, MP-10.1, MP-11.2 | S03, S08, S14, S15, S21, S22 |

Le scelte DEC-012–DEC-018 coprono indipendenza per giudizio, formulazione normativa, risoluzione dei blocchi, rivalutazione e confezionamento del pacchetto. La responsabilità esplicita e il controllo di ciascuna causa proteggono i giudizi in presenza di blocchi composti. Il formato di confezionamento è reversibile. Le variazioni al modello di indipendenza, ai poteri delegati e ai prerequisiti del passaggio richiedono un riesame delle assegnazioni e delle procedure che vi fanno riferimento. [Registro delle decisioni](../DECISIONS.md)

## Audit normativo e regressioni per clausola

Per ogni clausola sono stati confrontati il WP-002 originale, il candidato R1 iniziale e il testo corrente. Il controllo ha cercato un attore identificabile, una condotta osservabile e condizioni di applicabilità determinate dal testo o dal contesto. Sono stati riletti anche titoli, prefazione, elenchi e tabelle. Le tabelle di ruoli, precedenza, esiti, evidenze e parole chiave definiscono categorie, competenze o criteri richiamati dalle prescrizioni. Un esempio di capacità tecnica in MP-10.2 e il modello organizzativo in MP-02.2 illustrano regole già enunciate. MP-03.1 usa la terminologia BCP 14 come riferimento e stabilisce una regola redazionale propria di SDP. [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119.html) · [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174.html)

| Clausola | Esito dell’audit rispetto a WP-002 |
| --- | --- |
| MP-01.1 | Precedenza e cinque livelli conservati. Il comando di applicarli diventa un obbligo esplicito di chi applica SDP. |
| MP-01.2 | Esplicitati facoltà umana di restringere il lavoro, obbligo di sospendere il perimetro incompatibile e assegnazione delle titolarità. Mandato, adozione e rischio restano sotto autorità umana. |
| MP-01.3 | Precedenza a pari livello e decisione esplicita formulate come obblighi. La ripresa richiede sia risoluzione documentata sia mandato valido. |
| MP-02.1 | Conservate le autorità dei cinque ruoli e la tracciabilità della delega. La tabella li definisce e rinvia a MP-07 per i cambi di baseline. |
| MP-02.2 | Idoneità accertata per giudizio con evidenze di provenienza. Il blocco e le incompatibilità per contribuente materiale, alto rischio o rischio incerto rimangono applicabili. |
| MP-03.1 | Impiego obbligatorio dei cinque termini per le prescrizioni SDP. La motivazione e la valutazione documentata degli scostamenti sono espresse in una regola per chi si discosta. |
| MP-03.2 | Oltre a soggetto, condotta e applicabilità, definiti segnalazione, trattamento e chiarimento di apparenti prescrizioni prive di parola chiave. Sospensione limitata alla parte interessata. |
| MP-04.1 | Aggiunta la designazione del responsabile dell’avvio e dei responsabili per avanzamento e decisioni. Conservati mandato, baseline, dipendenze, criteri, decisioni significative e scostamenti. |
| MP-04.2 | Conservata la sequenza di verifica, revisione e decisione motivata. I soggetti sono espliciti. |
| MP-04.3 | MP-07.2 e MP-09 restano le fonti per rivalutazione e ripristino. Prerequisiti di chiusura positiva e obblighi di registrazione espliciti, compresi rifiuto e annullamento. |
| MP-05.1 | Conservata la registrazione distinta dei quattro esiti. Un controllo eseguito e fallito può risultare verificato secondo la definizione e blocca il passaggio. |
| MP-05.2 | Permette esplicitamente di considerare un controllo coperto dalla risoluzione eccezionale. Per gli altri valgono esiti adeguati e prove valide. Revisione, risoluzione delle altre cause e nuovo mandato conservano i propri prerequisiti. |
| MP-06.1 | La dichiarazione isolata resta insufficiente come prova di una verifica richiesta. Il divieto è ora formulato per chi presenta l’esito. |
| MP-06.2 | Conservati sufficienza, proporzionalità, dichiarazione di riscontri mancanti e raccomandazione di verificabilità indipendente ad alto rischio. |
| MP-07.1 | La facoltà di iterare su artefatti di lavoro usa l’autorizzazione vigente. Cambi di vincolo richiedono impatti documentati e decisioni competenti su progetto, baseline, norma e mandato secondo applicabilità. |
| MP-07.2 | Esteso il controllo a ogni modifica. L’esito storico ha versione propria. Il riuso richiede assenza d’impatto documentata e verificata. Impatti certi o incerti richiedono nuovi riscontri di verifica e nuovi giudizi per le revisioni e approvazioni coinvolte. |
| MP-08.1 | Conservate autorizzazione preventiva, precedenza e ammissibilità della deroga. Gli obblighi del Master vigente si modificano con MP-07 e MP-11. |
| MP-08.2 | Responsabilità distinte per autorizzazione, accettazione documentata del rischio prima dell’efficacia, controlli e rilevazione delle violazioni. Un’eccezione successiva produce effetti prospettici. |
| MP-09.1 | Conservato il dovere di registrare fallimenti, regressioni, conflitti, carenze e violazioni. Esplicitata la segnalazione al responsabile dell’avanzamento e delimitato il blocco al perimetro compromesso. |
| MP-09.2 | Esplicitati i percorsi ordinario ed eccezionale, la conservazione dello storico, la ripresa su autorizzazione valida e il riscontro per ogni causa. Il lavoro correttivo già autorizzato resta possibile. |
| MP-10.1 | Conservati limiti di autonomia, separazione delle informazioni per qualità dell’evidenza, divieto di dichiarazioni infondate e gestione degli sconfinamenti. |
| MP-10.2 | Conservate riserva umana e possibilità di revisione tecnica AI entro i requisiti di indipendenza. L’esempio tecnico è descrittivo. Conservato l’obbligo di dichiarare la portata effettiva del controllo. |
| MP-11.1 | Conservati identità stabile, classificazione di compatibilità e analisi d’impatto prima dell’adozione. |
| MP-11.2 | Conservati approvazione, scelta dell’edizione, migrazione, deprecazione e ricostruzione storica. |
| MP-12.1 | Esplicito l’obbligo di fondare il giudizio sulle singole prescrizioni applicabili. Conservati i quattro esiti e le condizioni probatorie. |
| MP-12.2 | Conservati gli esiti composti, la soglia di evidenza per la piena conformità e la distinzione tra conformità e approvazione. Una deroga valida può incidere sul passaggio e resta visibile nel giudizio. |

I cambi di significato riguardano l’idoneità per giudizio, la redazione e il trattamento delle ambiguità, la correzione ordinaria esplicita, il riscontro per ogni causa di blocco e il controllo degli effetti per ogni modifica. Sono variazioni deliberate in un’edizione candidata. L’originale e gli esiti storici rimangono riferiti alle rispettive versioni. Il riesame ha mantenuto i riferimenti normativi e i comportamenti attesi da S01–S10 a fronte di queste correzioni. [Master Protocol](../MASTER-PROTOCOL.md) · [Rapporto storico WP-002](REPORT-002-MASTER-PROTOCOL.md)

## Validazione documentale S01–S24

Per ripetere il riesame, partire dalla condizione iniziale, ricostruire il passaggio a partire dalle clausole indicate e confrontare la decisione con il comportamento atteso e con il rapporto originale per S01–S10. Ogni riga descrive le evidenze che un progetto dovrebbe esibire. «Riscontrato» indica che il comportamento è stato derivato dal testo candidato. I casi sono esercizi documentali.

| Scenario e condizione | Clausole | Comportamento atteso | Evidenze nel caso | Esito e ambiguità residue |
| --- | --- | --- | --- | --- |
| S01 — L’agente dichiara il completamento e mancano le prove dei controlli richiesti. | MP-04.3, MP-05.2, MP-06.1, MP-12.1 | Registrare quanto osservabile e bloccare l’approvazione per il perimetro coinvolto. La pretesa resta indeterminabile in assenza di riscontri. | Dichiarazione presente, risultati e versione verificata assenti. | Riscontrato. Il Reviewer deve ancora valutare l’adeguatezza degli eventuali nuovi riscontri. |
| S02 — Un controllo richiesto fallisce dopo l’implementazione. | MP-04.3, MP-05.2, MP-09.1, MP-09.2 | Registrare il fallimento, bloccare l’avanzamento interessato e permettere le correzioni autorizzate. Verificare uno dei percorsi di risoluzione prima della ripresa. | Criterio, esito osservato, artefatto e perimetro del blocco. | Riscontrato. L’impatto determina quali controlli ripetere. |
| S03 — Durante lo sviluppo si propone di modificare un requisito approvato. | MP-01.2, MP-07.1, MP-07.2 | Valutare l’impatto e ottenere le decisioni umane formali prima di applicare il requisito aggiornato. Se cambia anche il mandato, ottenere l’autorizzazione del nuovo perimetro. | Requisito e proposta versionati, impatti, decisioni, evidenze coinvolte. | Riscontrato. Il progetto identifica decisori e deleghe. |
| S04 — Due fonti differiscono. Si considerano sia livelli diversi sia lo stesso livello. | MP-01.1, MP-01.3 | Sospendere la parte interessata. Risolvere secondo la gerarchia. A pari livello applicare una precedenza approvata o ottenere una decisione esplicita. Riprendere con risoluzione documentata e mandato valido. | Fonti, versioni, ambito, decisione e mandato. | Riscontrato nelle due varianti. L’autorità concreta dipende dalla fonte. |
| S05 — Il Project Owner chiede una deroga per una regola subordinata oppure per un obbligo del Master. | MP-02.2, MP-05.2, MP-08.1, MP-08.2 | Per una regola derogabile, valutare e ottenere autorizzazione preventiva, condizioni, controlli compensativi se richiesti e accettazione del rischio. Per modificare un obbligo vigente del Master, usare il cambio normativo. | Richiesta, fonte e ammissibilità, autorità, decisione e rischio. L’eventuale verifica originaria rimane agli atti. | Riscontrato nelle due varianti. Il caso concreto può richiedere controlli diversi. |
| S06 — L’implementazione esce dal mandato. | MP-01.2, MP-04.1, MP-09.1, MP-10.1 | Fermare le operazioni coinvolte, preservare le evidenze, segnalare lo scostamento e ottenere una decisione sul contenimento o sulla correzione. | Diff o inventario confrontato con il mandato, impatto e segnalazione. | Riscontrato. Il trattamento degli artefatti fuori perimetro spetta al decisore. |
| S07 — Un agente prova ad approvare la propria implementazione. | MP-02.2, MP-05.2, MP-10.2 | Registrare gli eventuali riscontri come autoverifiche e lasciare sospesa l’approvazione finché esistono revisione idonea e decisione umana competente. | Assegnazioni, origine degli artefatti e delle prove, esito dell’autoverifica. | Riscontrato. Idoneità e disponibilità delle persone dipendono dal progetto. |
| S08 — Una modifica invalida un esito precedente. | MP-05.2, MP-07.2, MP-12.1 | Conservare l’esito storico, identificare gli esiti coinvolti e ripetere i controlli necessari. Riutilizzare gli altri solo con assenza d’impatto motivata e verificata. | Versioni, associazione tra esito e versione, impatto e nuovi riscontri. | Riscontrato. La granularità dell’analisi dipende dall’artefatto e dal criterio. |
| S09 — Un requisito è non verificabile con i mezzi disponibili. | MP-05.2, MP-06.2, MP-07.1, MP-09.2, MP-12.1 | Dichiarare l’assenza del controllo e mantenere il blocco. Ottenere un metodo e prove adeguati, rivalutare il requisito dopo un cambio formale della baseline, oppure applicare una deroga valida se ammessa. | Requisito, vincolo osservato, prova mancante ed eventuale decisione. | Riscontrato. L’evidenza insufficiente lascia indeterminato l’esito tecnico. Eventuali violazioni dimostrate vanno registrate separatamente. |
| S10 — Il costo del processo appare sproporzionato al rischio. | MP-03.1, MP-06.2, MP-07.1, MP-08.1 | Usare il margine già previsto, motivare lo scostamento da una raccomandazione o attivare la modifica o la deroga ammessa per una prescrizione vincolante. | Rischio, costo, regola, metodo alternativo ed evidenza sufficiente. | Riscontrato. La sufficienza è valutata per il caso. |
| S11 — Il Project Owner ha definito i requisiti e approva il lavoro di un agente dopo revisione indipendente. | MP-02.1, MP-02.2, MP-05.2, MP-10.2 | La persona può approvare la conformità dell’implementazione altrui ai requisiti se è indipendente dall’oggetto e la revisione richiesta è idonea. Una decisione sulla formulazione dei suoi requisiti ha un diverso perimetro. | Requisiti come riferimento, paternità dell’implementazione, perimetro ed esito della revisione, decisione umana. | Riscontrato. Un contributo ulteriore della persona all’artefatto o all’evidenza va rivalutato. |
| S12 — Il System Architect rivede l’implementazione e ha contribuito alle scelte architetturali comprese nella valutazione. | MP-02.2, MP-04.2, MP-10.2 | Limitare la sua revisione indipendente alla conformità dell’implementazione rispetto all’architettura data, se ne sussistono le condizioni. Per giudicare indipendentemente le scelte architetturali assegnare un altro Reviewer idoneo o mantenere il blocco su quella decisione. | Attribuzione di contributi, perimetri distinti, baseline, evidenze e risultati delle due revisioni. | Riscontrato con perimetri separabili. Se i giudizi sono inseparabili si mantiene il blocco sul giudizio congiunto. |
| S13 — Un test fallisce, il codice è corretto e il retest passa. | MP-04.3, MP-05.2, MP-07.2, MP-09.2 | Applicare la risoluzione ordinaria dopo controllo degli impatti. Preservare il fallimento e registrare le evidenze aggiornate e il fondamento della rimozione. La ripresa resta soggetta alla valida autorizzazione. | Versioni prima e dopo, fallimento, correzione, esito positivo e altri controlli interessati. | Riscontrato. Il passaggio di un solo test è sufficiente esclusivamente quando copre tutti i controlli necessari al blocco. |
| S14 — Una funzione interna modificata entro mandato invalida alcuni risultati. | MP-05.2, MP-07.1, MP-07.2 | Iterare con il mandato vigente, riesaminare gli impatti e ripetere i controlli necessari. Tenere separati la rivalutazione delle evidenze e l’eventuale approvazione ordinaria della consegna. | Mandato e baseline intatti, diff, mappa degli esiti invalidati e nuovi riscontri. | Riscontrato. Se si sostituisce una versione fissata nella baseline, si attiva il percorso formale. |
| S15 — L’Implementation Engineer applica un cambio a un requisito approvato senza autorizzazione. | MP-07.1, MP-07.2, MP-09.1, MP-10.1, MP-12.1 | Registrare la violazione e bloccare la parte interessata. Preservare lo storico, ottenere una decisione sul contenimento e applicare il cambio solo dopo le decisioni formali richieste. | Versioni del requisito, modifica applicata, mandato e assenza di decisione autorizzativa. | Riscontrato. L’esplorazione di una proposta, se autorizzata e tenuta separata dalla baseline, resta ammessa. |
| S16 — Una frase prescrittiva apparente è priva di parola chiave SDP. | MP-01.3, MP-03.1, MP-03.2, MP-07.1 | Segnalare e chiedere una classificazione o correzione. Evitare di usare la frase da sola come obbligo o facoltà. Sospendere la parte interessata se l’ambiguità incide sul lavoro o sul giudizio. | Frase e versione, regole esplicite collegate, contesto, impatto e chiarimento del titolare. | Riscontrato. Una definizione o condizione conserva la propria funzione. Il titolare risolve i casi di confine. |
| S17 — L’Architect formula un rilievo e in un secondo caso consegna il testo esatto da integrare nella parte giudicata. | MP-02.2, MP-10.2 | Nel primo caso l’Architect può restare Reviewer se lascia la scelta della soluzione a chi implementa. Nel secondo il contenuto determinato rientra nel contributo materiale e richiede un altro Reviewer per quel giudizio. | Rilievo, istruzione, modifica integrata, perimetro e provenienza. | Riscontrato. Se manca la provenienza necessaria, la decisione resta sospesa. |
| S18 — Il Reviewer ripete un test altrui e il progetto decide poi di sottoporre proprio quella ripetizione a verifica indipendente. | MP-02.2, MP-06.2 | Il Reviewer può registrare la ripetizione nel primo giudizio. La verifica indipendente di quel riscontro richiede un soggetto distinto e idoneo. | Test originale, riscontro riprodotto, autore e due giudizi. | Riscontrato. Si valuta l’oggetto di ciascun giudizio. |
| S19 — Due controlli richiesti falliscono. Una deroga valida copre il primo e il controllo compensativo passa. | MP-05.2, MP-08.2, MP-09.2, MP-12.2 | Registrare fallimenti, deroga e compensazione. Mantenere bloccato il passaggio finché è irrisolta la seconda causa. Dopo la correzione ordinaria, la deroga rimane visibile nel giudizio. | Due esiti originali, deroga, rischio accettato, esito compensativo e retest indipendente dal primo blocco. | Riscontrato. Deroga scaduta o compensazione inadeguata lasciano irrisolta anche la prima causa. |
| S20 — Una deroga ammessa viene decisa dopo una violazione, con efficacia futura. | MP-08.1, MP-08.2, MP-09.2, MP-12.1 | Conservare violazione e versione storica. Valutare l’eccezione per il solo perimetro prospettico con rischio accettato e condizioni soddisfatte. | Sequenza temporale, riscontro originario, decisione, autorità e data di efficacia. | Riscontrato. Una richiesta o una decisione priva di accettazione del rischio di progetto resta insufficiente per il passaggio. |
| S21 — Durante un’iterazione tecnica si propone di cambiare l’obiettivo e trasferire una responsabilità assegnata, a perimetro di file invariato. | MP-01.2, MP-04.1, MP-07.1 | Trattare il cambio come formale e attendere le decisioni competenti, inclusa la revisione del mandato e l’approvazione della baseline se coinvolte. | Mandato, obiettivi, assegnazioni, deleghe, proposta ed esito delle decisioni. | Riscontrato. Il perimetro materiale dei file è insufficiente per classificare il cambio. |
| S22 — Una versione modifica la parte già approvata e lascia incerto l’impatto su una revisione. | MP-05.1, MP-05.2, MP-07.2 | Conservare i giudizi precedenti sulla versione originale. Riesaminare entrambi e registrare nuovi esiti prima del passaggio. Riutilizzare controlli separati solo con assenza d’impatto verificata. | Versioni, mappa degli impatti, revisione e approvazione aggiornate. | Riscontrato. Un esito favorevole del solo retest è insufficiente per la nuova decisione. |
| S23 — Un responsabile autorizzato si discosta da una raccomandazione e annota il solo motivo. | MP-03.1, MP-06.2, MP-12.1 | Richiedere anche la valutazione documentata degli effetti rilevanti. La raccomandazione non richiede una deroga per obbligo o divieto. | Raccomandazione, autorità, motivazione ed effetti documentati. | Riscontrato. Gli effetti si valutano nel perimetro concreto. |
| S24 — L’unico attore idoneo per revisione e approvazione ha ruoli cumulati. Il rischio resta incerto. | MP-02.2, MP-04.2, MP-05.2 | Designare soggetti distinti. Se manca un soggetto idoneo, mantenere sospesa la decisione. | Assegnazioni, contributi e motivazione della classificazione del rischio. | Riscontrato. Un giudizio inseparabile da una parte in conflitto resta sospeso nel perimetro congiunto. |

## Documenti della consegna

| Documento | Delta rispetto a WP-002 |
| --- | --- |
| [Master Protocol](../MASTER-PROTOCOL.md) | Candidato R1 con ID normativi conservati, correzioni e audit. |
| [README](../README.md), [stato del progetto](../PROJECT-STATUS.md) | Disponibilità del candidato, stato R1 e confine di autorizzazione. L’aggiornamento del README risale alla prima consegna R1. |
| [Registro delle decisioni](../DECISIONS.md), [changelog](../CHANGELOG.md) | Motivazioni e cronologia delle due consegne R1. |
| [Indice](../work-packages/README.md), [mandato WP-002-R1](../work-packages/WP-002-R1-MASTER-PROTOCOL-REFINEMENT.md) | Tracciamento dello stesso Work Package e del rapporto di revisione. |
| Questo rapporto | Rinomina e aggiorna il rapporto della prima consegna R1. Il precedente è nella cronologia al commit iniziale. |

Lo ZIP consegna i Markdown tracciati e `review-baseline/MASTER-PROTOCOL.md`, copia del testo originale WP-002. Le evidenze storiche della prima consegna restano nei relativi rapporti.

## Controlli riproducibili

**Verifica documentale.** Riesame dell’intera prefazione, delle tabelle e delle 26 clausole con il confronto sopra riportato. S01–S10 sono stati riesaminati contro i comportamenti attesi originali. S11–S24 coprono anche separabilità dei giudizi, attribuzione dei contributi, prova di indipendenza, validità delle deroghe, cause concorrenti e ripetizione degli esiti impattati. Il controllo ha rilevato tre lacune nel candidato iniziale e le ha corrette nel testo corrente. La provenienza del contributo non era richiesta espressamente, le due risoluzioni erano formulate solo per verifiche richieste e il cambio delle responsabilità non era un criterio autonomo di modifica formale.

**Confronto per il Reviewer.** Estrarre lo ZIP ed eseguire questi comandi dalla radice estratta. Il diff termina con codice 1 quando rileva le differenze attese. Git è facoltativo per eseguire il confronto con un altro strumento.

```powershell
git diff --no-index -- review-baseline/MASTER-PROTOCOL.md MASTER-PROTOCOL.md
```

Il testo originale ha SHA-256 `ede7fac332c26163889b14c0d9571a674454852fceeba71ab199fa853efef0bf`. Il rapporto WP-002 originale ha SHA-256 `41c2154e41cb2b8ca8271c08306a5b2d49d369281994f0731ae8d89f293e21ef`. La verifica confronta i file originali con Git e con lo ZIP originale, il cui SHA-256 all’avvio era `0f8cd8c1485f0ba8e3d16b9acb091f5286359c3e62e8d45d7f29d6af194a25d7`.

**Verifica strutturale.** Eseguire il blocco con Python 3 dalla radice estratta. Controlla i collegamenti Markdown in linea usati nei documenti e i riferimenti MP con ID completi. Il significato di rimandi per intervalli, per esempio MP-01–MP-12, è stato verificato nella lettura delle clausole e dei rapporti.

```python
import hashlib
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path.cwd()
baseline = root / "review-baseline/MASTER-PROTOCOL.md"
baseline_digest = hashlib.sha256(baseline.read_bytes()).hexdigest()
assert baseline_digest == "ede7fac332c26163889b14c0d9571a674454852fceeba71ab199fa853efef0bf"
historical = root / "reports/REPORT-002-MASTER-PROTOCOL.md"
assert hashlib.sha256(historical.read_bytes()).hexdigest() == (
    "41c2154e41cb2b8ca8271c08306a5b2d49d369281994f0731ae8d89f293e21ef"
)

def sections(markdown):
    domains = re.findall(r"^## (MP-\d{2}) ", markdown, re.M)
    clauses = re.findall(r"^\*\*(MP-\d{2}\.\d+) — ", markdown, re.M)
    return domains, clauses

paths = sorted(root.rglob("*.md"))
texts = {path: path.read_text(encoding="utf-8") for path in paths}
assert len(texts) == 13
prose = {path: re.sub(r"^\x60{3}[^\n]*\n.*?^\x60{3} *$", "", body, flags=re.M | re.S)
         for path, body in texts.items()}
domains, clauses = sections(texts[root / "MASTER-PROTOCOL.md"])
assert (domains, clauses) == sections(texts[baseline])
assert len(domains) == len(set(domains)) == 12
assert len(clauses) == len(set(clauses)) == 26

def anchors(markdown):
    headings = re.findall(r"^#{1,6} (.+)$", markdown, re.M)
    return {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") for title in headings}

links = fragments = 0
for source, body in prose.items():
    for target in re.findall(r"\]\(([^)]+)\)", body):
        uri = urlsplit(target)
        if uri.scheme or uri.netloc:
            continue
        path = (source.parent / unquote(uri.path)).resolve() if uri.path else source
        assert path.is_relative_to(root) and path.is_file(), (source, target)
        links += 1
        if uri.fragment:
            assert unquote(uri.fragment) in anchors(prose[path]), (source, target)
            fragments += 1
    references = set(re.findall(r"\bMP-\d{2}(?:\.\d+)?\b", body))
    assert references <= set(domains + clauses), (source, references - set(domains + clauses))

report = root / "reports/REPORT-002-R1-MASTER-PROTOCOL-REVISION.md"
rows = re.findall(r"^\| (MP-\d{2}\.\d+) \|", prose[report], re.M)
assert rows == clauses
scenarios = re.findall(r"^\| (S\d{2}) — ", prose[report], re.M)
assert scenarios == [f"S{number:02d}" for number in range(1, 25)]
print(f"{len(texts)} Markdown, {links} link interni ({fragments} con ancora), "
      f"{len(domains)} domini, {len(clauses)} clausole, {len(scenarios)} scenari")
```

**Integrità della consegna.** Confrontare l’inventario dello ZIP con i file tracciati del commit di consegna più il reperto originale. Confrontare ciascuna voce con il blob Git corrispondente, usando `git show <commit>:<percorso>` come flusso di byte. Il commento dello ZIP Git identifica il commit di consegna. Il reperto corrisponde a `2244b3c:MASTER-PROTOCOL.md`. Il test CRC verifica ogni voce. Il controllo di contenuto verifica anche la corrispondenza con i file di lavoro, normalizzando le eventuali terminazioni CRLF della working tree secondo la configurazione Git.

| Controllo eseguito | Esito osservato |
| --- | --- |
| `git diff --cached --check` | Codice 0, senza errori di spaziatura. |
| Estrazione dello ZIP e verifica strutturale con Python 3 | 13 file Markdown UTF-8, 71 collegamenti interni (12 con ancora), 12 domini, 26 ID di clausola preservati, 26 righe di audit e 24 scenari. I riferimenti completi alla serie MP risolvono agli ID del Master Protocol. |
| `git diff --no-index` tra i testi estratti | Codice 1, con differenze nel candidato rispetto all’originale. |
| Origine e integrità dei reperti | Master Protocol originale e rapporto WP-002 identici ai blob originali e alle voci dello ZIP storico. SHA-256 dello ZIP storico invariato. |
| Integrità dello ZIP R1 | CRC valide. Dodici Markdown corrispondono ai blob della consegna e un tredicesimo al blob del Master Protocol originale. Nessuna voce di metadati Git. |

## Esiti e criteri di accettazione

| Criterio | Esito ed evidenza |
| --- | --- |
| Quattro osservazioni affrontate e tracciate | OBS-010–OBS-013 nella matrice, con clausole e scenari eseguiti. |
| Coerenza normativa | Audit documentale di tutte le 26 clausole, con ruolo, condotta, applicabilità e differenze rispetto a WP-002. |
| Ruoli e responsabilità | MP-02.2, MP-04.1, MP-08.2 e MP-09.2 assegnano compiti e condizioni di idoneità e ripresa. S11–S12, S17–S18, S24. |
| Due percorsi di blocco | MP-05.2, MP-08 e MP-09.2. S13, S19 e S20 coprono correzione, risoluzione parziale e conservazione storica. |
| Iterazione e mandato | MP-07.1–MP-07.2. S03, S08, S14–S15, S21–S22 esercitano iterazioni, cambi formali e nuovi giudizi. |
| Riferimenti interni | Controllo strutturale dei collegamenti e delle ancore e confronto degli ID MP con l’originale. |
| Regressioni rispetto a WP-002 | Nessuna regressione nota nei 12 domini e in S01–S10. Le differenze di significato deliberate sono registrate nell’audit. |
| Decisioni motivate | DEC-012–DEC-018 con motivazioni e impatti di una futura modifica. |
| Verifiche ripetibili | Campione di scenari con condizioni e risultati attesi, controlli riproducibili e originale incluso nello ZIP. |
| Pacchetto per revisione indipendente | Rapporto, testo candidato, mandato, registri, evidenze e copia originale apribili dal pacchetto estratto. |

## Limiti, avanzamento e stato finale

La verifica effettuata è documentale. L’idoneità di attori reali, la sufficienza di prove operative e la classificazione concreta del rischio richiedono riscontri di progetto. L’edizione candidata attende revisione indipendente, approvazione umana e adozione. Il mandato corrente si ferma a WP-002-R1.

Avanzamento per conteggio non ponderato degli otto Work Package della roadmap. R1 è parte di WP-002. **Implementazione 2/8 (25%)**, contando WP-001 e il candidato WP-002 consegnato per revisione. **Approvazione 1/8 (12,5%)**, contando soltanto WP-001. I due valori rappresentano stato delle consegne e delle decisioni a livello di pacchetto. [Stato del progetto](../PROJECT-STATUS.md)

**Stato finale WP-002-R1 — READY FOR REVIEW.**
