"""Read-only validation of the P04 candidate and illustrative planning dossiers."""

import argparse
from collections import Counter
from copy import deepcopy
from functools import lru_cache
import json
from pathlib import Path
import re
from runpy import run_path
from shutil import copy2
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
DEV = run_path(str(ROOT / "tools/validate_development.py"))
require, read, load, module, table = (DEV[name] for name in ("require","read","load","module","table"))
HISTORY = module("tools/validate_wp012.py")
indexed, graph, connected, lifecycle, eligible = (
    HISTORY[name] for name in ("indexed","graph","connected","lifecycle","eligible"))
PROTOCOL = "protocols/P04-implementation-planning.md"
GATE = "protocols/p04/G004-IMPLEMENTATION-READINESS-REVIEW.md"
MAP = "protocols/p04/INTEGRAZIONE.md"
FIXTURES = "artifacts/planning/examples/FIXTURES.json"
MANIFEST = "development/MANIFEST-WP-013.json"
OBSERVED = "reports/evidence/WP-013-ESITI.json"
SOURCES = ("vision","prd","flow","ds","trd","data")


def protocol_checks():
    text = read(PROTOCOL)
    headings = re.findall(r"^## .+$",text,re.M)
    require(len(headings) == 12 and headings == re.findall(r"^## .+$",read("protocols/PROTOCOL-TEMPLATE.md"),re.M)
            and text.startswith("# P04 — Implementation Planning\n") and "{{" not in text, "SEZIONI_PS")
    meta = text.split(headings[1],1)[0]
    for label in ("ID e titolo","Edizione, revisione e stato","Titolare e assegnazione",
                  "Standard applicato","Fonti normative","Decisione e attivazione (C)"):
        require(re.search(rf"^\| {re.escape(label)} \| [^|\n]+ \|$",meta,re.M), "METADATI_PS " + label)
    require(all(v in meta for v in ("0.1.0","WP-013/P04-R1","Per revisione","DEC-076","WP-003-R1")),
            "REVISIONE_PS")
    clauses = re.findall(r"^### (P04\.\d+) — .+$",text,re.M)
    require(clauses == [f"P04.{i}" for i in range(1,9)], "CLAUSOLE_P04")
    sections = re.split(r"^## .+$",text,flags=re.M)
    for section,prefix,count,columns in [(3,"ING",3,3),(4,"IN",6,6),(7,"OUT",6,5),(8,"CA",8,5),(9,"EV",6,5)]:
        rows = [line.strip("|").split("|") for line in sections[section].splitlines()
                if line.startswith(f"| {prefix}-")]
        keys = [row[0].strip().split()[0] for row in rows]
        require(keys == [f"{prefix}-{i:02}" for i in range(1,count+1)]
                and all(len(row) == columns and all(c.strip() for c in row) for row in rows),
                f"TABELLA_PS {prefix}")
        if prefix in {"IN","OUT","EV"}:
            categories = [row[1].strip() for row in rows]
            require(any(c.startswith("O") for c in categories)
                    and all(c[0] in "OCF" and c != "C" for c in categories), "CONDIZIONE_PS")

    checks = table(GATE,r"CHK-\d{2}")
    common = {row[0] for row in table("quality/CONTROL-CATALOG.md",r"CAT-\d{2}")}
    require([row[0] for row in checks] == [f"CHK-{i:02}" for i in range(1,25)], "INSIEME_CHK")
    require(all(len(row) == 8 and all(row) and row[1] in common
                and row[2] in {"CA-01","CA-02","CA-03","CA-04","CA-06"} for row in checks), "CHK_CA_CAT")
    for candidate,source in ((GATE,"quality/DEFINITION-TEMPLATE.md"),
                             ("protocols/p04/TEMPLATE-GR.md","quality/EXECUTION-TEMPLATE.md")):
        require(re.findall(r"^## .+$",read(candidate),re.M) == re.findall(r"^## .+$",read(source),re.M),
                "SEZIONI_QG")
    standard = table("lifecycle/TRANSIZIONI.md",r"T[EI]\d{2}")
    local = table(MAP,r"T[EI]\d{2}")
    require([row[:3] + row[4:6] for row in standard] == [row[:5] for row in local]
            and all(len(row) == 6 and all(row) for row in local), "PROIEZIONE_LIFECYCLE")
    require([row[0] for row in table(MAP,r"P04\.\d+")] == clauses, "MATRICE_NORMATIVA")
    return checks



def node(case, key):
    return case["ets"]["nodes"][f"{case['ns']}::{key}"]


def unit(case, key):
    return next(row for row in case["units"] if row["id"] == key)


def parallel(units, ancestry, left, right):
    return (left in units and right in units and left != right
            and left not in ancestry[right] and right not in ancestry[left]
            and not set(units[left]["writes"]) & set(units[right]["writes"]))


def precedences(units):
    closure = {}

    def visit(key,trail):
        require(key in units,"DIPENDENZA_INESISTENTE " + key)
        require(key not in trail,"DIPENDENZA_CICLICA " + key)
        if key not in closure:
            parents = units[key]["deps"]
            closure[key] = set(parents) | set().union(*(visit(parent,trail | {key}) for parent in parents))
        return closure[key]

    for key in units:
        visit(key,set())
    return closure


def resolve_applicability(key, facts, expected):
    if facts["applies"]:
        return facts["adopted"] and bool(facts.get("source")) and facts["source"] == expected
    return key not in {"vision","prd"} and bool(facts.get("reason") and facts.get("authority"))


def plan_model(case):
    units = {u["id"]:u for u in case["units"]}
    require(len({key.casefold() for key in units}) == len(case["units"]) and units,"ID_UNITA_DUPLICATO")
    require(case["profile"] in {"semplice","medio","complesso"} and case["scope"] and case["excludes"],"PROFILO_PIANO")
    requirements = indexed(case["req"],"REQ")
    prereqs = indexed(case["prereqs"],"PREREQUISITO")
    plans = indexed(case["plans"],"VFY")
    risks = indexed(case["risks"],"RISK")
    for key,(kind,state,owner,evidence,stop,producer) in prereqs.items():
        require(kind and state in {"FUTURE","BLOCKED","RESOLVED"} and owner and evidence and stop
                and (producer is None or producer in units),"PREREQUISITO_NON_RISOLTO " + key)
        if state == "RESOLVED":
            require(case.get("prereq_evidence",{}).get(key), "FATTIBILITA_SENZA_EVIDENZA " + key)
    covered,used_checks = set(),set()
    references = {field:set() for field in ("cmp","ctr","inv")}
    for key,u in units.items():
        require(u["ops"] and u["scope"] and not u.get("excluded_operation"),"OPERAZIONE_FUORI_PERIMETRO " + key)
        require(u["reason"] and u["req"],"UNITA_SENZA_MOTIVO " + key)
        require(u["size"] != "troppo_ampia","UNITA_TROPPO_AMPIA " + key)
        require(u["size"] != "frammento" or u.get("autonomous_outcome"),"FRAMMENTAZIONE_INGIUSTIFICATA " + key)
        require(u["output"],"DELIVERABLE_NON_IDENTIFICATO " + key)
        require(u["dor"] and u["dod"],"CRITERIO_COMPLETAMENTO_MANCANTE " + key)
        require(u["owner"] and u["authority"] and u["stop"] and u["risk"] in risks and u["writes"],
                "UNITA_SENZA_RESPONSABILE_O_STOP " + key)
        require(set(u["prereq"]) <= prereqs.keys(),"PREREQUISITO_INESISTENTE " + key)
        require(u["verify"] and set(u["verify"]) <= plans.keys(),"VERIFICHE_UNITA_NON_RISOLTE " + key)
        require(set(u["req"]) <= requirements.keys(),"REQUISITO_NON_RISOLTO " + key)
        require({"prd","trd","data"} <= u["context"].keys() and all(
            source in SOURCES and rev == case["versions"][source] for source,rev in u["context"].items()
        ),"RIFERIMENTO_UNITA_OBSOLETO " + key)
        if set(u["cmp"]) & {"CMP-UI","CMP-PORTAL"}:
            require({"flow","ds"} <= u["context"].keys(),"CONTESTO_ESPERIENZA_INCOMPLETO " + key)
        covered.update(u["req"])
        used_checks.update(u["verify"])
        for field in references:
            references[field].update(u[field])
    require(covered == requirements.keys(),"REQ_SENZA_COPERTURA")
    require(used_checks == plans.keys(),"VERIFICA_SENZA_UNITA")
    for field,catalog,diagnostic in [
        ("cmp","components","COMPONENTE_SENZA_UNITA"),
        ("ctr","contracts","CONTRATTO_SENZA_UNITA"),
        ("inv","invariants","INVARIANTE_SENZA_COPERTURA"),
    ]:
        require(references[field] == set(case[catalog]),diagnostic)
    require({row[1] for row in plans.values()} == {row[0] for row in requirements.values()},
            "CRITERIO_PRD_SENZA_VERIFICA")
    ancestry = precedences(units)
    position = {key:i for i,key in enumerate(case["order"])}
    require(position.keys() == units.keys() and len(position) == len(case["order"]),"ORDINE_UNITÀ_INCOMPLETO")
    require(all(position[dep] < position[key] for key,parents in ancestry.items() for dep in parents),
            "ORDINE_INCOMPATIBILE")
    conflicts = set()
    for key,u in units.items():
        for prerequisite in u["prereq"]:
            _,state,_,_,_,producer = prereqs[prerequisite]
            if producer and state != "RESOLVED" and position[producer] >= position[key]:
                conflicts.add((key,prerequisite))
    bypass = {(key,pre) for key,pre,reason in case["bypass"] if reason and pre in units[key]["prereq"]
              and prereqs[pre][1] != "RESOLVED"}
    require(conflicts == bypass,"PREREQUISITO_ANTICIPATO_NON_ATTRIBUITO")
    require(all(parallel(units,ancestry,a,b) and reason for a,b,reason in case["parallel"]),
            "PARALLELISMO_INCOMPATIBILE")
    require(case["strategy"] == "incrementale" and len(case["milestones"]) >= 2,
            "INTEGRAZIONE_FINALE_NON_MOTIVATA")
    require(all(set(steps) <= units.keys() and steps and reason and evidence
                for _,steps,reason,evidence in case["milestones"]),"MILESTONE_NON_RISOLTA")
    require(set(references["inv"]) <= set(case["regression"]) and case["regression"],
            "REGRESSIONE_NON_CONSIDERATA")
    estimate = case["estimates"]
    require(estimate["basis"] and estimate["resources"] and (
            estimate["state"] == "UNKNOWN" and estimate["date"] is None
            or estimate["state"] == "RANGE" and estimate.get("source") and estimate.get("range")
            ),"STIMA_ARBITRARIA")
    require(all(condition and owner and treatment for condition,owner,treatment in risks.values()),
            "RISCHIO_SENZA_TRATTAMENTO")
    return units,prereqs,ancestry,bypass


def readiness(case, key):
    units,prereqs,closure,_ = plan_model(case)
    completed = set(case.get("completed_units",[]))
    require(completed <= units.keys(),"COMPLETAMENTO_NON_RISOLTO")
    require(not completed or case.get("completion_evidence"),"COMPLETAMENTO_NON_DIMOSTRATO")
    prerequisites = {ident for name in closure[key] | {key} for ident in units[name]["prereq"]}
    if any(prereqs[ident][1] == "BLOCKED" for ident in prerequisites):
        return "BLOCKED"
    if closure[key] - completed or any(prereqs[ident][1] != "RESOLVED" for ident in prerequisites):
        return "CONDITIONAL"
    return "READY"


def authorisation(case, key):
    act = case.get("implementation_mandate") or {}
    return (act.get("human") is True and act.get("effective") is True
            and act.get("scope") == "implementation" and act.get("unit") == key
            and act.get("plan") == case["versions"]["plan"] and bool(act.get("limits")))


@lru_cache(maxsize=1)
def approved_inputs():
    source = HISTORY["load"](HISTORY["FIXTURES"])
    checks = HISTORY["protocol_checks"]()
    for case in source.values():
        HISTORY["close"](case,checks)
    return source


def obs022(case):
    prior = approved_inputs()[case["key"]]
    contracts = indexed(prior["contracts"],"CTR")
    entities = {ent[0]+"."+attr[0] for ent in prior["entities"] for attr in ent[-1]}
    if case["key"] == "A":
        required = {"ENT-TURNO.start","ENT-TURNO.end","ENT-LETTURA.contesto","ENT-LETTURA.esito"}
        require(required <= entities and required.isdisjoint(contracts["CTR-READ"][-2])
                and "ENT-TURNO.day" not in contracts["CTR-EDIT"][-2], "OSSERVAZIONE_DATI_NON_RISOLTA")
        prereq = "P-DATI-A"
        affected = {"UNIT-STORE","UNIT-READ","UNIT-EDIT"}
    else:
        require({"ENT-EVENTO.event_id","ENT-RICHIESTA.state"} <= entities and
                {"ENT-EVENTO.event_id","ENT-RICHIESTA.state"}.isdisjoint(contracts["CTR-COMMIT"][-2]),
                "OSSERVAZIONE_DATI_NON_RISOLTA")
        prereq = "P-DATI-B"
        affected = {"UNIT-CORE","UNIT-ACCESS"}
    require(all(prereq in unit(case,name)["prereq"] and readiness(case,name) == "BLOCKED"
                for name in affected), "LACUNA_DATI_SENZA_STOP")


def check_upstream(case):
    old = approved_inputs()[case["key"]]
    versions,upstream = case["versions"],case["upstream"]
    nodes,edges = graph(case)
    require(all(versions[k] == old["versions"][k] for k in ("vision","prd","flow","ds"))
            and upstream["prd"] == old["upstream"]["prd"] and upstream["exp"] == old["upstream"]["experience"],
            "BASE_STORICA_NON_RISOLTA")
    require(set(map(tuple,case["req"])) == {(row[0],row[1]) for row in old["req"]}, "REQ_VIGENTI_DIVERGENTI")
    pair = {versions["trd"],versions["data"]}
    for kind,objects in [("prd",{versions["prd"]}),("exp",{versions["flow"],versions["ds"]}),("arch",pair)]:
        approver = upstream[kind]
        require(nodes[approver]["human"] and nodes[approver]["simulated"]
                and connected(edges,approver,"L22") == objects,"ADOZIONE_VERSIONE_NON_RISOLTA")
    if case["key"] == "A":
        ref = upstream["arch"]
        require(ref in old["ets"]["nodes"] and connected(old["ets"]["links"],ref,"L22") == pair,
                "COPPIA_WP012_A_NON_RISOLTA")
        return
    change = upstream["revision"]
    historical = {old["versions"]["trd"],old["versions"]["data"]}
    failed = nodes[change["failed"]]
    require(old["gr"] == change["failed"] and failed["historical"]
            and old["ets"]["nodes"][old["gr"]]["result"] == failed["result"] == "FAIL"
            and set(failed["version"]) == historical and historical.isdisjoint(pair),"STORICO_G003_B_ALTERATO")
    require(nodes[change["success"]]["result"] == "PASS" and set(nodes[change["success"]]["version"]) == pair
            and set(nodes[change["fix"]]["before"]) == historical and set(nodes[change["fix"]]["after"]) == pair
            and nodes[change["rv"]]["result"] == "REVIEW PASSED"
            and connected(edges,change["rv"],"L21") == pair,"CORREZIONE_G003_B_NON_RISOLTA")
    dec = nodes[change["dec"]]
    require(dec["human"] and dec["simulated"] and dec["approval"] == upstream["arch"]
            and connected(edges,change["dec"],"L15",True) == {change["snap"]}
            and nodes[change["rv"]]["order"] < nodes[change["snap"]]["order"] < dec["order"]
            and pair | {change["success"],change["rv"],versions["prd"],versions["flow"],versions["ds"]}
            <= connected(edges,change["snap"],"L14",True),"ADOZIONE_G003_B_FUORI_QUADRO")
    text = read(change["location"])
    require(len(change["observations"]) == 22 and all(
        f"| CHK-{n:02} | {observation} | A · PASS" in text
        for n,observation in enumerate(change["observations"],1)),"PROVE_NUOVO_G003_B")
    qg = module("quality/checks/validate_model.py")
    require(qg["aggregate"](qg["load_model"]()[0],
                            qg["gate_facts"]("A","V","V",{"SOSTENUTO"})) == ("AG07","PASS"),
            "AGGREGAZIONE_G003_B")
    guards = {"AUT":True,"LIB":True}
    require([
        lifecycle("TE00","AV","NEW",REG=True),
        lifecycle("TE01","RA","E0",**guards,AVV=True),
        lifecycle("TE02","RA","E1",**guards,ESE=True),
        lifecycle("TE03","RA","E2",**guards,PRO=True,REV=True),
        lifecycle("TE07","RA","E3",**guards,PRO=True,REV=True,RIV=True,APR=True),
        lifecycle("TE09","AP","E4",**guards,PRO=True,RIV=True,APR=True,FAV=True),
        lifecycle("TE12","RA","E5",**guards,PRO=True,RIV=True,APP=True,POS=True),
    ] == ["A TE00 E0","A TE01 E1","A TE02 E2","A TE03 E3","A TE07 E4","A TE09 E5","A TE12 E6"],
        "CHIUSURA_G003_B")


def entry(case, operation="P04", preliminary=False):
    versions, title = case["versions"],case["signals"]
    authorised = title["valid"] and title["human"] and title["actor"] == "po" and operation in title["operations"]
    expected, applicability = case["baseline"],case["applicability"]
    keys = ("vision","prd") if preliminary else SOURCES
    ready = all(key in versions and versions[key] == expected[key] and resolve_applicability(
        key,applicability[key],expected[key]) for key in keys)
    if preliminary:
        require(operation == "studio-P04","STUDIO_SENZA_TITOLO_DISTINTO")
        ready = ready and bool(title.get("preliminary_limits"))
    elif ready:
        check_upstream(case)
    return lifecycle("TE01","RA","E0",AUT=authorised,LIB=True,AVV=ready)


def delivery(case, preliminary=False):
    title = case["signals"]
    return lifecycle("TE02","RA","E1",AUT=title["valid"],LIB=True,
                     ESE=not preliminary and "P04" in title["operations"])


def evidence_and_gate(case, checks, compare=True):
    nodes,edges = graph(case)
    versions = case["versions"]
    prd,trd,data,plan = (versions[key] for key in ("prd","trd","data","plan"))
    require(connected(edges,plan,"L27",True) == {versions[key] for key in SOURCES},
            "DIPENDENZA_BASELINE_DIVERGENTE")
    plans = {}
    criteria = {row[1] for row in case["req"]}
    for local,kind,ca,method,evidence,conditions in case["plans"]:
        key = f"{case['ns']}::{local}"
        actual = nodes[key]
        require(key not in plans and kind and ca in criteria and method and evidence and conditions
                and (actual["type"],actual["method"],actual["expectedEvidence"],actual["conditions"])
                == (kind,method,evidence,conditions),"PIANO_NON_RISOLTO")
        require(actual["status"] == "PLANNED" and not ({"objects","observed","result","order","execution"} & actual.keys())
                and not any(connected(edges,key,rel) for rel in ("L09","L11"))
                and not connected(edges,key,"L08",True)
                and connected(edges,key,"L27",True) == {prd,trd,data,plan},"PIANO_L08_O_ESITO_INDEBITO")
        require(connected(edges,key,"L07",True) == {f"{case['ns']}::{ca}"},"CRITERIO_PIANO_NON_RISOLTO")
        plans[key] = ca
    require(set(plans.values()) == criteria and plans.keys() == {
        key for key,item in nodes.items() if item["kind"] == "VERIFICATION" and item["type"] != "DOCUMENT"
    },"PIANI_NON_COPERTI")
    delta = case["delta"]
    affected = connected(edges,delta["ref"],"L17")
    require(nodes[delta["ref"]]["proposal"] and affected == set(delta["targets"])
            and {trd,data,plan} <= affected and affected & plans.keys(),"DELTA_IMPATTO_NON_RISOLTO")

    docs = {key:item for key,item in nodes.items() if item["kind"] == "VERIFICATION" and item["type"] == "DOCUMENT"}
    by_check = {item["check"]:key for key,item in docs.items()}
    require(len(by_check) == len(docs) and set(by_check) == {row[0] for row in checks},"CONTROLLI_GR_INCOMPLETI")
    qg = module("quality/checks/validate_model.py")
    contributions,current = {},set()
    for chk,_,criterion,condition,method,*_ in checks:
        key = by_check[chk]
        actual = nodes[key]
        n = int(chk[-2:])
        require(actual["method"] == method and set(actual["objects"]) == {plan}
                and connected(edges,key,"L08",True) == {plan}
                and connected(edges,key,"L07",True) == {f"{case['ns']}::CA-P04-{criterion[3:]}@WP-013/P04-R1"},
                "VERIFICA_DOCUMENTALE_NON_RISOLTA " + chk)
        records, proofs = connected(edges,key,"L11"),connected(edges,key,"L09")
        if str(n) in case["inactive"]:
            require(condition != "Tutti" and actual["status"] == "EXCLUDED"
                    and actual["condition"] == case["inactive"][str(n)] and not records and not proofs,
                    "ESCLUSIONE_CHECK_NON_RISOLTA")
            contributions[chk] = "ESCLUSO"
            continue
        require(actual["status"] == "EXECUTED" and len(records) == len(proofs) == 1,"PROVA_DOCUMENTALE_MANCANTE")
        ref,proof = next(iter(records)),next(iter(proofs))
        result,ev = nodes[ref],nodes[proof]
        require(set(result["objects"]) == set(ev["objects"]) == {plan} and result["check"] == chk
                and ev["observation"] and ev["type"] == "DOCUMENT"
                and connected(edges,ref,"L10",True) == {proof},"PROVA_FUORI_VERSIONE")
        contributions[chk] = qg["contribution"](
            (chk,criterion,"A","V",result["outcome"],result["validity"],result["proof"],"CURRENT","—",""),{})
        current.add(ref)
    gate_id = case["gr"]
    gate = nodes[gate_id]
    require(gate["gate"] == "SDP::G-004@WP-013/P04-R1" and gate["version"] == plan
            and current == connected(edges,gate_id,"L13",True),"GR_VERSIONE_O_CONTRIBUTI")
    ag,result = qg["aggregate"](qg["load_model"]()[0],
                               qg["gate_facts"]("A","V","V",set(contributions.values())))
    if compare:
        require(gate["result"] == result,"AGGREGATO_DIVERGENTE")
        violation = plan_model(case)[3]
        require(bool(violation) == all(contributions[k] == "NEGATIVO"
                                      for k in ("CHK-09","CHK-10","CHK-18","CHK-21")),
                "CONFLITTO_NON_RICONDUCIBILE")
    return ag,result,contributions


def close(case, checks):
    nodes,edges = graph(case)
    plan = case["versions"]["plan"]
    decision = nodes[case["conclusion"]]
    require(decision["simulated"] and decision["human"] and decision["actor"] == "po","ATTO_NON_IDONEO")
    decision_base = connected(edges,case["conclusion"],"L15",True)
    require(len(decision_base) == 1,"SNAPSHOT_ASSENTE")
    snap = next(iter(decision_base))
    assumptions = connected(edges,snap,"L14",True)
    require(set(case["versions"].values()) | {case["gr"],case["upstream"]["arch"]} <= assumptions
            and nodes[snap]["version"] == plan
            and all(nodes[ref].get("order",0) < nodes[snap]["order"] for ref in assumptions)
            and nodes[snap]["order"] < decision["order"],"SNAPSHOT_NON_ANTERIORE")
    require(lifecycle("TE00","AV","NEW",REG=True) == "A TE00 E0" and entry(case) == "A TE01 E1"
            and delivery(case) == "A TE02 E2","INGRESSO_NON_RISOLTO_P04")
    result = evidence_and_gate(case,checks)[1]
    require(not any(authorisation(case,u["id"]) for u in case["units"]),"TITOLO_OPERATIVO_INDEBITO")
    if result == "PASS":
        peer_review = {ref for ref,node in nodes.items()
                       if node["kind"] == "REVIEW" and node.get("actor") == case["roles"]["reviewer"]
                       and node["result"] == "REVIEW PASSED" and ref in assumptions
                       and connected(edges,ref,"L21") == {plan}}
        approvals = {ref for ref,node in nodes.items() if node["kind"] == "APPROVAL" and node.get("human")
                     and node.get("actor") == case["roles"]["approver"] and node.get("decision") == case["conclusion"]
                     and connected(edges,ref,"L22") == {plan}}
        require(decision["effect"] == "APPROVAZIONE" and peer_review and approvals
                and eligible(case,"reviewer") and eligible(case,"approver"),"ATTI_P04_NON_RISOLTI")
        guards = {"AUT":True,"LIB":True,"PRO":True}
        require([
            lifecycle("TE03","RA","E2",**guards,REV=True),
            lifecycle("TE07","RA","E3",**guards,REV=True,RIV=True,APR=True),
            lifecycle("TE09","AP","E4",**guards,RIV=True,APR=True,FAV=True),
            lifecycle("TE12","RA","E5",**guards,RIV=True,APP=True,POS=True),
        ] == ["A TE03 E3","A TE07 E4","A TE09 E5","A TE12 E6"],"CHIUSURA_POSITIVA_P04")
        return "E6_POSITIVO_PIANO_SENZA_MANDATO_OPERATIVO"
    causes = [ref for ref in assumptions if nodes[ref]["kind"] == "IMPEDIMENT" and connected(edges,ref,"L24",True)]
    require(result == "FAIL" and causes and decision["effect"] == "ANNULLAMENTO","CAUSA_O_ANNULLAMENTO_ASSENTE")
    require([
        lifecycle("TI01","RI","NEW",REG=True,IMP=True),
        lifecycle("TE03","RA","E2",AUT=True,LIB=False,PRO=False,REV=True),
        lifecycle("TE14","PO","E2",ANN=True,APER=True),
        lifecycle("TE13","RA","E5",NEG=True),
    ] == ["A TI01 I0","N E2","A TE14 E5","A TE13 E6"],"CHIUSURA_NEGATIVA_P04")
    return "E6_ANNULLATO_DOPO_FAIL"


def handoff(case):
    packet = case["handoff"]
    ident = packet["unit"]
    target = unit(case,ident)
    text = read(case["files"]["handoff"])
    require(packet["plan"] == case["versions"]["plan"] and packet["baseline"] == case["versions"]["baseline"]
            and packet["receiver"] and packet["receiverAssigned"] and packet["received"]
            and packet["operation"] == "lettura dossier" and packet["mandate"] is None
            and packet["limitations"] and packet["order"] > 61
            and all(ref in text for ref in [ident,packet["receiver"],packet["plan"],*target["context"].values()]),
            "HANDOFF_NON_RISOLTO")
    require(not authorisation(case,ident),"HANDOFF_CON_AUTORITA_INDEBITA")
    return "RICEVUTO_SOLA_LETTURA"


def compare_example(case):
    plan,record = (read(case["files"][key]) for key in ("plan","record"))

    def row(sequence):
        return "| " + " | ".join(", ".join(item) if isinstance(item,list) else item for item in sequence) + " |"

    for u in case["units"]:
        primary = [u[key] for key in ("id","reason","ops","scope","output","req","ctr","cmp")]
        primary += [u["inv"] or "inattiva nella preparazione",u["verify"],u["owner"] + ". " + u["authority"]]
        secondary = [u["id"],u["deps"] or "nessuna",u["prereq"] or "nessuna aggiuntiva",
                     u["writes"],u["dor"],u["dod"],u["stop"],u["risk"]]
        require(row(primary) in plan and row(secondary) in plan,"PLAN_E_FIXTURE_DIVERGENTI " + u["id"])
    for specification in case["plans"]:
        require(row(specification) in plan,"VERIFICHE_E_PLAN_DIVERGENTI " + specification[0])
    for n,observation in enumerate(case["obs"],1):
        key = f"{case['ns']}::EV-4{n:02}"
        archived = case["ets"]["nodes"].get(key)
        require(f"| CHK-{n:02} | {observation} |" in record
                and (archived is None or archived["observation"] == observation),"OSSERVAZIONE_DIVERGENTE " + key)


def wp012_regressions(manifest):
    before = load("development/MANIFEST-WP-012.json")["files"]
    preserved = ("artifacts/architecture/","protocols/p03/","protocols/P03-",
                 "reports/evidence/WP-012-","reports/REPORT-012-","tools/validate_wp012.py")
    protected = [name for name in before if name.startswith(preserved)]
    DEV["check_preserved"]("development/MANIFEST-WP-012.json",protected)
    fixtures = approved_inputs()
    checks = HISTORY["protocol_checks"]()
    for case in fixtures.values():
        HISTORY["design_status"](case)
        HISTORY["compare_example"](case)
        HISTORY["evidence_and_gate"](case,checks)
    observed = HISTORY["scenarios"](fixtures,checks)
    require(observed == load("reports/evidence/WP-012-ESITI.json"),"REGRESSIONE_WP012")
    return HISTORY["wp011_regressions"](manifest) | {"WP-012":len(observed),"WP-012_files":len(protected)}


def impacted_units(case, source, value):
    units,_,closure,_ = plan_model(case)
    if source == "data":
        starts = {key for key,record in units.items() if record["context"].get("data") == value}
    else:
        starts = {key for key,record in units.items() if value in record[source]}
    result = starts | {key for key,parents in closure.items() if parents & starts}
    require(result and set().union(*(set(units[key]["verify"]) for key in result)),
            "IMPATTO_SENZA_PROVE")
    return ",".join(sorted(result))


def replan(case, checks):
    before = deepcopy(case)
    proposed = deepcopy(case)
    proposed["order"].remove("UNIT-PROVE")
    proposed["order"].insert(proposed["order"].index("UNIT-RETRY"),"UNIT-PROVE")
    proposed["bypass"] = []
    unit(proposed,"UNIT-RETRY")["deps"].append("UNIT-PROVE")
    unit(proposed,"UNIT-RETRY")["dor"] = "Riscontro P-VECTOR risolto prima del ritento"
    unit(proposed,"UNIT-RETRY")["stop"] = "Stop fino alla prova di correlazione e unicità"
    require(not plan_model(proposed)[3] and readiness(proposed,"UNIT-RETRY") == "BLOCKED",
            "RIPIANIFICAZIONE_NON_RISOLTA")
    future = proposed["versions"]["plan"].rsplit("@",1)[0] + "@3"
    require(case == before and future != node(proposed,"GR-401-P04")["version"]
            and evidence_and_gate(case,checks)[1] == "FAIL","STORIA_O_RIUSO_INCOERENTE")
    return "ORDINE_CORRETTO_RIESAME_GR_NECESSARIO"


def scenarios(fixtures, checks):
    a,b = fixtures["A"],fixtures["B"]
    register = []

    def sample(name, template, expected, evaluate, modify=None):
        data = deepcopy(template)
        if modify:
            modify(data)
        try:
            actual = evaluate(data)
        except ValueError as error:
            actual = str(error).split(" ",1)[0]
        require(actual == expected,f"S{len(register)+1:02} {name}: atteso {expected}, osservato {actual}")
        register.append({"id":f"S{len(register)+1:02}", "scenario":name, "expected":expected,"observed":actual})

    def structural(case):
        plan_model(case)
        return "PIANO_STRUTTURA_VALIDA"

    def historical_b(case):
        prior = case["upstream"]["revision"]["before"]
        for key,version in zip(("trd","data"),prior):
            case["versions"][key] = version
            case["baseline"][key] = version
            case["applicability"][key].update(adopted=False,source=version)

    def obsolete(case):
        case["versions"]["ds"] = case["versions"]["ds"].rsplit("@",1)[0]+"@1"

    def remove_coverage(case, field, value):
        for record in case["units"]:
            if value in record[field]:
                record[field].remove(value)

    def unknown(case):
        node(case,"VR-418").update(outcome="INDETERMINATE",validity="UNKNOWN",proof="UNKNOWN")

    def prerequisite(case,key):
        row = next(item for item in case["prereqs"] if item[0] == key)
        return row

    def empirical(case):
        states = plan_model(case)[1]
        require(states["P-COMMIT-A"][1] == "FUTURE" and states["P-COMMIT-A"][-1] == "UNIT-POC",
                "PREREQUISITO_NON_RISOLTO")
        return "PREREQUISITO_E_PROVA_PIANIFICATI"

    def deny_execution(case):
        legal = authorisation(case,"UNIT-PREP")
        return lifecycle("TE01","RA","E0",AUT=legal,LIB=True,AVV=True)

    def prelim(case):
        historical_b(case)
        case["signals"].update(operations=["studio-P04"],preliminary_limits="Studio vincolato, senza consegna ordinaria")

    def no_implementation_after_plan(case):
        require(close(case,checks) == "E6_POSITIVO_PIANO_SENZA_MANDATO_OPERATIVO","PIANO_NON_CHIUSO")
        return deny_execution(case)

    sample("Mandato P04 efficace",a,"A TE01 E1",entry)
    sample("Mandato assente",a,"N E0",entry,lambda p:p["signals"].update(valid=False))
    sample("Baseline tecnica B precedente non adottata",b,"N E0",entry,historical_b)
    sample("Versione DS incompatibile",a,"N E0",entry,obsolete)
    sample("Artefatto applicabile mancante",a,"N E0",entry,lambda p:p["versions"].pop("trd"))
    sample("Inapplicabilità motivata per perimetro documentale autonomo",a,"ESCLUSIONE_MOTIVATA",
           lambda p:("ESCLUSIONE_MOTIVATA" if resolve_applicability("ds",{
               "applies":False,"adopted":False,"reason":"Perimetro solo modello logico senza consumatori di resa",
               "authority":"Atto simulato circoscritto"},p["versions"]["ds"]) else "ESCLUSIONE_INDEBITA"))
    sample("Requisito coperto con unità e CA",a,"PIANO_STRUTTURA_VALIDA",structural)
    sample("Requisito senza copertura",a,"REQ_SENZA_COPERTURA",structural,
           lambda p:remove_coverage(p,"req","REQ-001@2"))
    sample("Attività candidata fuori perimetro",a,"OPERAZIONE_FUORI_PERIMETRO",structural,
           lambda p:unit(p,"UNIT-READ").update(excluded_operation="sincronizzazione"))
    sample("Attività senza causa",a,"UNITA_SENZA_MOTIVO",structural,
           lambda p:unit(p,"UNIT-READ").update(reason=""))
    sample("Unità con esito verificabile e DoD",a,"PIANO_STRUTTURA_VALIDA",structural)
    sample("Unità troppo ampia con esiti indipendenti",a,"UNITA_TROPPO_AMPIA",structural,
           lambda p:unit(p,"UNIT-STORE").update(size="troppo_ampia"))
    sample("Frammento senza un risultato autonomo",a,"FRAMMENTAZIONE_INGIUSTIFICATA",structural,
           lambda p:unit(p,"UNIT-STORE").update(size="frammento"))
    sample("Deliverable non identificato",a,"DELIVERABLE_NON_IDENTIFICATO",structural,
           lambda p:unit(p,"UNIT-READ").update(output=""))
    sample("Criterio di completamento mancante",a,"CRITERIO_COMPLETAMENTO_MANCANTE",structural,
           lambda p:unit(p,"UNIT-READ").update(dod=""))
    sample("Precedenza valida e propagata",a,"DIPENDENZA_RISOLTA",
           lambda p:("DIPENDENZA_RISOLTA" if "UNIT-PREP" in plan_model(p)[2]["UNIT-STORE"] else "DIPENDENZA_ASSENTE"))
    sample("Dipendenza inesistente",a,"DIPENDENZA_INESISTENTE",structural,
           lambda p:unit(p,"UNIT-STORE")["deps"].append("UNIT-ASSENTE"))
    sample("Dipendenza circolare",a,"DIPENDENZA_CICLICA",structural,
           lambda p:unit(p,"UNIT-PREP")["deps"].append("UNIT-STORE"))
    sample("Ordine incompatibile",a,"ORDINE_INCOMPATIBILE",structural,
           lambda p:p["order"].reverse())
    sample("Parallelo su confini vista distinti",a,"PIANO_STRUTTURA_VALIDA",structural)
    sample("Parallelo incompatibile su confine condiviso",a,"PARALLELISMO_INCOMPATIBILE",structural,
           lambda p:unit(p,"UNIT-READ")["writes"].append("vista-modifica"))
    sample("Prerequisito empirico pianificato",a,"PREREQUISITO_E_PROVA_PIANIFICATI",empirical)
    sample("Prerequisito empirico irrisolto, bypass",b,"NEGATIVO",lambda p:evidence_and_gate(p,checks)[2]["CHK-18"])
    sample("Fattibilità dichiarata risolta senza prova",a,"FATTIBILITA_SENZA_EVIDENZA",structural,
           lambda p:prerequisite(p,"P-COMMIT-A").__setitem__(2,"RESOLVED"))
    sample("Unità pronta sul piano documentale",a,"READY",lambda p:readiness(p,"UNIT-PREP"))
    sample("Unità condizionata alla preparazione",a,"CONDITIONAL",lambda p:readiness(p,"UNIT-POC"))
    sample("Unità bloccata dalla mappa dati",a,"BLOCKED",lambda p:readiness(p,"UNIT-STORE"))
    sample("Unità pronta senza autorizzazione",a,"READY / SENZA_MANDATO",
           lambda p:readiness(p,"UNIT-PREP") + (" / AUTORIZZATA" if authorisation(p,"UNIT-PREP") else " / SENZA_MANDATO"))
    sample("Verifiche future con L07 e L27",a,"AG07 PASS",lambda p:" ".join(evidence_and_gate(p,checks)[:2]))
    sample("Verifica dichiarata eseguita senza evidenza",a,"PIANO_L08_O_ESITO_INDEBITO",
           lambda p:evidence_and_gate(p,checks),lambda p:node(p,"VFY-471").update(status="EXECUTED"))
    sample("Invariante senza copertura",a,"INVARIANTE_SENZA_COPERTURA",structural,
           lambda p:remove_coverage(p,"inv","INV-03"))
    sample("Contratto senza attività pertinente",a,"CONTRATTO_SENZA_UNITA",structural,
           lambda p:remove_coverage(p,"ctr","CTR-EMPTY"))
    sample("Regressione non considerata",a,"REGRESSIONE_NON_CONSIDERATA",structural,
           lambda p:p["regression"].remove("INV-03"))
    sample("Punti di integrazione incrementale",a,"PIANO_STRUTTURA_VALIDA",structural)
    sample("Integrazione finale priva di motivazione",a,"INTEGRAZIONE_FINALE_NON_MOTIVATA",structural,
           lambda p:p.update(strategy="finale"))
    sample("Rischio residuo con responsabile e risposta",a,"SOSTENUTO",lambda p:evidence_and_gate(p,checks)[2]["CHK-17"])
    sample("Stima ignota con condizione di riesame",a,"PIANO_STRUTTURA_VALIDA",structural)
    sample("Data arbitraria in stima ignota",a,"STIMA_ARBITRARIA",structural,
           lambda p:p["estimates"].update(date="giorno scelto senza base"))
    sample("Modifica di requisito con propagazione",a,"UNIT-EDIT,UNIT-INTEGRATE,UNIT-READ,UNIT-STORE",
           lambda p:impacted_units(p,"req","REQ-102@1"))
    sample("Modifica di contratto con propagazione",a,"UNIT-INTEGRATE,UNIT-READ",
           lambda p:impacted_units(p,"ctr","CTR-READ"))
    sample("Modifica del modello dati con propagazione",a,"UNIT-EDIT,UNIT-INTEGRATE,UNIT-POC,UNIT-PREP,UNIT-READ,UNIT-STORE",
           lambda p:impacted_units(p,"data",p["versions"]["data"]))
    sample("Ripianificazione del bypass senza riuso del GR",b,"ORDINE_CORRETTO_RIESAME_GR_NECESSARIO",
           lambda p:replan(p,checks))
    sample("Riferimento obsoleto del dossier di unità",a,"RIFERIMENTO_UNITA_OBSOLETO",structural,
           lambda p:unit(p,"UNIT-READ")["context"].update(trd=p["versions"]["trd"].rsplit("@",1)[0]+"@1"))
    sample("Handoff documentato senza trasferimento di titolo",a,"RICEVUTO_SOLA_LETTURA",handoff)
    sample("G-004 favorevole con unità condizionate",a,"AG07 PASS",lambda p:" ".join(evidence_and_gate(p,checks)[:2]))
    sample("G-004 negativo per bypass",b,"AG02 FAIL",lambda p:" ".join(evidence_and_gate(p,checks)[:2]))
    sample("G-004 indeterminato per base probatoria ignota",a,"AG04 INDETERMINATE",
           lambda p:" ".join(evidence_and_gate(p,checks,False)[:2]),unknown)
    sample("Reviewer autore del piano",a,"N E3",
           lambda p:lifecycle("TE07","RA","E3",AUT=True,LIB=True,PRO=True,REV=True,RIV=eligible(p,"reviewer"),APR=True),
           lambda p:p["roles"]["authors"].append("rv"))
    sample("Approver tenta di autoapprovare un proprio contributo",a,"N E4",
           lambda p:lifecycle("TE09","AP","E4",AUT=True,LIB=True,PRO=True,RIV=True,APR=True,FAV=eligible(p,"approver")),
           lambda p:p["roles"]["authors"].append("po"))
    sample("Tentativo di implementazione su piano già approvato",a,"N E0",no_implementation_after_plan)
    sample("Studio preliminare autorizzato e consegna ordinaria negata",b,"A TE01 E1 / N E1",
           lambda p:entry(p,"studio-P04",True) + " / " + delivery(p,True),prelim)
    sample("Chiusura positiva con unità bloccate e prove future",a,"E6_POSITIVO_PIANO_SENZA_MANDATO_OPERATIVO",
           lambda p:close(p,checks))
    sample("Chiusura negativa B con causa e annullamento",b,"E6_ANNULLATO_DOPO_FAIL",lambda p:close(p,checks))
    sample("OBS-022, arresto per CTR-READ e altri dati",a,"STOP_DATI_CONFERMATO",
           lambda p:(obs022(p) or "STOP_DATI_CONFERMATO"))
    sample("OBS-022, lacuna di dati privata del proprio arresto",a,"LACUNA_DATI_SENZA_STOP",
           obs022,lambda p:unit(p,"UNIT-READ")["prereq"].remove("P-DATI-A"))
    sample("Inapplicabilità priva di autorità",a,"ESCLUSIONE_NEGATA",
           lambda p:("ESCLUSIONE_NEGATA" if not resolve_applicability("ds",{
               "applies":False,"adopted":False,"reason":"preparazione"},p["versions"]["ds"]) else "ESCLUSIONE_INDEBITA"))
    sample("Evidenza fuori versione",a,"PROVA_FUORI_VERSIONE",
           lambda p:evidence_and_gate(p,checks),lambda p:node(p,"EV-407").update(objects=[p["versions"]["trd"]]))
    return register


def negative_checks(manifest):
    common = ("protocols/","quality/","lifecycle/","evidence/","artifacts/","tools/validate_")
    sources = [name for name in manifest["files"] if name.startswith(common)]
    sources += ["DECISIONS.md", manifest["registry"], MANIFEST]
    tests = []
    historical = module("tools/validate_wp010.py")

    def replace(old,new):
        def edit(text):
            require(old in text,"PUNTO_DI_MUTAZIONE_ASSENTE")
            return text.replace(old,new,1)
        return edit

    def change_case(mutation, name="A"):
        def edit(text):
            fixture = json.loads(text)
            mutation(fixture[name])
            return json.dumps(fixture,ensure_ascii=False)
        return edit

    with TemporaryDirectory(prefix="sdp-wp013-") as directory:
        root = Path(directory).resolve()
        require(root.name.startswith("sdp-wp013-") and root.is_dir(), "COPIA_TEMPORANEA_NON_RISOLTA")

        def inside(relative):
            path = (root / relative).resolve()
            require(path.is_relative_to(root), "PERCORSO_FUORI_COPIA")
            return path

        for relative in sources:
            local = inside(relative)
            local.parent.mkdir(exist_ok=True,parents=True)
            copy2(ROOT / relative,local)
        command = ("tools/validate_wp013.py","--check-fixtures")
        baseline = historical["run_child"](root,command,0)
        require(baseline.returncode == 0,"COPIA_PULITA_NON_VALIDA " + baseline.stderr)

        def reject(ident,relative,edit,expected,modes=(0,)):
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

        reject("M01",PROTOCOL,replace("## 03 Prerequisiti","## 03 Ingresso"),"SEZIONI_PS")
        reject("M02",PROTOCOL,replace("| Fonti normative |","| Fonti |"),"METADATI_PS")
        reject("M03",GATE,replace("| CHK-03 |","| CHK-02 |"),"INSIEME_CHK")
        reject("M04",MAP,replace("AUT,LIB,PRO,RIV,APR,FAV","AUT,LIB,PRO,RIV,APR"),"PROIEZIONE_LIFECYCLE")
        reject("M05","protocols/P05-imprevisto.md",lambda _: "# P05 — Inatteso\n","IDENTITA_NON_AUTORIZZATA")
        reject("M06","protocols/p04/duplicato.md",lambda _: "# G-004 — Duplicato\n","IDENTITA_DUPLICATA")
        reject("M07",manifest["registry"],replace('"candidate"','"adopted"'),"STATO_IDENTITA_NON_AUTORIZZATO")
        reject("M08",FIXTURES,change_case(lambda p:unit(p,"UNIT-READ").update(output="")),
               "DELIVERABLE_NON_IDENTIFICATO")
        reject("M09",FIXTURES,change_case(lambda p:unit(p,"UNIT-EDIT").update(dod="")),
               "CRITERIO_COMPLETAMENTO_MANCANTE")
        reject("M10",FIXTURES,change_case(lambda p:unit(p,"UNIT-PREP")["deps"].append("UNIT-STORE")),
               "DIPENDENZA_CICLICA")
        reject("M11",FIXTURES,change_case(lambda p:p["order"].reverse()),"ORDINE_INCOMPATIBILE")
        reject("M12",FIXTURES,change_case(lambda p:unit(p,"UNIT-READ")["writes"].append("vista-modifica")),
               "PARALLELISMO_INCOMPATIBILE")
        reject("M13",FIXTURES,change_case(lambda p:unit(p,"UNIT-READ")["prereq"].remove("P-DATI-A")),
               "LACUNA_DATI_SENZA_STOP")
        reject("M14",FIXTURES,change_case(lambda p:p["regression"].remove("INV-03")),
               "REGRESSIONE_NON_CONSIDERATA")
        reject("M15",FIXTURES,change_case(lambda p:p["estimates"].update(date="indicazione non provata")),
               "STIMA_ARBITRARIA")
        reject("M16",FIXTURES,change_case(lambda p:next(edge for edge in p["ets"]["links"]
              if edge["to"].endswith("VFY-471") and edge["type"]=="L27").update(type="L08")),
               "PIANO_L08_O_ESITO_INDEBITO",(0,1))
        reject("M17",FIXTURES,change_case(lambda p:node(p,"GR-401-P04").update(result="FAIL")),
               "AGGREGATO_DIVERGENTE")
        reject("M18",FIXTURES,change_case(lambda p:node(p,"GR-301").update(result="PASS"),"B"),
               "STORICO_G003_B_ALTERATO")
        reject("M19",load(FIXTURES)["A"]["files"]["plan"],
               replace("Vertical slice di consultazione verificata","Esito differente"),"PLAN_E_FIXTURE_DIVERGENTI")
        reject("M20",FIXTURES,change_case(lambda p:p["handoff"].update(received=False)),
               "HANDOFF_NON_RISOLTO")
        reject("M21",FIXTURES,change_case(lambda p:node(p,"EV-407").update(objects=[p["versions"]["trd"]])),
               "PROVA_FUORI_VERSIONE")
    return tests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--negative",action="store_true")
    mode.add_argument("--regressions",action="store_true")
    mode.add_argument("--check-fixtures",action="store_true")
    mode.add_argument("--capture-scenarios",action="store_true")
    parser.add_argument("--json",action="store_true")
    args = parser.parse_args()
    try:
        manifest = load(MANIFEST)
        if args.negative:
            output = {"mutations":negative_checks(manifest)}
        elif args.regressions:
            ids = DEV["identities"](manifest["registry"],manifest)
            adoptions = DEV["development_adoptions"](manifest)
            output = wp012_regressions(manifest) | {"identity_count":ids,"development_adoptions":adoptions}
        else:
            DEV["identities"](manifest["registry"],manifest)
            DEV["development_adoptions"](manifest)
            checks = protocol_checks()
            fixtures = load(FIXTURES)
            require(set(fixtures) == {"A","B"}, "ESEMPI_INCOMPLETI")
            examples = {}
            for key,case in fixtures.items():
                plan_model(case)
                obs022(case)
                handoff(case)
                conclusion = close(case,checks)
                compare_example(case)
                ag,outcome,states = evidence_and_gate(case,checks)
                examples[key] = {"AG":ag,"GR":outcome,"conclusion":conclusion,
                                 "contributions":dict(Counter(states.values()))}
            if args.check_fixtures:
                print("PASS P04/G-004 · struttura, due dossier, prove e modelli")
                return 0
            recorded = scenarios(fixtures,checks)
            if args.capture_scenarios:
                print(json.dumps(recorded,ensure_ascii=True,indent=2))
                return 0
            require(recorded == load(OBSERVED), "REGISTRO_SCENARI_DIVERGENTE")
            output = {"protocol_sections":12,"gate_checks":len(checks),"examples":examples,"scenarios":recorded}
        print(json.dumps(output,ensure_ascii=True,sort_keys=True,indent=None if args.json else 2))
        return 0
    except (OSError,ValueError,TypeError,KeyError,StopIteration,AssertionError,subprocess.SubprocessError) as error:
        print(f"FAIL WP-013: {error}",file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
