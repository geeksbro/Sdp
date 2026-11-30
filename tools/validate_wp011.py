"""Read-only validator for P02, G-002 and the two WP-011 illustrative dossiers."""

import argparse
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import re
from runpy import run_path
from shutil import copy2
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
DEVELOPMENT = run_path(str(ROOT / "tools/validate_development.py"))
require = DEVELOPMENT["require"]
read = DEVELOPMENT["read"]
load = DEVELOPMENT["load"]
module = DEVELOPMENT["module"]
table = DEVELOPMENT["table"]

PROTOCOL = "protocols/P02-experience-design.md"
GATE = "protocols/p02/G002-DESIGN-REVIEW.md"
MAP = "protocols/p02/INTEGRAZIONE.md"
FIXTURES = "artifacts/experience/examples/FIXTURES.json"
MANIFEST = "development/MANIFEST-WP-011.json"
OBSERVED = "reports/evidence/WP-011-ESITI.json"


def ids(prefix, size):
    return [f"{prefix}-{number:02}" for number in range(1, size + 1)]


def validate_protocol():
    protocol = read(PROTOCOL)
    headings = re.findall(r"^## .+$", protocol, re.M)
    require(len(headings) == 12 and headings == re.findall(r"^## .+$", read("protocols/PROTOCOL-TEMPLATE.md"), re.M)
            and protocol.startswith("# P02 — Experience Design\n") and "{{" not in protocol, "SEZIONI_PS")
    metadata = protocol.split(headings[1], 1)[0]
    for label in ("ID e titolo", "Edizione, revisione e stato", "Titolare e assegnazione",
                  "Standard applicato", "Fonti normative", "Decisione e attivazione (C)"):
        require(re.search(rf"^\| {re.escape(label)} \| [^|\n]+ \|$", metadata, re.M), "METADATI_PS " + label)
    require(all(value in metadata for value in ("0.1.0", "WP-011/P02-R1", "Per revisione", "DEC-066", "WP-003-R1")),
            "REVISIONE_PS")
    clauses = re.findall(r"^### (P02\.\d+) — .+$", protocol, re.M)
    require(clauses == [f"P02.{i}" for i in range(1, 9)], "CLAUSOLE_P02")
    sections = re.split(r"^## .+$", protocol, flags=re.M)
    for section, prefix, count, columns in [(3,"ING",3,3),(4,"IN",6,6),(7,"OUT",5,5),(8,"CA",7,5),(9,"EV",5,5)]:
        rows = [line.strip("|").split("|") for line in sections[section].splitlines()
                if line.startswith(f"| {prefix}-")]
        keys = [row[0].strip().split()[0] for row in rows]
        require(keys == ids(prefix, count) and all(len(row) == columns and all(c.strip() for c in row) for row in rows),
                f"TABELLA_PS {prefix}")
        if prefix in {"IN", "OUT", "EV"}:
            categories = [row[1].strip() for row in rows]
            require(any(c.startswith("O") for c in categories)
                    and all(c[0] in "OCF" and c != "C" for c in categories), "CONDIZIONE_PS")

    checks = table(GATE, r"CHK-\d{2}")
    common = {row[0] for row in table("quality/CONTROL-CATALOG.md", r"CAT-\d{2}")}
    require([row[0] for row in checks] == ids("CHK", 18), "INSIEME_CHK")
    require(all(len(row) == 8 and all(row) and row[1] in common
                and row[2] in {"CA-01","CA-02","CA-03","CA-04","CA-06"} for row in checks), "CHK_CA_CAT")
    for candidate, source in ((GATE,"quality/DEFINITION-TEMPLATE.md"),
                              ("protocols/p02/TEMPLATE-GR.md","quality/EXECUTION-TEMPLATE.md")):
        require(re.findall(r"^## .+$", read(candidate), re.M) == re.findall(r"^## .+$", read(source), re.M),
                "SEZIONI_QG")
    standard = table("lifecycle/TRANSIZIONI.md", r"T[EI]\d{2}")
    local = table(MAP, r"T[EI]\d{2}")
    require([row[:3] + row[4:6] for row in standard] == [row[:5] for row in local]
            and all(len(row) == 6 and all(row) for row in local), "PROIEZIONE_LIFECYCLE")
    require([row[0] for row in table(MAP, r"P02\.\d+")] == clauses, "MATRICE_NORMATIVA")
    return checks


def indexed(rows, name):
    keyed = {row[0]:row[1:] for row in rows}
    require(len({key.casefold() for key in keyed}) == len(rows) and all(keyed), "ID_DUPLICATO " + name)
    return keyed


def follow(case, label):
    path = indexed(case["paths"], "FLOW")
    states = indexed(case["states"], "ST")
    transitions = indexed(case["transitions"], "INT")
    start, steps = path[label]
    route = [start]
    for name in steps:
        require(name in transitions and transitions[name][0] == route[-1], "PERCORSO_DISCONTINUO " + label)
        route.append(transitions[name][1])
    require(states[route[-1]][-1], "PERCORSO_SENZA_RIENTRO " + label)
    return route


def validate_flow(case):
    tasks = indexed(case["tasks"], "TASK")
    requirements = indexed(case["sources"], "REQ")
    views = indexed(case["surfaces"], "VIEW")
    states = indexed(case["states"], "ST")
    transitions = indexed(case["transitions"], "INT")
    flows = indexed(case["paths"], "FLOW")
    roles = set(case["roles"])
    require(roles and case["profile"] in {"semplice","medio","complesso"} and case["platforms"] and case["scope"],
            "PROFILO_FLOW")
    covered = set()
    for task, (path, actor, references, context, intention, assumption, success) in tasks.items():
        require(path in flows and actor in roles and references and set(references) <= requirements.keys()
                and all((context,intention,assumption,success)), "COMPITO_NON_RISOLTO " + task)
        require(all(transitions[step][2] == actor for step in flows[path][1] if step in transitions),
                "RUOLO_PERCORSO_INCOERENTE " + task)
        covered.update(references)
    require(covered == requirements.keys(), "REQ_COMPORTAMENTALE_SCOPERTO")
    for view, (name, task_refs, actors, content, access) in views.items():
        require(task_refs and set(task_refs) <= tasks.keys() and actors and set(actors) <= roles
                and all((name,content,access)), "SUPERFICIE_NON_MOTIVATA " + view)
        require(all(tasks[task][1] in actors for task in task_refs), "RUOLO_SUPERFICIE " + view)
    require(set(views) == {row[0] for row in states.values()}, "STATO_O_SUPERFICIE_NON_RISOLTI")
    for state, (view, category, condition, usable) in states.items():
        require(view in views and category and condition and isinstance(usable, bool), "STATO_NON_DEFINITO " + state)
    features = {row[1] for row in states.values()}
    outgoing = {state:set() for state in states}
    for transition, item in transitions.items():
        origin, target, actor, event, condition, feedback, effect, uses, modes, tags = item
        require(origin in states and target in states, "STATO_NON_DEFINITO " + transition)
        require(actor in views[states[origin][0]][2] and actor in views[states[target][0]][2],
                "RUOLO_TRANSIZIONE " + transition)
        require(all((event,condition,feedback,effect,uses,modes,tags)), "INTERAZIONE_NON_DEFINITA " + transition)
        if "irreversible" in tags:
            require(states[origin][1] == "confirmation" and any(
                other[0] == origin and "alternate" in other[-1] for other in transitions.values()),
                "CONFERMA_O_RIENTRO_IRREVERSIBILE")
        if "repeat" in tags:
            require(origin == target and "text" in modes, "CONTRATTO_DI_RIPETIZIONE")
        features.update(tags)
        outgoing[origin].add(target)
    require(set(case["expected"]) <= features, "STATO_APPLICABILE_MANCANTE")
    usable = {key for key, row in states.items() if row[-1]}
    while True:
        expanded = usable | {key for key, destinations in outgoing.items() if usable & destinations}
        if expanded == usable:
            break
        usable = expanded
    require(usable == states.keys(), "NAVIGAZIONE_SENZA_USCITA")
    for path in flows:
        follow(case, path)
    visited = {state for path in flows for state in follow(case, path)}
    flow_ingress = {row[0] for row in flows.values()}
    visits = flow_ingress | visited
    while True:
        expanded = visits | set().union(*(outgoing[key] for key in visits))
        if expanded == visits:
            break
        visits = expanded
    require(visits == states.keys(), "STATO_IRRAGGIUNGIBILE")
    return states, transitions


def validate_tokens(case):
    tokens = indexed(case["tokens"], "TOK")
    themes = case["themes"]
    require(themes and len(set(themes)) == len(themes), "TEMI_NON_DEFINITI")
    for key, (layer, kind, unit, meaning, values) in tokens.items():
        require(layer in {"primitive","semantic","component"} and kind and unit and meaning,
                "TOKEN_CAMPI " + key)
        require(set(values) == set(themes), "TEMA_INCOMPLETO " + key)
    visited = set()

    def resolve(token, theme, trail):
        require(token in tokens, "TOKEN_INESISTENTE " + token)
        require(token not in trail, "CICLO_TOKEN " + token)
        if (token, theme) in visited:
            return
        layer, kind, unit, _, values = tokens[token]
        value = values[theme]
        require(isinstance(value, str) and value, "VALORE_TOKEN " + token)
        if value.startswith("TOK-"):
            resolve(value, theme, trail | {token})
            dependency = tokens[value]
            require(dependency[1:3] == [kind,unit], "TIPO_TOKEN_INCOMPATIBILE")
            require((layer == "semantic" and dependency[0] in {"primitive","semantic"})
                    or (layer == "component" and dependency[0] == "semantic"), "STRATO_TOKEN_INCOERENTE")
        else:
            require(kind != "color" or re.fullmatch(r"#[0-9A-Fa-f]{6}", value), "VALORE_COLORE")
        visited.add((token, theme))

    for theme in themes:
        for token in tokens:
            resolve(token, theme, set())
    return tokens


def validate_design(case, states, transitions):
    tokens = validate_tokens(case)
    components = indexed(case["components"], "CMP")
    families = {state[1] for state in states.values()}
    purposes = set()
    for key, (purpose, anatomy, refs, variants, rule, good, bad) in components.items():
        require(all((purpose,anatomy,refs,variants,rule,good,bad)), "COMPONENTE_SENZA_RESPONSABILITA " + key)
        require(purpose.strip().casefold() not in purposes, "COMPONENTE_DUPLICATO " + key)
        purposes.add(purpose.strip().casefold())
        require(set(refs) <= tokens.keys(), "TOK_COMPONENTE_NON_RISOLTO " + key)
        require(variants and set(variants) <= families and len(set(variants)) == len(variants),
                "VARIANTE_INCOERENTE " + key)
    used = set()
    for name, row in transitions.items():
        origin, target, *_, uses, modes, tags = row
        require(set(uses) <= components.keys(), "COMPONENTE_INESISTENTE " + name)
        for key in uses:
            require({states[origin][1],states[target][1]} & set(components[key][3]),
                    "VARIANTE_FUORI_CONTESTO " + key + "/" + name)
        used.update(uses)
        require(set(modes) <= {"text","visual","screen_reader","audio","haptic","color"}
                and set(modes) - {"color"}, "SEGNALE_SOLO_COLORE " + name)
    require(used == components.keys(), "COMPONENTE_SENZA_USO")

    a11y = indexed(case["a11y"], "AX")
    needs = {task[0] for task in case["tasks"]}
    a11y_coverage = set()
    for tasks, rule, method in a11y.values():
        require(tasks and rule and method and set(tasks) <= needs, "REGOLA_ACCESSIBILITA")
        a11y_coverage.update(tasks)
    require(a11y_coverage == needs, "REGOLA_ACCESSIBILITA_MANCANTE")
    motion = indexed(case["motion"], "MOT")
    for trigger, purpose, states_rule, timing, interrupted, reduced, performance in motion.values():
        require(trigger in transitions and purpose and states_rule and timing and performance,
                "MOTION_SENZA_FINALITA")
        require(interrupted and any("motion_interrupt" in row[-1] for row in transitions.values()),
                "MOTION_SENZA_INTERRUZIONE")
        require(reduced, "MOTION_SENZA_RIDUZIONE")


def history(case):
    versions, nodes = case["versions"], case["ets"]["nodes"]
    _, edges = graph(case)
    adopted = nodes[case["prdAct"]]
    require(adopted["human"] and adopted["simulated"]
            and connected(edges, case["prdAct"], "L22") == {versions["prd"]}, "PRD_ATTO_NON_RISOLTO")
    qg = module("quality/checks/validate_model.py")
    if case["case"] == "A":
        old = load("artifacts/prd/examples/FIXTURES.json")["A"]
        indexes = {node["id"]:node for node in old["nodes"]}
        prior = indexes.get(case["prdAct"], {})
        required = {node["id"].split("::")[1] for node in old["nodes"]
                    if node["kind"] == "REQUIREMENT" and not node.get("historical")}
        require(old["prd"] == versions["prd"] and old["vision"] == versions["vision"]
                and prior.get("human") and prior.get("simulated")
                and any(edge["type"] == "L22" and edge["from"] == case["prdAct"]
                        and edge["to"] == versions["prd"] for edge in old["links"])
                and {row[0] for row in case["sources"]} == required, "BASE_WP010_A_NON_RISOLTA")
        for req, ca, _ in case["sources"]:
            require(indexes[f"{case['ns']}::{ca}"]["requirement"] == f"{case['ns']}::{req}",
                    "CA_WP010_NON_RISOLTO")
        return
    old = load("artifacts/prd/examples/FIXTURES.json")["B"]
    item = case["rebase"]
    historical = next(node for node in old["nodes"] if node["id"] == old["gate"])
    require(historical["recorded"] == "FAIL" and old["prd"] == item["previous"]
            and old["gate"] == item["previousGate"]
            and nodes[item["previousGate"]]["result"] == "FAIL"
            and nodes[item["previousGate"]]["version"] == item["previous"]
            and versions["prd"] != item["previous"], "STORICO_B_ALTERATO")
    require(nodes[item["event"]]["after"] == versions["prd"]
            and nodes[item["contract"]]["scope"] and item["approval"] == case["prdAct"],
            "B_CORREZIONE_NON_RISOLTA")
    text = read(case["files"]["prd"])
    for number, observation in enumerate(item["observations"], 1):
        require(f"| CHK-{number:02} | {observation} | A · PASS" in text, "PROVA_NUOVO_PRD_B")
    require(item["checks"] == len(item["observations"]) == 17, "CHECK_G001_B")
    facts = qg["gate_facts"]("A", "V", "V", {"SOSTENUTO"})
    require(qg["aggregate"](qg["load_model"]()[0], facts) == ("AG07",item["expected"])
            and item["expected"] == nodes[item["currentGate"]]["result"] == "PASS"
            and nodes[item["currentGate"]]["version"] == versions["prd"]
            and nodes[item["review"]]["result"] == "REVIEW PASSED"
            and nodes[item["approval"]]["human"], "ADOZIONE_B_NON_RISOLTA")
    require(connected(edges, item["review"], "L21") == {versions["prd"]}, "REVISIONE_P01_B_FUORI_VERSIONE")
    adopted_act = [key for key, record in nodes.items() if record.get("adoption") == item["approval"]]
    require(len(adopted_act) == 1, "ATTO_P01_B")
    adoption_decision = nodes[adopted_act[0]]
    base = connected(edges,adopted_act[0],"L15",True)
    require(adoption_decision["human"] and adoption_decision["simulated"] and len(base) == 1, "QUADRO_P01_B")
    snapshot = next(iter(base))
    require({versions["prd"],item["contract"],item["currentGate"],item["review"]}
            <= connected(edges,snapshot,"L14",True)
            and nodes[item["review"]]["order"] < nodes[snapshot]["order"] < adoption_decision["order"],
            "QUADRO_P01_B_NON_ANTERIORE")
    guards = {"AUT":True,"LIB":True}
    require([
        lifecycle("TE00","AV","NEW",REG=True),
        lifecycle("TE01","RA","E0",**guards,AVV=True),
        lifecycle("TE02","RA","E1",**guards,ESE=True),
        lifecycle("TE03","RA","E2",**guards,PRO=True,REV=True),
        lifecycle("TE07","RA","E3",**guards,PRO=True,REV=True,RIV=True,APR=True),
        lifecycle("TE09","AP","E4",**guards,PRO=True,RIV=True,APR=True,FAV=True),
        lifecycle("TE12","RA","E5",**guards,PRO=True,RIV=True,APP=True,POS=True),
    ] == ["A TE00 E0","A TE01 E1","A TE02 E2","A TE03 E3","A TE07 E4","A TE09 E5",
          "A TE12 " + item["terminal"]], "CHIUSURA_P01_B")


def graph(case):
    raw = case["ets"]
    ets = module("evidence/checks/validate_model.py")
    nodes = raw["nodes"]
    require(len({ident.casefold() for ident in nodes}) == len(nodes), "ID_DOMINIO_ETS_DUPLICATO")
    for key, node in nodes.items():
        require(ets["KEY"].fullmatch(key) and key.startswith(case["ns"] + "::"), "ID_ETS_INVALIDO")
        if "location" in node:
            require(ets["valid_ref"](node["location"]), "FONTE_ETS_NON_RISOLTA")
    issues = set()
    edges = ets["build_edges"](raw, nodes, ets["model"]()[0], issues)
    require(not issues, "RELAZIONE_ETS " + ", ".join(sorted(issues)))
    require(len({edge["id"].casefold() for edge in edges}) == len(edges)
            and len({(e["type"],e["from"],e["to"]) for e in edges}) == len(edges),
            "RELAZIONE_ETS_DUPLICATA")
    allowed = {"L07","L08","L09","L10","L11","L12","L13","L14","L15","L17","L21","L22","L24","L27"}
    require(all(edge["type"] in allowed and edge["owner"] and edge["scope"] and edge["order"] > 0
                and ets["KEY"].fullmatch(edge["id"]) for edge in edges), "RELAZIONE_ETS_NON_AMMESSA")
    return nodes, edges


def connected(edges, key, kind, incoming=False):
    return module("evidence/checks/validate_model.py")["neighboring"](edges, key, kind, incoming)


def gate_result(case, checks, compare=True):
    nodes, edges = graph(case)
    versions = case["versions"]
    prd, flow, ds = (versions[key] for key in ("prd","flow","ds"))
    objects = {flow,ds}
    require(connected(edges, flow, "L27", True) == {prd}
            and connected(edges, ds, "L27", True) == {prd,flow}, "DIPENDENZA_BASELINE_DIVERGENTE")
    plans = {}
    for key, plan in nodes.items():
        if plan["kind"] != "VERIFICATION" or plan["type"] != "SOFTWARE":
            continue
        require(plan["status"] == "PLANNED" and plan["method"] and plan["expectedEvidence"]
                and not ({"objects","observed","result","order","execution"} & plan.keys())
                and not any(connected(edges,key,rel) for rel in ("L09","L11"))
                and not connected(edges,key,"L08",True)
                and connected(edges,key,"L27",True) == {prd,flow,ds}, "PIANO_L08_O_ESITO_INDEBITO")
        criteria = connected(edges,key,"L07",True)
        require(len(criteria) == 1 and nodes[next(iter(criteria))]["purpose"] == "PRODUCT",
                "CRITERIO_PIANO_NON_RISOLTO")
        plans[key] = next(iter(criteria)).split("::")[1]
    require(sorted(plans.values()) == sorted(row[1] for row in case["sources"]), "PIANI_NON_COPERTI")
    documents = [node for node in nodes.values() if node["kind"] == "VERIFICATION" and node["type"] == "DOCUMENT"]
    doc_checks = {node["check"] for node in documents}
    require(len(doc_checks) == len(documents) and doc_checks == {row[0] for row in checks}, "CONTROLLI_GR_INCOMPLETI")
    by_check = {node.get("check"):key for key,node in nodes.items()
                if node["kind"] == "VERIFICATION" and node["type"] == "DOCUMENT"}
    qg = module("quality/checks/validate_model.py")
    contributions = {}
    current = set()
    for chk, _, criterion, condition, method, *_ in checks:
        key = by_check[chk]
        item = nodes[key]
        numeric = int(chk[-2:])
        applicability = numeric not in {int(number) for number in case["inactive"]}
        expected = ({flow} if numeric <= 8 or numeric == 18 else
                    {ds} if numeric <= 11 else objects)
        require(item["method"] == method and set(item["objects"]) == expected
                and connected(edges,key,"L08",True) == expected
                and connected(edges,key,"L07",True) == {f"{case['ns']}::CA-P02-{criterion[3:]}@WP-011/P02-R1"},
                "VERIFICA_DOCUMENTALE_NON_RISOLTA " + chk)
        records, proofs = connected(edges,key,"L11"), connected(edges,key,"L09")
        if not applicability:
            require(condition != "Tutti" and item["status"] == "EXCLUDED" and item["condition"]
                    and not records and not proofs, "ESCLUSIONE_CHECK_NON_RISOLTA")
            contributions[chk] = "ESCLUSO"
            continue
        require(item["status"] == "EXECUTED" and len(records) == len(proofs) == 1, "PROVA_DOCUMENTALE_MANCANTE")
        ref, evidence = next(iter(records)), next(iter(proofs))
        result, ev = nodes[ref], nodes[evidence]
        require(set(result["objects"]) == set(ev["objects"]) == expected
                and result["check"] == chk and ev["observation"] and ev["type"] == "DOCUMENT"
                and connected(edges,ref,"L10",True) == {evidence}, "PROVA_FUORI_VERSIONE")
        contributions[chk] = qg["contribution"](
            (chk, criterion, "A", "V", result["outcome"], result["validity"], result["proof"], "CURRENT", "—", ""), {})
        current.add(ref)
    gate_id = case["gr"]
    gate = nodes[gate_id]
    require(gate["gate"] == "SDP::G-002@WP-011/P02-R1" and set(gate["version"]) == objects
            and current == connected(edges, gate_id, "L13", True), "GR_VERSIONE_O_CONTRIBUTI")
    ag, result = qg["aggregate"](qg["load_model"]()[0],
                                  qg["gate_facts"]("A", "V", "V", set(contributions.values())))
    if compare:
        require(gate["result"] == result == case["gate"], "AGGREGATO_DIVERGENTE")
        protected = case["sideEffects"]["protected"]
        actions = indexed(case["transitions"], "INT")
        prohibited = [record for record in case["sideEffects"]["exposures"]
                      if record["data"] in protected and record["role"] == "revisore"]
        require(all(item["transition"] in actions and actions[item["transition"]][2] == item["role"]
                    and item["data"] in actions[item["transition"]][6] for item in prohibited),
                "CONFLITTO_NON_RICONDUCIBILE")
        require(bool(prohibited) == (contributions["CHK-07"] == "NEGATIVO"
                and contributions["CHK-18"] == "NEGATIVO"), "CONFLITTO_E_GR_DIVERGENTI")
    return ag, result, contributions


def lifecycle(ident, actor, phase, **facts):
    lc = module("lifecycle/checks/validate_model.py")
    catalog = lc["model"]()[1]
    edge = next(item for item in catalog if item.id == ident)
    require(phase in edge.origins, "FASE_ORIGINE_LC")
    return lc["decide"]([edge], actor, facts, phase)


def entry(case, operation="P02"):
    versions, title = case["versions"], case["mandate"]
    auth = title["effective"] and title["human"] and title["issuer"] == "po" and operation in title["scope"]
    resolved = case["adopted"] and versions["prd"] == versions["expected_prd"]
    if resolved:
        history(case)
    return lifecycle("TE01","RA","E0",AUT=auth,LIB=True,AVV=resolved)


def eligible(case):
    actors = case["auth"]
    return (actors["rv"] not in actors["contributors"]
            and actors["ap"] in actors["humans"] and actors["ap"] not in actors["contributors"])


def close(case, checks):
    nodes, edges = graph(case)
    versions = {case["versions"]["flow"],case["versions"]["ds"]}
    dec = nodes[case["decision"]]
    require(dec["simulated"] and dec["human"] and dec["actor"] == "po", "ATTO_NON_IDONEO")
    decision_base = connected(edges,case["decision"],"L15",True)
    require(len(decision_base) == 1, "SNAPSHOT_ASSENTE")
    snap = next(iter(decision_base))
    assumptions = connected(edges,snap,"L14",True)
    require(versions | {case["gr"], case["versions"]["prd"], case["prdAct"]} <= assumptions
            and set(nodes[snap]["version"]) == versions
            and all(nodes[ref].get("order",0) < nodes[snap]["order"] for ref in assumptions)
            and nodes[snap]["order"] < dec["order"], "SNAPSHOT_NON_ANTERIORE")
    require(lifecycle("TE00","AV","NEW",REG=True) == "A TE00 E0"
            and entry(case) == "A TE01 E1"
            and lifecycle("TE02","RA","E1",AUT=True,LIB=True,ESE=True) == "A TE02 E2", "INGRESSO_NON_RISOLTO")
    result = gate_result(case, checks)[1]
    if result == "PASS":
        peer_review = {ref for ref,node in nodes.items()
                       if node["kind"] == "REVIEW" and node.get("actor") == case["auth"]["rv"]
                       and node["result"] == "REVIEW PASSED" and ref in assumptions
                       and connected(edges,ref,"L21") == versions}
        approvals = {ref for ref,node in nodes.items() if node["kind"] == "APPROVAL" and node.get("human")
                     and node.get("actor") == case["auth"]["ap"] and node.get("decision") == case["decision"]
                     and connected(edges,ref,"L22") == versions}
        require(dec["effect"] == "APPROVAZIONE" and peer_review and approvals and eligible(case), "ATTI_P02_NON_RISOLTI")
        const = {"AUT":True,"LIB":True,"PRO":True}
        require([
            lifecycle("TE03","RA","E2",**const,REV=True),
            lifecycle("TE07","RA","E3",**const,REV=True,RIV=True,APR=True),
            lifecycle("TE09","AP","E4",**const,RIV=True,APR=True,FAV=True),
            lifecycle("TE12","RA","E5",**const,RIV=True,APP=True,POS=True),
        ] == ["A TE03 E3","A TE07 E4","A TE09 E5","A TE12 E6"], "CHIUSURA_POSITIVA_P02")
        return "E6_POSITIVO_CON_PROVE_FUTURE"
    causes = [ref for ref in assumptions if nodes[ref]["kind"] == "IMPEDIMENT"
              and connected(edges,ref,"L24",True)]
    require(result == "FAIL" and causes and dec["effect"] == "ANNULLAMENTO", "CAUSA_O_ANNULLAMENTO_ASSENTE")
    require([
        lifecycle("TI01","RI","NEW",REG=True,IMP=True),
        lifecycle("TE03","RA","E2",AUT=True,LIB=False,PRO=False,REV=True),
        lifecycle("TE14","PO","E2",ANN=True,APER=True),
        lifecycle("TE13","RA","E5",NEG=True),
    ] == ["A TI01 I0","N E2","A TE14 E5","A TE13 E6"], "CHIUSURA_NEGATIVA_P02")
    return "E6_ANNULLATO_DOPO_FAIL"


def compare_example(case):
    flow = read(case["files"]["flow"])
    ds = read(case["files"]["ds"])
    report = read(case["files"]["record"])
    def row(record):
        return "| " + " | ".join(", ".join(item) if isinstance(item,list) else item for item in record) + " |"

    for name, origin, target, *details in case["transitions"]:
        require(row([f"INT-{name}",f"ST-{origin}",f"ST-{target}",*details]) in flow,
                "FLOW_E_FIXTURE_DIVERGENTI " + name)
    for name, *details, usable in case["states"]:
        require(row([f"ST-{name}",*details,"sì" if usable else "rientro necessario"]) in flow,
                "STATO_E_FIXTURE_DIVERGENTI " + name)
    for path in case["paths"]:
        require(row(path) in flow, "PERCORSO_E_FIXTURE_DIVERGENTI " + path[0])
    if "```mermaid" in flow:
        diagram = flow.split("```mermaid",1)[1].split("```",1)[0]
        transitions = indexed(case["transitions"], "INT")
        drawn = re.findall(r"^\s+(\w+)(?:\[[^\]]+\])? -->\|(\w+)\| (\w+)", diagram, re.M)
        expected = set(entity(case,"paths","FLOW-01")[2] + entity(case,"paths","FLOW-ALT-01")[2])
        require({name for _,name,_ in drawn} == expected and len(drawn) == len(expected)
                and all(transitions[name][:2] == [start,end] for start,name,end in drawn),
                "VISTA_DERIVATA_DIVERGENTE")
    for key, layer, kind, unit, role, themes in case["tokens"]:
        values = ", ".join(f"{theme} {value}" for theme,value in themes.items())
        require(row([key,layer,kind,unit,role,values]) in ds, "DS_E_FIXTURE_DIVERGENTI " + key)
    for component in case["components"]:
        require(row(component) in ds, "COMPONENTE_E_FIXTURE_DIVERGENTI " + component[0])
    for number, observation in enumerate(case["obs"],1):
        key = f"EV-2{number:02}"
        record = case["ets"]["nodes"].get(f"{case['ns']}::{key}")
        require(f"| CHK-{number:02} | {observation} |" in report
                and (record is None or record["observation"] == observation), "OSSERVAZIONE_DIVERGENTE " + key)


def entity(case, field, key):
    return next(row for row in case[field] if row[0] == key)


def node(case, ref):
    return case["ets"]["nodes"][f"{case['ns']}::{ref}"]


def changed_token(case, changed):
    before = deepcopy(case)
    candidate = deepcopy(case)
    token = entity(candidate,"tokens",changed)
    token[5][candidate["themes"][0]] = "TOK-INK"
    impacted = {changed}
    while True:
        expanded = impacted | {item[0] for item in candidate["tokens"] if impacted & set(item[5].values())}
        if expanded == impacted:
            break
        impacted = expanded
    components = {item[0] for item in candidate["components"] if impacted & set(item[3])}
    uses = {row[0] for row in candidate["transitions"] if components & set(row[8])}
    validate_tokens(candidate)
    require(before == case and node(case,"GR-201") == node(before,"GR-201")
            and uses and components == {"CMP-02","CMP-03"}, "IMPATTO_TOKEN_NON_RISOLTO")
    return "ALIAS_COMPONENTI_SUPERFICI_PROVE_DA_RIVALUTARE"


def prd_delta(case):
    previous = case["versions"]["prd"]
    versions = case["versions"]
    replacement = previous.rsplit("@",1)[0] + "@3"
    versions["expected_prd"] = replacement
    require(entry(case) == "N E0", "USO_CORRENTE_PRD_OBSOLETO")
    wp009 = module("tools/validate_wp009.py")
    old = wp009["load_fixtures"]()["A"]
    return wp009["clone_change"](old,"PRD",True)


def flow_status(case):
    validate_flow(case)
    return "FLOW_STRUTTURA_VALIDA"


def design_status(case):
    validate_design(case,*validate_flow(case))
    return "DS_STRUTTURA_VALIDA"


def scenario_results(fixtures, checks):
    a,b = fixtures["A"],fixtures["B"]
    observed = []

    def sample(name, base, expected, evaluate, modify=None):
        data = deepcopy(base)
        if modify:
            modify(data)
        try:
            actual = evaluate(data)
        except ValueError as error:
            actual = str(error).split(" ",1)[0]
        require(actual == expected, f"S{len(observed)+1:02} {name}: atteso {expected}, osservato {actual}")
        observed.append({"id":f"S{len(observed)+1:02}", "scenario":name, "expected":expected, "observed":actual})

    def assert_transition(data, event, flag, expected):
        _, transitions = validate_flow(data)
        require(flag in transitions[event][-1], "EVENTO_CONDIZIONE_DIVERGENTE")
        return expected

    def uncovered(data):
        for task in data["tasks"]:
            if "REQ-102@1" in task[3]:
                task[3].remove("REQ-102@1")

    def component_duplicate(data):
        duplicate = list(entity(data,"components","CMP-01"))
        duplicate[0] = "CMP-99"
        data["components"].append(duplicate)

    def dead_end(data):
        data["transitions"] = [t for t in data["transitions"] if t[0] != "BACK"]

    def missing_loading(data):
        data["states"] = [s for s in data["states"] if s[0] != "LOAD"]

    def historical_b(data):
        data["versions"]["prd"] = data["rebase"]["previous"]
        data["versions"]["expected_prd"] = data["rebase"]["previous"]
        data["adopted"] = False

    def record_unknown(data):
        node(data,"VR-212").update(outcome="INDETERMINATE", validity="UNKNOWN", proof="UNKNOWN")

    def fake_object(data):
        data["ets"]["links"].append({"id":f"{data['ns']}::TL-999", "type":"L08",
                                   "from":data["versions"]["flow"], "to":f"{data['ns']}::VFY-260",
                                   "order":99, "owner":"ie", "scope":data["name"]})

    def path(data, name):
        return "→".join(follow(data,name))

    sample("Mandato P02 efficace",a,"A TE01 E1",entry)
    sample("Mandato assente",a,"N E0",entry,lambda p:p["mandate"].update(effective=False))
    sample("PRD non adottato, caso B storico",b,"N E0",entry,historical_b)
    sample("Versione PRD obsoleta",a,"N E0",entry,lambda p:p["versions"].update(
        prd=f"{p['ns']}::ART-002@1"))
    sample("Requisito senza copertura",a,"REQ_COMPORTAMENTALE_SCOPERTO",flow_status,uncovered)
    sample("Superficie senza motivazione",a,"SUPERFICIE_NON_MOTIVATA",flow_status,
           lambda p:entity(p,"surfaces","VIEW-02").__setitem__(2,[]))
    sample("Flusso ordinario completo",a,"LIST→LOAD→READ→LIST",lambda p:path(p,"FLOW-01"))
    sample("Alternativa per turno assente",a,"LIST→LOAD→MISSING→LIST",lambda p:path(p,"FLOW-ALT-01"))
    sample("Stato vuoto con informazione distinta",a,"STATO_VUOTO_RISOLTO",
           lambda p:assert_transition(p,"EMPTY","empty","STATO_VUOTO_RISOLTO"))
    sample("Attesa precede la lettura",a,"LIST→LOAD→READ→LIST",lambda p:path(p,"FLOW-01"))
    sample("Errore di orari",a,"ERRORE_RISOLTO",lambda p:assert_transition(p,"BAD","error","ERRORE_RISOLTO"))
    sample("Recupero da errore",a,"READ→EDIT→INVALID→EDIT→READ",lambda p:path(p,"FLOW-ALT-02"))
    sample("Salva offline",a,"OFFLINE_RISOLTO",lambda p:assert_transition(p,"SAVE","offline","OFFLINE_RISOLTO"))
    sample("Permesso negato e ritorno",b,"DRIVER→DENIED→DRIVER",lambda p:path(p,"FLOW-ALT-01"))
    sample("Interruzione e ripristino",a,"EDIT→INTERRUPT→RESTORE→LIST",lambda p:path(p,"FLOW-03"))
    sample("Invio irreversibile con conferma e alternativa",b,"PROTEZIONE_RISOLTA",
           lambda p:assert_transition(p,"SEND","irreversible","PROTEZIONE_RISOLTA"))
    sample("Interazione ripetuta con singolo effetto",b,"RIPETIZIONE_RISOLTA",
           lambda p:assert_transition(p,"REPEAT","repeat","RIPETIZIONE_RISOLTA"))
    sample("Navigazione senza uscita valida",a,"NAVIGAZIONE_SENZA_USCITA",flow_status,dead_end)
    sample("Stato applicabile non definito",a,"STATO_NON_DEFINITO",flow_status,missing_loading)
    sample("Interazione incompatibile con PRD",b,"NEGATIVO",lambda p:gate_result(p,checks)[2]["CHK-07"])
    sample("Token semantico valido",a,"DS_STRUTTURA_VALIDA",design_status)
    sample("Alias verso token inesistente",a,"TOKEN_INESISTENTE",design_status,
           lambda p:entity(p,"tokens","TOK-TEXT")[5].update(chiaro="TOK-ASSENTE"))
    sample("Alias in ciclo",a,"CICLO_TOKEN",design_status,
           lambda p:(entity(p,"tokens","TOK-TEXT")[5].update(chiaro="TOK-STATUS"),
                     entity(p,"tokens","TOK-STATUS")[5].update(chiaro="TOK-TEXT")))
    sample("Componente privo di responsabilità",a,"COMPONENTE_SENZA_RESPONSABILITA",design_status,
           lambda p:entity(p,"components","CMP-01").__setitem__(1,""))
    sample("Variante incoerente",a,"VARIANTE_INCOERENTE",design_status,
           lambda p:entity(p,"components","CMP-02")[4].append("stato-ignoto"))
    sample("Duplicazione di responsabilità di componente",a,"COMPONENTE_DUPLICATO",design_status,component_duplicate)
    sample("Tema alternativo incompleto",a,"TEMA_INCOMPLETO",design_status,
           lambda p:entity(p,"tokens","TOK-STATUS")[5].pop("scuro"))
    sample("Regola di accessibilità mancante",a,"REGOLA_ACCESSIBILITA_MANCANTE",design_status,
           lambda p:p.update(a11y=[]))
    sample("Feedback affidato solamente al colore",a,"SEGNALE_SOLO_COLORE",design_status,
           lambda p:entity(p,"transitions","SAVE").__setitem__(9,["color"]))
    sample("Finalità Motion documentata",a,"DS_STRUTTURA_VALIDA",design_status)
    sample("Nuova azione interrompe animazione",a,"INTERRUZIONE_MOTION_RISOLTA",
           lambda p:assert_transition(p,"LEAVE","motion_interrupt","INTERRUZIONE_MOTION_RISOLTA"))
    sample("Profilo ridotto documentato",a,"DS_STRUTTURA_VALIDA",design_status)
    sample("Cambio di requisito adottato rende la base obsoleta",a,
           "PRD->DATA,DS,FLOW,PLAN,TRD; RIESAME; STORICO_INTEGRO",prd_delta)
    sample("Cambio di token condiviso",a,"ALIAS_COMPONENTI_SUPERFICI_PROVE_DA_RIVALUTARE",
           lambda p:changed_token(p,"TOK-STATUS"))
    sample("Impatto trasversale WP-009 da Flow",a,"FLOW->DATA,DS,PLAN,TRD; RIESAME; STORICO_INTEGRO",
           lambda p:module("tools/validate_wp009.py")["clone_change"](
               module("tools/validate_wp009.py")["load_fixtures"]()["B"],"FLOW",True))
    sample("G-002 favorevole",a,"AG07 PASS",lambda p:" ".join(gate_result(p,checks)[:2]))
    sample("G-002 negativo",b,"AG02 FAIL",lambda p:" ".join(gate_result(p,checks)[:2]))
    sample("G-002 indeterminato per riscontro ignoto",a,"AG04 INDETERMINATE",
           lambda p:" ".join(gate_result(p,checks,compare=False)[:2]),record_unknown)
    sample("Reviewer in conflitto con la prova",a,"N E3",
           lambda p:lifecycle("TE07","RA","E3",AUT=True,LIB=True,PRO=True,REV=True,RIV=eligible(p),APR=True),
           lambda p:p["auth"]["contributors"].append("rv"))
    sample("P03 senza mandato proprio",a,"N E0",lambda p:entry(p,"P03"))
    sample("Implementazione senza mandato proprio",a,"N E0",lambda p:entry(p,"implementation"))
    sample("Chiusura documentale con piani pendenti",a,"E6_POSITIVO_CON_PROVE_FUTURE",lambda p:close(p,checks))
    sample("PRD B corretto con atto e base distinti",b,"A TE01 E1",entry)
    sample("Annullamento P02 dopo il FAIL",b,"E6_ANNULLATO_DOPO_FAIL",lambda p:close(p,checks))
    sample("L08 indebito su piano software senza oggetto",a,"PIANO_L08_O_ESITO_INDEBITO",
           lambda p:gate_result(p,checks),fake_object)
    sample("Riduzione movimento omessa",a,"MOTION_SENZA_RIDUZIONE",design_status,
           lambda p:entity(p,"motion","MOT-01").__setitem__(6,""))
    sample("Approver unico umano e autore",a,"N E4",
           lambda p:lifecycle("TE09","AP","E4",AUT=True,LIB=True,PRO=True,RIV=True,APR=True,FAV=eligible(p)),
           lambda p:p["auth"]["contributors"].append("po"))
    sample("Correzione richiesta e autorizzata",a,"A TE06 E1",
           lambda p:lifecycle("TE06","RA","E3",AUT=True,COR=True,RICH=True,CAM=True))
    sample("Correzione senza analisi del delta",a,"N E3",
           lambda p:lifecycle("TE06","RA","E3",AUT=True,COR=True,RICH=True,CAM=False))
    sample("Ripresa con causa aperta",b,"N E2",
           lambda p:lifecycle("TE17","RA","E2",AUT=True,RIP=False,APER=True))
    sample("Risoluzione e ripresa ordinaria nel medesimo stato",b,"A TI02 I1 / A TE17 E2",
           lambda p:lifecycle("TI02","RA","I0",ORD=True) + " / "
           + lifecycle("TE17","RA","E2",AUT=True,RIP=True,APER=True))
    return observed


def negative_checks(manifest):
    common = ("protocols/", "quality/", "lifecycle/", "evidence/", "artifacts/", "tools/validate_")
    sources = [name for name in manifest["files"] if name.startswith(common)]
    sources += ["DECISIONS.md", manifest["registry"], MANIFEST]
    tests = []
    historical = module("tools/validate_wp010.py")

    def replace(old, new):
        def edit(text):
            require(old in text, "PUNTO_DI_MUTAZIONE_ASSENTE")
            return text.replace(old,new,1)
        return edit

    def change_case(change, name="A"):
        def edit(text):
            cases = json.loads(text)
            change(cases[name])
            return json.dumps(cases,ensure_ascii=False)
        return edit

    with TemporaryDirectory(prefix="sdp-wp011-") as directory:
        root = Path(directory).resolve()
        require(root.name.startswith("sdp-wp011-") and root.is_dir(), "COPIA_TEMPORANEA_NON_RISOLTA")

        def inside(relative):
            path = (root / relative).resolve()
            require(path.is_relative_to(root), "PERCORSO_FUORI_COPIA")
            return path

        for relative in sources:
            local = inside(relative)
            local.parent.mkdir(exist_ok=True,parents=True)
            copy2(ROOT / relative,local)
        command = ("tools/validate_wp011.py","--check-fixtures")
        baseline = historical["run_child"](root,command,0)
        require(baseline.returncode == 0, "COPIA_PULITA_NON_VALIDA " + baseline.stderr)

        def kill(ident, relative, edit, expected, modes=(0,)):
            path = inside(relative)
            original = path.read_bytes() if path.exists() else None
            try:
                path.write_text(edit(original.decode("utf-8") if original else ""),
                                encoding="utf-8",newline="\n")
                for color in modes:
                    test = historical["run_child"](root,command,color)
                    require(test.returncode != 0 and expected in historical["ANSI"].sub("",test.stderr),
                            f"MUTAZIONE_NON_RILEVATA {ident} {test.stderr}")
                tests.append({"id":ident,"diagnostic":expected,"runs":len(modes)})
            finally:
                if original is None:
                    path.unlink()
                else:
                    path.write_bytes(original)

        kill("M01",PROTOCOL,replace("## 03 Prerequisiti","## 03 Ingresso"),"SEZIONI_PS")
        kill("M02",PROTOCOL,replace("| Fonti normative |","| Fonti |"),"METADATI_PS")
        kill("M03",GATE,replace("| CHK-03 |","| CHK-02 |"),"INSIEME_CHK")
        kill("M04",MAP,replace("AUT,LIB,PRO,RIV,APR,FAV","AUT,LIB,PRO,RIV,APR"),"PROIEZIONE_LIFECYCLE")
        kill("M05","protocols/P03-riservato.md",lambda _: "# P03 — Riservato\n","IDENTITA_RISERVATA_OCCUPATA")
        kill("M06","protocols/p02/duplicato.md",lambda _: "# G-002 — Duplicato\n","IDENTITA_DUPLICATA")
        kill("M07","protocols/P99-senza-atto.md",lambda _: "# P99 — Senza atto\n","IDENTITA_NON_AUTORIZZATA")
        kill("M08",manifest["registry"],replace('"candidate"','"adopted"'),"STATO_IDENTITA_NON_AUTORIZZATO")
        kill("M09",FIXTURES,change_case(lambda p:entity(p,"surfaces","VIEW-03").__setitem__(2,[])),
             "SUPERFICIE_NON_MOTIVATA")
        kill("M10",FIXTURES,change_case(lambda p:entity(p,"transitions","OPEN").__setitem__(2,"NON-ESISTE")),
             "STATO_NON_DEFINITO")
        kill("M11",FIXTURES,change_case(lambda p:entity(p,"tokens","TOK-TEXT")[5].update(chiaro="TOK-TEXT")),
             "CICLO_TOKEN")
        kill("M12",FIXTURES,change_case(lambda p:entity(p,"tokens","TOK-STATUS")[5].pop("scuro")),
             "TEMA_INCOMPLETO")
        kill("M13",FIXTURES,change_case(lambda p:entity(p,"motion","MOT-01").__setitem__(6,"")),
             "MOTION_SENZA_RIDUZIONE")
        kill("M14",FIXTURES,change_case(lambda p:next(edge for edge in p["ets"]["links"]
             if edge["to"].endswith("VFY-260") and edge["type"]=="L27").update(type="L08")),
             "PIANO_L08_O_ESITO_INDEBITO",(0,1))
        kill("M15",FIXTURES,change_case(lambda p:node(p,"GR-201").update(result="FAIL")),
             "AGGREGATO_DIVERGENTE")
        kill("M16",FIXTURES,change_case(lambda p:node(p,"GR-001").update(result="PASS"),"B"),
             "STORICO_B_ALTERATO")
        kill("M17",load(FIXTURES)["A"]["files"]["flow"],replace("Turno salvato, orario valido e nota","Falso esito"),
             "FLOW_E_FIXTURE_DIVERGENTI")
        kill("M18",FIXTURES,change_case(lambda p:entity(p,"transitions","SAVE").__setitem__(9,["color"])),
             "SEGNALE_SOLO_COLORE")
    return tests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--negative",action="store_true")
    mode.add_argument("--check-fixtures",action="store_true")
    mode.add_argument("--capture-scenarios",action="store_true")
    parser.add_argument("--json",action="store_true")
    args = parser.parse_args()
    try:
        manifest = load(MANIFEST)
        if args.negative:
            output = {"mutations":negative_checks(manifest)}
        else:
            DEVELOPMENT["identities"](manifest["registry"],manifest)
            DEVELOPMENT["development_adoptions"](manifest)
            checks = validate_protocol()
            fixtures = load(FIXTURES)
            require(set(fixtures) == {"A","B"}, "ESEMPI_INCOMPLETI")
            examples = {}
            for key,case in fixtures.items():
                validate_design(case,*validate_flow(case))
                conclusion = close(case,checks)
                compare_example(case)
                ag,outcome,states = gate_result(case,checks)
                examples[key] = {"AG":ag,"GR":outcome,"conclusion":conclusion,
                                 "contributions":dict(Counter(states.values()))}
            if args.check_fixtures:
                print("PASS P02/G-002 · struttura, due dossier, prove e modelli")
                return 0
            scenarios = scenario_results(fixtures,checks)
            if args.capture_scenarios:
                print(json.dumps(scenarios,ensure_ascii=True,indent=2))
                return 0
            require(scenarios == load(OBSERVED), "REGISTRO_SCENARI_DIVERGENTE")
            output = {"protocol_sections":12,"gate_checks":len(checks),"examples":examples,"scenarios":scenarios}
        print(json.dumps(output,ensure_ascii=True,sort_keys=True,indent=None if args.json else 2))
        return 0
    except (OSError,ValueError,TypeError,KeyError,StopIteration,AssertionError) as error:
        print(f"FAIL WP-011: {error}",file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
