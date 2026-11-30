"""Validate the conceptual WP-009 fixtures or run Foundation with the development inventory."""

import argparse
from copy import deepcopy
import json
from pathlib import Path, PurePosixPath
import re
from runpy import run_path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "artifacts/examples/FIXTURES.json"
DEVELOPMENT_MANIFEST = "development/MANIFEST-WP-009.json"
KINDS = {"VISION", "PRD", "FLOW", "DS", "TRD", "DATA", "PLAN"}
REF = re.compile(r"[A-Za-z0-9_.\-/]+::[A-Za-z0-9_.\-/]+(?:@[A-Za-z0-9_.+/\-]+)?")


def demand(valid, diagnostic):
    if not valid:
        raise ValueError(diagnostic)


def load_fixtures():
    return json.loads(FIXTURES.read_text(encoding="utf-8"))


def relation_kinds():
    text = (ROOT / "evidence/RELATIONS.md").read_text(encoding="utf-8")
    return {kind: (set(source.strip().split(",")), set(target.strip().split(",")))
            for kind, source, target in re.findall(r"^\| (L\d{2}) \| ([^|]+)\| ([^|]+)\|", text, re.M)}


def validate_ets(project):
    nodes, edges = project["nodes"], project["edges"]
    identities = [*nodes, *(edge["id"] for edge in edges)]
    demand(all(REF.fullmatch(ref) for ref in identities), "IDENTITA_ETS_INVALIDA")
    demand(len({ref.casefold() for ref in identities}) == len(identities), "IDENTITA_ETS_DUPLICATA")
    allowed = relation_kinds()
    for edge in edges:
        left, right = allowed[edge["kind"]]
        origin, destination = nodes.get(edge["from"]), nodes.get(edge["to"])
        demand(origin is not None and destination is not None, "RIFERIMENTO_ETS_IRRISOLTO")
        demand(("*" in left or origin in left) and ("*" in right or destination in right), "ESTREMI_ETS_INVALIDI")
    return {(edge["kind"],edge["from"],edge["to"]) for edge in edges}


def reachable(source, edges, required_only=False):
    seen, todo = set(), [source]
    while todo:
        current = todo.pop()
        for row in edges:
            target = row["dependent"]
            if row["upstream"] != current or target in seen or required_only and not row["required"]:
                continue
            seen.add(target)
            todo.append(target)
    return seen


def validate_dependencies(project, versions, triples):
    edges = project["dependencies"]
    for row in edges:
        source, target = row["upstream"], row["dependent"]
        demand(source in versions and target in versions, "VERSIONE_INCOMPATIBILE")
        demand(("L27",source,target) in triples, "DIPENDENZA_ETS_ASSENTE")
    for source in versions:
        demand(source not in reachable(source,edges,True), "CICLO_PREREQUISITI")
        dependents = reachable(source,edges)
        if source in dependents:
            cycle = {item for item in dependents if source in reachable(item,edges)}
            allowed = any(set(group["members"])==cycle and group["verified"] and group["external_resolved"]
                          and group["same_decision"] for group in project.get("coordination", []))
            demand(allowed, "CICLO_NON_COORDINATO")


def validate_placement(project):
    entries = list(project["artifacts"].values())
    locators = []
    for entry in entries:
        file = PurePosixPath(entry["file"])
        demand(not file.is_absolute() and ".." not in file.parts and ":" not in str(file) and "\\" not in str(file)
               and bool(entry["anchor"] and entry["owner"]), "LOCAZIONE_NON_RISOLVIBILE")
        locators.append((str(file).casefold(),entry["anchor"].casefold()))
    demand(len(locators)==len(set(locators)), "ANCORA_CONSOLIDATA_DUPLICATA")
    files = len({file for file,_ in locators})
    profile = project["profile"]
    fits = (files==1 if profile=="simple" else 1<files<len(entries) if profile=="medium"
            else files==len(entries) if profile=="complex" else False)
    demand(fits, "PROFILO_NON_DIMOSTRATO")
    return files


def validate_baseline(project, versions):
    baseline, snap = project["baseline"], project["snapshot"]
    registry = baseline["versions"]
    excluded = baseline["applicability"]
    demand(set(registry).isdisjoint(excluded) and set(registry) | set(excluded)==KINDS
           and all(record["reason"] and record["authority"] for record in excluded.values())
           and registry==versions and baseline["adoption"]
           and baseline["judgments"]=="sufficient_for_fixture",
           "BASELINE_INCOMPLETA")
    demand(snap["baseline"]==baseline["id"] and snap["epoch"]==baseline["epoch"]
           and snap["versions"]==registry and snap["mandate"]==project["planning_mandate"]["id"]
           and bool(snap["authority"]), "SNAPSHOT_OBSOLETO")


def validate_ownership(entries, versions):
    for key in {entry["key"] for entry in entries}:
        related = [entry for entry in entries if entry["key"]==key]
        original = [entry for entry in related if not entry["projection"]]
        demand(len(original)==1 and original[0]["origin"]==versions[original[0]["kind"]], "CONFLITTO_FONTE")
        demand(all(entry["origin"]==original[0]["origin"] and entry["value"]==original[0]["value"]
                   for entry in related), "PROIEZIONE_DIVERGENTE")
    return "FONTE_UNICA_E_PROIEZIONE_CONCORDE"


def assess(project):
    versions = {key: entry["ref"] for key,entry in project["artifacts"].items()}
    refs=set(versions.values())
    demand(len(refs)==len(versions) and all(project["nodes"].get(ref)=="ARTIFACT_VERSION" for ref in refs),
           "VERSIONE_NON_RISOLTA")
    files=validate_placement(project)
    validate_baseline(project,versions)
    triples=validate_ets(project)
    validate_dependencies(project,refs,triples)
    validate_ownership(project["ownership"],versions)
    requirements={r["id"]:r for r in project["requirements"]}
    behaviors={row["key"]:row for row in project["behaviors"]}
    for key, requirement in requirements.items():
        source=requirement["source"]
        origin=project["origin_sections"].get(source,{})
        demand(origin.get("artifact")==versions["VISION"] and origin.get("anchor")
               and ("L01",source,key) in triples, "REQUISITO_SENZA_FONTE")
        criterion=requirement["criterion"]
        demand(("L02",key,criterion) in triples, "REQUISITO_SENZA_CRITERIO")
        if requirement["needs_flow"]:
            demand(any(key in behavior["requires"] for behavior in behaviors.values()), "REQUISITO_SENZA_COMPORTAMENTO")
        proofs=[row for row in project["verifications"] if row["criterion"]==criterion]
        demand(any(v["status"]=="executed" and v["version"]==versions["FLOW"]
                   and ("L07",criterion,v["id"]) in triples and ("L08",v["version"],v["id"]) in triples
                   and ("L09",v["id"],v["evidence"]) in triples for v in proofs), "REQUISITO_SENZA_VERIFICA")
    for behavior in behaviors.values():
        refs_used=behavior["requires"]
        demand(bool(refs_used) and set(refs_used)<=requirements.keys(), "FUNZIONALITA_SENZA_MOTIVO")
    for screen in project["screens"]:
        demand(screen["behavior"] in behaviors, "SCHERMATA_SENZA_MOTIVO")
    for component in project["components"]:
        uses, reason=component["uses"], component["reason"]
        demand(set(uses)<=behaviors.keys() and bool(uses or reason), "COMPONENTE_SENZA_USO")
    for decision in project["decisions"]:
        objective=requirements.get(decision["requirement"])
        demand(bool(objective) and decision["snapshot"]==project["snapshot"]["id"]
               and ("L15",decision["snapshot"],decision["id"]) in triples
               and ("L14",versions["TRD"],decision["snapshot"]) in triples,
               "DECISIONE_TECNICA_SENZA_FONDAMENTO")
        demand(decision["maximum_seconds"]<=objective["max_latency_seconds"], "TRD_INCOMPATIBILE_CON_PRD")
    owners={entity["key"]:entity for entity in project["entities"]}
    for entity in owners.values():
        demand(bool(entity["owner"]), "ENTITA_SENZA_RESPONSABILE")
    for unit in project["units"]:
        demand(set(unit["requires"])<=requirements.keys() and bool(unit["requires"] or unit["reason"])
               and unit["entity"] in owners, "UNITA_SENZA_RIFERIMENTO")
    return f"COERENTE_{files}_FILE"


def clone_change(project, source, formal_approval):
    demand(formal_approval, "CAMBIO_FORMALE_NON_AUTORIZZATO")
    current=deepcopy(project["baseline"])
    prior=current["versions"][source]
    impact=reachable(prior,project["dependencies"])
    names=sorted(kind for kind,entry in project["artifacts"].items() if entry["ref"] in impact)
    candidate=deepcopy(current)
    candidate["epoch"]+=1
    candidate["versions"][source]=prior.rsplit("@",1)[0]+"@2"
    candidate["adoption"]=None
    demand(current==project["baseline"] and candidate["versions"][source]!=prior, "STORIA_MODIFICATA")
    altered=deepcopy(project)
    altered["baseline"]=candidate
    demand(candidate["epoch"]!=altered["snapshot"]["epoch"] and altered["snapshot"]==project["snapshot"],
           "QUADRO_STORICO_MODIFICATO")
    return f"{source}->"+",".join(names)+"; RIESAME; STORICO_INTEGRO"


def packet(project):
    return {"product":project["namespace"],"baseline":project["baseline"]["id"],
            "snapshot":project["snapshot"]["id"],"epoch":project["baseline"]["epoch"],
            "artifacts":project["baseline"]["versions"],"mandate":project["planning_mandate"]["id"],
            "operation":"handoff","limits":["definition","handoff"]}


def receive(payload, project):
    demand(payload==packet(project), "HANDOFF_NON_RISOLTO")
    title=project["planning_mandate"]
    demand(title["valid"] and title["issuer"]=="po" and payload["operation"] in title["scope"],
           "HANDOFF_SENZA_MANDATO")
    assess(project)
    return "HANDOFF_RISOLTO_7_VERSIONI"


def reviewer_check(project):
    roles=project["roles"]
    demand(roles["reviewer"] not in roles["reviewer_contributors"], "CONFLITTO_REVIEWER")
    demand(roles["approver_human"] and roles["approver"] not in roles["approval_contributors"],
           "APPROVATORE_NON_IDONEO")
    return "ATTI_COMPATIBILI_NELLA_FIXTURE"


def implementation_attempt(project):
    title=project["planning_mandate"]
    lc=run_path(str(ROOT/"lifecycle/checks/validate_model.py"))
    _, catalog, _, _, _, _=lc["model"]()
    item=next(row for row in catalog if row.id=="TE01")
    demand(project["gate"]["status"]=="sufficient_for_fixture"
           and project["gate"]["version"]==project["baseline"]["versions"]["PLAN"], "PIANO_NON_VERIFICATO_NELLA_FIXTURE")
    authorized=title["valid"] and title["issuer"]=="po" and "implementation" in title["scope"]
    return lc["decide"]([item],"RA",{"AUT":authorized,"LIB":True,"AVV":True},"E0")


def inject_cycle(case, hard):
    source,target=case["artifacts"]["TRD"]["ref"],case["artifacts"]["FLOW"]["ref"]
    case["dependencies"].append({"upstream":source,"dependent":target,"required":hard})
    case["edges"].append({"id":case["namespace"]+"::TL-090","kind":"L27","from":source,"to":target})
    return source,target


def execute_scenarios(fixtures):
    a,b=fixtures["A"],fixtures["B"]
    rows=[]
    def check(number,expected,call):
        try:
            actual=call()
        except ValueError as err:
            actual=str(err)
        demand(actual==expected, f"S{number:02d}: atteso {expected}, osservato {actual}")
        rows.append({"id":f"S{number:02d}","expected":expected,"observed":actual})

    def alter(project,edit,execute=assess):
        candidate=deepcopy(project)
        edit(candidate)
        return execute(candidate)

    check(1,"FONTE_UNICA_E_PROIEZIONE_CONCORDE",lambda:validate_ownership(
        a["ownership"],a["baseline"]["versions"]))
    check(2,"CONFLITTO_FONTE",lambda:alter(a,lambda p:p["ownership"][1].update(
        projection=False,value=20,origin=p["artifacts"]["TRD"]["ref"])))
    check(3,"REQUISITO_SENZA_FONTE",lambda:alter(a,lambda p:p["origin_sections"].clear()))
    check(4,"FUNZIONALITA_SENZA_MOTIVO",lambda:alter(a,lambda p:p["behaviors"][1].update(requires=[])))
    check(5,"COMPONENTE_SENZA_USO",lambda:alter(a,lambda p:p["components"][0].update(uses=[])))
    check(6,"TRD_INCOMPATIBILE_CON_PRD",lambda:alter(b,lambda p:p["decisions"][0].update(maximum_seconds=120)))
    check(7,"ENTITA_SENZA_RESPONSABILE",lambda:alter(b,lambda p:p["entities"][0].update(owner="")))
    check(8,"UNITA_SENZA_RIFERIMENTO",lambda:alter(a,lambda p:p["units"][0].update(requires=[])))
    check(9,"CICLO_PREREQUISITI",lambda:alter(b,lambda p:inject_cycle(p,True)))
    check(10,"PRD->DATA,DS,FLOW,PLAN,TRD; RIESAME; STORICO_INTEGRO",lambda:clone_change(a,"PRD",True))
    check(11,"DATA->PLAN; RIESAME; STORICO_INTEGRO",lambda:clone_change(b,"DATA",True))
    check(12,"FLOW->DATA,DS,PLAN,TRD; RIESAME; STORICO_INTEGRO",lambda:clone_change(a,"FLOW",True))
    check(13,"VERSIONE_INCOMPATIBILE",lambda:alter(b,lambda p:p["dependencies"][5].update(
        upstream=p["artifacts"]["FLOW"]["ref"].replace("@1","@0"))))
    check(14,"SNAPSHOT_OBSOLETO",lambda:alter(b,lambda p:p["baseline"].update(epoch=2)))
    check(15,"BASELINE_INCOMPLETA",lambda:alter(a,lambda p:p["baseline"]["versions"].pop("PLAN")))
    check(16,"COERENTE_1_FILE",lambda:assess(a))
    check(17,"COERENTE_7_FILE",lambda:assess(b))

    def separate_handoff():
        command=[sys.executable,str(Path(__file__).resolve()),"--receive"]
        reply=subprocess.check_output(command,cwd=ROOT,input=json.dumps(packet(b)),
                                      encoding="utf-8",stderr=subprocess.PIPE)
        return reply.strip()
    check(18,"HANDOFF_RISOLTO_7_VERSIONI",separate_handoff)
    check(19,"CONFLITTO_REVIEWER",lambda:alter(b,lambda p:p["roles"].update(reviewer="ie"),reviewer_check))
    check(20,"N E0",lambda:implementation_attempt(a))
    check(21,"SCHERMATA_SENZA_MOTIVO",lambda:alter(b,lambda p:p["screens"][0].update(behavior="BEH-99")))
    check(22,"REQUISITO_SENZA_VERIFICA",lambda:alter(a,lambda p:p["verifications"][0].update(status="planned")))
    def coordinate(case):
        members=inject_cycle(case,False)
        case["coordination"]=[{"members":list(members),"verified":True,"external_resolved":True,"same_decision":True}]
    check(23,"COERENTE_7_FILE",lambda:alter(b,coordinate))
    check(24,"CAMBIO_FORMALE_NON_AUTORIZZATO",lambda:clone_change(a,"PRD",False))
    def medium(case):
        case["profile"]="medium"
        case["artifacts"]["DS"]["file"]=case["artifacts"]["FLOW"]["file"]
        case["artifacts"]["DATA"]["file"]=case["artifacts"]["TRD"]["file"]
    check(25,"COERENTE_5_FILE",lambda:alter(b,medium))
    check(26,"DECISIONE_TECNICA_SENZA_FONDAMENTO",lambda:alter(b,lambda p:p["decisions"][0].update(
        snapshot=p["namespace"]+"::SNAP-999")))
    check(27,"ANCORA_CONSOLIDATA_DUPLICATA",lambda:alter(a,lambda p:p["artifacts"]["PRD"].update(anchor="vision")))
    check(28,"APPROVATORE_NON_IDONEO",lambda:alter(a,lambda p:p["roles"].update(approval_contributors=["po"]),reviewer_check))
    return rows


def check_reserved_identities():
    protocols = {match.group(1) for source in (ROOT/"protocols").glob("P*.md")
                 if (match:=re.match(r"(P\d+)-",source.name))}
    sources = [*(ROOT/"protocols").rglob("*.md"),*(ROOT/"quality").rglob("*.md")]
    gates = {match for source in sources
             for match in re.findall(r"^# (G-\d{3,})\b",source.read_text(encoding="utf-8"),re.M)}
    proposed = {(f"P{number:02}",f"G-{number:03}") for number in range(1,5)}
    interface=(ROOT/"artifacts/INTERFACCE-P01-P04.md").read_text(encoding="utf-8")
    demand("P00" in protocols and "G-000" in gates, "BASELINE_P00_G0_NON_RISOLTA")
    demand(all(p not in protocols and g not in gates and p in interface and g in interface for p,g in proposed),
           "IDENTITA_PROTOCOLLO_O_GATE_OCCUPATA")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--foundation", action="store_true")
    mode.add_argument("--receive", action="store_true")
    parser.add_argument("--json",action="store_true")
    args=parser.parse_args()
    if args.foundation:
        foundation=run_path(str(ROOT/"tools/validate_foundation.py"))["main"]
        foundation.__globals__["MANIFEST"]=DEVELOPMENT_MANIFEST
        sys.argv=[sys.argv[0],*(["--json"] if args.json else [])]
        return foundation()
    try:
        fixtures=load_fixtures()
        if args.receive:
            print(receive(json.load(sys.stdin),fixtures["B"]))
            return 0
        check_reserved_identities()
        rows=execute_scenarios(fixtures)
        if args.json:
            print(json.dumps(rows,ensure_ascii=True,sort_keys=True))
        else:
            print(f"{len(rows)} scenari WP-009 concordi. Interfacce proposte P01-P04 verificate.")
            for row in rows:
                print(f"{row['id']} | {row['observed']}")
        return 0
    except (OSError,ValueError,KeyError,subprocess.SubprocessError) as err:
        print(f"FAIL WP-009: {err}",file=sys.stderr)
        return 1


if __name__=="__main__":
    sys.exit(main())
