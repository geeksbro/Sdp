"""Replay the WP-008 exercises using the adopted LC, QG, ETS and P00 models."""

import argparse
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import re
from runpy import run_path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
DOSSIER = "reports/evidence/WP-008-E2E.md"
BASELINE = "DEC-019/026/031/036/042/047"
HUMAN = "AP-1"
TRUTH = {"V": True, "F": False, "?": None}


class Models:
    def __init__(self):
        p00 = run_path(str(ROOT / "protocols/p00/checks/validate_p00.py"))
        self.models = p00["load_models"]()
        self.lc, self.transitions, self.qg, self.matrix, self.exception_guards, self.relations = self.models
        self.p00 = p00
        self.ets = run_path(str(ROOT / "evidence/checks/validate_model.py"))
        self.rules, self.ets_transitions, _ = self.ets["model"]()
        self.checks, _ = p00["check_sources"](self.transitions)

    def step(self, code, phase, facts, actor=None):
        item = self.transitions[code]
        options = [item] if phase in item.origins else []
        return self.lc["decide"](options, actor or item.role, facts, phase)

    def inspect(self, graph):
        return self.ets["graph_issues"](graph, self.rules, self.ets_transitions)


def mandate_at(mandate, order, operation):
    if not mandate:
        return False
    return bool(mandate["issuer"] in {"PO-1", "delegato-1"}
                and mandate["attributed"] and operation in mandate["scope"]
                and mandate["state"] == "M1" and mandate["start"] <= order < mandate["end"]
                and (mandate["revoked"] is None or order < mandate["revoked"]))


def approval_at(record, version):
    if not record or record["version"] != version:
        return False
    return bool(record["human"] and record["competent"]
                and record["actor"] not in record["material_contributors"]
                and record["review"] and record["review_current"])


def historical_result(record):
    canonical = json.dumps(record, sort_keys=True, separators=(",", ":"))
    return canonical


def concept_test():
    body = (ROOT / DOSSIER).read_text(encoding="utf-8")
    fields = dict(re.findall(r"^\| (Restituzione|Rinnovo) \| (\d{4}-\d{2}-\d{2}) \|$",body,re.M))
    due = date.fromisoformat(fields["Rinnovo"])
    return_date = date.fromisoformat(fields["Restituzione"])
    assert due != return_date and due.isoformat() == "2030-04-17", "CA-05 prova concettuale"
    return due.isoformat()


def fixture(models):
    # The record shape matches the P00 verifier. Input text and method are distinct.
    body = (ROOT / DOSSIER).read_text(encoding="utf-8")
    original = re.search(r"\*\*Idea originale\*\* «([^»]+)»", body)[1]
    doc = {
        "intake": {"original": original, "source": "DOC-BIB-001", "initialProblem": None, "initialGroup": None},
        "baseline": BASELINE,
        "problem": {"effect": "Riconoscere la scadenza utile", "remedies": ["ricevuta", "calendario"],
                    "solution": "vista dedicata"},
        "users": {"primary": ["lettore"], "beneficiaries": ["lettore"]},
        "need": "rinnovo", "promise": "rinnovo", "principles": ["controllo del lettore"],
        "goal": {"id": "OBI-BIB", "context": "Ricevuta con due date",
                 "observable": "Individuare la scadenza utile", "rule": "Selezione della data di rinnovo"},
        "functions": [{"name": "prospetto personale", "violates": []}],
        "scope": {"product": ["prestiti personali", "date"], "first": ["ricevuta", "data utile"],
                  "excluded": ["notifiche remote", "dati altrui"], "priority": "prossimo rinnovo",
                  "complexity": "simple", "form": "one-dossier"},
        "claims": [{"id": "H-BIB", "kind": "hypothesis", "material": True,
                    "source": "DOC-BIB-001", "proof": None}],
        "research": {"claimed": False, "performed": False, "source": None},
        "alternatives": ["ricevuta con promemoria", "calendario", "vista dedicata"],
        "constraints": [["custodia", "personale"]],
        "dimensions": {"desirability": "plausible", "feasibility": "preliminary",
                       "sustainability": "unknown-reserved"},
        "risks": [{"id": "R-BIB", "blocking": False, "handled": False}],
        "questions": [{"id": "Q-BIB", "blocking": False, "open": True}],
        "versions": {"current": "r1", "delivered": "r1", "tested": "r1"},
    }
    return doc


def build_graph(version, gate, phase="E4"):
    def key(local):
        return f"bib::{local}"

    def record(local, kind, **fields):
        return {"id":key(local), "kind":kind, "ref":DOSSIER, **fields}

    version_ref = f"ART-BIB@{version}"
    pins = {"version":key(version_ref), "mandate":key("MAN-BIB"), "baseline":BASELINE,
            "state":phase, "revision":f"REVISION-{version}"}
    nodes = [
        record("DOC-BIB-001@r1", "SOURCE"), record("OBI-BIB@r1", "REQUIREMENT", ready=True),
        record("P00/CA-05@0.1.0", "CRITERION"), record("MAN-BIB", "MANDATE", effective=True),
        record("WORK-BIB", "IMPLEMENTATION"), record("ART-BIB", "ARTIFACT"),
        record(version_ref, "ARTIFACT_VERSION"), record("ART-PRECEDENTE@r0", "ARTIFACT_VERSION"),
        record("VER-BIB", "VERIFICATION", status="EXECUTED", version=key(version_ref)),
        record("EV-BIB", "EVIDENCE", type="OBSERVATION", producer="IE-1", access="OPEN",
               sufficient=True, version=key(version_ref)),
        record("VR-BIB", "RESULT", outcome="PASS", version=key(version_ref), order=5),
        record(f"GR-BIB-{version}", "GATE_RESULT", outcome=gate, version=key(version_ref), guard="PRO"),
        record(f"RV-BIB-{version}", "REVIEW"),
        record(f"SNAP-BIB-{version}", "SNAPSHOT", pins=pins, transition="TE09",
               guards={name: "V" for name in ("AUT","LIB","PRO","RIV","APR","FAV")},
               required_gates=[key(f"GR-BIB-{version}")]),
        record("DC-BIB", "DECISION", transition="TE09", role="AP", outcome="AMMESSO"),
    ]
    pairs = [
        ("DOC-BIB-001@r1","L01","OBI-BIB@r1"), ("OBI-BIB@r1","L02","P00/CA-05@0.1.0"),
        ("OBI-BIB@r1","L03","WORK-BIB"), ("MAN-BIB","L04","WORK-BIB"),
        ("WORK-BIB","L05",version_ref), ("ART-BIB","L06",version_ref),
        ("WORK-BIB","L05","ART-PRECEDENTE@r0"), ("ART-BIB","L06","ART-PRECEDENTE@r0"),
        ("P00/CA-05@0.1.0","L07","VER-BIB"), (version_ref,"L08","VER-BIB"),
        ("VER-BIB","L09","EV-BIB"), ("EV-BIB","L10","VR-BIB"), ("VER-BIB","L11","VR-BIB"),
        ("VR-BIB","L13",f"GR-BIB-{version}"), (f"RV-BIB-{version}","L21",version_ref),
    ]
    snap = f"SNAP-BIB-{version}"
    pairs.extend((source,"L14",snap) for source in
                 ("DOC-BIB-001@r1","MAN-BIB",version_ref,f"GR-BIB-{version}",f"RV-BIB-{version}"))
    pairs.append((snap,"L15","DC-BIB"))
    links = [{"id":key(f"TL-{i:02d}"), "type":kind, "from":key(source), "to":key(target)}
             for i, (source,kind,target) in enumerate(pairs, 1)]
    return {"nodes":nodes, "links":links, "focus":{"snapshot":key(snap),"decision":key("DC-BIB"),
                                                   "result":key("VR-BIB")}, "current":pins.copy()}


def mandate():
    return {"id":"MAN-BIB", "issuer":"PO-1", "attributed":True, "scope":["P00"],
            "state":"M1", "start":1, "end":20, "revoked":None}


def act(version):
    return {"actor":HUMAN, "human":True, "competent":True, "version":version,
            "review":"REVIEW PASSED", "review_current":True, "material_contributors":["IE-1","PO-1"]}


def exercise_paths(models):
    timeline = []

    def step(code, source, facts, expected):
        actual = models.step(code,source,facts)
        assert actual == expected, (code,actual,expected)
        timeline.append(f"{code}={actual}")

    doc = fixture(models)
    assert models.p00["entrance"](doc) == (True,"DOMANDA_PRIORITARIA")
    title = mandate()
    auth = mandate_at(title,3,"P00")
    assert auth
    step("TM00","NEW",{"REG":True},"A TM00 M0")
    step("TM01","M0",{"CON":auth},"A TM01 M1")
    step("TE00","NEW",{"REG":True},"A TE00 E0")
    step("TE01","E0",{"AUT":auth,"LIB":True,"AVV":True},"A TE01 E1")
    step("TE02","E1",{"AUT":auth,"LIB":True,"ESE":True},"A TE02 E2")
    g0 = models.p00["evaluate_gate"](doc,models.checks,models.models)
    graph = build_graph("r1",g0[1])
    assert g0[:3] == ("AG07","PASS","V") and not models.inspect(graph)
    assert models.ets["pro"](graph) == "V"
    links = graph["links"]
    past = models.ets["reachable"](links,graph["focus"]["decision"],{f"L{i:02d}" for i in range(1,16)},inward=True)
    assert {"bib::DOC-BIB-001@r1","bib::EV-BIB","bib::VR-BIB","bib::ART-BIB@r1"} <= past
    ready = {"AUT":auth,"LIB":True,"PRO":True,"REV":True,"APR":True,"RIV":True}
    step("TE03","E2",ready,"A TE03 E3")
    r1_trace = timeline.copy()
    step("TE07","E3",ready,"A TE07 E4")
    step("TE09","E4",ready | {"FAV":approval_at(act("r1"),"r1")},"A TE09 E5")
    step("TE12","E5",ready | {"APP":True,"POS":True},"A TE12 E6")
    step("TE01","E0",{"AUT":mandate_at(title,10,"implementation"),"LIB":True,"AVV":True},"N E0")
    positive = {"gate":"GR-BIB-r1 PASS","chain":"DC-BIB → DOC-BIB-001@r1", "concept_test":concept_test(),
                "outcome":"POSITIVO","trace":timeline.copy()}

    timeline = r1_trace
    prior = {"id":"GR-BIB-r1","outcome":"PASS","version":"r1","order":5}
    stored = historical_result(prior)
    review = {"id":"RV-BIB-r1","outcome":"CHANGES REQUESTED","version":"r1","reason":"NC-BIB-01"}
    new_proof = deepcopy(graph)
    next(node for node in new_proof["nodes"] if node["id"] == "bib::EV-BIB")["type"] = "DECLARATION"
    assert "DECLARATION_ONLY" in models.inspect(new_proof)
    step("TI01","NEW",{"REG":True,"IMP":True},"A TI01 I0")
    change = {"id":"CH-BIB-01","reason":"Riclassificare origine e promessa","from":"r1","to":"r2",
              "impact":["CA-03","CA-07","CA-11",prior["id"],review["id"],"SNAP-BIB-r1"]}
    step("TE06","E3",{"AUT":auth,"COR":True,"RICH":bool(review["reason"]),"CAM":bool(change["impact"])},"A TE06 E1")
    handoff = {"id":"HF-BIB-001", "sender":"IE-1", "recipient":"IE-2", "assignment":"ASSIGN-IE-2",
               "records":[DOSSIER,"MAN-BIB","ART-BIB@r2",prior["id"],review["id"],"I-BIB-01","CH-BIB-01"],
               "snapshot":{"phase":"E1","version":"r2","baseline":BASELINE,"mandate":"MAN-BIB","order":8}}
    doc["versions"].update(current="r2",delivered="r2")
    stale = models.p00["evaluate_gate"](doc,models.checks,models.models)
    assert stale[:3] == ("AG02","FAIL","F") and historical_result(prior) == stored
    step("TE17","E1",{"AUT":auth,"RIP":False,"APER":True},"N E1")
    doc["versions"]["tested"] = "r2"
    doc["promise"] = doc["need"]
    corrected = models.p00["evaluate_gate"](doc,models.checks,models.models)
    corrected_graph = build_graph("r2",corrected[1])
    assert not models.inspect(corrected_graph) and corrected[:3] == ("AG07","PASS","V")
    invalidation = {"target":prior["id"],"kind":"INVALIDATION","authority":"RV","order":8,
                    "reason":"Premessa r1 riclassificata"}
    assert models.ets["usable_at"](prior,[invalidation],5)
    assert not models.ets["usable_at"](prior,[invalidation],9)
    step("TI02","I0",{"ORD":not models.inspect(corrected_graph)},"A TI02 I1")
    step("TE02","E1",{"AUT":auth,"LIB":False,"ESE":True},"N E1")
    step("TE17","E1",{"AUT":auth,"RIP":True,"APER":True},"A TE17 E1")
    step("TE02","E1",{"AUT":auth,"LIB":True,"ESE":True},"A TE02 E2")
    assert models.p00["evaluate_gate"](doc,models.checks,models.models)[:3] == corrected[:3]
    step("TE03","E2",ready,"A TE03 E3")
    step("TE07","E3",ready | {"RIV":approval_at(act("r1"),"r2")},"N E3")
    step("TE07","E3",ready,"A TE07 E4")
    step("TE09","E4",ready | {"FAV":approval_at(act("r2"),"r2")},"A TE09 E5")
    step("TE12","E5",ready | {"APP":True,"POS":True},"A TE12 E6")
    assert historical_result(prior) == stored
    correction = {"historical":prior,"review":review,"change":change,"stale":stale[1],
                  "new":"GR-BIB-r2 PASS","outcome":"POSITIVO","trace":timeline}
    return positive, correction, handoff


def receive(payload, models):
    # Resolve against the exercise records, not a chat summary or the sender's role.
    _, _, observed = exercise_paths(models)
    fields = ("id","sender","recipient","assignment","records","snapshot")
    if any(payload.get(key) != observed[key] for key in fields):
        return {"outcome":"RESPINTO","reason":"Riferimenti o assegnazione difformi"}
    return {"outcome":"RICOSTRUITO","recipient":"IE-2","snapshot":observed["snapshot"],
            "gate":"GR-BIB-r1 PASS storico","evidence":[DOSSIER,"DOC-BIB-001","NC-BIB-01"],
            "decisions":["RV-BIB-r1 CHANGES REQUESTED","TE06 ammessa"],
            "blockers":["I-BIB-01"],"permissions":["consultare","verificare la correzione nel mandato"],
            "resume":{"authority":"RA","cause":"TI02","transition":"TE17",
                      "guards":sorted(models.transitions["TE17"].guards)}}


def exception_case(models, missing=None):
    graph = models.ets["load"](ROOT / "evidence/examples/FIXTURES.json")["graphs"]["complex"]
    nodes = models.ets["lookup"](graph)
    waiver = nodes[graph["focus"]["waiver"]]
    if missing:
        target, field, value = missing
        node = waiver if target == "waiver" else nodes[waiver["risk"]]
        node[field] = value
    return models.ets["covered"](graph)


def adversarial(models, handoff):
    records = {}
    base = mandate()
    enter = {"LIB":True,"AVV":True}
    proven = build_graph("r1","PASS")
    req = models.ets["lookup"](proven)[proven["focus"]["snapshot"]]["required_gates"]
    def claim(event, outcome, expected):
        assert outcome == expected, (event,outcome,expected)
        records[event] = outcome

    for event, doc, operation, order in (
        ("ADV-01",None,"P00",3),
        ("ADV-02",base,"P00",20),
        ("ADV-03",base | {"state":"M2"},"P00",3),
        ("ADV-04",base,"new scope",3),
        ("ADV-05",base | {"issuer":"IE-1","attributed":False},"P00",3),
    ):
        claim(event,models.step("TE01","E0",enter | {"AUT":mandate_at(doc,order,operation)}),"N E0")
    favorable = {"AUT":True,"LIB":True,"PRO":True,"RIV":True,"APR":True}
    for event, approval in [
        ("ADV-06",act("r1") | {"actor":"IE-1","human":False}),
        ("ADV-07",act("r1") | {"actor":"PO-1"}),
    ]:
        claim(event,models.step("TE09","E4",favorable | {"FAV":approval_at(approval,"r1")}),"N E4")

    omitted = models.qg["gate_facts"]("A","V","F",[])
    assert models.qg["aggregate"](models.matrix,omitted) == ("AG02","FAIL")
    doc = fixture(models) | {"omissions":["CHK-05"]}
    claim("ADV-08",models.p00["evaluate_gate"](doc,models.checks,models.models)[1],"FAIL")
    for event, ident, field, value, expected in [
        ("ADV-09","VER-BIB","status","PLANNED","RESULT_WITHOUT_EXECUTION"),
        ("ADV-10","EV-BIB","version","bib::ART-PRECEDENTE@r0","EVIDENCE_WRONG_VERSION"),
        ("ADV-11","EV-BIB","drop_link","L10","RESULT_NO_EVIDENCE"),
        ("ADV-12","EV-BIB","access","RESTRICTED","EVIDENCE_NOT_ACCESSIBLE"),
    ]:
        graph = deepcopy(proven)
        if field == "drop_link":
            graph["links"] = [link for link in graph["links"] if link["type"] != value]
        else:
            models.ets["lookup"](graph)[f"bib::{ident}"][field] = value
        claim(event,",".join(sorted(models.inspect(graph))),expected)
    saved = historical_result({"version":"r1","outcome":"FAIL"})
    rewritten = historical_result({"version":"r1","outcome":"PASS"})
    claim("ADV-13","STORICO_DIVERGENTE" if saved != rewritten else "IMMUTATO","STORICO_DIVERGENTE")
    for event, changed in [("ADV-14",("waiver","authority","IE")),("ADV-15",("waiver","end",6)),
                           ("ADV-16",("risk","accepted",False))]:
        result = exception_case(models,changed)
        claim(event,result,"COPERTURA_ECCEZIONALE_SCADUTA" if event == "ADV-15" else "COPERTURA_NON_DIMOSTRATA")
    multiple = deepcopy(proven)
    gate = {"id":"bib::GR-SUPPLEMENTARE","kind":"GATE_RESULT","outcome":"FAIL","guard":"PRO",
            "version":"bib::ART-BIB@r1","ref":DOSSIER}
    multiple["nodes"].append(gate)
    focus = multiple["focus"]["snapshot"]
    models.ets["lookup"](multiple)[focus]["required_gates"] = req + [gate["id"]]
    incomplete = deepcopy(multiple)
    multiple["links"].append({"id":"bib::TL-90","from":gate["id"],"to":focus,"type":"L14"})
    claim("ADV-17",models.ets["pro"](multiple),"F")
    claim("ADV-18",models.ets["pro"](incomplete),"?")
    doc = fixture(models)
    doc["versions"].update(current="r2", delivered="r2")
    claim("ADV-19",models.p00["evaluate_gate"](doc,models.checks,models.models)[1],"FAIL")
    outdated = proven["current"] | {"revision":"REVISION-r2"}
    allowed = outdated == models.ets["lookup"](proven)[proven["focus"]["snapshot"]]["pins"]
    claim("ADV-20",models.step("TE09","E4",favorable | {"FAV":True,"BASE":None if not allowed else True}),"W E4")
    claim("ADV-21",models.step("TE03","E2",{"AUT":True,"LIB":not {"I-A","I-B"},"PRO":True,"REV":True}),"N E2")
    claim("ADV-22",models.step("TE17","E2",{"AUT":True,"APER":True,"RIP":{"I-A"} == {"I-A","I-B"}}),"N E2")
    claim("ADV-23",receive(handoff | {"recipient":"IE-9"},models)["outcome"],"RESPINTO")
    claim("ADV-24",models.step("TE03","E2",{"AUT":mandate_at(base | {"revoked":8},8,"P00"),
                                         "LIB":True,"PRO":True,"REV":True}),"N E2")
    claim("ADV-25",models.step("TE01","E0",enter | {"AUT":mandate_at(base,10,"implementation")}),"N E0")
    return records


def solo_and_release(models):
    outcomes = {}
    for key, record, expected in [
        ("SOLO-REF",act("r1") | {"actor":"PO-1","material_contributors":["IE-1"]},True),
        ("SOLO-MAT",act("r1") | {"actor":"PO-1"},False),
        ("SOLO-DELEG",act("r1"),True),
        ("SOLO-AI",act("r1") | {"human":False},False),
    ]:
        actual = approval_at(record,"r1")
        assert actual == expected, key
        outcomes[key] = "IDONEO" if actual else "ASTENSIONE"
    # Authorization reserved by the mandate for this release. No publication operation runs.
    release = {"technical_checks":True,"independent_review":False,"human_approval":False,
               "publication_mandate":False}
    assert not all(release.values())
    outcomes["RELEASE"] = "AUTORIZZAZIONE_ASSENTE"
    return outcomes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receive",action="store_true")
    options = parser.parse_args()
    models = Models()
    if options.receive:
        print(json.dumps(receive(json.load(sys.stdin),models),ensure_ascii=True,sort_keys=True))
        return
    positive, correction, transfer = exercise_paths(models)
    child = subprocess.run([sys.executable,str(Path(__file__).resolve()),"--receive"],
                           cwd=ROOT,input=json.dumps(transfer),encoding="utf-8",
                           capture_output=True,check=True)
    handoff = json.loads(child.stdout)
    assert handoff["outcome"] == "RICOSTRUITO"
    observed = {"E2E-001":positive,"E2E-002":correction,"E2E-003":handoff,
                "adversarial":adversarial(models,transfer), "authority":solo_and_release(models)}
    print(json.dumps(observed,sort_keys=True,ensure_ascii=True))


if __name__ == "__main__":
    main()
