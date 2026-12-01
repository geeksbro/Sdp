"""Repeat the integrated SDP exercises on fictional, versioned dossiers."""

import argparse
from collections import Counter
from copy import deepcopy
from datetime import date
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from runpy import run_path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
DEV = run_path(str(ROOT / "tools/validate_development.py"))
require, read, load, module, table = (DEV[name] for name in ("require", "read", "load", "module", "table"))
FOLDER = "reports/evidence/wp014/"
OBSERVED = "reports/evidence/WP-014-ESITI.json"
GATE_FILES = (
    "protocols/p00/G0-CONCEPT-REVIEW.md",
    "protocols/p01/G001-REQUIREMENTS-REVIEW.md",
    "protocols/p02/G002-DESIGN-REVIEW.md",
    "protocols/p03/G003-ARCHITECTURE-REVIEW.md",
    "protocols/p04/G004-IMPLEMENTATION-READINESS-REVIEW.md",
)
STAGES = (("vision",), ("prd",), ("flow", "ds"), ("trd", "data"), ("plan",))
OWNERS = dict(zip(("identity", "criteria", "behavior", "presentation", "contracts", "data", "schedule"),
                  (key for group in STAGES for key in group)))
JUSTIFY = ("SOSTENUTO", "ESCLUSO")


@lru_cache(maxsize=1)
def quality():
    model = module("quality/checks/validate_model.py")
    return model, model["load_model"]()[0]


def LC(*args, **facts):
    return module("tools/validate_wp013.py")["lifecycle"](*args, **facts)


def mandate_valid(mandate, operation, scope, at, assignee="IE"):
    return bool(mandate and mandate["status"] == "M1" and mandate["issued"] <= at <= mandate["expires"]
                and mandate_is_human(mandate) and mandate["scope"] == scope
                and operation in mandate["operations"] and mandate["assignee"] == assignee)


def mandate_is_human(mandate):
    return mandate["human"] is True and mandate["authority"] in {"PO", "DELEGATED-HUMAN"}


def gate_state(gate, identity, outputs, interface_issues=()):
    QG, matrix = quality()
    if gate is None:
        return QG["aggregate"](matrix, QG["gate_facts"]("?", "?", "?", {"DUBBIO"}))
    order_and_objects = (gate["id"] == identity and outputs == gate["basis"]
                         and bool(gate["proofId"] and gate["resultId"] and gate["verificationId"]))
    outcome = gate["history"] if gate["executed"] else "NOT_EXECUTED"
    contribution = QG["contribution"]((
        "DOC", "CA", "A", "V", outcome, "VALID" if order_and_objects else "INVALID",
        gate["evidence"], "CURRENT" if gate["current"] else "NEW_NO", "—", "",
    ), {})
    contributions = {contribution} | ({"NEGATIVO"} if interface_issues else set())
    return QG["aggregate"](matrix, QG["gate_facts"]("A", "V", "V", contributions))


def typed_trace(stage):
    """Project the current stage to ETS relations and validate the adopted endpoint types."""
    gate = stage["gate"]
    if not gate or not gate["executed"]:
        return 0
    ETS = module("evidence/checks/validate_model.py")
    relations = ETS["model"]()[0]
    version = stage["outputs"][0]
    verify, proof, result = (gate[key] for key in ("verificationId", "proofId", "resultId"))
    nodes = {
        "criterion": {"kind": "CRITERION"},
        verify: {"kind": "VERIFICATION", "status": "EXECUTED"},
        proof: {"id": proof, "kind": "EVIDENCE", "version": version, "type": "DOCUMENT",
                "access": "OPEN", "sufficient": gate["evidence"] == "SUFFICIENT"},
        result: {"id": result, "kind": "RESULT", "version": version, "outcome": gate["history"]},
        gate["id"]: {"kind": "GATE_RESULT"},
        stage["mandate"]["id"]: {"kind": "MANDATE"},
        "review": {"kind": "REVIEW"},
        "approval": {"kind": "APPROVAL"},
        "snapshot": {"kind": "SNAPSHOT"},
        "decision": {"kind": "DECISION"},
        "product-plan": {"kind": "VERIFICATION", "status": "PLANNED"},
    }
    nodes.update({ref: {"kind": "ARTIFACT_VERSION"} for ref in stage["inputs"] + stage["outputs"]})
    tuples = [("criterion", "L07", verify), (verify, "L09", proof), (proof, "L10", result),
              (verify, "L11", result), (result, "L13", gate["id"]), ("snapshot", "L15", "decision"),
              ("criterion", "L07", "product-plan")]
    tuples += [(source, "L14", "snapshot") for source in
               [stage["mandate"]["id"], gate["id"], "review", result, *stage["snapshot"]["versions"]]]
    for output in stage["outputs"]:
        tuples += [(output, "L08", verify), ("review", "L21", output), ("approval", "L22", output),
                   (output, "L27", "product-plan")]
        tuples += [(previous, "L27", output) for previous in stage["inputs"]]
    links = [{"id": str(i), "from": src, "type": kind, "to": dst}
             for i, (src, kind, dst) in enumerate(tuples)]
    issues = set()
    edges = ETS["build_edges"]({"links": links}, nodes, relations, issues)
    ETS["inspect_result"](nodes[result], nodes, edges, issues)
    require(not issues, "TRACCIA_ETS " + ", ".join(sorted(issues)))
    return len(edges)


def check_documents(documents):
    for record in documents.values():
        reference = (ROOT / record["file"]).resolve()
        require(reference.is_relative_to(ROOT) and record["version"] in read(record["file"]),
                "VERSIONE_NON_RISOLTA " + record["version"])


def trace_stages(stages, documents, interfaces=None):
    """Follow usable adoptions in order. A historical PASS alone cannot create a usable act."""
    require(len(stages) == len(STAGES), "CATENA_INCOMPLETA")
    check_documents(documents)
    adopted = []
    issues = set()
    observed = {}
    seen = set()
    for i, stage in enumerate(stages):
        identity, protocol = f"G-00{i}", f"P0{i}"
        outputs = [documents[key]["version"] for key in STAGES[i]]
        expected_inputs = [documents[key]["version"] for part in STAGES[:i] for key in part]
        require(stage["protocol"] == protocol and stage["outputs"] == outputs
                and stage["execution"] not in seen, "STAGE_ID " + protocol)
        seen.add(stage["execution"])
        inputs_ok = stage["inputs"] == expected_inputs == adopted
        if not inputs_ok:
            issues.add("BASE")
        mandate = stage["mandate"]
        at = stage["delivery"] - 1
        effective = mandate_valid(mandate, protocol, "definition", at)
        if not effective:
            issues.add("AUT")
        history = [LC("TE00", "AV", "NEW", REG=True)]
        history.append(LC("TE01", "RA", "E0", AUT=effective, LIB=True, AVV=inputs_ok))
        if history[-1] != "A TE01 E1":
            observed[protocol] = {"steps": history, "adopted": False, "result": "NON_ESEGUITO"}
            continue
        ag, gr = gate_state(stage["gate"], identity, outputs, (interfaces or {}).get(i, ()))
        gate = stage["gate"] or {}
        review, snapshot, approval = (stage[field] for field in ("review", "snapshot", "approval"))
        gate_ok = (gr == gate.get("result") == "PASS" and
                   stage["delivery"] < gate.get("order", 0) < review["at"])
        if not gate_ok:
            issues.add("GATE")
        rv = (review["assigned"] and review["actor"] not in stage["contributors"]
              and review["result"] == "REVIEW PASSED" and review["basis"] == outputs)
        if not rv:
            issues.add("RIV")
        snap = (snapshot["versions"] == expected_inputs + outputs and
                snapshot["gate"] == identity and snapshot["mandate"] == mandate["id"] and
                snapshot["result"] == gate.get("resultId") and snapshot["review"] == review["actor"] and
                review["at"] < snapshot["at"] < approval["at"] < stage["closed"])
        if not snap:
            issues.add("SNAPSHOT")
        ap = (approval["human"] and approval["assigned"] and approval["simulated"] and approval["adopted"]
              and approval["actor"] not in stage["contributors"] and approval["basis"] == outputs)
        if not ap:
            issues.add("APP")
        guards = {"LIB": True, "PRO": gate_ok, "RIV": rv, "APR": True, "REV": True}
        events = (
            ("TE02", "RA", "E1", stage["delivery"], {"ESE": True}),
            ("TE03", "RA", "E2", gate.get("order", stage["delivery"] + 1), guards),
            ("TE07", "RA", "E3", review["at"], guards),
            ("TE09", "AP", "E4", approval["at"], guards | {"FAV": ap and snap}),
            ("TE12", "RA", "E5", stage["closed"], guards | {"APP": ap and snap, "POS": True}),
        )
        for ident, actor, phase, when, facts in events:
            aut = mandate_valid(mandate, protocol, "definition", when)
            if not aut:
                issues.add("AUT")
            attempt = LC(ident, actor, phase, AUT=aut, **({"LIB": True} | facts))
            history.append(attempt)
            if not attempt.startswith("A "):
                break
        closed = history[-1] == "A TE12 E6"
        if closed:
            adopted.extend(outputs)
        observed[protocol] = {"steps": history, "aggregate": ag, "result": gr, "adopted": closed,
                              "ets_links": typed_trace(stage) if closed else 0}
    return observed, issues


def dependencies(graph, starts):
    pending, selected = list(starts), set(starts)
    while pending:
        for unit in graph.get(pending.pop(), ()):
            if unit not in selected:
                selected.add(unit)
                pending.append(unit)
    return selected


def scope_issues(case):
    found = set()
    for requirement in case["reqs"].values():
        if requirement["source"] not in case["reqSources"] or requirement["owner"] != "prd":
            found.add("REQ_SOURCE")
        if not requirement["criterion"]:
            found.add("CRITERION")
    if set(case["features"]) - set(case["scope"]):
        found.add("FEATURE_SCOPE")
    if case["authorities"] != OWNERS or any(
        case["baselineInputs"][key] != case["documents"][key]["version"] for key in ("prd", "vision")
    ):
        found.add("BASE")
    return found


def experience_issues(case):
    found = set()
    surface = case["flow"]["surface"]
    if surface["requirement"] not in case["reqs"]:
        found.add("SURFACE")
    if len(set(surface["states"])) != len(surface["states"]):
        found.add("STATE")
    flow = case["flow"]["temporal"]
    if flow["before"] == flow["after"] or not all(flow.values()):
        found.add("TEMPORAL")
    if set(case["design"]["used"]) - set(case["design"]["tokens"]):
        found.add("TOKEN")
    if not case["design"]["authorised"]:
        found.add("DS_CHANGE")
    return found


def technical_issues(case):
    found = set()
    if case["contracts"]["read"]["behavior"] != case["flow"]["surface"]["behavior"]:
        found.add("CONTRACT_FLOW")
    for contract in case["contracts"].values():
        needed = set(contract["input"] + contract["output"] + contract["effects"])
        if needed != set(contract["declared"]) or needed - case["attributes"].keys():
            found.add("DATA")
        if any(not case["attributes"][item] for item in needed & case["attributes"].keys()):
            found.add("DATA_SOURCE")
    invariant = case["invariant"]
    if not all(invariant.values()) or invariant["contract"] not in case["contracts"]:
        found.add("INVARIANT")
    if case["dependency"]["producer"] != case["dependency"]["consumerRequires"]:
        found.add("TECH_DEP")
    for kind, assertion in (("feasibility", "DEMONSTRATED"), ("mitigation", "EFFECTIVE")):
        risk = case[kind]
        if risk["claim"] == assertion and not risk["proof"]:
            found.add(kind.upper())
    return found


def plan_issues(case):
    found = set()
    units = case["units"]
    graph = {key: set(unit["requires"]) for key, unit in units.items()}
    closure = {key: dependencies(graph, needed) for key, needed in graph.items()}
    if any(key in parents or parents - units.keys() for key, parents in closure.items()):
        found.add("CYCLE")
    if any(unit["scope"] not in case["scope"] for unit in units.values()):
        found.add("UNIT_SCOPE")
    for left, right in case["parallel"]:
        if left in closure[right] or right in closure[left] or set(units[left]["writes"]) & set(units[right]["writes"]):
            found.add("PARALLEL")
    point = case["empirical"]
    provider, dependent = point["order"]
    if (provider not in closure[dependent] or point["condition"] not in units[dependent]["pending"]
            or (not point["result"] and not point["held"])):
        found.add("EMPIRICAL")
    verification = case["vfy"]
    if verification["state"] != "PLANNED" or set(verification["links"]) != {"L07", "L27"} \
            or verification["objects"] or verification["result"]:
        found.add("PLANNED")
    return found


def operational_issues(case):
    found = set()
    if case["requestedResume"]:
        attempt = LC("TE17", "RA", "E2", AUT=True, RIP=not case["open"], APER=True)
        if attempt != "A TE17 E2":
            found.add("IMPEDIMENT")
    title = case.get("executionTitle")
    if case["implementationRequest"] or title:
        at = 51
        authorised = title and "status" in title and mandate_valid(title, "prep", "implementation", at)
        if not authorised:
            found.add("NO_IMPLEMENTATION_MANDATE")
    if "handoff" in case:
        handoff = case["handoff"]
        if not handoff["packet"] or not handoff["received"]:
            found.add("HANDOFF")
        if not handoff["assignment"] or handoff["operation"] not in handoff["authority"]:
            found.add("RECEIVER")
    if "release" in case and case["release"]["requested"]:
        release = case["release"]
        if not (release["approval"] and release["approval"]["human"] and release["mandate"]
                and mandate_valid(release["mandate"], "publish", "release", 52)):
            found.add("NO_PUBLICATION_APPROVAL")
    return found


def assess(case):
    if "stages" not in case:
        return plan_issues(case) | operational_issues(case)
    interfaces = interface_issues(case)
    return (trace_stages(case["stages"], case["documents"], interfaces)[1]
            | set().union(*interfaces.values()) | operational_issues(case))


def interface_issues(case):
    return {1: scope_issues(case), 2: experience_issues(case),
            3: technical_issues(case), 4: plan_issues(case)}


def changed(base, path, value):
    mutant = deepcopy(base)
    keys = path.split(".")
    cursor = mutant
    for part in keys[:-1]:
        cursor = cursor[int(part) if isinstance(cursor, list) else part]
    terminal = int(keys[-1]) if isinstance(cursor, list) else keys[-1]
    require(cursor[terminal] != value or path == "open", "MUTAZIONE_NON_APPLICATA " + path)
    cursor[terminal] = value
    return mutant


def adversarial(fixtures):
    rows = []
    for trial in fixtures["adversarial"]:
        base = fixtures[trial["case"]]
        mutant = changed(base, trial["path"], trial["replace"])
        if trial["layer"] == "resume":
            mutant["requestedResume"] = True
        observed = assess(mutant)
        require(trial["expected"] in observed, trial["id"] + " non rilevato: " + repr(observed))
        row = {"id": trial["id"], "target": trial["expected"], "detected": sorted(observed)}
        if "stages" in mutant:
            path, _ = trace_stages(mutant["stages"], mutant["documents"], interface_issues(mutant))
            denied = {key: event["steps"][-1] for key, event in path.items() if not event["adopted"]}
            if denied:
                row["blocked_transitions"] = denied
        rows.append(row)
    require(len(rows) >= 40 and len({row["id"] for row in rows}) == len(rows), "CATALOGO_AVVERSARIALE")
    return rows


def temporal_reads(reads):
    source = {"view": "ST-LIST", "active": "R2", "persisted": "rev-7"}
    results = []
    required = {"id", "day", "start", "end", "note"}
    for index, event in enumerate(reads, 1):
        if event["response"] != source["active"]:
            effect, after = "ignora risposta tardiva", source["view"]
        elif event["kind"] == "record":
            complete = required <= set(event["fields"])
            effect, after = ("proietta turno", "ST-DETAIL") if complete else ("mantieni contesto", "ST-INCOMPLETE")
        else:
            effect, after = {
                "empty": ("rendi assenza certa", "ST-EMPTY"),
                "rest": ("rendi riposo", "ST-REST"),
                "error": ("mantieni contesto e segnala errore", "ST-ERROR"),
            }[event["kind"]]
        require(after == event["expected"], f"LET-{index}")
        results.append({"before": source["view"], "event": event["kind"], "matched": event["response"] == "R2",
                        "effect": effect, "after": after, "persistent_write": False})
    return results


def persistence():
    # Paper model for the four fields of the assertion (day, revision, interval, note)
    # plus record identity. No interaction with the iOS or browser storage of a product.
    before = ("turno-1", "2026-03-31", 1, (540, 1020), None)
    tests = (
        ("valid", "2026-03-31", 1, (600, 1080), "after_commit", True),
        ("conflict", "2026-03-31", 0, (600, 1080), "after_commit", False),
        ("other_day", "2026-04-01", 1, (600, 1080), "after_commit", False),
        ("inverse", "2026-03-31", 1, (1080, 600), "after_commit", False),
        ("interruption_before", "2026-03-31", 1, (600, 1080), "before_commit", False),
        ("interruption_after", "2026-03-31", 1, (600, 1080), "after_commit", True),
    )
    observations = {}
    for label, day, rev, interval, observed_point, expected in tests:
        allowed = day == before[1] and rev == before[2] and 0 <= interval[0] < interval[1] < 1440
        written = allowed and observed_point == "after_commit"
        recovered = (before[0], day, rev + 1, interval, before[4]) if written else before
        require(written == expected and recovered[0] == before[0] and recovered[4] is None
                and (recovered[2] == 2) == written, "RECUPERO " + label)
        observations[label] = {"wrote": written, "recovered": list(recovered)}
    return observations


def changed_baseline(delta):
    impacted = dependencies(delta["graph"], {delta["source"]}) - {delta["source"]}
    require(impacted == set(delta["impacted"]) and not (impacted & set(delta["unchanged"])), "PROPAGAZIONE")
    for reference in delta["historic"]:
        affected = impacted.intersection(reference["depends"])
        bridge = reference.get("bridge")
        require(reference["state"] == ("SUPERSEDED" if affected else "REUSE_SCOPED"), "IMPACTO " + reference["id"])
        if not affected:
            require(bridge and bridge["approved"] and bridge["source"] != bridge["target"] and bridge["condition"],
                    "RIUSO_SENZA_RIVALUTAZIONE")
    for name in OWNERS.values():
        same = delta["from"][name]["version"] == delta["to"][name]["version"]
        require(same == (name == "vision") and (name.upper() in impacted) != same, "REVISIONE " + name)
    stages, issues = trace_stages(delta["stages"], delta["to"])
    require(not issues and all(row["adopted"] for row in stages.values()), "ADOZIONE_A4")
    countdown = {minutes: 540-minutes for minutes in (520, 540, 550) if minutes < 540}
    require(countdown == {520: 20}, "SOGLIA_A4")
    return {"impacted": sorted(impacted), "unchanged": delta["unchanged"], "retained": delta["historic"],
            "new_stages": stages, "countdown_example_minutes": countdown[520]}


def conditioned_plan(case):
    check_documents(case["documents"])
    for item in case["historical"]:
        require(item["needle"] in read(item["file"]), "STORICO_NEGATIVO_ASSENTE " + item["file"])
    revised = {"id": "G-004", "basis": [case["documents"]["plan"]["version"]], "executed": True,
               "result": "PASS", "history": "PASS", "evidence": "SUFFICIENT", "current": True,
               "proofId": "EV-B4", "resultId": "VR-B4", "verificationId": "VFY-B4-DOC"}
    outcome = gate_state(revised, "G-004", revised["basis"])
    bypass_model = changed(case, "empirical.order", list(reversed(case["empirical"]["order"])))
    require(assess(bypass_model) == {"EMPIRICAL"}, "BYPASS_NON_RILEVATO")
    bypass = gate_state(revised, "G-004", revised["basis"], plan_issues(bypass_model))
    stop = LC("TI01", "RI", "NEW", REG=True, IMP=True)
    data_resolved = LC("TI02", "RA", "I0", ORD=True)
    retry = LC("TE17", "RA", "E2", AUT=True, RIP=not case["open"], APER=True)
    no_title = LC("TE01", "RA", "E0", AUT=False, LIB=True, AVV=True)
    failed_close = [LC("TE14", "PO", "E2", ANN=True, APER=True), LC("TE13", "RA", "E5", NEG=True)]
    require(outcome == ("AG07", "PASS") and bypass == ("AG02", "FAIL")
            and (stop, data_resolved, retry, no_title, failed_close)
            == ("A TI01 I0", "A TI02 I1", "N E2", "N E0", ["A TE14 E5", "A TE13 E6"]),
            "FATTIBILITA_RITIRI")
    return {"conditioned": outcome, "bypass": bypass, "open": case["open"], "after_partial": retry,
            "no_title_after_hypothetical_proof": no_title, "historical_negative_records": len(case["historical"]),
            "closure_of_negative": failed_close}


def receive(packet):
    """The receiving process opens only the assigned packet and its allowlisted sources."""
    target = packet["assignment"]
    require(packet["unit"] == "UNIT-READ" and target["simulated"]
            and set(target["allowed"]) == {"read", "report-discrepancies"}, "DESTINATARIO_NON_RISOLTO")
    require(set(packet["sourceRoles"]) == {"authority", "requirements", "context"}, "DOSSIER_INCOMPLETO")
    paths = {}
    for kind, source in packet["sourceRoles"].items():
        path = (ROOT / source["file"]).resolve()
        require(path.is_relative_to(ROOT) and path.is_file(), "FONTE_RICEVENTE " + kind)
        body = path.read_bytes()
        require(all(needle in body.decode("utf-8") for needle in source["needles"]), "PASSAGGIO_INCOMPLETO " + kind)
        paths[kind] = {"sha256": sha256(body).hexdigest(), "bytes": len(body)}
    authority = read(packet["sourceRoles"]["authority"]["file"])
    requirement = read(packet["sourceRoles"]["requirements"]["file"])
    mandate_p01 = "MAN-001@1"
    require(mandate_p01 in authority and mandate_p01 in requirement and "APP-201" in authority,
            "TITOLO_STORICO_INCOERENTE")
    baseline = re.search(r"turni-fixture::BASE-A3@\d+", authority)
    require(baseline is not None, "INDICE_RICEVENTE")
    versions = sorted(set(re.findall(r"(?:turni::ART-VISION@r1|turni-fixture::ART-00[1-7]@\d)", authority)))
    expected = {"turni::ART-VISION@r1", *(f"turni-fixture::ART-00{i}@{2 if i<5 else 3}" for i in range(2, 8))}
    require(expected <= set(versions), "BASELINE_RICEVENTE")
    return {"mandate": "MAN-A3-PLAN (simulato, definizione conclusa)", "baseline": sorted(expected),
            "baseline_index": baseline.group(), "prior_mandate": mandate_p01,
            "decisions": ["ALIAS-A1", "APP-201", "APP-A3-ARCH", "APP-A3-PLAN"],
            "requirements": ["REQ-001@2/CA-01@2", "REQ-104@1/CA-04@1"], "unit": packet["unit"],
            "dependencies": ["UNIT-STORE"], "blockers": ["P-COMMIT-A"],
            "assignment": target["id"], "permitted": target["allowed"], "implementation": "DENIED",
            "future": ["VFY-474", "VFY-475"], "sources": paths}


def independent_receiver(packet):
    args = [sys.executable, str(Path(__file__).resolve()), "--receive"]
    environment = os.environ | {"PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}
    result = subprocess.run(args, cwd=ROOT, input=json.dumps(packet), env=environment,
                            text=True, encoding="utf-8", capture_output=True)
    require(result.returncode == 0, result.stderr)
    recovered = json.loads(result.stdout)
    require(recovered["implementation"] == "DENIED" and recovered["unit"] == "UNIT-READ", "RICEZIONE")
    incomplete = deepcopy(packet)
    del incomplete["sourceRoles"]["requirements"]
    negative = subprocess.run(args, cwd=ROOT, input=json.dumps(incomplete), env=environment,
                              text=True, encoding="utf-8", capture_output=True)
    require(negative.returncode == 1 and "DOSSIER_INCOMPLETO" in negative.stderr, "RICEZIONE_INDEBITA")
    return recovered | {"incomplete_packet": "DENIED"}


def filter_controls(case):
    QG, matrix = quality()
    stages, issues = trace_stages(case["stages"], case["documents"])
    require(not issues and all(row["adopted"] for row in stages.values()), "CATENA_FILTRI")
    rows = table(FOLDER + "FILTRI-CONTROLLI.md", r"G-00[0-4]")
    by_gate = {}
    for i, path in enumerate(GATE_FILES):
        ident = f"G-00{i}"
        policy = {row[0]: row for row in table(path, r"CHK-\d{2}")}
        chosen = [row for row in rows if row[0] == ident]
        require(len(chosen) == len(policy) and {row[1] for row in chosen} == policy.keys(),
                "CHECK_FILTRI " + ident)
        for _, check, state, observation in chosen:
            require(bool(observation) and state in JUSTIFY and
                    (state == "SOSTENUTO" or (i != 0 and policy[check][3] != "Tutti")),
                    "CONDIZIONE_FILTRI " + check)
        votes = [row[2] for row in chosen]
        require(QG["aggregate"](matrix, QG["gate_facts"]("A", "V", "V", set(votes)))
                == ("AG07", "PASS"), "GR_FILTRI " + ident)
        by_gate[ident] = dict(Counter(votes))
    last = date(2026, 3, 1)
    elapsed = [(date.fromisoformat(value) - last).days for value in ("2026-03-30", "2026-03-31",
                                                                      "2026-04-01", "2026-02-28")]
    require(elapsed == [29, 30, 31, -1], "DATE_FILTRI")
    return {"stages": stages, "controls": by_gate, "date_examples": elapsed,
            "status": ["IN_ATTESA", "RAGGIUNTO", "RAGGIUNTO", "ANOMALIA"]}


def l08_definition():
    relation = {row[0]: row[1:3] for row in table("evidence/RELATIONS.md", r"L\d{2}")}
    require(relation["L08"] == ["ARTIFACT_VERSION", "VERIFICATION"]
            and relation["L27"] == ["ARTIFACT_VERSION", "ARTIFACT_VERSION,VERIFICATION"], "SEMANTICA_ETS")
    original = next(row for row in table("protocols/p01/INTEGRAZIONE.md", r"L08"))
    require("piano" in " ".join(original).casefold(), "OSSERVAZIONE_ORIGINALE")
    candidate = read("reports/evidence/wp014/P01-INTEGRAZIONE-R2-CANDIDATA.md")
    require("L08" in candidate and "versione specifica" in candidate and "L27" in candidate
            and "non adottata" in candidate, "RETTIFICA_NON_RISOLTA")
    cases = (
        ("document_inspection", "PRD@2", "PRD@2", {"L07", "L08"}, True),
        ("planned_future_with_no_object", None, None, {"L07", "L27"}, True),
        ("wrong_l08_from_baseline", None, "PRD@2", {"L07", "L08"}, False),
        ("specific_future_prototype", "PROTOTYPE@1", "PROTOTYPE@1", {"L07", "L08", "L27"}, True),
        ("stale_prototype", "PROTOTYPE@2", "PROTOTYPE@1", {"L07", "L08"}, False),
    )
    observed = {}
    for label, obj, linked, links, expected in cases:
        valid = ("L08" in links and obj is not None and obj == linked) if linked else "L08" not in links
        require(valid == expected, "L08 " + label)
        observed[label] = {"accepted": valid, "links": sorted(links)}
    return {"status": "RETTIFICA_CANDIDATA", "cases": observed}


def contract_observations():
    doc = "reports/evidence/WP-014-OSSERVAZIONI.md"
    rows = table(doc, r"[AB] · CTR-[A-Z]+")
    actual = set()
    missing_on_read = set()
    for side, family in (("A", "turni"), ("B", "ritiri")):
        folder = "artifacts/architecture/examples/" + family + "/"
        contracts = table(folder + "TRD.md", r"CTR-[A-Z]+")
        data = table(folder + "DATA.md", r"ENT-[A-Z]+")
        fields = {f"{entry[0]}.{entry[1]}" for entry in data if len(entry) == 7}
        for contract in contracts:
            actual.add(f"{side} · {contract[0]}")
            references = set(re.findall(r"ENT-[A-Z]+\.\w+", contract[-2]))
            require(references and references <= fields, "RIFERIMENTO_DATI_CONTRATTO " + contract[0])
            if side == "A" and contract[0] == "CTR-READ":
                needed = {"ENT-TURNO.start", "ENT-TURNO.end", "ENT-LETTURA.contesto", "ENT-LETTURA.esito"}
                require(needed <= fields and needed.isdisjoint(references), "BASELINE_OBS022")
                missing_on_read = needed
    require({row[0] for row in rows} == actual and len(rows) == len(actual) == 10, "CATALOGO_OBS022")
    events = (("receipt", 13, "K7"), ("duplicate", 13, "K7"),
              ("late", 12, "K7"), ("unrelated", 14, "X7"))
    last, commits = 0, {}
    for label, sequence, key in events:
        accepted = key == "K7" and sequence > last
        if accepted:
            last = sequence
        commits[label] = accepted
    require(commits == {"receipt": True, "duplicate": False, "late": False, "unrelated": False},
            "CORRELAZIONE_RITIRI")
    fields = {"id", "address", "assignee", "event_id", "sequence", "state"}
    projections = {
        "driver_assigned": sorted(fields & {"id", "address"}),
        "driver_other": [],
        "reviewer": sorted(fields & {"event_id", "sequence", "state"}),
    }
    return {"contracts": sorted(actual), "omissions_in_historical_read": sorted(missing_on_read),
            "turni_recovery": persistence(), "ritiri_event_model": commits, "ritiri_projections": projections}


def startup(case):
    p00 = case["stages"][0]["mandate"]
    attempts = {
        "bare_request": LC("TE01", "RA", "E0", AUT=False, LIB=True, AVV=False),
        "adoption_only": LC("TE01", "RA", "E0", AUT=False, LIB=True, AVV=True),
        "adoption_and_mandate": LC("TE01", "RA", "E0",
                                  AUT=mandate_valid(p00, "P00", "definition", 2), LIB=True, AVV=True),
    }
    require(list(attempts.values()) == ["N E0", "N E0", "A TE01 E1"], "AVVIO_P00")
    return attempts


def execute():
    fixtures = load(FOLDER + "FIXTURES.json")
    a, b = fixtures["A"], fixtures["B"]
    require(not assess(a) and not assess(b), "BASELINE_DELL_ESERCIZIO")
    chain, issues = trace_stages(a["stages"], a["documents"])
    require(not issues and all(stage["adopted"] for stage in chain.values()), "PERCORSO_POSITIVO")
    packet = load(a["handoff"]["packet"])
    premature = deepcopy(a)
    premature["implementationRequest"] = True
    no_title = LC("TE01", "RA", "E0", AUT=False, LIB=True, AVV=True)
    require(assess(premature) == {"NO_IMPLEMENTATION_MANDATE"} and no_title == "N E0",
            "AUTORIZZAZIONE_PREMATURA")
    return {
        "e2e": {
            "E2E-001": {"chain": chain, "documentary_doR": "UNIT-PREP READY", "operational": "DENIED",
                        "implementation_gates_open": a["open"]},
            "E2E-002": changed_baseline(fixtures["change"]),
            "E2E-003": conditioned_plan(b),
            "E2E-004": independent_receiver(packet),
            "E2E-005": {"plan": chain["P04"]["result"], "documentary_doR": "READY", "entry": no_title},
        },
        "independent_subject": filter_controls(fixtures["C"]),
        "startup": startup(fixtures["C"]),
        "observations": {"OBS-020": l08_definition(), "OBS-021": temporal_reads(fixtures["reads"]),
                         "OBS-022": contract_observations()},
        "adversarial": adversarial(fixtures),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--capture", action="store_true", help="Emette le osservazioni senza aggiornare il registro")
    modes.add_argument("--receive", action="store_true")
    parser.add_argument("--json", action="store_true")
    options = parser.parse_args()
    try:
        if options.receive:
            result = receive(json.load(sys.stdin))
        else:
            result = execute()
            # Normalize JSON types (tuples and lists) before checking the recorded observations.
            result = json.loads(json.dumps(result))
            if not options.capture:
                require(result == load(OBSERVED), "REGISTRO_WP014_DIVERGENTE")
        print(json.dumps(result, ensure_ascii=True, sort_keys=True,
                         indent=None if options.json or options.receive else 2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, AssertionError, StopIteration, subprocess.SubprocessError) as error:
        print(f"FAIL WP-014: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
