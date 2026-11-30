"""Read-only validation of the WP-005 documentary model and its fixtures."""

from itertools import product
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
QUALITY = ROOT / "quality"
EVIDENCE = ROOT / "reports" / "evidence"
GUARDS = {"AVV", "ESE", "PRO", "RIV", "APP", "RIP", "POS"}
TRUTHS = {"V", "F", "?"}
GATE_RESULTS = {"PASS", "PASS_WITH_EXCEPTION", "FAIL", "INDETERMINATE", "NOT_APPLICABLE"}


def read(path):
    return path.read_text(encoding="utf-8")


def rows(text):
    for line in text.splitlines():
        if line.startswith("| ") and line.endswith(" |"):
            yield [cell.strip() for cell in line[1:-1].split("|")]


def select(text, pattern):
    return [row for row in rows(text) if re.fullmatch(pattern, row[0])]


def unique(records):
    index = {row[0]: row[1:] for row in records}
    assert len(index) == len(records), "Identificativi duplicati"
    return index


def load_model():
    result_doc = read(QUALITY / "RESULTS.md")
    agg = select(result_doc, r"AG\d{2}")
    assert [row[0] for row in agg] == [f"AG{i:02}" for i in range(1,8)]
    assert all(len(row) == 7 and row[-1] in GATE_RESULTS for row in agg)
    assert all(row[1] in {"A", "N", "?", "*"} and set(row[2:6]) <= {"0", "1", "*"} for row in agg)
    assert [row[0] for row in select(result_doc, r"CC\d{2}")] == [f"CC{i:02}" for i in range(1,7)]
    integration = read(QUALITY / "LIFECYCLE-INTEGRATION.md")
    profiles = {row[0]: row[1:] for row in rows(integration) if row[0] in GUARDS}
    assert set(profiles) == GUARDS and len([r for r in rows(integration) if r[0] in GUARDS]) == 7
    assert all(len(row) == 5 and all(row) for row in profiles.values())
    accept_exception = {g for g, r in profiles.items() if "PASS_WITH_EXCEPTION" in r[1]}
    assert accept_exception == {"PRO", "RIP"}
    transitions = unique(select(read(ROOT / "lifecycle" / "TRANSIZIONI.md"), r"TE\d{2}"))
    included = [(row[0], row[1]) for row in select(integration, r"TE\d{2}") if len(row) == 4 and all(row)]
    expected = {(ident, g) for ident, rec in transitions.items() for g in rec[3].split(",") if g in GUARDS}
    assert set(included) == expected and len(included) == len(expected), "Matrice lifecycle incompleta"
    return agg, accept_exception, transitions, included


def aggregate(matrix, facts):
    for ident, *rest in matrix:
        match, result = rest[:-1], rest[-1]
        if all(expected == "*" or expected == actual for expected, actual in zip(match, facts)):
            return ident, result
    raise AssertionError(f"Nessuna riga AG per {facts}")


def assert_aggregation(matrix):
    visited = set()
    combinations = 0
    for mode, neg, doubt, active, covered in product(("A", "N", "?"), *[("0","1")]*4):
        if mode == "N" and (neg, doubt, active, covered) != ("0","0","0","0"):
            continue
        if covered == "1" and active == "0":
            continue
        combinations += 1
        ident, result = aggregate(matrix, (mode, neg, doubt, active, covered))
        visited.add(ident)
        if mode == "N":
            assert result == "NOT_APPLICABLE"
        elif neg == "1":
            assert result == "FAIL", "Un requisito negativo non è compensabile"
        elif mode == "?" or doubt == "1" or active == "0":
            assert result == "INDETERMINATE", "I dati indeterminati o l'insieme vuoto non bastano"
        else:
            assert result == ("PASS_WITH_EXCEPTION" if covered == "1" else "PASS")
    assert visited == {row[0] for row in matrix}
    return combinations


def contribution(check, exceptions):
    _, _, app, basis, history, validity, proof, version, exception, _ = check
    assert app in {"A", "N", "?"} and basis in TRUTHS
    assert history in {"PASS", "FAIL", "NOT_EXECUTED", "INDETERMINATE", "—"}
    assert validity in {"VALID", "INVALID", "UNKNOWN", "NOT_EVALUATED"}
    assert proof in {"SUFFICIENT", "MISSING", "INSUFFICIENT", "UNKNOWN", "CONFLICT", "NONE"}
    assert version in {"CURRENT", "NEW_OK", "NEW_NO"}
    assert exception == "—" or exception in exceptions
    if app == "N" and basis == "V":
        return "ESCLUSO"
    if app == "?" or basis != "V" or proof == "CONFLICT":
        return "DUBBIO"
    usable = validity == "VALID" and proof == "SUFFICIENT" and version != "NEW_NO"
    if history == "PASS" and usable:
        return "SOSTENUTO"
    deficient = (
        (history == "FAIL" and usable) or history == "NOT_EXECUTED"
        or validity == "INVALID" or proof in {"MISSING", "INSUFFICIENT"} or version == "NEW_NO"
    )
    if deficient and exception != "—" and all(value == "V" for value in exceptions[exception]):
        return "COPERTO"
    return "NEGATIVO" if deficient else "DUBBIO"


def gate_facts(mode, basis, completeness, results):
    assert mode in {"A", "N", "?"} and {basis, completeness} <= TRUTHS
    if basis != "V" or (mode == "N" and (set(results) - {"ESCLUSO"} or completeness != "V")):
        mode = "?"
    neg = "NEGATIVO" in results or completeness == "F"
    doubt = "DUBBIO" in results or completeness == "?"
    active = bool({"SOSTENUTO", "NEGATIVO", "COPERTO"} & set(results))
    covered = "COPERTO" in results
    return (mode, *("1" if item else "0" for item in (neg, doubt, active, covered)))


def conjunction(values):
    assert set(values) <= TRUTHS
    return "F" if "F" in values else "?" if "?" in values else "V"


def guard_value(result, guard, base, accept_exception):
    if result == "PASS_WITH_EXCEPTION" and guard not in accept_exception:
        return "F"
    evidence = {
        "PASS": "V", "PASS_WITH_EXCEPTION": "V", "FAIL": "F",
        "INDETERMINATE": "?", "NOT_APPLICABLE": "V",
    }
    # For NOT_APPLICABLE, Base must cover the rest of the guard independently.
    return conjunction([evidence[result], base])


def read_cases(matrix, accept_exception, transitions, included):
    sections = re.split(r"^## (Q\d{2}) — [^\n]+\n", read(EVIDENCE / "WP-005-SCENARI.md"), flags=re.M)
    case_ids = sections[1::2]
    assert case_ids == [f"Q{i:02}" for i in range(1,42)]
    exceptions = unique(select(sections[0], r"X\d{2}"))
    assert len(exceptions) == 8 and all(len(x) == 8 and set(x) <= TRUTHS for x in exceptions.values())
    total_checks = 0
    outcomes = []
    ag_rules = set()
    seen_guards = set()
    outcome_count = {"AMMESSO":0, "NEGATO":0, "IN_ATTESA":0}
    for ident, section in zip(case_ids, sections[2::2]):
        normal = list(rows(section))
        assert len(normal) >= 6 and "**Fondamento.**" in section, ident
        state, trans, guard, actor, mode, basis, completeness, base, aut, lib, other, exp_gate, exp_value, exp_decision = normal[2]
        checks = select(section, r"CHK-\d{2}")
        assert len(checks) == len(normal)-5 and all(len(row) == 10 and re.fullmatch(r"CA-\d{2}", row[1]) for row in checks)
        unique(checks)
        assert (trans, guard) in included, ident
        official = transitions[trans]
        origins, required, necessary_role = set(official[0].split(",")), set(official[3].split(",")), official[4]
        assert state in origins and all((v in TRUTHS) if key in required else v == "—"
                                        for key, v in (("AUT",aut), ("LIB",lib))), ident
        results = [contribution(check, exceptions) for check in checks]
        assert results == [check[-1] for check in checks], (ident, results)
        rule, result = aggregate(matrix, gate_facts(mode, basis, completeness, results))
        value = guard_value(result, guard, base, accept_exception)
        rest = conjunction([value, other, *[v for v in (aut,lib) if v != "—"]])
        decision = "NEGATO" if actor != necessary_role or rest == "F" else "IN_ATTESA" if rest == "?" else "AMMESSO"
        assert (result, value, decision) == (exp_gate, exp_value, exp_decision), (ident,result,value,decision)
        destination = official[1] if decision == "AMMESSO" and official[1] != "=" else state
        outcomes.append([ident, rule, result, value, decision, destination, ", ".join(results)])
        ag_rules.add(rule)
        seen_guards.add(guard)
        total_checks += len(checks)
        outcome_count[decision] += 1
    assert ag_rules == {row[0] for row in matrix} and seen_guards == GUARDS
    recorded = EVIDENCE / "WP-005-RISCONTRI.md"
    if recorded.is_file():
        assert select(read(recorded), r"Q\d{2}") == outcomes, "Riscontri registrati diversi"
    return outcomes, total_checks, outcome_count


def examples():
    standard = read(QUALITY / "STANDARD.md")
    qv = select(standard, r"QV\d{2}")
    assert [row[0] for row in qv] == [f"QV{i:02}" for i in range(1,15)]
    definitions = re.findall(r"^\| (D\d [^|]+) \|", standard, re.M)
    executions = re.findall(r"^\| (E\d [^|]+) \|", standard, re.M)
    assert len(definitions) == 5 and len(executions) == 6
    for template, expected in [("DEFINITION-TEMPLATE.md",definitions), ("EXECUTION-TEMPLATE.md",executions)]:
        assert re.findall(r"^## (.+)$", read(QUALITY/template), re.M) == expected
    categories = unique(select(read(QUALITY / "CONTROL-CATALOG.md"), r"CAT-\d{2}"))
    assert set(categories) == {f"CAT-{i:02}" for i in range(1,16)}
    simple = read(QUALITY / "examples" / "G-901-DOSSIER.md")
    complex_case = read(QUALITY / "examples" / "G-902-ARCHIVIO.md")
    for doc in (simple, complex_case):
        assert "{{" not in doc and re.findall(r"^## (.+)$", doc, re.M) == definitions + executions
        d3 = doc.split("## D3 ",1)[1].split("## D4 ",1)[0]
        e3 = doc.split("## E3 ",1)[1].split("## E4 ",1)[0]
        configured = unique(select(d3, r"CHK-\d{2}"))
        observed = unique(select(e3, r"CHK-\d{2}"))
        assert set(configured) == set(observed) and len(configured) > 0
        assert all(len(r) == 7 and r[0] in categories and all(r) for r in configured.values())
        assert all(len(r) == 6 and all(r) for r in observed.values())
        assert all(section.strip() for section in re.split(r"^## [DE]\d .+$", doc, flags=re.M))
    p90 = read(ROOT / "protocols" / "examples" / "P90-dossier-documentale.md")
    source_values = select(p90, r"D-\d{2}")
    assert source_values == select(simple, r"D-\d{2}")
    assert [row[0] for row in source_values] == ["D-02","D-01"]
    assert all(len(row) == 3 and row[1] == row[2] for row in source_values)
    archive = select(complex_case, r"T\d")
    assert len(archive) == len(unique(archive)) == 2
    assert all(len(row) == 4 and row[1] == row[2] and Path(row[1]).suffix in {".txt",".md"} for row in archive)
    missing = [row for row in archive if row[3] == "assente"]
    assert len(missing) == 1
    compensation = re.search(r"^Catalogo compensativo K17/r1, unica riga per T2\. (.+)\.$", complex_case, re.M)
    assert compensation and compensation.group(1).split(" · ") == [missing[0][0],"A-17/r2",missing[0][1],"it"]
    assert all(term in complex_case for term in ("FAIL R-ARC-02","ACC-ARC-17","ACC-ARC-08","PASS_WITH_EXCEPTION","NAPR"))
    return len(categories)


def references():
    mp = read(ROOT / "MASTER-PROTOCOL.md")
    ps = read(ROOT / "protocols" / "PROTOCOL-STANDARD.md")
    lc = read(ROOT / "lifecycle" / "LIFECYCLE.md")
    qg = read(QUALITY / "QUALITY-GATE-SYSTEM.md")
    sources = set(re.findall(r"^## ((?:MP|PS|LC|QG)-\d{2}) ", "\n".join((mp, ps, lc, qg)), re.M))
    sources.update(re.findall(r"^\*\*(MP-\d{2}\.\d+) —", mp, re.M))
    sources.update(row[0] for row in select(read(ROOT / "lifecycle" / "TRANSIZIONI.md"), r"T[MEI]\d{2}"))
    sources.update(row[0] for row in select(read(ROOT / "lifecycle" / "INVARIANTI.md"), r"INV\d{2}"))
    for path in [*QUALITY.rglob("*.md"), EVIDENCE / "WP-005-SCENARI.md",
                 ROOT / "reports" / "REPORT-005-QUALITY-GATE-SYSTEM.md"]:
        references = set(re.findall(r"\b(?:(?:MP|PS|LC|QG)-\d{2}(?:\.\d+)?|T[MEI]\d{2}|INV\d{2})\b", read(path)))
        assert references <= sources, (path, references - sources)


def main():
    matrix, accept_exception, transitions, included = load_model()
    combinations = assert_aggregation(matrix)
    outcomes, checks, counts = read_cases(matrix, accept_exception, transitions, included)
    categories = examples()
    references()
    print(f"Struttura: {len(matrix)} righe AG, {combinations} combinazioni astratte, "
          f"{len(included)} coppie transizione-guardia, {categories} categorie, 2 esempi.")
    print(f"Scenari: {len(outcomes)}, {checks} controlli, "
          f"{counts['AMMESSO']} ammessi, {counts['NEGATO']} negati, {counts['IN_ATTESA']} in attesa.")
    for row in outcomes:
        print("| " + " | ".join(row) + " |")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Eseguire Python senza ottimizzazione per abilitare le verifiche.")
    main()
