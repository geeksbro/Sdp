"""Read-only WP-006 checks for reference tables and bounded illustrative fixtures."""

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = ROOT / "evidence"
REPORT_EVIDENCE = ROOT / "reports" / "evidence"
KEY = re.compile(r"[A-Za-z0-9._/-]+::[A-Za-z0-9._/-]+(?:@[A-Za-z0-9._+/-]+)?")
FORWARD = {"L01","L02","L03","L04","L05","L06","L07","L08","L09","L10","L11","L12","L13","L14","L15"}
IMPACT = FORWARD | {"L17","L24","L27"}


def read(path):
    return path.read_text(encoding="utf-8")


def load(path):
    return json.loads(read(path))


def tabular(text, id_pattern):
    return [parts for line in text.splitlines() if line.startswith("| ") and line.endswith(" |")
            and re.fullmatch(id_pattern, (parts := [cell.strip() for cell in line[1:-1].split("|")])[0])]


def model():
    relations = tabular(read(EVIDENCE / "RELATIONS.md"), r"L\d{2}")
    assert [r[0] for r in relations] == [f"L{i:02}" for i in range(1,28)]
    assert all(len(row) == 4 and all(row) for row in relations)
    rules = {code: (set(origin.split(",")),set(target.split(","))) for code,origin,target,_ in relations}
    state_machine = tabular(read(ROOT / "lifecycle/TRANSIZIONI.md"), r"T[MEI]\d{2}")
    transitions = {r[0]:r for r in state_machine}
    mapped = tabular(read(EVIDENCE / "INTEGRATION.md"), r"T[MEI]\d{2}")
    assert [r[0] for r in mapped] == [r[0] for r in state_machine], "Matrice lifecycle incompleta"
    assert all(len(r) == 2 and r[1] for r in mapped)
    qg_mapped = tabular(read(EVIDENCE / "INTEGRATION.md"), r"AVV|ESE|PRO|RIV|APP|RIP|POS")
    adopted = tabular(read(ROOT / "quality/LIFECYCLE-INTEGRATION.md"), r"AVV|ESE|PRO|RIV|APP|RIP|POS")
    assert [r[0] for r in qg_mapped] == [r[0] for r in adopted] and len(qg_mapped) == 7
    templates = read(EVIDENCE / "TEMPLATES.md")
    assert len(re.findall(r"^## (?:Registro|Matrice|Analisi|Decision Snapshot|Handoff)", templates, re.M)) == 8
    assert [r[0] for r in tabular(templates, r"TV\d{2}")] == [f"TV{i:02}" for i in range(1,13)]
    return rules, transitions, len(qg_mapped)


def lookup(graph):
    return {record["id"]: record for record in graph["nodes"]}


def neighboring(edges, key, kind, inward=False):
    a, b = ("to", "from") if inward else ("from","to")
    return {link[b] for link in edges if link["type"] == kind and link[a] == key}


def valid_ref(location):
    relative = location.split("#", 1)[0]
    if not relative or ":" in relative or "\\" in relative or PurePosixPath(relative).is_absolute():
        return False
    target = (ROOT / relative).resolve()
    return target.is_relative_to(ROOT) and target.is_file()


def build_edges(graph, nodes, rules, issues):
    valid = []
    for link in graph["links"]:
        if not {"id","type","from","to"} <= link.keys():
            issues.add("LINK_FIELDS_MISSING")
            continue
        src = nodes.get(link["from"])
        dst = nodes.get(link["to"])
        if not src or not dst:
            issues.add("UNRESOLVED_LINK")
            continue
        code = link["type"]
        allowed = rules.get(code)
        if not allowed or any("*" not in kinds and obj["kind"] not in kinds
                              for kinds, obj in zip(allowed,(src,dst))):
            issues.add("LINK_TYPE_INCOHERENT")
            continue
        if code == "L18" and (src["kind"] != dst["kind"] or src["id"] == dst["id"] or not link.get("reason")):
            issues.add("CORRECTION_INCOHERENT")
            continue
        if link.get("current") is False:
            issues.add("OBSOLETE_LINK")
        valid.append(link)
    return valid


def inspect_result(node, nodes, edges, issues):
    verifications = neighboring(edges,node["id"],"L11",True)
    if not verifications:
        issues.add("RESULT_NO_VERIFICATION")
    if node.get("outcome") not in {"PASS","FAIL"}:
        return
    if any(nodes[identifier].get("status") != "EXECUTED" for identifier in verifications):
        issues.add("RESULT_WITHOUT_EXECUTION")
    evidences = [nodes[identifier] for identifier in neighboring(edges,node["id"],"L10",True)]
    if not evidences:
        issues.add("RESULT_NO_EVIDENCE")
        return
    applicable = [e for e in evidences if e.get("version") == node.get("version")]
    if len(applicable) != len(evidences):
        issues.add("EVIDENCE_WRONG_VERSION")
    acquisition_sets = [neighboring(edges,evidence["id"],"L09",True) for evidence in applicable]
    if any(sources and not sources & verifications for sources in acquisition_sets):
        issues.add("EVIDENCE_WRONG_ACQUISITION")
    if not applicable:
        return
    substantive = [e for e in applicable if e.get("type") != "DECLARATION"]
    if not substantive:
        issues.add("DECLARATION_ONLY")
        return
    consultable = [e for e in substantive if e.get("access") == "OPEN"]
    if not consultable:
        issues.add("EVIDENCE_NOT_ACCESSIBLE")
    elif not any(e.get("sufficient") is True for e in consultable):
        issues.add("EVIDENCE_INSUFFICIENT")


def graph_issues(graph, rules, transitions):
    issues = set()
    keys = [x.get("id","") for x in graph["nodes"] + graph["links"]]
    if len({key.casefold() for key in keys}) != len(keys):
        issues.add("DUPLICATE_ID")
    if any(not KEY.fullmatch(key) for key in keys):
        issues.add("INVALID_KEY")
    if any(not {"id","kind","ref"} <= node.keys() for node in graph["nodes"]):
        return issues | {"NODE_FIELDS_MISSING"}
    nodes = lookup(graph)
    edges = build_edges(graph,nodes,rules,issues)
    for identifier,node in nodes.items():
        kind = node["kind"]
        if not valid_ref(node["ref"]):
            issues.add("UNRESOLVED_RECORD")
        if kind in {"SOURCE","REQUIREMENT","CRITERION","ARTIFACT_VERSION"} and "@" not in identifier:
            issues.add("REVISION_REQUIRED")
        if kind == "REQUIREMENT" and node.get("ready"):
            if not neighboring(edges,identifier,"L01",True):
                issues.add("REQ_NO_SOURCE")
            criteria = neighboring(edges,identifier,"L02")
            if not criteria or any(not neighboring(edges,c,"L07") for c in criteria):
                issues.add("REQ_WITHOUT_VERIFICATION")
            if not neighboring(edges,identifier,"L03"):
                issues.add("REQ_WITHOUT_IMPLEMENTATION")
        elif kind == "ARTIFACT_VERSION":
            if not neighboring(edges,identifier,"L06",True):
                issues.add("VERSION_NO_ARTIFACT")
            implementations = neighboring(edges,identifier,"L05",True)
            mandates = {m for i in implementations for m in neighboring(edges,i,"L04",True)}
            if node.get("imported"):
                if nodes.get(node.get("mandate"),{}).get("kind") != "MANDATE":
                    issues.add("VERSION_NO_MANDATE")
            elif not mandates:
                issues.add("VERSION_NO_MANDATE")
        elif kind == "VERIFICATION":
            if not neighboring(edges,identifier,"L07",True):
                issues.add("VERIFICATION_NO_CRITERION")
            if node.get("version") not in neighboring(edges,identifier,"L08",True):
                issues.add("VERIFICATION_NO_VERSION")
        elif kind == "EVIDENCE":
            if not neighboring(edges,identifier,"L09",True):
                issues.add("EVIDENCE_ORPHAN")
            if nodes.get(node.get("version"),{}).get("kind") != "ARTIFACT_VERSION":
                issues.add("EVIDENCE_NO_VERSION")
            if not node.get("producer"):
                issues.add("EVIDENCE_NO_PROVENANCE")
        elif kind == "RESULT":
            inspect_result(node,nodes,edges,issues)
        elif kind == "CHANGE" and not node.get("reason"):
            issues.add("CHANGE_NO_REASON")
        elif kind == "SNAPSHOT":
            pins = node.get("pins",{})
            sources = neighboring(edges,identifier,"L14",True)
            transition = transitions.get(node.get("transition"))
            if (not {"version","mandate","baseline","state","revision"} <= pins.keys()
                    or not {pins.get("version"),pins.get("mandate")} <= sources
                    or not any(nodes[source]["kind"] == "SOURCE" for source in sources)
                    or not transition or pins.get("state") not in transition[1].split(",")
                    or set(node.get("guards",{})) != set(transition[4].split(","))):
                issues.add("SNAPSHOT_INCOMPLETE")
        elif kind == "DECISION":
            if len(neighboring(edges,identifier,"L15",True)) != 1:
                issues.add("DECISION_NO_BASIS")
            if node.get("transition") not in transitions or node.get("role") != transitions[node["transition"]][5]:
                issues.add("DECISION_AUTHORITY")
    return issues


def reachable(edges, seed, kinds, inward=False):
    a,b = ("to","from") if inward else ("from","to")
    seen = {seed}
    while True:
        new = {edge[b] for edge in edges if edge[a] in seen and edge["type"] in kinds}
        if new <= seen:
            return seen
        seen |= new


def ordered_path(edges, start, types):
    found = {start}
    for link_type in types:
        found = {item for node in found for item in neighboring(edges,node,link_type)}
    return found


def covered(graph):
    nodes = lookup(graph)
    refs = graph["focus"]
    w, snapshot = nodes[refs["waiver"]],nodes[refs["snapshot"]]
    order = snapshot["order"]
    if not w["start"] <= order < w["end"]:
        return "COPERTURA_ECCEZIONALE_SCADUTA"
    risk, impediment = nodes[w["risk"]], nodes[w["resolution"]]
    compensation = nodes[w["compensation"]]
    resolution = impediment["resolution"]
    proof = nodes[resolution["proof"]]
    applies = (
        w["preventive"] and w["admissible"] and w["authority"] == "AP"
        and risk["accepted"] and risk["authority"] == "PO"
        and w["issued"] < w["start"] and risk["order"] <= w["start"]
        and compensation["outcome"] == "PASS" and compensation["version"] == w["version"]
        and proof["version"] == w["version"] and proof["access"] == "OPEN" and proof["sufficient"]
        and compensation["id"] in neighboring(graph["links"],proof["id"],"L10")
        and impediment["status"] == "I1" and resolution["type"] == "EXCEPTIONAL" and resolution["actor"] == "RA"
        and compensation["order"] < resolution["order"] <= w["acceptance"]["order"] <= order
        and w["acceptance"]["role"] == "AP" and bool(w["acceptance"]["ref"])
        and w["acceptance"]["transition"] == snapshot["transition"]
        and w["version"] == w["acceptance"]["version"] == snapshot["pins"]["version"]
        and refs["result"] in neighboring(graph["links"],w["id"],"L19")
    )
    return "COPERTURA_ECCEZIONALE_VALIDA" if applies else "COPERTURA_NON_DIMOSTRATA"


def pro(graph):
    nodes = lookup(graph)
    snapshot = nodes[graph["focus"]["snapshot"]]
    linked = neighboring(graph["links"],snapshot["id"],"L14",True)
    components = {node for node in linked if nodes[node]["kind"] == "GATE_RESULT"}
    values = []
    for required in snapshot["required_gates"]:
        if required not in components:
            values.append("?")
            continue
        gate = nodes[required]
        result = gate["outcome"]
        if gate["version"] != snapshot["pins"]["version"] or gate["guard"] != "PRO" or result == "FAIL":
            values.append("F")
        elif result == "PASS_WITH_EXCEPTION":
            linked_results = neighboring(graph["links"],gate["id"],"L13",True)
            identified = (gate.get("waiver") == graph["focus"].get("waiver")
                          and bool(gate.get("waiver")) and graph["focus"]["result"] in linked_results)
            values.append("V" if identified and covered(graph) == "COPERTURA_ECCEZIONALE_VALIDA" else "F")
        elif result == "PASS" or result == "NOT_APPLICABLE" and gate.get("basis"):
            values.append("V")
        else:
            values.append("?")
    if "F" in values:
        return "F"
    return "?" if components != set(snapshot["required_gates"]) or not values or "?" in values else "V"


def capture(bundle, dataset):
    records = bundle["datasets"][dataset]
    observed = records["observed"]
    checksum = hashlib.sha256("".join("|".join(row)+"\n" for row in observed).encode()).hexdigest()
    expected = records["expected"]
    differences = abs(len(expected)-len(observed)) + sum(a != b for a,b in zip(expected,observed))
    return {"dataset":dataset, "rows":len(observed), "differences":differences, "hash_match":checksum == records["sha256"]}


def usable_at(result, events, order):
    return result["order"] <= order and not any(
        record["kind"] == "INVALIDATION" and record["target"] == result["id"]
        and record["order"] <= order and record["reason"] and record["authority"] == "RV"
        for record in events
    )


def handoff(graph, rules, transitions):
    context = graph["handoff"]
    nodes = lookup(graph)
    assert not graph_issues(graph,rules,transitions)
    required = {"id","objective","execution","snapshot","decision","mandate","baseline","state","version",
                "verified","open","limit","role","allowed","transition","authority","conditions","evidence","history"}
    assert required <= context.keys() and all(context[key] for key in required)
    snapshot = nodes[context["snapshot"]]
    decision = nodes[context["decision"]]
    visited = reachable(graph["links"], decision["id"], FORWARD | {"L19","L20"}, inward=True)
    assert {context["mandate"],context["version"],*context["verified"],*context["evidence"],*context["history"]} <= visited
    assert snapshot["pins"] == graph["current"]
    assert all(snapshot["pins"][key] == context[key] for key in ["baseline","state","version","mandate"])
    assert nodes[context["mandate"]]["effective"] and context["role"] == "IE"
    causes = {key for key in visited if nodes[key]["kind"] == "IMPEDIMENT" and nodes[key]["status"] == "I0"}
    assert causes == set(context["open"]) and causes
    transition = transitions[context["transition"]]
    assert context["state"] in transition[1].split(",")
    assert set(context["conditions"]) == set(transition[4].split(",")) and transition[5] == context["authority"]
    assert pro(graph) == "V" and snapshot["guards"]["LIB"] == "F" and decision["outcome"] == "NEGATO"
    return {"handoff":context["id"],"objective":context["objective"],"state":context["state"],
            "version":context["version"],"authority":context["authority"],"permitted":context["allowed"],
            "blocked":sorted(causes),"next":context["transition"],"guards":context["conditions"],
            "decision":decision["outcome"],"mandate":context["mandate"],"baseline":context["baseline"]}


def apply_changes(graph, changes):
    for action, collection, *args in changes:
        if action == "current":
            (value,) = args
            graph["current"][collection] = value
        elif action in {"add","append"}:
            graph[collection].append(deepcopy(args[0]))
        else:
            identifier = args[0]
            found = next(record for record in graph[collection] if record["id"] == identifier)
            if action == "remove":
                graph[collection].remove(found)
            elif action == "duplicate":
                graph[collection].append(deepcopy(found))
            elif action == "set":
                found[args[1]] = deepcopy(args[2])
            else:
                raise AssertionError(action)


def subprocess_result(option, argument=None):
    command = [sys.executable, str(Path(__file__).resolve()), option]
    if argument:
        command.append(argument)
    run = subprocess.run(command,cwd=ROOT,capture_output=True)
    return run.returncode, json.loads(run.stdout)


def evaluate(case, graph, rules, transitions):
    nodes = lookup(graph)
    refs = graph["focus"]
    params = case["parameters"]
    probe = case["probe"]
    if probe == "graph":
        return ",".join(sorted(graph_issues(graph,rules,transitions))) or "COERENTE", "Diagnostica documentale"
    if probe in {"forward","reverse"}:
        assert not graph_issues(graph,rules,transitions)
        if probe == "forward":
            criterion_path = ["L01","L02","L07","L09","L10","L13","L14","L15"]
            artifact_path = ["L01","L03","L05","L08","L11","L13","L14","L15"]
            assert {refs["decision"]} <= ordered_path(graph["links"],refs["source"],criterion_path)
            assert {refs["decision"]} <= ordered_path(graph["links"],refs["source"],artifact_path)
            return "CATENA_COMPLETA", "Due percorsi convergenti verificati"
        seen = reachable(graph["links"],refs["decision"],FORWARD,inward=True)
        assert {"SOURCE","REQUIREMENT","CRITERION","MANDATE","ARTIFACT_VERSION","VERIFICATION","EVIDENCE"} <= {nodes[x]["kind"] for x in seen}
        return "ORIGINE_RICOSTRUITA", f"{len(seen)} record raggiunti da DC-001"
    if probe == "demo":
        rc, result = subprocess_result("--demo",params["dataset"])
        assert result["hash_match"] and result["rows"] == 2
        if params["dataset"] == "dossier":
            assert rc == 0 and result["differences"] == 0
            return "TEST_RIPRODOTTO", "2 righe, 0 divergenze, SHA-256 coerente, exit 0"
        assert rc == 1 and result["differences"] == 1
        return "INTEGRO_MA_ERRATO", "2 righe, 1 divergenza, SHA-256 coerente, exit 1"
    if probe == "repeat":
        assert nodes[refs["verification"]]["reproducibility"] == "UNAVAILABLE"
        return "NON_RIPRODUCIBILE", "Nuovo esito assente nel caso"
    if probe == "impact":
        seen = reachable(graph["links"],params["seed"],IMPACT)
        assert refs["second"] in seen and refs["snapshot"] in seen
        outcome = "IMPATTO_TRASVERSALE" if refs["first"] in seen else "IMPATTO_CIRCOSCRITTO"
        return outcome, f"{len(seen)} elementi candidati al riesame"
    if probe == "reuse":
        proof = graph["reuses"][0]
        if proof["impact"] == "UNKNOWN":
            return "RIUSO_IN_ATTESA","Assenza di impatto non determinabile"
        assert proof["result"] == refs["result"] and proof["to"] == refs["alternative"]
        assert proof["criterion"] in neighboring(graph["links"], refs["verification"],"L07",True)
        assert proof["method"] == nodes[refs["verification"]]["method"]
        source = nodes[proof["evidence"]]
        valid = (proof["verified"] and proof["authority"] == "RV" and proof["impact"] == "NO_IMPACT"
                 and source["access"] == "OPEN" and source["sufficient"]
                 and source["version"] == nodes[refs["result"]]["version"])
        return ("RIUSO_PERTINENTE" if valid else "RIUSO_NEGATO"),"Storico di r1 conservato"
    if probe == "invalidation":
        node = nodes[refs["result"]]
        invalidation = graph["events"][0]
        assert invalidation["kind"] == "INVALIDATION" and invalidation["target"] == node["id"]
        assert invalidation["reason"] and invalidation["authority"] == "RV" and invalidation["order"] > node["order"]
        assert node["outcome"] == "PASS" and usable_at(node,graph["events"],invalidation["order"]-1)
        assert not usable_at(node,graph["events"],invalidation["order"])
        return "POSITIVO_INUTILIZZABILE_STORICO_CONSERVATO","Record di invalidazione separato"
    if probe == "waiver_history":
        assert covered(graph) == "COPERTURA_ECCEZIONALE_VALIDA" and nodes[refs["result"]]["outcome"] == "FAIL"
        return "FAIL_CONSERVATO_CON_COPERTURA","FAIL originario e atto distinti"
    if probe == "waiver":
        return covered(graph),"Perimetro, atti e durata confrontati"
    if probe == "correction":
        assert not graph_issues(graph,rules,transitions)
        before,after = nodes[params["old"]],nodes[params["new"]]
        assert before["order"] < after["order"] and before["value"] != after["value"]
        assert before["id"] in neighboring(graph["links"],after["id"],"L18")
        return "RETTIFICA_CON_ORIGINALE","Due record distinti e motivo collegato"
    if probe == "ordinary":
        item = nodes[params["impediment"]]
        proof = nodes[item["resolution"]["proof"]]
        assert item["status"] == "I1" and item["resolution"]["actor"] == "RA" and item["resolution"]["type"] == "ORDINARY"
        assert proof["version"] == refs["version"] and proof["access"] == "OPEN" and proof["sufficient"]
        assert nodes[refs["snapshot"]]["guards"]["LIB"] == "F"
        return "RISOLUZIONE_ORDINARIA_ACCERTATA","Prova corrente, ripresa distinta"
    if probe == "decision":
        assert "DECISION_AUTHORITY" in graph_issues(graph,rules,transitions)
        return "AUTORITA_INIDONEA","Ruolo diverso dal catalogo adottato"
    if probe == "snapshot":
        old = nodes[refs["snapshot"]]["pins"]
        current = graph["current"]
        differences = {key for key in old.keys() | current.keys() if old.get(key) != current.get(key)}
        assert differences == {"revision","version"}
        return "SNAPSHOT_OBSOLETO","Revisione del quadro e versione del dossier cambiate"
    if probe == "gates":
        value = pro(graph)
        if value == "V":
            assert nodes[refs["snapshot"]]["guards"]["LIB"] == "F"
            return "PRO_V_SENZA_AUTORIZZAZIONE_IMPLICITA","PRO V e LIB F, TE08 non ammessa"
        return {"F":"PRO_F","?":"PRO_IGNOTA"}[value],"Nessun passaggio positivo"
    if probe == "handoff":
        rc, recovered = subprocess_result("--handoff")
        assert rc == 0 and recovered["decision"] == "NEGATO" and recovered["blocked"]
        assert recovered["next"] == "TE17" and recovered["state"] == "E3"
        return "HANDOFF_RICOSTRUITO_CON_BLOCCO","Nuovo processo: E3, I-ARC-04 aperto, TE17 richiede RA"
    raise AssertionError(probe)


def verify_sources(bundle):
    p90 = read(ROOT / "protocols/examples/P90-dossier-documentale.md")
    expected = [list(row) for row in re.findall(r"^\| (D-\d+) \| ([^,]+), ([0-9.]+) \|",p90,re.M)]
    assert bundle["datasets"]["dossier"]["expected"] == expected
    g901 = read(ROOT / "quality/examples/G-901-DOSSIER.md")
    assert all(value in g901 for value in ("GR-901-01","E-01/dossier/r1","CA-01"))
    g902 = read(ROOT / "quality/examples/G-902-ARCHIVIO.md")
    assert all(value in g902 for value in ("R-ARC-02","ACC-ARC-17","ACC-ARC-08","PASS_WITH_EXCEPTION"))
    p91 = read(ROOT / "protocols/examples/P91-verifica-pacchetto.md")
    assert "G1 alla prima verifica" in p91 and "Deroga locale" in p91


def main():
    if not __debug__:
        raise SystemExit("Eseguire Python senza ottimizzazione.")
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--demo",choices=["dossier","broken"])
    modes.add_argument("--handoff",action="store_true")
    args = parser.parse_args()
    bundle = load(EVIDENCE/"examples/FIXTURES.json")
    if args.demo:
        outcome = capture(bundle,args.demo)
        print(json.dumps(outcome))
        return int(not outcome["hash_match"] or bool(outcome["differences"]))
    rules, transitions, qg_count = model()
    if args.handoff:
        print(json.dumps(handoff(bundle["graphs"]["complex"],rules,transitions)))
        return 0
    verify_sources(bundle)
    assert all(not graph_issues(g,rules,transitions) for g in bundle["graphs"].values()), {
        k:graph_issues(v,rules,transitions) for k,v in bundle["graphs"].items()
    }
    cases = load(REPORT_EVIDENCE/"WP-006-CASI.json")["cases"]
    assert [case["id"] for case in cases] == [f"S{i:02}" for i in range(1,40)]
    documented = re.findall(r"^\| (S\d{2}) ·",read(REPORT_EVIDENCE/"WP-006-SCENARI.md"),re.M)
    assert documented == [case["id"] for case in cases]
    observed = []
    for case in cases:
        graph = deepcopy(bundle["graphs"][case["graph"]])
        apply_changes(graph,case["changes"])
        result, detail = evaluate(case,graph,rules,transitions)
        assert result == case["expected"], (case["id"],result,case["expected"])
        observed.append([case["id"],result,detail])
    report = REPORT_EVIDENCE/"WP-006-RISCONTRI.md"
    if report.exists():
        assert tabular(read(report),r"S\d{2}") == observed, "Riscontri registrati diversi"
    print(f"Struttura: {len(rules)} tipi di relazione, {len(transitions)} transizioni, {qg_count} guardie QG, 8 template.")
    print(f"Scenari: {len(observed)} concordi; due grafi integri, due confronti e un handoff in processi separati.")
    for row in observed:
        print("| " + " | ".join(row) + " |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
