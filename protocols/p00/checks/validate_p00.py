"""Check P00 documentation and replay synthetic cases without writing to the repository."""

import argparse
from collections import defaultdict
from copy import deepcopy
import json
from pathlib import Path
import re
from runpy import run_path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
P00 = ROOT / "protocols" / "p00"
EXAMPLES = P00 / "examples"
RECEIPTS = ROOT / "reports" / "evidence"
TRUTH = {"V": True, "F": False, "?": None}


def read(path):
    return path.read_text(encoding="utf-8")


def data(path):
    return json.loads(read(path))


def rows(body, pattern):
    for line in body.splitlines():
        if line.startswith("|") and line.endswith("|"):
            cells = [cell.strip() for cell in line[1:-1].split("|")]
            if re.fullmatch(pattern, cells[0]):
                assert all(cells), ("Campo di tabella vuoto", cells)
                yield cells


def index(records, width):
    result = {}
    for key, *values in records:
        assert len(values) == width, ("Numero campi", key)
        assert key.casefold() not in {name.casefold() for name in result}, ("ID duplicato", key)
        result[key] = values
    return result


def field_ids(text, prefix):
    numbers = set()
    pattern = rf"\b{prefix}-(\d{{2}})(?:–(?:{prefix}-)?(\d{{2}}))?((?:/\d{{2}})*)"
    for first, last, extra in re.findall(pattern, text):
        numbers.update(range(int(first), int(last or first) + 1))
        numbers.update(int(item) for item in extra.split("/") if item)
    return {f"{prefix}-{number:02d}" for number in numbers}


def check_sources(lifecycle):
    protocol = read(ROOT / "protocols/P00-product-initiation.md")
    template = read(ROOT / "protocols/PROTOCOL-TEMPLATE.md")
    chapter = r"^## (.+)$"
    assert re.findall(chapter, protocol, re.M) == re.findall(chapter, template, re.M), "Sezioni PS"
    assert protocol.startswith("# P00 — Product Initiation\n") and "{{" not in protocol, "Identità PS"
    meta = index(rows(protocol, r"ID e titolo|Edizione, revisione e stato|Titolare e assegnazione|"
                     r"Standard applicato|Fonti normative|Decisione e attivazione \(C\)"), 1)
    assert len(meta) == 6 and meta["ID e titolo"] == ["P00 — Product Initiation"], "Metadati O/C"
    assert re.fullmatch(r"0\.1\.0 · WP-007/P00-R\d+ · Per revisione", meta["Edizione, revisione e stato"][0])
    assert "DEC-042" in meta["Titolare e assegnazione"][0] and "Non applicabile —" in meta["Decisione e attivazione (C)"][0]
    clauses = re.findall(r"^### (P00\.\d+) — .+$", protocol, re.M)
    assert clauses == [f"P00.{i}" for i in range(1, 9)], "Clausole PS"
    for body in re.split(r"^### P00\.\d+ — .+$", protocol, flags=re.M)[1:]:
        assert re.search(r"\b(MUST|SHOULD|MAY)\b", body), "Prescrizione PS"

    for family, width in [("IN", 5), ("OUT", 5), ("EV", 5)]:
        records = list(rows(protocol, rf"{family}-\d{{2}} .+"))
        fields = index([[key.split()[0], *tail] for key, *tail in records], width)
        assert any(r[0] == "O" for r in fields.values()), ("Famiglia O", family)
        assert any(r[0].startswith("C · ") for r in fields.values()), ("Famiglia C", family)
        assert all(re.fullmatch(r"[OF]|C · .+", r[0]) for r in fields.values()), family

    ca = index(rows(protocol, r"CA-\d{2}"), 5)
    ev = {key.split()[0] for key, *_ in rows(protocol, r"EV-\d{2} .+")}
    assert set(ca) == {f"CA-{i:02d}" for i in range(1, 17)}, "Criteri PS"
    assert all(field_ids(values[-1], "EV") and field_ids(values[-1], "EV") <= ev for values in ca.values())
    trace = index(rows(protocol, r"P00\.\d+"), 2)
    assert set(trace) == set(clauses)
    assert set().union(*(field_ids(values[0], "CA") for values in trace.values())) == set(ca)
    assert all(field_ids(values[1], "EV") and field_ids(values[1], "EV") <= ev for values in trace.values())

    gate = read(P00 / "G0-CONCEPT-REVIEW.md")
    gate_template = read(ROOT / "quality/DEFINITION-TEMPLATE.md")
    assert re.findall(chapter, gate, re.M) == re.findall(chapter, gate_template, re.M), "Sezioni QG"
    assert gate.startswith("# G-000 — Concept Review\n"), "Identità G"
    checks = index(rows(gate, r"CHK-\d{2}"), 4)
    categories = {key for key, *_ in rows(read(ROOT / "quality/CONTROL-CATALOG.md"), r"CAT-\d{2}")}
    assert list(checks) == [f"CHK-{i:02d}" for i in range(1,13)], "Insieme G0"
    for number, (criterion, category, _, _) in enumerate(checks.values(), 1):
        assert criterion == f"CA-{number:02d}" and criterion in ca and category in categories, "Riferimento CHK/CA"
    g_template = read(P00 / "TEMPLATES.md")
    assert re.findall(r"^\| (E[1-6]) [^|]+ \(O\) \|", g_template, re.M) == [f"E{i}" for i in range(1,7)]
    integration = read(P00 / "INTEGRATION.md")
    mapping = index(rows(integration, r"T[MEI]\d{2}"), 4)
    assert list(mapping) == list(lifecycle), "Matrice LC"
    for code, item in lifecycle.items():
        states, guards, role, local = mapping[code]
        assert role == item.role and states == f"{','.join(item.origins)} → {item.target}", code
        assert set(guards.split(",")) == item.guards, code
        assert ("G0 per PRO" in local) == (code in {"TE03","TE07","TE09","TE12"}), code
    profile = index(rows(integration, r"AVV|ESE|PRO|RIV|APP|RIP|POS"), 1)
    assert len(profile) == 7
    return tuple(checks), set(ca)


def load_models():
    lifecycle = run_path(str(ROOT / "lifecycle/checks/validate_model.py"))
    quality = run_path(str(ROOT / "quality/checks/validate_model.py"))
    evidence = run_path(str(ROOT / "evidence/checks/validate_model.py"))
    _, catalog, _, _, _, _ = lifecycle["model"]()
    transitions = {item.id: item for item in catalog}
    matrix, exception_guards, _, _ = quality["load_model"]()
    relation_types, _, _ = evidence["model"]()
    return lifecycle, transitions, quality, matrix, exception_guards, relation_types


def cases_and_inputs():
    return data(RECEIPTS / "WP-007-CASI.json"), data(EXAMPLES / "SCENARIO-INPUTS.json")


def materialize(case, fixtures):
    record = deepcopy(fixtures[case["example"]])
    for path, value in case["changes"].items():
        target = record
        keys = path.split(".")
        for key in keys[:-1]:
            target = target[key]
        target[keys[-1]] = value
    return record


def assessments(doc):
    values = defaultdict(set)
    for dimension, value in doc["constraints"]:
        values[dimension].add(value)
    conflict = any(len(choices) > 1 for choices in values.values())
    problem, scope, goal, dimensions = (doc[key] for key in ("problem","scope","goal","dimensions"))
    version_scope = not set(scope["first"]).intersection(scope["excluded"])
    form = {"simple":"one-dossier", "complex":"indexed-dossier"}
    valid_form = scope.get("form") == form.get(scope.get("complexity"))
    correct_claims = all(claim["source"] and (claim["kind"] != "fact" or claim["proof"])
                         for claim in doc["claims"] if claim["material"])
    research = doc["research"]
    critical_gap = any(q["blocking"] and q["open"] for q in doc["questions"])
    risk = any(r["blocking"] and not r["handled"] for r in doc["risks"])
    feasibility = False if risk else None if dimensions["feasibility"] == "unknown-blocking" else True
    return (
        bool(problem["effect"] and problem["remedies"] and problem["effect"] != problem["solution"]),
        bool(doc["users"]["primary"] and doc["users"]["beneficiaries"]),
        None if doc["promise"] is None else doc["promise"] == doc["need"],
        bool(doc["principles"]) and not any(f["violates"] for f in doc["functions"]),
        all(goal[field] for field in ("context","observable","rule")),
        bool(scope["product"] and scope["first"] and scope["excluded"] and scope["priority"]) and version_scope,
        correct_claims and (not research["claimed"] or bool(research["performed"] and research["source"])),
        valid_form and all(dimensions.values()),
        bool(doc["alternatives"]) and not conflict,
        feasibility,
        all((doc["intake"]["source"], doc["intake"]["original"], goal["id"], doc["versions"]["current"])),
        not critical_gap,
    )


def evaluate_gate(doc, checks, models):
    _, _, quality, matrix, exception_guards, _ = models
    assessed = assessments(doc)
    assert len(assessed) == len(checks)
    omitted = doc.get("omissions", [])
    assert len(omitted) == len(set(omitted)) and set(omitted) <= set(checks), "Omissioni non valide"
    version = doc["versions"]
    same = version["tested"] == version["current"] == version["delivered"]
    current = "CURRENT" if same else "NEW_NO"
    details = {}
    for check, outcome in zip(checks, assessed):
        if check in omitted:
            continue
        historical = {True: "PASS", False: "FAIL", None: "INDETERMINATE"}[outcome]
        proof = "UNKNOWN" if outcome is None else "SUFFICIENT"
        item = (check, "CA-" + check[-2:], "A", "V", historical,
                "VALID" if same else "INVALID", proof, current, "—", "")
        details[check] = (historical, quality["contribution"](item, {}))
    facts = quality["gate_facts"]("A", "V", "F" if omitted else "V",
                                   [contribution for _, contribution in details.values()])
    ag, result = quality["aggregate"](matrix, facts)
    value = quality["guard_value"](result, "PRO", "V", exception_guards)
    return ag, result, value, details


def change_supported(change, versions):
    return bool(change and change["previous"] == versions["current"] and change["proposed"]
                and change["proposed"] != change["previous"] and change["reason"] and change["impact"])


def proof_of_judgment(doc, review, approval, version):
    roles = doc["mandate"]["roles"]
    review_ok = bool(review and review["version"] == version and review["qualified"])
    approval_ok = bool(approval and approval["version"] == version and approval["act"]
                       and approval["human"] and approval["independent"] and approval["actor"] == roles["AP"]
                       and roles["AP"] != roles["IE"])
    cancel = doc.get("cancel")
    cancel_ok = bool(cancel and cancel["human"] and cancel["actor"] == roles["PO"] and cancel["reason"])
    return review_ok, approval_ok, cancel_ok


def entrance(doc):
    if not doc["baseline"] or not doc.get("p00_adopted", True):
        return False, "BASELINE_P00_INEFFICACE"
    subject = doc.get("application", {})
    if subject.get("kind") == "bug-only":
        return False, "P00_INAPPLICABILE"
    if subject.get("kind") == "redefinition":
        if not (subject.get("previous") and subject.get("delta")):
            return False, "BASE_PRECEDENTE_ASSENTE"
        return True, "RIDEFINIZIONE_DOCUMENTATA"
    intake = doc["intake"]
    return bool(intake["original"] and intake["source"]), (
        "INPUT_SUFFICIENTE" if intake.get("initialProblem") and intake.get("initialGroup")
        else "DOMANDA_PRIORITARIA"
    )


def handoff_from(doc, checked, state, active):
    hf = doc["handoff"]
    assert set(hf["conditions"]) == {"AUT","RIP","APER"} and hf["authority"] == "RA", "Autorità di ripresa"
    assert state == "E2" and active and set(active) == set(doc["blockers"]), "Stato handoff difforme"
    assert doc["mandate"]["active"] and doc["namespace"] == hf["namespace"] and checked[1] == "FAIL"
    assignment = hf["assignment"]
    assert (assignment["actor"], assignment["role"], assignment["mandate"]) == (
        hf["receiver"], "IE", doc["mandate"]["id"]), "Assegnazione ricevente"
    assert set(assignment["scope"]) == {"read","check","authorized_questions"}
    example = read(EXAMPLES / doc["document"])
    for ident in [hf["id"], hf["gr"], hf["snapshot"], hf["at"], hf["receiver"], *hf["risks"], *active]:
        assert ident in example, ("Riferimento handoff", ident)
    for src in hf["sources"]:
        path = (EXAMPLES / src).resolve()
        assert not Path(src).is_absolute() and path.is_relative_to(P00) and path.is_file(), src
    return {"instance":doc["instance"], "phase":state, "version":doc["versions"]["current"],
            "objective":doc["goal"]["observable"], "mandate":doc["mandate"]["id"],
            "baseline":doc["baseline"], "gate":checked[1], "gr":hf["gr"], "snapshot":hf["snapshot"],
            "blockers":sorted(active), "next":"TE17", "receiver":hf["receiver"], "authority":hf["authority"],
            "conditions":hf["conditions"], "permitted":assignment["scope"],
            "restrictions":hf["restrictions"], "source_count":len(hf["sources"])}


def replay(doc, route, checks, models, handoff=False):
    lc, transitions, *_ = models
    mandate, versions, review, approval = (doc[key] for key in ("mandate","versions","review","approval"))
    phase = {"M":"NEW","E":"NEW"}
    causes = {}
    trace = []
    evaluation = None
    intent = doc["intent"]
    verdict = None
    pending_resume = False
    handoff_result = None
    for event in route:
        if event == "HANDOFF":
            assert handoff
            handoff_result = handoff_from(doc, evaluation, phase["E"], {key for key,s in causes.items() if s == "I0"})
            continue
        if event == "TE01-NEXT":
            other_facts = {"AUT": "implementation" in mandate["scope"], "LIB": True, "AVV": False}
            result = lc["decide"]([transitions["TE01"]], "RA", other_facts, "E0")
            trace.append((event,result))
            continue

        code, _, incident = event.partition(":")
        item = transitions[code]
        cycle = code[1]
        current = causes.get(incident,"NEW") if cycle == "I" else phase[cycle]
        assert item.role in mandate["roles"] or item.role == "RI", ("Autorità mancante", code)
        authorized = phase["M"] == "M1" and mandate["active"] and "product_initiation" in mandate["scope"]
        open_causes = {key for key, status in causes.items() if status == "I0"}
        rev_ok, act_ok, annul_ok = proof_of_judgment(doc, review, approval, versions["current"])
        change = versions["change"]
        can_change = change_supported(change, versions)
        proof = None if evaluation is None else TRUTH[evaluation[2]]
        if evaluation is not None and versions["current"] != versions["tested"]:
            proof = False
        facts = {
            "REG":bool(doc["instance"] and mandate["id"]),
            "CON":mandate["active"], "AUT":authorized,
            "LIB":not open_causes and not pending_resume,
            "AVV":entrance(doc)[0],
            "ESE":versions["delivered"] == versions["current"],
            "PRO":proof, "REV":True, "APR":True,
            "RIV":rev_ok and review["verdict"] == "REVIEW PASSED",
            "APP":act_ok and intent == "positive",
            "FAV":act_ok and approval["verdict"] == "APPROVE",
            "RIN":act_ok and approval["verdict"] == "DEFER",
            "RIF":act_ok and approval["verdict"] == "REFUSE",
            "COR":bool(can_change and change["in_scope"]), "CAM":can_change,
            "RICH":rev_ok and review["verdict"] == "CHANGES REQUESTED",
            "APER":intent not in {"refused","cancelled"},
            "ANN":annul_ok, "POS":intent == "positive", "NEG":intent in {"refused","cancelled"},
            "RIP":pending_resume and not open_causes,
            "IMP":incident in doc["blockers"], "ORD":incident in doc.get("resolutions", []),
        }
        result = lc["decide"]([item] if current in item.origins else [],item.role,facts,current)
        trace.append((event,result))
        if not result.startswith("A "):
            continue
        destination = item.destination(current)
        if cycle == "I":
            causes[incident] = destination
        else:
            phase[cycle] = destination
        if code == "TI01":
            pending_resume = True
        elif code == "TE17":
            pending_resume = False
        elif code == "TE02":
            evaluation = evaluate_gate(doc, checks, models)
        elif code in {"TE06","TE15"}:
            versions["archive"].append({"version":versions["current"],"result":evaluation[1],"ref":"GR-A-001"})
            versions["current"] = change["proposed"]
        elif code in {"TE09","TE11","TE14"}:
            intent = {"TE09":"positive","TE11":"refused","TE14":"cancelled"}[code]
        elif code in {"TE10","TE12","TE13"}:
            verdict = "RINVIATO" if code == "TE10" else {
                "positive":"POSITIVO","refused":"RIFIUTATO","cancelled":"ANNULLATO",
            }[intent]
    return phase["E"], evaluation, trace, verdict, handoff_result


def findings(doc, phase, gate, trace, verdict, handoff_result):
    decisions = dict(trace)
    outcomes = {k:v for k,v in decisions.items() if v.startswith("A ")}
    versions = doc["versions"]
    archive_pass = any(item["version"] == "r1" and item["result"] == "PASS" and item["ref"]
                       for item in versions["archive"])
    if gate is None:
        admissible, entrance_finding = entrance(doc)
        yield "AVVIO_NEGATO" if phase == "E0" and admissible else entrance_finding
        return

    yield "PRO_" + gate[2]
    yield from (f"{check}:{contribution}" for check, (_,contribution) in gate[3].items())
    yield from ("E03_OMESSO_" + check for check in doc.get("omissions", []))
    if verdict:
        yield verdict
    if len(doc["alternatives"]) >= 2:
        yield "ALTERNATIVA_TRACCIATA"
    if any(q["open"] for q in doc["questions"]) and not any(q["open"] and q["blocking"] for q in doc["questions"]):
        yield "QUESTIONI_NON_BLOCCANTI"
    if doc["scope"]["form"] == "one-dossier":
        yield "DOSSIER_UNICO"
    if doc["scope"]["form"] == "indexed-dossier":
        yield "DOSSIER_INDICIZZATO"
    if archive_pass and versions["current"] == "r2" and versions["tested"] == "r1":
        if "TE15" in outcomes:
            yield "R2_CON_STORICO_R1"
        if gate[1] == "FAIL":
            yield "R1_INUTILIZZABILE_STORICO_CONSERVATO"
    if "TE06" in outcomes and doc["review"]["verdict"] == "CHANGES REQUESTED" and archive_pass:
        yield "REVIEW_CORRETTIVA_CONSERVATA"
    if decisions.get("TE09") == "N E4" and "TE12" not in outcomes:
        yield "APPROVAZIONE_NEGATA"
    if decisions.get("TE07") == "N E3":
        yield "INOLTRO_NEGATO"
    if decisions.get("TE05") == "N E2":
        yield "SCORCIATOIA_NEGATA"
    if decisions.get("TE15") == "N E3" and not versions["change"]["in_scope"]:
        yield "CAMBIO_FUORI_MANDATO"
    if decisions.get("TE01-NEXT") == "N E0":
        yield "SUCCESSIVO_N_E0"
    if handoff_result and handoff_result["phase"] == "E2" and len(handoff_result["blockers"]) == 2:
        yield "HANDOFF_E2_2_CAUSE"
    if gate[1] == "FAIL" and any(value == "DUBBIO" for _,value in gate[3].values()):
        yield "DUBBIO_CONSERVATO"
    attempts = [result for event,result in trace if event == "TE17"]
    if attempts == ["N E2","A TE17 E2"] and "TE03" in outcomes:
        yield "RIPRESA_DOPO_TUTTE_LE_CAUSE"


def record_kind(key):
    local = key.split("::")[-1]
    label = local.split("-")[0]
    if local.startswith("ART-"):
        return "ARTIFACT_VERSION" if "@" in local else "ARTIFACT"
    return {"SRC":"SOURCE","OBI":"REQUIREMENT","REQ":"REQUIREMENT","CA":"CRITERION",
            "IMP":"IMPLEMENTATION","MAN":"MANDATE","GR":"GATE_RESULT","I":"IMPEDIMENT",
            "VFY":"VERIFICATION","EV":"EVIDENCE","VR":"RESULT","SNAP":"SNAPSHOT",
            "REV":"REVIEW","APP":"APPROVAL","DC":"DECISION","CLAIM":"CLAIM"}[label]


def has_path(links, start, relations, finish, reverse=False):
    visited = {start}
    for relation in relations:
        visited = {target if not reverse else source for source,code,target in links if code == relation
                   and (source if not reverse else target) in visited}
    return finish in visited


def examples_match(fixtures, cases, checks, criteria, models):
    relation_types = models[-1]
    for letter, doc in fixtures.items():
        example = read(EXAMPLES / doc["document"])
        assert doc["intake"]["original"] in example and doc["baseline"].startswith("simulated-"), ("Originale",letter)
        assert "simulati" in example
        assert f"{doc['namespace']}::ART-VISION@{doc['versions']['current']}" in example, ("Versione dossier",letter)
        result = evaluate_gate(doc, checks, models)
        definitions = index(rows(example, r"CHK-\d{2} / CA-\d{2}"), 4)
        assert len(definitions) == len(checks)
        for pair, (history, observed, reference, contribution) in definitions.items():
            check, criterion = pair.split(" / ")
            assert check in checks and criterion in criteria and check[-2:] == criterion[-2:]
            numeric = check[-2:]
            historical, expected_contribution = result[-1][check]
            assert history == f"VR-{letter}-{numeric} · {historical}" and contribution == expected_contribution, (letter, check)
            assert re.fullmatch(rf"\[EV-{letter}-{numeric}\]\(#[^)]+\)", reference), reference
            assert len(observed) > 15
        assert f"{result[0]}{', ' if letter == 'A' else ' '}{result[1]}" in example
        identifiers = index(rows(example, rf"TL-{letter}-\d+"), 4)
        links = set()
        for source, relation, target, _ in identifiers.values():
            lhs, rhs = relation_types[relation]
            assert record_kind(source) in lhs and record_kind(target) in rhs, (letter, relation, source, target)
            assert (source,relation,target) not in links, ("Relazione doppia",letter)
            links.add((source,relation,target))
        criterion = f"P00::CA-{'01' if letter == 'A' else '09'}@0.1.0"
        vfy = f"VFY-{letter}-{criterion.split('@')[0][-2:]}"
        origin, decision = f"SRC-{letter}@r1", f"DC-{letter}-001"
        lead = ["L01","L02","L07"]
        tail = ["L09","L10","L13","L14","L15"]
        assert has_path(links,origin,lead,vfy), ("Catena criterio",letter)
        assert has_path(links,origin,["L01","L03","L05","L08"],vfy), ("Catena artefatto",letter)
        assert has_path(links,vfy,tail,decision), ("Catena decisione",letter)
        assert has_path(links,decision,list(reversed(lead+tail)),origin,reverse=True), ("Ricostruzione inversa",letter)
        # Compare the illustrated event log with the path that is actually replayed.
        journal = example.split("## Decisione e consuntivo\n", 1)[1].split("## Tracciabilità", 1)[0]
        observed = [step for _, action, _ in rows(journal, rf"{letter}\d{{2}}")
                    for step in re.findall(r"\bT[MEI]\d{2}\b", action)]
        case_id = {"A":"S27", "B":"S32"}[letter]
        route = next(case["route"] for case in cases if case["id"] == case_id)
        expected = list(dict.fromkeys(event.split(":")[0] for event in route))
        assert list(dict.fromkeys(observed)) == expected, ("Percorso illustrativo", letter, observed, expected)
    return len(fixtures)


def execute_handoff(case_id, cases, fixtures, checks, models):
    case = next(case for case in cases if case["id"] == case_id)
    doc = materialize(case, fixtures)
    *_, receipt = replay(doc,case["route"],checks,models,handoff=True)
    assert receipt, "Percorso handoff incompleto"
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--handoff", action="store_true", help="Ricostruisce HF-B-001 in un processo separabile")
    modes.add_argument("--draft-receipts", action="store_true", help="Emette righe da confrontare con il registro")
    options = parser.parse_args()
    models = load_models()
    checks, criteria = check_sources(models[1])
    cases, fixtures = cases_and_inputs()
    assert set(fixtures) == {"A","B"}
    assert [case["id"] for case in cases] == [f"S{i:02d}" for i in range(1,43)], "Casi incompleti"
    examples = examples_match(fixtures,cases,checks,criteria,models)
    if options.handoff:
        print(json.dumps(execute_handoff("S21",cases,fixtures,checks,models), sort_keys=True))
        return
    records = []
    for case in cases:
        case_id = case["id"]
        assert all(case[key] for key in ("input","title","start","norm","limit","route")), case_id
        use_handoff = "HANDOFF" in case["route"]
        doc = materialize(case, fixtures)
        phase, gate, trace, verdict, _ = replay(doc,case["route"],checks,models,handoff=use_handoff)
        receipt = None
        if use_handoff:
            process = subprocess.run([sys.executable,str(Path(__file__).resolve()),"--handoff"],
                                     cwd=ROOT,check=True,capture_output=True,text=True,encoding="utf-8")
            receipt = json.loads(process.stdout)
            assert receipt["mandate"] == doc["mandate"]["id"] and receipt["gate"] == gate[1]
        states = case["expected"].split(" | ")
        prefix, selected = states[:-1], states[-1]
        observed = [phase, f"{gate[0]} {gate[1]}"] if gate else [phase]
        computed = set(findings(doc,phase,gate,trace,verdict,receipt))
        assert observed == prefix and selected in computed, (case_id, case["expected"],observed,sorted(computed),trace)
        step_log = ", ".join(f"{event}={outcome}" for event,outcome in trace)
        records.append(f"| {case_id} | {' · '.join([*observed,selected])} | {step_log} |")
    assert list(re.findall(r"^\| (S\d{2}) ·",read(RECEIPTS / "WP-007-SCENARI.md"),re.M)) == [
        case["id"] for case in cases
    ]
    if not options.draft_receipts:
        documented = re.findall(r"^\| S\d{2} \|.+\|$",read(RECEIPTS / "WP-007-RISCONTRI.md"),re.M)
        assert documented == records, "Registro osservato divergente"
    print(f"P00: 12 sezioni, 8 clausole, {len(criteria)} criteri, {len(checks)} controlli G0, {len(models[1])} transizioni e 7 guardie proiettate.")
    print(f"Scenari: {len(records)} concordi, {examples} esempi tracciati, handoff in processo separato.")
    print("\n".join(records))


if __name__ == "__main__":
    main()
