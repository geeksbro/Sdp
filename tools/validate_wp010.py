"""Validate the local WP-010 candidate and exercise the illustrative P01 records."""

import argparse
from collections import Counter
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from runpy import run_path
from shutil import copy2
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = "protocols/P01-requirements-engineering.md"
GATE = "protocols/p01/G001-REQUIREMENTS-REVIEW.md"
MAPPING = "protocols/p01/INTEGRAZIONE.md"
FIXTURES = "artifacts/prd/examples/FIXTURES.json"
IDENTITIES = "development/IDENTITA-WP-010.json"
MANIFEST = "development/MANIFEST-WP-010.json"
OBSERVED = "reports/evidence/WP-010-ESITI.json"
PARENT = "953ec9645b2a9bcfb042c6acfc41bae62a4dada6"
WP009_TREE = "e783ef98a2264b94d825242ce947a7fba7be08da"
HISTORICAL_DOCS = {
    "protocols/p00/INDEX.md", "protocols/examples/P90-dossier-documentale.md",
    "protocols/examples/P91-verifica-pacchetto.md", "quality/examples/G-901-DOSSIER.md",
    "quality/examples/G-902-ARCHIVIO.md",
}
TITLE = re.compile(r"^# (P\d{2,}|G-\d{3,})\b", re.M)
ANSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")


def require(condition, diagnostic):
    if not condition:
        raise ValueError(diagnostic)


def read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


def load(relative):
    return json.loads(read(relative))


@lru_cache(maxsize=None)
def module(relative):
    return run_path(str(ROOT / relative))


def rows(relative, pattern):
    return module("evidence/checks/validate_model.py")["tabular"](read(relative), pattern)


def ids(prefix, count):
    return [f"{prefix}-{number:02}" for number in range(1, count + 1)]


def validate_identities():
    registry = load(IDENTITIES)
    relevant = {f"P{i:02}" for i in range(5)} | {f"G-{i:03}" for i in range(5)}
    require(registry.keys() == relevant, "REGISTRO_IDENTITA_INCOMPLETO")
    states = {"P00":"adopted", "G-000":"adopted", "P01":"candidate", "G-001":"candidate"}
    decisions = read("DECISIONS.md")
    found = {}
    for folder in ("protocols", "quality"):
        for path in sorted((ROOT / folder).rglob("*.md")):
            relative = path.relative_to(ROOT).as_posix()
            if relative in HISTORICAL_DOCS:
                continue
            content = read(relative)
            identities = TITLE.findall(content)
            name = re.match(r"(P\d{2,}|G-\d{3,})-", path.name)
            require(not name or identities == [name.group(1)], "DENOMINAZIONE_IDENTITA_INCOERENTE")
            for ident in identities:
                require(ident not in found, f"IDENTITA_DUPLICATA {ident}")
                found[ident] = relative

    for ident, record in registry.items():
        state = states.get(ident, "reserved")
        require(record["state"] == state, f"STATO_IDENTITA_NON_AUTORIZZATO {ident}")
        if state == "reserved":
            require(ident not in found and ident in read(record["source"]),
                    f"IDENTITA_RISERVATA_OCCUPATA {ident}")
        else:
            path = record["path"]
            decision = "DEC-047" if state == "adopted" else "DEC-060"
            require(found.get(ident) == path and record["decision"] == decision
                    and re.search(rf"^\| {decision} \|", decisions, re.M),
                    f"IDENTITA_SENZA_ATTO {ident}")
            if state == "candidate":
                text = read(path)
                require(record["revision"] in text and "Per revisione" in text,
                        f"METADATI_IDENTITA_CANDIDATA {ident}")
    require(found.keys() <= registry.keys(),
            "IDENTITA_NON_AUTORIZZATA " + ", ".join(sorted(found.keys() - registry.keys())))
    return len(found)


def validate_structure():
    body = read(PROTOCOL)
    sections = re.findall(r"^## .+$", body, re.M)
    require(sections == re.findall(r"^## .+$", read("protocols/PROTOCOL-TEMPLATE.md"), re.M)
            and len(sections) == 12, "SEZIONI_PS_DIVERGENTI")
    require(body.startswith("# P01 — Requirements Engineering\n") and "{{" not in body,
            "TITOLO_O_SEGNAPOSTO")
    metadata = body.split(sections[1], 1)[0]
    for field in ("ID e titolo", "Edizione, revisione e stato", "Titolare e assegnazione",
                  "Standard applicato", "Fonti normative", "Decisione e attivazione (C)"):
        require(re.search(rf"^\| {re.escape(field)} \| [^|\n]+ \|$", metadata, re.M),
                f"METADATO_OBBLIGATORIO {field}")
    require(all(value in metadata for value in ("0.1.0", "WP-010/P01-R1", "WP-003-R1",
                                                "DEC-060", "Per revisione")), "METADATI_PROPOSTA")
    clauses = re.findall(r"^### (P01\.\d+) — .+$", body, re.M)
    require(clauses == [f"P01.{number}" for number in range(1, 9)], "IDENTIFICATIVI_CLAUSOLE")
    all_sections = re.split(r"^## .+$", body, flags=re.M)
    for prefix, size, section, columns in [("ING", 3, 3, 3), ("IN", 6, 4, 6),
                                          ("OUT", 5, 7, 4), ("CA", 7, 8, 5), ("EV", 5, 9, 4)]:
        entries = [list(map(str.strip, line.strip("|").split("|")))
                   for line in all_sections[section].splitlines() if line.startswith(f"| {prefix}-")]
        actual = [entry[0].split()[0] for entry in entries]
        require(actual == ids(prefix, size) and all(len(item) == columns and all(item) for item in entries),
                f"IDENTIFICATIVI_E_CAMPI {prefix}")
        if prefix in {"IN", "OUT", "EV"}:
            require(all(item[1][0] in "OCF" and item[1] != "C" for item in entries)
                    and any(item[1].startswith("O") for item in entries), f"CATEGORIA {prefix}")
    checks = rows(GATE, r"CHK-\d{2}")
    require([row[0] for row in checks] == ids("CHK", 17), "INSIEME_CHK")
    categories = {row[0] for row in rows("quality/CONTROL-CATALOG.md", r"CAT-\d{2}")}
    require(all(len(row) == 8 and all(row) and row[1] in categories
                and row[2] in ids("CA", 5) for row in checks), "RIFERIMENTO_CHK_CA")
    for prefix, nums, paths in [
        ("D", 5, (GATE, "protocols/p01/TEMPLATE-DEFINIZIONE-G001.md")),
        ("E", 6, ("protocols/p01/TEMPLATE-GR.md",)),
    ]:
        for path in paths:
            template = "quality/DEFINITION-TEMPLATE.md" if prefix == "D" else "quality/EXECUTION-TEMPLATE.md"
            require(re.findall(r"^## .+$", read(path), re.M) == re.findall(r"^## .+$", read(template), re.M)
                    and len(re.findall(rf"^## {prefix}\d ", read(path), re.M)) == nums, "SEZIONI_QG")
    projection = rows(MAPPING, r"T[EI]\d{2}")
    common = rows("lifecycle/TRANSIZIONI.md", r"T[EI]\d{2}")
    require([row[:5] for row in projection] == [row[:3] + row[4:6] for row in common],
            "PROIEZIONE_LIFECYCLE")
    normative = rows(MAPPING, r"P01\.\d+")
    require([row[0] for row in normative] == clauses and all(all(row) for row in normative),
            "MATRICE_NORMATIVA")
    return checks


def graph(project):
    ets = module("evidence/checks/validate_model.py")
    nodes = ets["lookup"](project)
    require(len({key.casefold() for key in nodes}) == len(project["nodes"]), "IDENTITA_ETS_DUPLICATA")
    prefix = project["product"] + "::"
    for key, node in nodes.items():
        require(key.startswith(prefix) and ets["KEY"].fullmatch(key)
                and ets["valid_ref"](node["location"]), f"IDENTITA_ETS {key}")
        if node["kind"] in {"SOURCE", "REQUIREMENT", "CRITERION", "ARTIFACT_VERSION", "MANDATE"}:
            require("@" in key, f"REVISIONE_ETS_ASSENTE {key}")
    issues = set()
    edges = ets["build_edges"](project, nodes, ets["model"]()[0], issues)
    require(not issues, "ETS " + ", ".join(sorted(issues)))
    require(len({row["id"].casefold() for row in edges}) == len(edges)
            and len({(row["type"], row["from"], row["to"]) for row in edges}) == len(edges),
            "RELAZIONE_ETS_DUPLICATA")
    allowed = {"L01","L02","L07","L08","L09","L10","L11","L12","L13",
               "L14","L15","L17","L21","L22","L24","L27"}
    require(all(edge["type"] in allowed and edge["owner"] and edge["scope"] and edge["order"] > 0
                and edge["id"].startswith(prefix) and ets["KEY"].fullmatch(edge["id"])
                for edge in edges), "LAVORO_FUTURO_O_RELAZIONE_INCOMPLETA")
    return nodes, edges


def neighbors(edges, key, kind, inward=False):
    return module("evidence/checks/validate_model.py")["neighboring"](edges, key, kind, inward)


def fields(record, keys, label):
    require(all(record.get(key) for key in keys.split()), label)


def validate_prd(project):
    require(project["simulation"], "ESEMPIO_NON_IDENTIFICATO")
    nodes, edges = graph(project)
    prd, vision = project["prd"], project["vision"]
    version = nodes[prd]
    fields(version, "product steward author edition scope redaction mandate norms sequence previous",
           "PRD_CAMPI_OBBLIGATORI")
    require(version["artifact_type"] == "PRD" and version["mandate"] == project["mandate"]
            and nodes[version["previous"]]["historical"], "PRD_STORIA_O_MANDATO")
    require(vision in neighbors(edges, prd, "L27", True), "VISION_NON_TRACCIATA")
    require(any(node["kind"] == "SOURCE" and node.get("parent_version") == vision
                and neighbors(edges, node["id"], "L01") for node in nodes.values()),
            "PERCORSO_VISION_PRD_ASSENTE")
    goal_sources = {goal["id"]: goal["source"] for goal in project["goals"]}
    require(len(goal_sources) == len(project["goals"]) and all(goal["description"] for goal in project["goals"]),
            "OBIETTIVO_INCOMPLETO")
    requirements = {key: node for key, node in nodes.items()
                    if node["kind"] == "REQUIREMENT" and not node.get("historical")}
    covered = Counter()
    for key, requirement in requirements.items():
        fields(requirement, "type source objective actor context statement priority criteria redaction satisfaction",
               f"REQUISITO_INCOMPLETO {key}")
        origin, goal = requirement["source"], requirement["objective"]
        require(origin in neighbors(edges, key, "L01", True) and goal in goal_sources
                and goal_sources[goal] in neighbors(edges, key, "L01", True), "REQUISITO_SENZA_FONTE")
        covered[goal] += 1
        require(requirement["artifact"] == prd and set(requirement["dependencies"]) <= requirements.keys(),
                "VERSIONE_OBSOLETA_O_DIPENDENZA")
        require(requirement["satisfaction"] == "NOT_EVALUATED", "SODDISFACIMENTO_NON_DIMOSTRATO")
        criteria = set(requirement["criteria"])
        require(len(criteria) == len(requirement["criteria"])
                and criteria == neighbors(edges, key, "L02"), "COPERTURA_CRITERI")
        for criterion in criteria:
            item = nodes[criterion]
            fields(item, "applicability inputs method decision expected_evidence basis plan", "CRITERIO_INCOMPLETO")
            require(item["purpose"] == "PRODUCT" and item["requirement"] == key
                    and nodes.get(item["basis"], {}).get("kind") == "SOURCE", "FONDAMENTO_CRITERIO")
            plan = item["plan"]
            record = nodes[plan]
            fields(record, "method expected_evidence baseline", "PIANO_INCOMPLETO")
            require(record["purpose"] == "PRODUCT" and record["status"] == "PLANNED"
                    and record["baseline"] == prd and plan in neighbors(edges, criterion, "L07")
                    and plan in neighbors(edges, prd, "L27"), "PIANO_PRODOTTO_NON_TRACCIATO")
            require(not ({"result", "outcome", "artifact", "observed", "actor", "order"} & record.keys())
                    and not any(neighbors(edges, plan, rel) for rel in ("L09", "L11")),
                    "PIANO_CON_ESITO_INDEBITO")
    require(covered.keys() == goal_sources.keys(), "OBIETTIVO_NON_COPERTO")
    for assumption in project["assumptions"]:
        fields(assumption, "status description owner resolve", "IPOTESI_NON_ATTRIBUITA")
        require(assumption["status"] == "ASSUMPTION", "IPOTESI_PRESENTATA_COME_FATTO")
    return nodes, edges


def evaluate_gate(project, checks, recorded=True):
    nodes, edges = validate_prd(project)
    version = project["prd"]
    require(project["gate"] in nodes and nodes[project["gate"]]["version"] == version,
            "GR_VERSIONE_OBSOLETA")
    gate = nodes[project["gate"]]
    require(gate["gate"] == "SDP::G-001@WP-010/P01-R1" and gate["simulated"], "DEFINIZIONE_GR")
    document = [node for node in nodes.values()
                if node["kind"] == "VERIFICATION" and node["purpose"] == "DOCUMENT"]
    by_check = {item["check"]: item for item in document}
    require(len(by_check) == len(document) and sorted(by_check) == [row[0] for row in checks],
            "GR_CHECK_INCOMPLETI_O_DUPLICATI")
    qg = module("quality/checks/validate_model.py")
    matrix = qg["load_model"]()[0]
    contributions, all_results = {}, set()
    for ident, _, ca, condition, method, *_ in checks:
        item = by_check[ident]
        key = item["id"]
        fields(item, "actor order basis method", "VERIFICA_DOCUMENTALE_INCOMPLETA")
        criteria = neighbors(edges, key, "L07", True)
        require(item["method"] == method and item["artifact"] == version
                and neighbors(edges, key, "L08", True) == {version}
                and len(criteria) == 1 and nodes[next(iter(criteria))].get("normative")
                == f"SDP-P01::{ca}@WP-010/P01-R1", "VERIFICA_DOCUMENTALE_NON_RISOLTA")
        results = neighbors(edges, key, "L11")
        evidence = neighbors(edges, key, "L09")
        if item["status"] == "EXCLUDED":
            require(condition != "Tutti" and not results and not evidence, "ESCLUSIONE_NON_AMMESSA")
            contributions[ident] = "ESCLUSO"
            continue
        require(item["status"] == "EXECUTED" and results and evidence, "VERIFICA_DOCUMENTALE_NON_PROVATA")
        require(len(results) == 1, "RISULTATO_DOCUMENTALE_DUPLICATO")
        result_id = next(iter(results))
        result = nodes[result_id]
        all_results.add(result_id)
        fields(result, "outcome validity proof observation", "RISULTATO_DOCUMENTALE_INCOMPLETO")
        require(result["version"] == version and result["check"] == ident
                and neighbors(edges, result_id, "L10", True) == evidence
                and all(nodes[ref]["version"] == version and ident in nodes[ref]["checks"]
                        and nodes[ref].get("claim") == result["observation"]
                        for ref in evidence), "RISCONTRO_DOCUMENTALE_FUORI_VERSIONE")
        outcome, validity, proof = (result[key] for key in ("outcome", "validity", "proof"))
        contributions[ident] = qg["contribution"](
            (ident, ca, "A", "V", outcome, validity, proof, "CURRENT", "—", ""), {})
    require(all_results == neighbors(edges, project["gate"], "L13", True),
            "CONTRIBUTI_GR_NON_RISOLTI")
    facts = qg["gate_facts"]("A", "V", "V", set(contributions.values()))
    row, result = qg["aggregate"](matrix, facts)
    if recorded:
        require(gate["recorded"] == result, "AGGREGATO_GR_DIVERGENTE")
    for decision in (node for node in nodes.values() if node["kind"] == "DECISION"):
        sources = neighbors(edges, decision["id"], "L15", True)
        require(decision["human"] and decision["simulated"] and len(sources) == 1,
                "DECISIONE_SENZA_QUADRO")
        snapshot = nodes[next(iter(sources))]
        prior = neighbors(edges, snapshot["id"], "L14", True)
        direct = neighbors(edges, decision["id"], "L12", True)
        require(snapshot["order"] < decision["order"] and snapshot["version"] in prior
                and decision["id"] not in prior and direct <= prior, "QUADRO_NON_ANTERIORE")
    return row, result, contributions


def lifecycle(ident, actor, current, **facts):
    lc = module("lifecycle/checks/validate_model.py")
    _, catalog, _, _, _, _ = lc["model"]()
    transition = next(item for item in catalog if item.id == ident)
    require(current in transition.origins, "FASE_DI_ORIGINE_INCOERENTE")
    return lc["decide"]([transition], actor, facts, current)


def entry(project, operation="P01"):
    nodes, edges = graph(project)
    mandate = nodes.get(project["mandate"], {})
    title = bool(mandate.get("effective") and mandate.get("human") and mandate.get("issuer") == "po"
                 and operation in mandate.get("scope", []))
    vision_id = project["vision"]
    vision = nodes.get(vision_id, {})
    act = nodes.get(vision.get("approval"), {})
    ready = (vision.get("adopted") is True and act.get("human") is True
             and act["id"] in neighbors(edges, vision_id, "L22", True)
             and bool(project["prerequisites"]["baseline"]) and project["prerequisites"]["designations"])
    return lifecycle("TE01", "RA", "E0", AUT=title, LIB=project["prerequisites"]["unblocked"], AVV=ready)


def eligibility(project, role):
    roles = project["roles"]
    if role == "reviewer":
        return roles["reviewer"] not in set(roles["authors"] + roles["review_contributors"])
    return roles["approval_actor"] in roles["human_approvers"] and roles["approval_actor"] not in set(
        roles["authors"] + roles["approval_contributors"])


def positive(project, checks):
    require(entry(project) == "A TE01 E1", "PERCORSO_POSITIVO_SENZA_INGRESSO")
    lc = [lifecycle("TE00", "AV", "NEW", REG=True), entry(project),
          lifecycle("TE02", "RA", "E1", AUT=True, LIB=True, ESE=True)]
    nodes, edges = graph(project)
    valid = evaluate_gate(project, checks)[1] == "PASS"
    revision = any(node["kind"] == "REVIEW" and node["verdict"] == "REVIEW PASSED"
                   and node.get("actor") == project["roles"]["reviewer"]
                   for node in (nodes[ref] for ref in neighbors(edges, project["prd"], "L21", True)))
    approved = any(node.get("actor") == project["roles"]["approval_actor"] and node.get("human")
                   and node.get("decision") in nodes for node in
                   (nodes[ref] for ref in neighbors(edges, project["prd"], "L22", True)))
    ready = eligibility(project, "reviewer") and revision
    authority = eligibility(project, "approver") and approved
    lc.extend([
        lifecycle("TE03", "RA", "E2", AUT=True, LIB=True, PRO=valid, REV=True),
        lifecycle("TE07", "RA", "E3", AUT=True, LIB=True, PRO=valid, REV=True, RIV=ready, APR=True),
        lifecycle("TE09", "AP", "E4", AUT=True, LIB=True, PRO=valid, RIV=ready, APR=True, FAV=authority),
        lifecycle("TE12", "RA", "E5", AUT=True, LIB=True, PRO=valid, RIV=ready, APP=authority, POS=True),
    ])
    require(lc == ["A TE00 E0", "A TE01 E1", "A TE02 E2", "A TE03 E3",
                   "A TE07 E4", "A TE09 E5", "A TE12 E6"], "PERCORSO_POSITIVO_INCOERENTE")
    return "E6_POSITIVO_CON_PROVE_PRODOTTO_PIANIFICATE"


def negative_path(project, checks):
    require(entry(project) == "A TE01 E1", "PERCORSO_NEGATIVO_SENZA_INGRESSO")
    nodes, edges = graph(project)
    require(evaluate_gate(project, checks)[1] == "FAIL", "GUASTO_DOCUMENTALE_NON_PROVATO")
    impediments = [node["id"] for node in nodes.values() if node["kind"] == "IMPEDIMENT"]
    reason = any(neighbors(edges, item, "L24", True) for item in impediments)
    cancelled = any(node["kind"] == "DECISION" and node["effect"] == "ANNULLAMENTO_SIMULATO"
                    and node["actor"] == "po" and node["human"] for node in nodes.values())
    actual = [
        lifecycle("TE00", "AV", "NEW", REG=True),
        lifecycle("TE02", "RA", "E1", AUT=True, LIB=True, ESE=True),
        lifecycle("TI01", "RI", "NEW", REG=True, IMP=reason),
        lifecycle("TE03", "RA", "E2", AUT=True, LIB=False, PRO=False, REV=True),
        lifecycle("TE14", "PO", "E2", ANN=cancelled, APER=True),
        lifecycle("TE13", "RA", "E5", NEG=cancelled),
    ]
    require(actual == ["A TE00 E0", "A TE02 E2", "A TI01 I0", "N E2", "A TE14 E5", "A TE13 E6"],
            "PERCORSO_NEGATIVO_INCOERENTE")
    return "E6_ANNULLATO_DOPO_AG02"


def find(project, suffix):
    return next(node for node in project["nodes"] if node["id"] == project["product"] + "::" + suffix)


def check_example_text(project):
    prd = find(project, "ART-002@2")
    example = read(prd["location"])
    for node in project["nodes"]:
        if node["kind"] == "RESULT":
            require(f"| {node['check']} | {node['observation']} |" in example,
                    f"ESEMPIO_E_RISCONTRO_DIVERGENTI {node['id']}")
        if node["kind"] == "REQUIREMENT" and not node.get("historical"):
            require(node["statement"] in example, f"ESEMPIO_E_REQUISITO_DIVERGENTI {node['id']}")
        if node.get("purpose") == "PRODUCT" and node["kind"] == "CRITERION" and not node.get("historical"):
            require(all(node[field] in example for field in ("inputs", "method", "decision", "expected_evidence")),
                    f"ESEMPIO_E_CRITERIO_DIVERGENTI {node['id']}")


def revised_requirement(project, subject, approved):
    require(approved, "CAMBIO_FORMALE_NON_AUTORIZZATO")
    before, edges = validate_prd(project)
    former_prd = project["prd"]
    base_approval = find(project, "APP-001")
    require(base_approval["simulated"] and base_approval["actor"] == project["roles"]["approval_actor"]
            and eligibility(project, "approver")
            and former_prd in neighbors(edges, base_approval["id"], "L22"),
            "BASE_DI_MODIFICA_NON_ADOTTATA")
    after = deepcopy(project)
    old_ref = find(project, subject)["id"]
    new_ref = old_ref.rsplit("@", 1)[0] + "@3"
    new_prd = former_prd.rsplit("@", 1)[0] + "@3"
    after["prd"] = new_prd
    next_version = deepcopy(before[former_prd])
    next_version.update(id=new_prd, previous=former_prd, sequence=before[former_prd]["sequence"] + 1)
    after["nodes"].append(next_version)

    for record in after["nodes"]:
        if record["kind"] == "REQUIREMENT" and record.get("artifact") == former_prd:
            record["artifact"] = new_prd
            record["criteria"] = [new_ref if item == old_ref else item for item in record["criteria"]]
        if record.get("purpose") == "PRODUCT" and record.get("requirement") == old_ref:
            record["requirement"] = new_ref
        if record.get("purpose") == "PRODUCT" and record.get("baseline") == former_prd:
            record["baseline"] = new_prd
        if "dependencies" in record:
            record["dependencies"] = [new_ref if item == old_ref else item for item in record["dependencies"]]
        if record["id"] == old_ref:
            record["id"] = new_ref
            if record["kind"] == "REQUIREMENT":
                record["statement"] += " Segnalare l’assenza anche dopo riapertura."
            else:
                record["decision"] += " Ripetere la prova di assenza dopo riapertura."
    after["nodes"].append(dict(before[old_ref], historical=True))
    prior = next(record for record in after["nodes"] if record["id"] == former_prd)
    prior["historical"] = True
    for link in after["links"]:
        if link["type"] in {"L01", "L02", "L07"}:
            for side in ("from", "to"):
                if link[side] == old_ref:
                    link[side] = new_ref
        if link["type"] == "L27":
            for side in ("from", "to"):
                if link[side] == former_prd:
                    link[side] = new_prd
    require(before[old_ref] == find(project, subject) and before[former_prd].get("historical") is None
            and find(after, "GR-001") == find(project, "GR-001"), "STORICO_MODIFICATO")
    try:
        evaluate_gate(after, validate_structure())
    except ValueError as error:
        require(str(error) == "GR_VERSIONE_OBSOLETA", f"NUOVA_BASE_NON_RISOLTA {error}")
    else:
        raise ValueError("ESITO_STORICO_RIUSATO")
    return "NUOVA_REVISIONE_GIUDIZI_DA_RIVALUTARE"


def baseline_change(project):
    wp009 = module("tools/validate_wp009.py")
    before = wp009["load_fixtures"]()["A"]
    require(find(project, "CHANGE-001")["before"] == before["baseline"]["versions"]["PRD"],
            "BASE_WP009_NON_CORRELATA")
    return wp009["clone_change"](before, "PRD", True)


def scenario_results(fixtures, checks):
    a, b = fixtures["A"], fixtures["B"]
    rows_out = []

    def sample(label, project, expected, evaluate, edit=None):
        candidate = deepcopy(project)
        if edit:
            edit(candidate)
        try:
            observed = evaluate(candidate)
        except ValueError as error:
            if not str(error).startswith(expected.split(" ", 1)[0]):
                raise
            observed = str(error).split(" ", 1)[0]
        require(observed == expected, f"S{len(rows_out)+1:02} {label}: {expected} != {observed}")
        rows_out.append({"id": f"S{len(rows_out)+1:02}", "scenario":label,
                         "expected":expected, "observed":observed})

    def prd(project):
        validate_prd(project)
        return "STRUTTURA_PRD_VALIDA"

    def status(project, check):
        _, _, contributions = evaluate_gate(project, checks, recorded=False)
        return contributions[check]

    def document_observation(project, check, state, observation):
        # This is an explicit reviewer input, not a text classifier.
        ending = check.split("-")[1]
        finding, proof = find(project, "VR-1" + ending), find(project, "EV-1" + ending)
        finding.update(outcome=state, observation=observation)
        proof["claim"] = observation

    def adjudicate(check, state, description):
        return lambda project: document_observation(project, check, state, description)

    def omit_origin(project):
        key = find(project, "REQ-001@2")["id"]
        project["links"] = [edge for edge in project["links"]
                            if not (edge["type"] == "L01" and edge["to"] == key)]

    def add_goal(project):
        goal = deepcopy(project["goals"][0])
        goal["id"] = "obiettivo-non-coperto"
        project["goals"].append(goal)

    def single_human_conflict(project):
        project["roles"]["approval_contributors"] = ["po"]
        permit = eligibility(project, "approver")
        return lifecycle("TE09", "AP", "E4", AUT=True, LIB=True, PRO=True, RIV=True, APR=True, FAV=permit)

    sample("Mandato P01 efficace", a, "A TE01 E1", entry)
    sample("Mandato assente", a, "N E0", entry,
           lambda p: find(p, "MAN-001@1").update(effective=False))
    sample("Vision non adottata", a, "N E0", entry,
           lambda p: find(p, "ART-001@1").update(adopted=False))
    sample("Requisito con fonte legittima", a, "STRUTTURA_PRD_VALIDA", prd)
    sample("Requisito privo di fonte", a, "REQUISITO_SENZA_FONTE", prd, omit_origin)
    sample("Obiettivo senza copertura", a, "OBIETTIVO_NON_COPERTO", prd, add_goal)
    sample("Enunciato ambiguo accertato", a, "NEGATIVO", lambda p: status(p, "CHK-05"),
           adjudicate("CHK-05", "FAIL", "Rapidamente non indica un esito distinguibile nel caso pertinente."))
    sample("Duplicato accertato", a, "NEGATIVO", lambda p: status(p, "CHK-06"),
           adjudicate("CHK-06", "FAIL", "Due schede con stessa fonte, condizioni ed effetto ripetono l’obbligo."))
    sample("Contraddizione sul medesimo stato", b, "NEGATIVO", lambda p: status(p, "CHK-06"))
    sample("FR con criterio verificabile", a, "SOSTENUTO", lambda p: status(p, "CHK-07"))
    sample("NFR con criterio verificabile", a, "SOSTENUTO", lambda p: status(p, "CHK-09"))
    sample("Soglia arbitraria accertata", a, "NEGATIVO", lambda p: status(p, "CHK-08"),
           adjudicate("CHK-08", "FAIL", "Soglia introdotta per convenienza dell’autore; scelta priva di fonte."))
    sample("Criterio di accettazione mancante", a, "REQUISITO_INCOMPLETO", prd,
           lambda p: find(p, "REQ-001@2").update(criteria=[]))
    sample("Metodo qualitativo esplicito", a, "SOSTENUTO", lambda p: status(p, "CHK-08"))
    sample("Piano di verifica senza esecuzione", a, "STRUTTURA_PRD_VALIDA", prd)
    sample("Piano presentato come verifica con esito", a, "PIANO_CON_ESITO_INDEBITO", prd,
           lambda p: find(p, "VFY-201").update(outcome="PASS"))
    sample("Ipotesi presentata come fatto", a, "IPOTESI_PRESENTATA_COME_FATTO", prd,
           lambda p: p["assumptions"][0].update(status="FACT"))
    sample("Preferenza elevata a vincolo", a, "NEGATIVO", lambda p: status(p, "CHK-12"),
           adjudicate("CHK-12", "FAIL", "Riepilogo in una schermata imposto senza atto vincolante."))
    sample("Priorità equiparata a deroga", a, "NEGATIVO", lambda p: status(p, "CHK-10"),
           adjudicate("CHK-10", "FAIL", "I criteri attivi sono soppressi per la sola priorità desiderabile."))
    sample("Prescrizione di soluzione senza fonte", a, "NEGATIVO", lambda p: status(p, "CHK-05"),
           adjudicate("CHK-05", "FAIL", "Il testo prescrive una tecnologia senza vincolo autorizzante."))
    sample("Fattibilità indeterminata", b, "DUBBIO", lambda p: status(p, "CHK-11"))
    sample("Cambia un requisito adottato", a, "NUOVA_REVISIONE_GIUDIZI_DA_RIVALUTARE",
           lambda p: revised_requirement(p, "REQ-001@2", True))
    sample("Cambia un criterio di accettazione", a, "NUOVA_REVISIONE_GIUDIZI_DA_RIVALUTARE",
           lambda p: revised_requirement(p, "CA-01@2", True))
    sample("GR di versione obsoleta", a, "GR_VERSIONE_OBSOLETA", lambda p: evaluate_gate(p, checks),
           lambda p: find(p, "GR-001").update(version=find(p, "ART-002@1")["id"]))
    sample("Propagazione di impatto oltre il PRD", a,
           "PRD->DATA,DS,FLOW,PLAN,TRD; RIESAME; STORICO_INTEGRO", baseline_change)
    sample("G-001 favorevole", a, "AG07 PASS", lambda p: " ".join(evaluate_gate(p, checks)[:2]))
    sample("G-001 negativo con dubbio indipendente", b, "AG02 FAIL",
           lambda p: " ".join(evaluate_gate(p, checks)[:2]))
    sample("G-001 indeterminato, conflitto risolto", b, "AG04 INDETERMINATE",
           lambda p: " ".join(evaluate_gate(p, checks, recorded=False)[:2]),
           adjudicate("CHK-06", "PASS", "Alternativa attesa/conferma scelta e obblighi riconciliati."))
    sample("Reviewer coinvolto nelle prove", a, "N E3",
           lambda p: lifecycle("TE07","RA","E3",AUT=True,LIB=True,PRO=True,REV=True,
                               RIV=eligibility(p, "reviewer"), APR=True),
           lambda p: p["roles"]["review_contributors"].append("rv"))
    sample("Tentativo di avvio P02 senza mandato", a, "N E0", lambda p: entry(p, operation="P02"))
    sample("Tentativo di implementazione senza mandato", a, "N E0",
           lambda p: entry(p, operation="implementation"))
    sample("Reviewer indipendente", a, "A TE07 E4",
           lambda p: lifecycle("TE07","RA","E3",AUT=True,LIB=True,PRO=True,REV=True,
                               RIV=eligibility(p, "reviewer"), APR=True))
    sample("Approver umano idoneo, proponente del bisogno", a, "A TE09 E5",
           lambda p: lifecycle("TE09","AP","E4",AUT=True,LIB=True,PRO=True,RIV=True,APR=True,
                               FAV=eligibility(p, "approver")))
    sample("Approver non umano", a, "N E4",
           lambda p: lifecycle("TE09","AP","E4",AUT=True,LIB=True,PRO=True,RIV=True,APR=True,
                               FAV=eligibility(p, "approver")),
           lambda p: p["roles"].update(human_approvers=[]))
    sample("Unico umano autore dei criteri", a, "N E4", single_human_conflict)
    sample("Chiusura positiva con prove software pianificate", a,
           "E6_POSITIVO_CON_PROVE_PRODOTTO_PIANIFICATE", lambda p: positive(p, checks))
    sample("Annullamento motivato dopo FAIL", b, "E6_ANNULLATO_DOPO_AG02",
           lambda p: negative_path(p, checks))
    sample("Delta formale privo di autorizzazione", a, "CAMBIO_FORMALE_NON_AUTORIZZATO",
           lambda p: revised_requirement(p, "REQ-001@2", False))
    return rows_out


def wp009_compatibility():
    historical_manifest = load("development/MANIFEST-WP-009.json")
    protections = ("artifacts/", "tools/validate_wp009.py",
                   "reports/evidence/WP-009-", "reports/REPORT-009-", "work-packages/WP-009-")
    files = {name: digest for name, digest in historical_manifest["files"].items()
             if name.startswith(protections)}
    for name, digest in files.items():
        require(sha256((ROOT / name).read_bytes()).hexdigest() == digest, f"STORICO_WP009_DIVERGENTE {name}")

    foundation = module("tools/validate_foundation.py")
    if foundation["environment_git"]():
        git = ["git", "-C", str(ROOT)]
        actual = subprocess.check_output([*git, "rev-parse", f"{PARENT}:artifacts"], text=True).strip()
        require(actual == WP009_TREE, "IDENTITA_ALBERO_ADOTTATO_WP009")
    wp009 = module("tools/validate_wp009.py")
    observed = wp009["execute_scenarios"](wp009["load_fixtures"]())
    require(observed == load("reports/evidence/WP-009-ESITI.json"), "REGRESSIONE_SCENARI_WP009")
    return {"scenarios":len(observed), "historical_files":len(files),
            "identities":validate_identities()}


def run_child(root, arguments, color):
    env = os.environ | {"PYTHONIOENCODING":"utf-8", "PYTHONDONTWRITEBYTECODE":"1",
                        "PYTHON_COLORS":str(color)}
    if color:
        env.pop("NO_COLOR", None)
        env["FORCE_COLOR"] = "1"
    else:
        env["NO_COLOR"] = "1"
        env.pop("FORCE_COLOR", None)
    return subprocess.run([sys.executable, *arguments], cwd=root, env=env,
                          text=True, encoding="utf-8", capture_output=True)


def negative_checks():
    scratch_files = {"tools/validate_wp010.py", "DECISIONS.md", FIXTURES, IDENTITIES}
    manifest = load(MANIFEST)
    scratch_files.update(name for name in manifest["files"]
                         if name.startswith(("protocols/", "quality/", "lifecycle/", "evidence/", "artifacts/")))
    tests = []

    def replace(old, new):
        def transform(text):
            require(old in text, "PUNTO_DI_MUTAZIONE_ASSENTE")
            return text.replace(old, new, 1)
        return transform

    def mutate_fixture(text, edit):
        data = json.loads(text)
        edit(data["A"])
        return json.dumps(data, ensure_ascii=False, indent=2)

    with TemporaryDirectory(prefix="sdp-wp010-") as location:
        scratch = Path(location).resolve()
        require(scratch.name.startswith("sdp-wp010-") and scratch.is_dir(),
                "COPIA_TEMPORANEA_NON_RISOLTA")

        def scratch_path(relative):
            path = (scratch / relative).resolve()
            require(path.is_relative_to(scratch), "MUTAZIONE_FUORI_COPIA")
            return path

        for name in sorted(scratch_files):
            target = scratch_path(name)
            target.parent.mkdir(parents=True, exist_ok=True)
            copy2(ROOT / name, target)

        def check(name, relative, edit, diagnostic, modes=(0,)):
            path = scratch_path(relative)
            original = path.read_bytes() if path.is_file() else None
            try:
                path.write_text(edit("" if original is None else original.decode("utf-8")),
                                encoding="utf-8", newline="\n")
                for color in modes:
                    run = run_child(scratch, ("tools/validate_wp010.py", "--check-fixtures"), color)
                    require(run.returncode != 0 and diagnostic in ANSI.sub("", run.stderr),
                            f"MUTAZIONE_NON_RILEVATA {name} {run.stderr}")
                tests.append({"id":name, "diagnostic":diagnostic, "runs":len(modes)})
            finally:
                if original is None:
                    path.unlink()
                else:
                    path.write_bytes(original)

        clean = run_child(scratch, ("tools/validate_wp010.py", "--check-fixtures"), 0)
        require(clean.returncode == 0, f"COPIA_DI_CONTROLLO_NON_VALIDA {clean.stderr}")
        check("M01", PROTOCOL, replace("## 03 Prerequisiti", "## 03 Ingresso"), "SEZIONI_PS_DIVERGENTI")
        check("M02", PROTOCOL, replace("| Fonti normative |", "| Norme |"), "METADATO_OBBLIGATORIO")
        check("M03", GATE, replace("| CHK-06 |", "| CHK-05 |"), "INSIEME_CHK")
        check("M04", GATE, replace("| CA-01 |", "| CA-99 |"), "RIFERIMENTO_CHK_CA")
        check("M05", MAPPING, replace("AUT,LIB,PRO,RIV,APR,FAV", "AUT,LIB,PRO,RIV,APR"), "PROIEZIONE_LIFECYCLE")
        check("M06", "protocols/P02-collisione.md", lambda _: "# P02 — Collisione\n",
              "IDENTITA_RISERVATA_OCCUPATA")
        check("M07", "protocols/p01/duplicato.md", lambda _: "# G-001 — Duplicato\n",
              "IDENTITA_DUPLICATA")
        check("M08", "protocols/P99-estraneo.md", lambda _: "# P99 — Estraneo\n",
              "IDENTITA_NON_AUTORIZZATA")
        check("M09", IDENTITIES, replace('"candidate"', '"adopted"'), "STATO_IDENTITA_NON_AUTORIZZATO")
        check("M10", FIXTURES, lambda txt: mutate_fixture(
            txt, lambda p: next(link for link in p["links"] if link["type"] == "L01").update(to="sconosciuto")),
              "UNRESOLVED_LINK")
        check("M11", FIXTURES, lambda txt: mutate_fixture(
            txt, lambda p: find(p, "VFY-201").update(outcome="PASS")), "PIANO_CON_ESITO_INDEBITO", (0, 1))
        check("M12", FIXTURES, lambda txt: mutate_fixture(
            txt, lambda p: find(p, "GR-001").update(recorded="FAIL")), "AGGREGATO_GR_DIVERGENTE")
        check("M13", FIXTURES, lambda txt: mutate_fixture(
            txt, lambda p: find(p, "EV-106").update(version=find(p, "ART-002@1")["id"])),
              "RISCONTRO_DOCUMENTALE_FUORI_VERSIONE")
        check("M14", FIXTURES, lambda txt: mutate_fixture(
            txt, lambda p: find(p, "SNAP-001").update(order=62)), "QUADRO_NON_ANTERIORE")

        command = ("-c", "raise AssertionError('DIAGNOSTICA_WP010')")
        plain, forced = [run_child(scratch, command, mode) for mode in (0, 1)]
        require(plain.returncode == forced.returncode != 0 and not ANSI.search(plain.stderr),
                "TRACCEBACK_DIAGNOSTICO_INCOERENTE")
        had_color = bool(ANSI.search(forced.stderr))
        colored_body = forced.stderr if had_color else "\x1b[31m" + forced.stderr + "\x1b[0m"
        require(ANSI.sub("", colored_body) == plain.stderr and "AssertionError: DIAGNOSTICA_WP010" in plain.stderr,
                "NORMALIZZAZIONE_ANSI_INCOERENTE")
    return {"mutations":tests, "traceback":"REAL_ANSI" if had_color else "INJECTED_ANSI"}


def foundation_suite(as_json):
    # Keep the historical runner intact. Its subprocesses inherit this local override.
    os.environ["PYTHON_COLORS"] = "0"
    os.environ["NO_COLOR"] = "1"
    os.environ.pop("FORCE_COLOR", None)
    foundation = module("tools/validate_foundation.py")["main"]
    foundation.__globals__["MANIFEST"] = MANIFEST

    def verify_package():
        payload = load(MANIFEST)
        authority = payload["wp009_adoption"]
        require(authority["decision"] == "DEC-060" and authority["commit"] == PARENT
                and authority["artifacts_tree"] == WP009_TREE
                and authority["zip_sha256"] == "6958c8225c345033459d68c310b8cf1e49c727223f66877bf5d6a5c8e977498a",
                "INVENTARIO_ADOZIONE_WP009")
        require(payload["protocols"] == ["P00"] and payload["gates"] == ["G-000"]
                and payload["candidate"] == {"protocol":"P01", "gate":"G-001", "authority":"DEC-060"},
                "INVENTARIO_IDENTITA")
        wp009_compatibility()

    verify_package()
    sys.argv = [sys.argv[0], *(["--json"] if as_json else [])]
    return foundation()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--foundation", action="store_true")
    mode.add_argument("--wp009", action="store_true")
    mode.add_argument("--negative", action="store_true")
    mode.add_argument("--check-fixtures", action="store_true")
    mode.add_argument("--capture-scenarios", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        if args.foundation:
            return foundation_suite(args.json)
        if args.wp009:
            output = wp009_compatibility()
        elif args.negative:
            output = negative_checks()
        else:
            validate_identities()
            checks = validate_structure()
            fixtures = load(FIXTURES)
            require(set(fixtures) == {"A", "B"}, "ESEMPI_INCOMPLETI")
            gates = {key: evaluate_gate(project, checks) for key, project in fixtures.items()}
            for project in fixtures.values():
                check_example_text(project)
            positive(fixtures["A"], checks)
            negative_path(fixtures["B"], checks)
            if args.check_fixtures:
                print("Identità, struttura, grafo, gate e percorsi P01 verificati.")
                return 0
            observed = scenario_results(fixtures, checks)
            if args.capture_scenarios:
                print(json.dumps(observed, ensure_ascii=True, indent=2))
                return 0
            require(observed == load(OBSERVED), "REGISTRO_SCENARI_DIVERGENTE")
            output = {"scenarios":observed, "protocol_sections":12, "gate_checks":len(checks),
                      "examples":{key: {"matrix":row, "result":result, "counts":dict(Counter(checks.values()))}
                                  for key, (row, result, checks) in gates.items()}}
        print(json.dumps(output, ensure_ascii=True, indent=None if args.json else 2, sort_keys=True))
        return 0
    except (OSError, ValueError, KeyError, AssertionError, subprocess.SubprocessError) as error:
        print(f"FAIL WP-010: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
