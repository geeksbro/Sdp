# REPORT-003 — Protocol Standard & Template

**SDP 0.1.0 (Foundation)** · 29 novembre 2026 · **READY FOR REVIEW**

## Mandato, stato iniziale e baseline

Il repository indipendente aveva radice `D:/Brain/04-Experiments/ex`, ramo `main`, working tree pulita, zero remote e HEAD `ab19b2302ccb50e787da64ef76e72fe6bdbe59e2`. Il materiale includeva le consegne WP-001, WP-002 e WP-002-R1. Il Project Owner ha comunicato l’approvazione di WP-002-R1 a seguito della revisione indipendente, l’adozione del Master Protocol nella baseline della Foundation e l’autorizzazione di WP-003. La decisione e il mandato sono registrati nel commit `dae99fb489b42bdfa371002df99edadb77e913d1`. Il Master Protocol adottato è l’edizione **0.1.0, testo WP-002-R1** con blob Git `d5c51e924e13cd168523bb6a9e608254e1c29978`. Il file conserva la stessa identità della consegna approvata. [Mandato del Project Owner](../work-packages/WP-003-PROTOCOL-STANDARD.md#mandato-del-project-owner) · [DEC-019](../DECISIONS.md)

## Materiale consegnato e scelte strutturali

| Artefatto | Funzione |
| --- | --- |
| [Protocol Standard](../protocols/PROTOCOL-STANDARD.md) | Fonte normativa proposta per identità, struttura, contenuto, revisione e mantenimento dei protocolli operativi. |
| [Template Markdown](../protocols/PROTOCOL-TEMPLATE.md) | Copia compilabile delle dodici sezioni con campi e segnaposto. |
| [Istruzioni e checklist V01–V16](../protocols/COMPILAZIONE-E-VALIDAZIONE.md) | Flusso di redazione, criteri di controllo e modalità di annotazione degli esiti. |
| [Protocollo illustrativo P90](../protocols/examples/P90-dossier-documentale.md) | Candidato svolto e riscontro di una esecuzione fittizia ripetibile per lettura. |
| [Casi di non conformità e di confine](../protocols/examples/CASI-NON-CONFORMI.md) | Variazioni indipendenti e esiti attesi derivati dal testo. |
| [Mandato](../work-packages/WP-003-PROTOCOL-STANDARD.md), [stato](../PROJECT-STATUS.md), [indice](../work-packages/README.md), [changelog](../CHANGELOG.md), [registro decisioni](../DECISIONS.md), [README](../README.md) | Autorizzazione, baseline, stato, storia e accesso ai deliverable. |
| Questo rapporto e `SDP-0.1.0-WP-003-review.zip` | Audit, tracciabilità e copie per la revisione indipendente. |

DEC-020–DEC-023 registrano le scelte di struttura, identificazione, tracciabilità e collocazione. La sequenza fissa rende visibile un requisito mancante. Il contenuto condizionale motivato e le tabelle brevi permettono di usare lo stesso template per un’attività semplice. La numerazione rappresenta le classi di modifica del Master Protocol. Lo standard regola i dati e i riferimenti che i mandati successivi potranno usare. La collocazione sotto `protocols/` rende individuabili fonte, copia da compilare e guida, mentre `examples/` contiene il materiale illustrativo. [Registro delle decisioni](../DECISIONS.md)

## Matrice di tracciabilità rispetto al Master Protocol

| Fonte adottata | Requisito strutturale WP-003 | Clausola proposta | Controllo |
| --- | --- | --- | --- |
| [MP-01 Authority Model](../MASTER-PROTOCOL.md#mp-01-authority-model) | Fonti ed edizioni identificabili, precedenza, autorizzazione, titolarità e riferimenti ai conflitti | PS-01, PS-03, PS-08 | V02, V14, V16 |
| [MP-02 Governance Model](../MASTER-PROTOCOL.md#mp-02-governance-model) | Ruoli con compiti e fonte di assegnazione, oggetto dei giudizi e rinvio all’indipendenza | PS-05, PS-09 | V08, V15 |
| [MP-03 Normative Language](../MASTER-PROTOCOL.md#mp-03-normative-language) | Clausole identificabili e formulate con parole chiave e condizioni esplicite | PS-01, PS-02, PS-03, PS-05 | V01, V03, V16 |
| [MP-04 Lifecycle Principles](../MASTER-PROTOCOL.md#mp-04-lifecycle-principles) | Obiettivi, applicabilità, avvio, dipendenze, input, procedura, verifiche, output e conclusione | PS-04, PS-05, PS-06, PS-09 | V05–V12, V15 |
| [MP-05 Transition Control](../MASTER-PROTOCOL.md#mp-05-transition-control) | Uscita riferita a esiti di verifica, revisione e decisioni applicabili. Verifica strutturale registrata e revisione come prerequisiti per l’approvazione del documento | PS-06, PS-09 | V11, V12, V15 |
| [MP-06 Evidence Policy](../MASTER-PROTOCOL.md#mp-06-evidence-policy) | Tipi di evidenza, contenuto, metodo, esiti osservati, limiti, versione e reperibilità | PS-06, PS-07 | V12, V13 |
| [MP-07 Change Control](../MASTER-PROTOCOL.md#mp-07-change-control) | Baseline risolvibile, classificazione e storico delle modifiche con riferimenti agli impatti | PS-03, PS-07, PS-09 | V02, V04, V13, V15 |
| [MP-08 Exception Handling](../MASTER-PROTOCOL.md#mp-08-exception-handling) | Dichiarazione di derogabilità, ambito, condizioni e riscontri compensativi con decisione sul caso | PS-08 | V14, V16 |
| [MP-09 Failure Handling](../MASTER-PROTOCOL.md#mp-09-failure-handling) | Responsabile, registro del blocco e riscontri per la ripresa | PS-06, PS-08 | V11, V14 |
| [MP-10 AI Compliance](../MASTER-PROTOCOL.md#mp-10-ai-compliance) | Redazione e ruoli AI entro il mandato, decisioni autorizzative riservate e riscontri effettivi | PS-01, PS-05, PS-07, PS-08, PS-09 | V08, V13–V16 |
| [MP-11 Versioning Policy](../MASTER-PROTOCOL.md#mp-11-versioning-policy) | ID ed edizioni stabili, incrementi per classe, compatibilità, adozione, deprecazione e migrazione | PS-03, PS-09 | V02, V04, V15 |
| [MP-12 Compliance Model](../MASTER-PROTOCOL.md#mp-12-compliance-model) | Collegamenti tra clausole, criteri e riscontri, con esiti riferibili alla versione e al perimetro | PS-06, PS-07, PS-09 | V12, V13, V15 |

## Validazione documentale

Riesame eseguito dall’Implementation Engineer. Sono state confrontate le dodici intestazioni di standard, template e P90, i campi attivabili per le rispettive condizioni e i riferimenti dalla procedura alla registrazione. Per P90 la checklist V01–V16 non ha rilevato carenze strutturali. Le voci condizionali inattive motivano la loro inapplicabilità. Il percorso parte da IN-01 e IN-02, produce OUT-01 attraverso P90.1, applica CA-01 in P90.2 e usa EV-01 per l’uscita positiva. Nel riscontro E-01 l’ordine è D-02, D-01 e la lettura delle due righe rileva zero divergenze. Le decisioni e le persone dell’esempio sono fittizie.

Per riprodurre il riesame dei difetti, aprire P90, applicare a una copia pulita il delta del caso indicato e seguire lo specifico punto della checklist fino alla clausola dello standard e alla fonte superiore. Per C02 verificare direttamente le colonne del confronto, ignorando il vecchio risultato di esempio. Durante la preparazione sono state precisate la revisione identificabile delle proposte, la registrazione esterna delle decisioni e la distinzione tra deroga prevista dall’edizione e deroga valida per una singola esecuzione. Il riesame finale ha usato i documenti con queste correzioni.

| Caso | Controllo | Riscontro osservato nel caso |
| --- | --- | --- |
| N01 | V02 | Versione ancora leggibile nello storico, con metadato di identità assente. Rilevato. |
| N02 | V03 | «Utili» e «appropriato» lasciano indeterminati insieme e ordine delle righe. Rilevato. |
| N03 | V08 | Uscita e ripresa dipendono da un ruolo privo di assegnazione nel caso. Rilevato. |
| N04 | V12 | «Soddisfacente» senza caratteristiche osservabili non determina l’esito. Rilevato. |
| N05 | V06 | Il registro resta indispensabile per l’ingresso e non ha fonte o disponibilità determinata. Rilevato. |
| N06 | V16 | La facoltà locale di ampliare il mandato contraddice MP-01.2 e MP-10.1. Rilevato. |
| N07 | V13 | La dichiarazione sostituisce il confronto richiesto e non consente di sostenere CA-01. Rilevato. |
| N08 | V11 | La sola presenza di OUT-01 perde prova, criterio e blocchi come condizioni di uscita. Rilevato. |
| N09 | V14 | La richiesta informale non documenta ammissibilità, autorizzazione o decisione sul rischio. Rilevato. |
| N09b | V14 | L’eventuale ammissibilità locale e la compensazione lasciano il passaggio bloccato in assenza di decisione valida. Rilevato. |
| N10 | V01 | La scomparsa del blocco condizionale lascia indeterminata la sua applicabilità. Rilevato. |
| N11 | V13 | CA-01 rimanda all’ID EV-02, assente dalle specifiche. Rilevato. |
| N12 | V04 | Una richiesta con un solo ID prima ammessa non entra nella procedura nuova. La modifica richiede la classe incompatibile, 1.0.0 e impatti documentati. Rilevato. |
| N13 | V09 | «Fase sospesa» non ha una destinazione ricostruibile. Rilevato. |
| C01 | V01 | Sommario e note editoriali facoltativi omessi senza rilievo. |
| C02 | V12, V13 | Ordine conservato, divergenza nella versione di D-01 (1.0.0 rispetto a 1.1.0). CA-01 fallisce, con uscita positiva bloccata. |

I casi sono esercizi di applicazione documentale. Il controllo strutturale riproducibile del pacchetto verifica inventario e riferimenti, senza attribuire esiti automatici agli esercizi semantici. [Delta degli esercizi](../protocols/examples/CASI-NON-CONFORMI.md) · [Checklist](../protocols/COMPILAZIONE-E-VALIDAZIONE.md#checklist-di-validazione-strutturale)

## Controlli tecnici riproducibili

Dalla radice estratta dello ZIP, eseguire il blocco con Python 3. Il controllo verifica i documenti UTF-8, i collegamenti Markdown in linea e le ancore usate, la forma canonica e la copertura della matrice. Gli intervalli di riferimenti e il loro significato sono stati riesaminati nel confronto documentale.

```python
import hashlib
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path.cwd()
texts = {p: p.read_text(encoding="utf-8") for p in sorted(root.rglob("*.md"))
         if ".git" not in p.relative_to(root).parts}
assert len(texts) == 19
prose = {p: re.sub(r"^\x60{3}[^\n]*\n.*?^\x60{3} *$", "", body, flags=re.M | re.S)
         for p, body in texts.items()}

def anchors(markdown):
    headings = re.findall(r"^#{1,6} (.+)$", markdown, re.M)
    return {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") for title in headings}

links = fragments = 0
for source, body in prose.items():
    for target in re.findall(r"\]\(([^)]+)\)", body):
        uri = urlsplit(target)
        if uri.scheme or uri.netloc:
            continue
        file = (source.parent / unquote(uri.path)).resolve() if uri.path else source
        assert file.is_relative_to(root) and file.is_file(), (source, target)
        links += 1
        if uri.fragment:
            assert file in prose and unquote(uri.fragment) in anchors(prose[file]), (source, target)
            fragments += 1

standards = root / "protocols"
standard = prose[standards / "PROTOCOL-STANDARD.md"]
template = prose[standards / "PROTOCOL-TEMPLATE.md"]
sample = prose[standards / "examples/P90-dossier-documentale.md"]
canonical = re.findall(r"^\| (\d{2} [^|]+) \|", standard, re.M)
assert len(canonical) == 12
for document in (template, sample):
    assert canonical == re.findall(r"^## (\d{2} .+)$", document, re.M)
assert "{{" not in sample and "}}" not in sample
checks = re.findall(r"^\| (V\d{2}) \|", prose[standards / "COMPILAZIONE-E-VALIDAZIONE.md"], re.M)
assert checks == [f"V{n:02d}" for n in range(1, 17)]
rules = re.findall(r"^## (PS-\d{2}) —", standard, re.M)
assert rules == [f"PS-{n:02d}" for n in range(1, 10)]
domains = re.findall(r"^## (MP-\d{2}) ", prose[root / "MASTER-PROTOCOL.md"], re.M)
master_clauses = re.findall(r"^\*\*(MP-\d{2}\.\d+) — ", prose[root / "MASTER-PROTOCOL.md"], re.M)
report = prose[root / "reports/REPORT-003-PROTOCOL-STANDARD.md"]
matrix = re.findall(r"^\| \[(MP-\d{2}) (.*)$", report, re.M)
assert [domain for domain, _ in matrix] == domains
assert {item for _, row in matrix for item in re.findall(r"\bPS-\d{2}\b", row)} == set(rules)
for source in [*standards.rglob("*.md"), root / "reports/REPORT-003-PROTOCOL-STANDARD.md"]:
    body = prose[source]
    assert set(re.findall(r"\bMP-\d{2}(?:\.\d+)?\b", body)) <= set(domains + master_clauses), source
    assert set(re.findall(r"\bPS-\d{2}\b", body)) <= set(rules), source
    assert set(re.findall(r"\bV\d{2}\b", body)) <= set(checks), source
master = (root / "MASTER-PROTOCOL.md").read_bytes()
git_blob = b"blob " + str(len(master)).encode() + b"\0" + master
assert hashlib.sha1(git_blob).hexdigest() == "d5c51e924e13cd168523bb6a9e608254e1c29978"
print(f"{len(texts)} Markdown, {links} link interni ({fragments} con ancora), "
      f"{len(canonical)} sezioni canoniche, {len(rules)} clausole PS, "
      f"{len(checks)} controlli in checklist, {len(domains)} domini MP tracciati")
```

Lo ZIP si genera dal commit di consegna con `git -c core.autocrlf=false archive --format=zip --output=SDP-0.1.0-WP-003-review.zip HEAD`, eseguito nella radice SDP. Il commento ZIP identifica il commit. Per ripetere il controllo di integrità, confrontare le voci con l’inventario di `git ls-tree -r --name-only <commit>` e i relativi blob da `git show <commit>:<percorso>`, letti come byte, ed eseguire il controllo CRC delle voci. I due archivi storici WP-002 e WP-002-R1 sono stati confrontati con gli SHA-256 rilevati all’avvio.

| Controllo eseguito | Esito osservato |
| --- | --- |
| Verifica del delta in indice con `git diff --cached --check` | Codice 0. |
| Blocco Python eseguito dalla copia estratta | 19 Markdown UTF-8, 128 collegamenti interni (29 con ancora), 12 sezioni canoniche, 9 clausole PS, 16 controlli e 12 domini MP tracciati. |
| Inventario, CRC e contenuto dello ZIP | 19 voci Markdown corrispondono ai 19 blob in inventario Git. Le CRC sono valide. |
| Verifica della baseline e della storia | Blob adottato identico al testo approvato. Rapporti storici identici ai rispettivi blob e SHA-256 dei due ZIP storici invariati. |

## Accettazione, limiti e stato

| Criterio del mandato | Riscontro |
| --- | --- |
| Approvazione di WP-002-R1, adozione identificabile e autorizzazione WP-003 | Decisione del Project Owner nel mandato, DEC-019 e verifica dell’identità del blob. |
| Standard completo e proporzionato | PS-01–PS-09, le dodici sezioni, classificazione O/C/F e possibilità di riusare riferimenti comuni. La matrice rende verificabile la copertura dei requisiti. |
| Template canonico, istruzioni e criteri di verifica | Corrispondenza delle dodici intestazioni, P90 compilato e checklist V01–V16. |
| Conformità e non conformità | P90 e i nove difetti richiesti, con controlli di confine aggiuntivi, esiti registrati e modifiche ripetibili. |
| Riferimenti e integrazioni con il Master Protocol | Tutti i dodici domini nella matrice. Ingresso, uscita, criteri e riscontri espongono riferimenti documentali per i mandati successivi. |
| Registri, rapporto e pacchetto | Inventario, controlli di integrità e contenuti estratti verificabili per la revisione. |

La lettura documentale verifica applicabilità e completezza strutturale nei casi esaminati. La sufficienza delle evidenze di una futura esecuzione dipenderà dal suo rischio e perimetro. Workflow, Quality Gate, Evidence & Traceability e P00 attendono i rispettivi mandati. Lo standard proposto WP-003 è **READY FOR REVIEW**. Revisione, approvazione e adozione spettano ai ruoli competenti.
