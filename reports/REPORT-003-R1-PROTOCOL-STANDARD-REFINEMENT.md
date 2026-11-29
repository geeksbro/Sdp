# REPORT-003-R1 — Protocol Standard Refinement & Compliance Validation

**SDP 0.1.0 (Foundation)** · 30 novembre 2026 · **READY FOR REVIEW**

## Mandato e baseline

La revisione indipendente della prima consegna WP-003 ha comunicato **CHANGES REQUESTED** dopo averne confermato l’integrità strutturale. Il Project Owner ha autorizzato WP-003-R1 per OBS-014–OBS-016. All’avvio Git indicava `D:/Brain/04-Experiments/ex` come radice, ramo `main`, working tree pulita, zero remote e HEAD `85c9ff6644ba753b771da5356a62e5ede350d158`. Il report originale e lo ZIP WP-003 conservano gli esiti precedenti. [Mandato correttivo](../work-packages/WP-003-R1-PROTOCOL-STANDARD-REFINEMENT.md) · [Rapporto storico](REPORT-003-PROTOCOL-STANDARD.md)

La baseline resta il Master Protocol 0.1.0 adottato tramite WP-002-R1, blob Git `d5c51e924e13cd168523bb6a9e608254e1c29978`. Il candidato PS mantiene l’edizione proposta 0.1.0 identificata dalla revisione WP-003-R1. La correzione rende espliciti requisiti che incidevano sulla verifica strutturale, in particolare le famiglie C vuote e le categorie EV. Un documento redatto sul candidato precedente può richiedere l’aggiunta di tali informazioni. L’adozione di PS è ancora in attesa di decisione. [Registro delle decisioni](../DECISIONS.md) · [Stato del progetto](../PROJECT-STATUS.md)

## Osservazioni, interventi e riscontri

| Rilievo | Anomalia riscontrata | Intervento | Evidenza |
| --- | --- | --- | --- |
| OBS-014 | PS-02 richiedeva motivazione per i C inattivi, ma le tabelle 04 e 07 consentivano il silenzio. In 09 la categoria C non era rappresentata. In 10 mancava un campo dedicato agli impedimenti specifici | PS-02 stabilisce una nota per famiglia vuota e dato o motivo per i C espliciti. PS-07 distingue la definizione dal fatto osservato in esecuzione. PS-08 esplicita i dati dell’impedimento locale. Template, guida, V01, V07, V10, V13, V14 ed esempi recepiscono gli stessi campi | [Matrice O/C/F](evidence/WP-003-R1-MATRICE-OCF.md) · [Casi C01, C03–C10](evidence/WP-003-R1-CASI-VALIDAZIONE.md) |
| OBS-015 | Il rapporto originario aggregava V01–V16 in un solo giudizio su P90 | Ogni controllo ha documento e revisione, clausola, metodo, posizione, atteso, osservato, esito, inapplicabilità e limiti. I casi storici sono stati ripetuti sul candidato revisionato | [Registro V01–V16](evidence/WP-003-R1-REGISTRO-V01-V16.md) · [Riesecuzione dei casi](evidence/WP-003-R1-CASI-VALIDAZIONE.md) |
| OBS-016 | P90 esercitava un solo percorso locale | P91 usa il template esistente per catalogazione e restituzione, con ruoli aggiuntivi, dati condizionali, decisione sull’avviso, blocco per versione e risoluzione ordinaria | [P91-ILL-1](../protocols/examples/P91-verifica-pacchetto.md) · [Verifica individuale P91](evidence/WP-003-R1-REGISTRO-V01-V16.md#p91--riscontri-del-riesame) |

DEC-024 mantiene la struttura di DEC-020 e precisa l’inapplicabilità per campo, famiglia e singola esecuzione. Una nota di famiglia evita record fittizi per elementi assenti. La categoria EV esplicita il caso in cui un riscontro diventa necessario. DEC-025 registra la destinazione delle prove e la natura didattica dei due esempi. Le 12 sezioni di PS-02, gli ID PS-01–PS-09 e le convenzioni di identificazione e versione restano il riferimento per leggere il delta. [Standard](../protocols/PROTOCOL-STANDARD.md) · [Template](../protocols/PROTOCOL-TEMPLATE.md) · [Istruzioni e checklist](../protocols/COMPILAZIONE-E-VALIDAZIONE.md)

## Riscontro sullo standard e proporzionalità

Il Protocol Standard è la fonte strutturale per i protocolli operativi Pnn. Il riesame del candidato applica le stesse esigenze sostanziali di identificazione, responsabilità, applicabilità e verificabilità ai documenti che lo rendono utilizzabile. La conformità formale alle dodici sezioni e alla numerazione Pnn è esercitata su P90 e P91, i due documenti che appartengono alla classe di protocolli descritta in PS-01–PS-03.

| Controllo sul candidato | Metodo e riscontro |
| --- | --- |
| PS-01 e PS-03 · Autorità, identità e linguaggio | Controllate l’identità della proposta 0.1.0 WP-003-R1, le parole chiave nella parte prescrittiva e i rimandi MP rispetto alla baseline DEC-019. Titoli PS conservati come riferimenti alla fonte strutturale. |
| PS-02 · Struttura e categorie | Confrontata ogni voce della tabella normativa con la posizione nel template e in P90. Verificata la rappresentazione opposta delle famiglie C in P91 e l’omissione lecita di F in P90. Il controllo copre anche gli atti parziali in C10. |
| PS-04 e PS-05 · Mandato, ingresso e ruoli | Per il candidato, il mandato correttivo e DEC-019 identificano input e perimetro. L’Implementation Engineer registra la verifica. Il Reviewer e il Project Owner mantengono i rispettivi giudizi. Nei due esempi le assegnazioni fittizie conducono dall’ingresso all’uscita. |
| PS-06 e PS-07 · Output, criteri e prove | Gli output effettivi della revisione sono elencati nel mandato e collegati ai criteri nella presente relazione. I registri danno metodo, riscontro, risultato e limiti. La corrispondenza fra dati e conclusione è verificabile in E-01, E-11 ed E-12. |
| PS-08 · Impedimenti ed eccezioni | Verificata la separazione tra rinvio generale, impedimento locale e deroga in template ed esempi. In C08 il dato mancante resta bloccante. In E-11 la ripresa conserva G1 e richiede riscontro G2. N09 e N09b esercitano il limite della deroga. |
| PS-09 · Revisione e storico | Il precedente CHANGES REQUESTED, la revisione corrente, i risultati del controllo strutturale e la futura decisione indipendente sono identificati separatamente. Rapporti e pacchetti storici conservati. |

P90 compilato richiede due input O, un output O, un criterio e una prova O. Le tre famiglie C vuote sono motivate con una nota ciascuna. P91 conserva lo stesso scheletro e aggiunge le sole voci richieste dai suoi percorsi. Il confronto ha verificato che la procedura e le prove si possono ricostruire senza introdurre sezioni o un sistema di esecuzione.

| Caso | Applicazione dei criteri |
| --- | --- |
| P90 E-01 | Ordine D-02, D-01. Titoli e versioni coincidono in entrambe le righe del confronto CA-01. OUT-01 e EV-01 sostengono l’unica conclusione locale. |
| P91 E-11 · CATALOGA | CA-01 verifica identità, profilo e G2 usato. G1 sospende OUT-02 e il secondo riscontro G2 autorizza la ripresa nel medesimo ramo. CA-02 riscontra due nomi in ordine, indice.md e nota.txt, con estensioni ammesse. Conclusione positiva. |
| P91 E-12 · RESTITUISCI | IN-03 attivo. CA-03 riscontra PK-11/r1, META e il fatto riportato nella scheda. EV-03 conserva revisione e decisione fittizie sull’avviso r1. Conclusione alternativa con OUT-03. Uno stesso fatto registrato motiva l’inattività di OUT-02, CA-02 ed EV-02. |

## Verifiche riproducibili

Il riesame dell’Implementation Engineer è documentale. Per ripeterlo, aprire le revisioni P90-ILL-2 e P91-ILL-1 ed eseguire i metodi del registro V01–V16. Applicare poi le modifiche descritte nei casi su copie pulite e confrontare le posizioni con gli esiti riportati. I controlli locali dei dati hanno anche ricostruito le modifiche isolate e confrontato i valori dei tre riscontri illustrativi. Gli esercizi normativi e le assegnazioni dei ruoli rimangono illustrativi. [Specifiche dei casi](../protocols/examples/CASI-NON-CONFORMI.md) · [Esiti osservati](evidence/WP-003-R1-CASI-VALIDAZIONE.md)

Dalla radice estratta dello ZIP, eseguire questo blocco con Python 3 per controllare inventario, riferimenti Markdown in linea, struttura e indici delle evidenze. I confronti di merito si ripetono con i registri.

```python
import hashlib
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path.cwd()
docs = {p: p.read_text(encoding="utf-8") for p in root.rglob("*.md")
        if ".git" not in p.relative_to(root).parts}
assert len(docs) == 25
prose = {p: re.sub(r"^\x60{3}[^\n]*\n.*?^\x60{3} *$", "", t, flags=re.M | re.S)
         for p, t in docs.items()}

def anchors(text):
    return {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            for title in re.findall(r"^#{1,6} (.+)$", text, re.M)}

links = fragments = 0
for source, text in prose.items():
    for target in re.findall(r"\]\(([^)]+)\)", text):
        uri = urlsplit(target)
        if uri.scheme or uri.netloc:
            continue
        path = (source.parent / unquote(uri.path)).resolve() if uri.path else source
        assert path.is_relative_to(root) and path.is_file(), (source, target)
        links += 1
        if uri.fragment:
            assert path in prose and unquote(uri.fragment) in anchors(prose[path]), (source, target)
            fragments += 1

p = root / "protocols"
standard = prose[p / "PROTOCOL-STANDARD.md"]
template = prose[p / "PROTOCOL-TEMPLATE.md"]
guide = prose[p / "COMPILAZIONE-E-VALIDAZIONE.md"]
p90 = prose[p / "examples/P90-dossier-documentale.md"]
p91 = prose[p / "examples/P91-verifica-pacchetto.md"]
sections = re.findall(r"^\| (\d{2} [^|]+) \|", standard, re.M)
assert len(sections) == 12
assert all(re.findall(r"^## (\d{2} .+)$", doc, re.M) == sections for doc in (template, p90, p91))
rules = re.findall(r"^## (PS-\d{2}) —", standard, re.M)
assert rules == [f"PS-{n:02d}" for n in range(1, 10)]
checks = re.findall(r"^\| (V\d{2}) \|", guide, re.M)
assert checks == [f"V{n:02d}" for n in range(1, 17)]
for sample, expected in [(p90, [(2,0,0),(1,0,0),(1,0,0)]),
                         (p91, [(2,1,1),(1,2,0),(1,4,0)])]:
    assert "{{" not in sample
    for (prefix, label), totals in zip([("IN","Input"), ("OUT","Output"), ("EV","Evidenze")], expected):
        rows = re.findall(r"^\| " + prefix + r"-\d{2} [^|\n]+ \| ([OCF])[^|\n]* \|", sample, re.M)
        assert tuple(rows.count(c) for c in "OCF") == totals
        marker = f"**{label} condizionali**"
        assert marker in template
        assert sample.count(marker + " Non applicabile — ") == int("C" not in rows)

e = root / "reports/evidence"
matrix = prose[e / "WP-003-R1-MATRICE-OCF.md"]
fields = re.findall(r"^\| (\d{2}\.\d+) [^|]+ \| ([OCF]) \|", matrix, re.M)
assert len(fields) == len({key for key, _ in fields})
assert {key[:2] for key, _ in fields} == {f"{n:02d}" for n in range(13)}
assert {category for _, category in fields} == set("OCF")
ledger = prose[e / "WP-003-R1-REGISTRO-V01-V16.md"]
for portion in re.split(r"^## P91 .+\n", ledger, maxsplit=1, flags=re.M):
    assert re.findall(r"^\| (V\d{2}) \|", portion, re.M) == checks
p90_rows = re.findall(r"^\| V\d{2} \| P90 .* \|$", ledger, re.M)
assert all(len(row.strip("|").split("|")) == 10 for row in p90_rows)
assert len(p90_rows) == 16
cases = prose[p / "examples/CASI-NON-CONFORMI.md"]
case_results = prose[e / "WP-003-R1-CASI-VALIDAZIONE.md"]
ids = re.findall(r"^\| ([NC]\d{2}b?) ·", cases, re.M)
observed = re.findall(r"^\| ([NC]\d{2}b?)(?:a/b(?:/c)?)? ·", case_results, re.M)
assert ids == observed and len(ids) == 24

master = (root / "MASTER-PROTOCOL.md").read_bytes()
git_blob = b"blob " + str(len(master)).encode() + b"\0" + master
assert hashlib.sha1(git_blob).hexdigest() == "d5c51e924e13cd168523bb6a9e608254e1c29978"
mp = prose[root / "MASTER-PROTOCOL.md"]
domains = re.findall(r"^## (MP-\d{2}) ", mp, re.M)
mp_clauses = re.findall(r"^\*\*(MP-\d{2}\.\d+) — ", mp, re.M)
for text in [standard, template, guide, p90, p91, matrix, ledger, cases, case_results]:
    assert set(re.findall(r"\bMP-\d{2}(?:\.\d+)?\b", text)) <= set(domains + mp_clauses)
    assert set(re.findall(r"\bPS-\d{2}\b", text)) <= set(rules)
    assert set(re.findall(r"\bV\d{2}\b", text)) <= set(checks)
print(f"{len(docs)} Markdown, {links} link interni ({fragments} con ancora)")
print(f"{len(sections)} sezioni, {len(rules)} clausole PS, {len(fields)} righe O/C/F, "
      f"{len(checks)} controlli per esempio, {len(ids)} casi documentali, {len(domains)} domini MP")
```

Lo ZIP si genera dal commit di consegna con `git -c core.autocrlf=false archive --format=zip --output=SDP-0.1.0-WP-003-R1-review.zip HEAD`. Il commento ZIP riporta il commit. L’integrità si verifica confrontando inventario e byte con `git ls-tree -r --name-only <commit>` e `git show <commit>:<percorso>`, oltre al controllo CRC. Per il confronto storico, la prima consegna WP-003 è identificata da `85c9ff6` e lo ZIP originale ha SHA-256 `b92a0c209a6d1b8c2b90b10954bddb41a97d81bbd0becf965d0753f89c042598`.

| Controllo tecnico eseguito | Esito osservato |
| --- | --- |
| `git diff --cached --check` | Codice 0. |
| Blocco Python dalla copia estratta di R1 | 25 Markdown, 171 riferimenti interni di cui 32 con ancora, 12 sezioni canoniche, 9 clausole PS, 57 righe O/C/F, 16 controlli per esempio, 24 casi e 12 domini MP. |
| ZIP e baseline | Tutte le CRC valide. Le 25 voci Markdown coincidono con i blob Git. Il blob Master coincide con WP-002-R1. |
| Consegne storiche | Rapporti e mandati precedenti identici ai blob iniziali, tre ZIP storici con SHA-256 invariato. La verifica ripetuta sullo ZIP WP-003 originale ha restituito 19 Markdown, 128 collegamenti interni e 29 ancore, come nella prima consegna. |

## Accettazione e stato finale

| Criterio | Riscontro |
| --- | --- |
| 1. O/C/F allineati | Matrice campo per campo, attraversata per template e P90, con P91 per le famiglie C attive. |
| 2. Inapplicabilità determinabile | PS-02 e PS-07 chiariscono documento, famiglia ed esecuzione. C03–C10 verificano il confine tra inapplicabilità e dato mancante. |
| 3. V01–V16 con prove individuali | Sedici registrazioni riproducibili per P90-ILL-2. P91-ILL-1 ha un secondo riepilogo individuale dei sedici controlli. |
| 4. Nove difetti ancora rilevabili | Riesecuzione N01–N09, tutti individuati. |
| 5. Caso semplice e complesso | P90 E-01 e P91 E-11/E-12. Riscontri per criteri, due conclusioni, impedimento e ripresa. |
| 6. Riferimenti interni validi | Verifica dei collegamenti e delle ancore dalla copia estratta, oltre al confronto semantico nei registri. |
| 7. Master Protocol invariato | Corrispondenza del blob e dei byte in indice e nello ZIP con la consegna WP-002-R1 approvata. |
| 8. Interventi tracciati alle osservazioni | Matrice OBS-014–OBS-016 nel rapporto e motivazioni in DEC-024–DEC-025. |
| 9. Regressioni note | Nessuna osservata nella riesecuzione dei casi storici, nel confronto degli ID e nelle verifiche di integrità. |
| 10. Risultati corrispondenti ai controlli | Confronti dei dati, posizioni e metodi documentati. Report e registri distinguono riesame documentale, verifica tecnica e dati fittizi. |

**WP-003-R1 è READY FOR REVIEW.** Lo stato documenta la prontezza del candidato per la revisione indipendente. La decisione di approvazione e la successiva adozione rimangono in carico al Project Owner. WP-004 e i mandati seguenti richiedono autorizzazioni separate.
