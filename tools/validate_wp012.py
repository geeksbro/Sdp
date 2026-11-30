"""Read-only validation of the P03 candidate and its illustrative architecture dossiers."""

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
HISTORY = module("tools/validate_wp011.py")
indexed, graph, connected, lifecycle = (HISTORY[name] for name in ("indexed","graph","connected","lifecycle"))
PROTOCOL = "protocols/P03-technical-architecture.md"
GATE = "protocols/p03/G003-ARCHITECTURE-REVIEW.md"
MAP = "protocols/p03/INTEGRAZIONE.md"
FIXTURES = "artifacts/architecture/examples/FIXTURES.json"
MANIFEST = "development/MANIFEST-WP-012.json"
OBSERVED = "reports/evidence/WP-012-ESITI.json"


def protocol_checks():
    text = read(PROTOCOL)
    headings = re.findall(r"^## .+$",text,re.M)
    require(len(headings) == 12 and headings == re.findall(r"^## .+$",read("protocols/PROTOCOL-TEMPLATE.md"),re.M)
            and text.startswith("# P03 — Technical Architecture\n") and "{{" not in text, "SEZIONI_PS")
    meta = text.split(headings[1],1)[0]
    for label in ("ID e titolo","Edizione, revisione e stato","Titolare e assegnazione",
                  "Standard applicato","Fonti normative","Decisione e attivazione (C)"):
        require(re.search(rf"^\| {re.escape(label)} \| [^|\n]+ \|$",meta,re.M), "METADATI_PS " + label)
    require(all(v in meta for v in ("0.1.0","WP-012/P03-R1","Per revisione","DEC-071","WP-003-R1")),
            "REVISIONE_PS")
    clauses = re.findall(r"^### (P03\.\d+) — .+$",text,re.M)
    require(clauses == [f"P03.{i}" for i in range(1,9)], "CLAUSOLE_P03")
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
    require([row[0] for row in checks] == [f"CHK-{i:02}" for i in range(1,23)], "INSIEME_CHK")
    require(all(len(row) == 8 and all(row) and row[1] in common
                and row[2] in {"CA-01","CA-02","CA-03","CA-04","CA-06"} for row in checks), "CHK_CA_CAT")
    for candidate,source in ((GATE,"quality/DEFINITION-TEMPLATE.md"),
                             ("protocols/p03/TEMPLATE-GR.md","quality/EXECUTION-TEMPLATE.md")):
        require(re.findall(r"^## .+$",read(candidate),re.M) == re.findall(r"^## .+$",read(source),re.M),
                "SEZIONI_QG")
    standard = table("lifecycle/TRANSIZIONI.md",r"T[EI]\d{2}")
    local = table(MAP,r"T[EI]\d{2}")
    require([row[:3] + row[4:6] for row in standard] == [row[:5] for row in local]
            and all(len(row) == 6 and all(row) for row in local), "PROIEZIONE_LIFECYCLE")
    require([row[0] for row in table(MAP,r"P03\.\d+")] == clauses, "MATRICE_NORMATIVA")
    return checks


def item(case, field, key):
    return next(row for row in case[field] if row[0] == key)


def node(case, key):
    return case["ets"]["nodes"][f"{case['ns']}::{key}"]


def dependencies(components):
    visited = set()

    def walk(key, trail):
        require(key in components, "DIPENDENZA_INESISTENTE " + key)
        require(key not in trail, "DIPENDENZA_CICLICA " + key)
        if key in visited:
            return
        for other in components[key][-1]:
            walk(other, trail | {key})
        visited.add(key)

    for name in components:
        walk(name,set())


def architecture(case):
    components = indexed(case["components"],"CMP")
    responsibilities = set()
    for key,(purpose,reason,boundary,_) in components.items():
        require(purpose and reason and boundary, "COMPONENTE_SENZA_MOTIVO " + key)
        require(purpose.casefold() not in responsibilities, "RESPONSABILITA_DUPLICATA " + key)
        responsibilities.add(purpose.casefold())
    require(case["profile"] in {"semplice","medio","complesso"} and case["scope"], "PROFILO_ARCHITETTURA")
    dependencies(components)
    contracts = indexed(case["contracts"],"CTR")
    used = set()
    for key,(kind,caller,provider,before,event,condition,effect,after,error,access,data,tags) in contracts.items():
        require(kind in {"interno","esterno","osservabile"} and caller in components and provider in components
                and caller != provider and all((before,event,condition,effect,after,error,access,data,tags)),
                "CONTRATTO_INCOMPLETO " + key)
        used.update((caller,provider))
    consumed = used | {dep for component in components.values() for dep in component[-1]}
    require(consumed == components.keys(), "COMPONENTE_NON_RISOLTO")
    req = indexed(case["req"],"REQ")
    for name,(ca,observable,contract_ids,commitment) in req.items():
        require(ca and observable and commitment and contract_ids and set(contract_ids.split(", ")) <= contracts.keys(),
                "REQUISITO_SENZA_RESPONSABILITA " + name)
    require(set(row[0] for row in case["quality"]) <= req.keys()
            and all(row[1] in contracts and row[2] and row[3] for row in case["quality"]), "QUALITA_NON_RISOLTA")
    performance = [row for row in case["quality"] if row[0] == case["policies"]["performance"]]
    require(len(performance) == 1 and "performance" in contracts[performance[0][1]][-1],
            "PRESTAZIONE_SENZA_COPERTURA")
    for key,(problem,options,criteria,choice,risk,status) in indexed(case["tech"],"DEC").items():
        require(problem and options and criteria and choice and risk, "TECNOLOGIA_ARBITRARIA " + key)
        require(status in {"HYPOTHESIZED","DOCUMENTED","DEMONSTRATED","INDETERMINATE","INCOMPATIBLE"},
                "STATO_FATTIBILITA")
        if status == "DEMONSTRATED":
            proofs = [item for item in case["ets"]["nodes"].values() if item["kind"] == "VERIFICATION"
                      and item["status"] == "EXECUTED" and item["type"] in {"POC","BENCHMARK"}]
            require(proofs, "FATTIBILITA_NON_DIMOSTRATA")
    return components,contracts


def data_architecture(case, components, contracts):
    stores = indexed(case["stores"],"STORE")
    for location,(medium,kind,boundary,owner,retention,recovery) in stores.items():
        require(medium and kind in {"authority","derived"} and boundary and owner in components
                and retention and recovery, "PERSISTENZA_NON_ATTRIBUITA " + location)
    if case["policies"]["offline"]:
        require(not case["operation"]["sync"] and case["operation"]["localOnly"]
                and all(store[2] == "device" for store in stores.values()),
                "PERSISTENZA_INCOMPATIBILE_CON_PRD")

    entities = indexed(case["entities"],"ENT")
    fields = {}
    for key,(meaning,origin,owner,identity,location,attrs) in entities.items():
        require(meaning and origin and owner in components and location in stores, "ENTITA_SENZA_TITOLARE " + key)
        attributes = indexed(attrs,"ATTR")
        require(identity in attributes and attributes[identity][2] == "required", "IDENTITA_ENTITA " + key)
        for attribute,(kind,meaning,supply,classification,source) in attributes.items():
            require(kind and meaning and source and supply in {"required","nullable","unknown"},
                    "ATTRIBUTO_AMBIGUO " + key + "." + attribute)
            require(classification in {"internal","private","restricted","public"},
                    "DATO_NON_CLASSIFICATO " + key + "." + attribute)
            fields[key + "." + attribute] = classification
    for name,(origin,target,forward,backward,description) in indexed(case["relations"],"REL").items():
        require(origin in entities and target in entities and description, "RELAZIONE_INCOERENTE " + name)
        for cardinality in (forward,backward):
            match = re.fullmatch(r"(\d+)\.\.(\d+|\*)", cardinality)
            require(match, "CARDINALITA_NON_DEFINITA " + name)
            require(match[2] == "*" or int(match[1]) <= int(match[2]), "CARDINALITA_INCOERENTE " + name)
    require(set(case["requiredFields"]) <= fields.keys()
            and all(set(ctr[-2]) <= fields.keys() for ctr in contracts.values()), "DATO_FLOW_ASSENTE")
    for key,(entity,attrs,rule,owner,ctr,method) in indexed(case["invariants"],"INV").items():
        require(entity in entities and attrs and all(entity + "." + name in fields for name in attrs) and rule,
                "INVARIANTE_SENZA_CAMPI " + key)
        require(owner in components and ctr in contracts and owner in contracts[ctr][1:3]
                and owner != "CMP-UI" and method, "INVARIANTE_SENZA_RESPONSABILE " + key)

    operation = case["operation"]
    require(operation["commit"] == "atomic", "INTEGRITA_NON_PRESERVATA")
    require(operation["partialRule"] == "last-complete" and operation["conflictRule"] == "reject-and-reload",
            "PERDITA_O_CONFLITTO_NON_GESTITO")
    require(operation["secrets"] in {"NONE","PROTECTED_REFERENCE"}, "SEGRETO_IN_CONFIGURAZIONE_NON_PROTETTA")
    for key,(actor,kind,rule,state) in indexed(case["security"],"SEC").items():
        require(actor and kind and rule and state == "PROGETTATA", "MITIGAZIONE_SENZA_PROVA " + key)
        if actor == "revisore":
            require("ENT-RICHIESTA.address" not in contracts["CTR-AUDIT"][-2], "AUTORIZZAZIONE_INCOMPATIBILE")
    for key,(before,after,compatibility,transformation,recovery,status) in indexed(case["migrations"],"MIG").items():
        require(before != after and before and after and compatibility == "compatibile",
                "MIGRAZIONE_INCOMPATIBILE " + key)
        require(transformation and recovery, "PERDITA_DATI_NON_GESTITA " + key)
        require(status == "PLANNED", "MIGRAZIONE_SENZA_PROVA " + key)
    return fields


def design_status(case):
    data_architecture(case,*architecture(case))
    return "COPPIA_STRUTTURA_VALIDA"


def eligible(case, role):
    roles = case["roles"]
    if role == "reviewer":
        return roles["reviewer"] not in roles["authors"]
    return roles["approver"] in roles["humans"] and roles["approver"] not in roles["authors"]


@lru_cache(maxsize=1)
def approved_inputs():
    source = HISTORY["load"](HISTORY["FIXTURES"])
    checks = HISTORY["validate_protocol"]()
    for project in source.values():
        HISTORY["close"](project,checks)
    return source


def check_upstream(case):
    old = approved_inputs()[case["key"]]
    versions, upstream = case["versions"], case["upstream"]
    nodes, edges = graph(case)
    require(versions["vision"] == old["versions"]["vision"] and versions["prd"] == old["versions"]["prd"]
            and upstream["prd"] == old["prdAct"], "BASE_PRD_STORICA_NON_RISOLTA")
    require({(row[0],row[1]) for row in case["req"]} == {(row[0],row[1]) for row in old["sources"]},
            "REQUISITI_VIGENTI_DIVERGENTI")
    experience = {versions["flow"],versions["ds"]}
    require(connected(edges,upstream["prd"],"L22") == {versions["prd"]}
            and connected(edges,upstream["experience"],"L22") == experience
            and nodes[upstream["prd"]]["human"] and nodes[upstream["experience"]]["human"],
            "ADOZIONE_VERSIONE_NON_RISOLTA")
    if case["key"] == "A":
        ref = upstream["experience"]
        require(experience == {old["versions"]["flow"],old["versions"]["ds"]}
                and ref in old["ets"]["nodes"] and connected(old["ets"]["links"],ref,"L22") == experience,
                "COPPIA_WP011_A_NON_RISOLTA")
        return
    dossier = upstream["revision"]
    historical = {old["versions"]["flow"],old["versions"]["ds"]}
    failed = nodes[dossier["fail"]]
    require(old["gr"] == dossier["fail"] and failed["historical"]
            and old["gate"] == failed["result"] == "FAIL" and set(failed["version"]) == historical
            and historical.isdisjoint(experience), "STORICO_G002_B_ALTERATO")
    require(nodes[dossier["good"]]["result"] == "PASS"
            and set(nodes[dossier["good"]]["version"]) == experience
            and set(nodes[dossier["change"]]["before"]) == historical
            and set(nodes[dossier["change"]]["after"]) == experience
            and connected(edges,dossier["review"],"L21") == experience
            and nodes[dossier["review"]]["result"] == "REVIEW PASSED", "CORREZIONE_G002_B_NON_RISOLTA")
    approval = nodes[dossier["approval"]]
    require(approval["human"] and approval["simulated"] and approval["approval"] == upstream["experience"]
            and connected(edges,dossier["approval"],"L15",True) == {dossier["snapshot"]}
            and nodes[dossier["review"]]["order"] < nodes[dossier["snapshot"]]["order"] < approval["order"]
            and experience | {dossier["good"],dossier["review"],versions["prd"]}
            <= connected(edges,dossier["snapshot"],"L14",True), "ADOZIONE_G002_B_FUORI_QUADRO")
    text = read(dossier["location"])
    require(len(dossier["observations"]) == 18 and all(f"| CHK-{n:02} | {observation} |" in text
            for n,observation in enumerate(dossier["observations"],1)), "PROVE_NUOVO_G002_B")
    qg = module("quality/checks/validate_model.py")
    require(qg["aggregate"](qg["load_model"]()[0],
                            qg["gate_facts"]("A","V","V",{"SOSTENUTO","ESCLUSO"})) == ("AG07","PASS"),
            "AGGREGAZIONE_G002_B")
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
        "CHIUSURA_G002_B")


def entry(case, operation="P03", preliminary=False):
    versions, title = case["versions"], case["signals"]
    authorised = title["valid"] and title["human"] and title["actor"] == "po" and operation in title["operations"]
    expected = case["baseline"]
    adopted = case["adoption"]
    core = all(adopted[key] and versions[key] == expected[key] for key in ("vision","prd"))
    experiences = all(adopted[key] and versions[key] == expected[key] for key in ("flow","ds"))
    if preliminary:
        require(operation == "studio-P03", "TITOLO_PRELIMINARE_INCOERENTE")
        ready = core and bool(title.get("preliminary_limits"))
    else:
        ready = core and experiences
        if ready:
            check_upstream(case)
    return lifecycle("TE01","RA","E0",AUT=authorised,LIB=True,AVV=ready)


def delivery(case, preliminary=False):
    title = case["signals"]
    return lifecycle("TE02","RA","E1",AUT=title["valid"],LIB=True,
                     ESE=not preliminary and "P03" in title["operations"])


def evidence_and_gate(case, checks, compare=True):
    nodes,edges = graph(case)
    versions = case["versions"]
    prd,flow,ds,trd,data = (versions[key] for key in ("prd","flow","ds","trd","data"))
    subjects = {trd,data}
    require(connected(edges,trd,"L27",True) == {prd,flow,ds}
            and connected(edges,data,"L27",True) == {prd,flow,trd}, "DIPENDENZA_BASELINE_DIVERGENTE")
    criteria = {row[1] for row in case["req"]}
    plans = {}
    for plan,kind,ca,method,evidence in case["plans"]:
        key = f"{case['ns']}::{plan}"
        actual = nodes[key]
        require(key not in plans and kind in {"POC","BENCHMARK","SOFTWARE","MIGRATION"}
                and actual["type"] == kind and ca in criteria and method and evidence
                and actual["method"] == method and actual["expectedEvidence"] == evidence,
                "PIANO_NON_RISOLTO")
        require(actual["status"] == "PLANNED" and not ({"objects","observed","result","order","execution"} & actual.keys())
                and not any(connected(edges,key,rel) for rel in ("L09","L11"))
                and not connected(edges,key,"L08",True)
                and connected(edges,key,"L27",True) == {prd,trd,data}, "PIANO_L08_O_ESITO_INDEBITO")
        require(connected(edges,key,"L07",True) == {f"{case['ns']}::{ca}"}, "CRITERIO_PIANO_NON_RISOLTO")
        plans[key] = ca
    require(set(plans.values()) == criteria and plans.keys() == {
        key for key,item in nodes.items() if item["kind"] == "VERIFICATION" and item["type"] != "DOCUMENT"
    }, "PIANI_NON_COPERTI")
    for adr,*_ in case["tech"]:
        key = f"{case['ns']}::{adr}"
        decision = nodes[key]
        base = connected(edges,key,"L15",True)
        require(len(base) == 1 and decision["actor"] == "ie" and decision["status"],
                "DECISIONE_SENZA_FONDAMENTO")
        snapshot = next(iter(base))
        require({prd,flow,ds,case["signals"]["title"]} <= connected(edges,snapshot,"L14",True)
                and nodes[snapshot]["order"] < decision["order"], "DECISIONE_SENZA_FONDAMENTO")
    delta = case["delta"]
    change = nodes[delta["ref"]]
    affected = connected(edges,delta["ref"],"L17")
    require(change["proposal"] and affected == set(delta["targets"])
            and subjects <= affected and affected & plans.keys(), "DELTA_IMPATTO_NON_RISOLTO")
    require((prd in affected) == (change["authority"] == "PRD"), "AUTORITA_DELTA_NON_RISOLTA")

    docs = {key:item for key,item in nodes.items() if item["kind"] == "VERIFICATION" and item["type"] == "DOCUMENT"}
    by_check = {item["check"]:key for key,item in docs.items()}
    require(len(by_check) == len(docs) and set(by_check) == {row[0] for row in checks}, "CONTROLLI_GR_INCOMPLETI")
    qg = module("quality/checks/validate_model.py")
    contributions, current = {}, set()
    for chk,_,criterion,condition,method,*_ in checks:
        key = by_check[chk]
        actual = nodes[key]
        n = int(chk[-2:])
        expected = {trd} if n <= 11 or n == 17 else {data} if 12 <= n <= 16 else subjects
        require(actual["method"] == method and set(actual["objects"]) == expected
                and connected(edges,key,"L08",True) == expected
                and connected(edges,key,"L07",True) == {f"{case['ns']}::CA-P03-{criterion[3:]}@WP-012/P03-R1"},
                "VERIFICA_DOCUMENTALE_NON_RISOLTA " + chk)
        records, proofs = connected(edges,key,"L11"), connected(edges,key,"L09")
        if str(n) in case["inactive"]:
            require(condition != "Tutti" and actual["status"] == "EXCLUDED"
                    and actual["condition"] == case["inactive"][str(n)] and not records and not proofs,
                    "ESCLUSIONE_CHECK_NON_RISOLTA")
            contributions[chk] = "ESCLUSO"
            continue
        require(actual["status"] == "EXECUTED" and len(records) == len(proofs) == 1,
                "PROVA_DOCUMENTALE_MANCANTE")
        ref,proof = next(iter(records)),next(iter(proofs))
        result,ev = nodes[ref],nodes[proof]
        require(set(result["objects"]) == set(ev["objects"]) == expected and result["check"] == chk
                and ev["observation"] and ev["type"] == "DOCUMENT"
                and connected(edges,ref,"L10",True) == {proof}, "PROVA_FUORI_VERSIONE")
        contributions[chk] = qg["contribution"](
            (chk,criterion,"A","V",result["outcome"],result["validity"],result["proof"],"CURRENT","—",""),{})
        current.add(ref)
    gate_id = case["gr"]
    gate = nodes[gate_id]
    require(gate["gate"] == "SDP::G-003@WP-012/P03-R1" and set(gate["version"]) == subjects
            and current == connected(edges,gate_id,"L13",True), "GR_VERSIONE_O_CONTRIBUTI")
    ag,result = qg["aggregate"](qg["load_model"]()[0],
                                qg["gate_facts"]("A","V","V",set(contributions.values())))
    if compare:
        require(gate["result"] == result, "AGGREGATO_DIVERGENTE")
        violation = case["policies"]["idempotentAtExternal"] and case["operation"]["repeatKey"] != "same-request"
        require(bool(violation) == case["operation"]["knownFailure"]
                and bool(violation) == all(contributions[k] == "NEGATIVO"
                                           for k in ("CHK-03","CHK-07","CHK-13","CHK-17")),
                "CONFLITTO_NON_RICONDUCIBILE")
    return ag,result,contributions


def close(case, checks):
    nodes,edges = graph(case)
    pair = {case["versions"]["trd"],case["versions"]["data"]}
    decision = nodes[case["conclusion"]]
    require(decision["simulated"] and decision["human"] and decision["actor"] == "po", "ATTO_NON_IDONEO")
    decision_base = connected(edges,case["conclusion"],"L15",True)
    require(len(decision_base) == 1, "SNAPSHOT_ASSENTE")
    snap = next(iter(decision_base))
    assumptions = connected(edges,snap,"L14",True)
    require(pair | {case["gr"],case["versions"]["prd"],case["upstream"]["experience"]} <= assumptions
            and set(nodes[snap]["version"]) == pair
            and all(nodes[ref].get("order",0) < nodes[snap]["order"] for ref in assumptions)
            and nodes[snap]["order"] < decision["order"], "SNAPSHOT_NON_ANTERIORE")
    require(lifecycle("TE00","AV","NEW",REG=True) == "A TE00 E0" and entry(case) == "A TE01 E1"
            and delivery(case) == "A TE02 E2", "INGRESSO_NON_RISOLTO_P03")
    result = evidence_and_gate(case,checks)[1]
    if result == "PASS":
        peer_review = {ref for ref,node in nodes.items()
                       if node["kind"] == "REVIEW" and node.get("actor") == case["roles"]["reviewer"]
                       and node["result"] == "REVIEW PASSED" and ref in assumptions
                       and connected(edges,ref,"L21") == pair}
        approvals = {ref for ref,node in nodes.items() if node["kind"] == "APPROVAL" and node.get("human")
                     and node.get("actor") == case["roles"]["approver"] and node.get("decision") == case["conclusion"]
                     and connected(edges,ref,"L22") == pair}
        require(decision["effect"] == "APPROVAZIONE" and peer_review and approvals
                and eligible(case,"reviewer") and eligible(case,"approver"), "ATTI_P03_NON_RISOLTI")
        guards = {"AUT":True,"LIB":True,"PRO":True}
        require([
            lifecycle("TE03","RA","E2",**guards,REV=True),
            lifecycle("TE07","RA","E3",**guards,REV=True,RIV=True,APR=True),
            lifecycle("TE09","AP","E4",**guards,RIV=True,APR=True,FAV=True),
            lifecycle("TE12","RA","E5",**guards,RIV=True,APP=True,POS=True),
        ] == ["A TE03 E3","A TE07 E4","A TE09 E5","A TE12 E6"], "CHIUSURA_POSITIVA_P03")
        return "E6_POSITIVO_CON_PROVE_FUTURE"
    causes = [ref for ref in assumptions if nodes[ref]["kind"] == "IMPEDIMENT" and connected(edges,ref,"L24",True)]
    require(result == "FAIL" and causes and decision["effect"] == "ANNULLAMENTO", "CAUSA_O_ANNULLAMENTO_ASSENTE")
    require([
        lifecycle("TI01","RI","NEW",REG=True,IMP=True),
        lifecycle("TE03","RA","E2",AUT=True,LIB=False,PRO=False,REV=True),
        lifecycle("TE14","PO","E2",ANN=True,APER=True),
        lifecycle("TE13","RA","E5",NEG=True),
    ] == ["A TI01 I0","N E2","A TE14 E5","A TE13 E6"], "CHIUSURA_NEGATIVA_P03")
    return "E6_ANNULLATO_DOPO_FAIL"


def compare_example(case):
    trd,data,report = (read(case["files"][key]) for key in ("trd","data","record"))

    def row(record):
        return "| " + " | ".join(", ".join(item) if isinstance(item,list) else item for item in record) + " |"

    for field in ("req","contracts","tech","quality","security","plans"):
        for record in case[field]:
            require(row(record) in trd, "TRD_E_FIXTURE_DIVERGENTI " + record[0])
    for field in ("relations","invariants","stores","migrations"):
        for record in case[field]:
            require(row(record) in data, "DATA_E_FIXTURE_DIVERGENTI " + record[0])
    for ent,*body,attrs in case["entities"]:
        require(row([ent,*body]) in data and all(row([ent,*attr]) in data for attr in attrs),
                "MODELLO_DATI_DIVERGENTE " + ent)
    for n,observation in enumerate(case["obs"],1):
        key = f"{case['ns']}::EV-3{n:02}"
        record = case["ets"]["nodes"].get(key)
        require(f"| CHK-{n:02} | {observation} |" in report
                and (record is None or record["observation"] == observation), "OSSERVAZIONE_DIVERGENTE " + key)


def wp011_regressions(manifest):
    before = load("development/MANIFEST-WP-011.json")["files"]
    preserved = ("artifacts/experience/","protocols/p02/","protocols/P02-",
                 "reports/evidence/WP-011-","reports/REPORT-011-","tools/validate_wp011.py","tools/validate_development.py")
    protected = [name for name in before if name.startswith(preserved)]
    DEV["check_preserved"]("development/MANIFEST-WP-011.json",protected)
    fixtures = approved_inputs()
    checks = HISTORY["validate_protocol"]()
    for case in fixtures.values():
        HISTORY["validate_design"](case,*HISTORY["validate_flow"](case))
        HISTORY["compare_example"](case)
        HISTORY["gate_result"](case,checks)
    observed = HISTORY["scenario_results"](fixtures,checks)
    require(observed == load("reports/evidence/WP-011-ESITI.json"), "REGRESSIONE_WP011")
    return DEV["regressions"](manifest) | {"WP-011":len(observed),"WP-011_files":len(protected)}


def architecture_impact(case, source):
    changed = deepcopy(case)
    before = case["versions"][source]
    changed["versions"][source] = before.rsplit("@",1)[0] + "@3"
    require(case["versions"][source] == before and changed["versions"][source] != before,
            "STORIA_MODIFICATA")
    _,edges = graph(case)
    scope = {before}
    while True:
        targets = {edge["to"] for edge in edges if edge["type"] == "L27" and edge["from"] in scope}
        if targets <= scope:
            break
        scope |= targets
    require(any(target.split("::")[-1].startswith("VFY-36") for target in scope),
            "IMPATTO_PROVE_ASSENTE")
    revision = node(case,"GR-301")["version"]
    require(before in revision and changed["versions"][source] not in revision,
            "RIUSO_EVIDENZA_NON_VALIDATO")
    if source == "trd":
        require(case["versions"]["data"] in scope, "IMPATTO_DATA_NON_RISOLTO")
        return "DATA_E_PROVE_DA_RIVALUTARE"
    consumers = {row[0] for row in case["contracts"] if "ENT-TURNO.note" in row[-2]}
    require({"CTR-EDIT","CTR-RECOVER"} <= consumers, "CONTRATTI_DIPENDENTI_NON_RISOLTI")
    return "PROVE_E_CONTRATTI_DA_RIVALUTARE"


def observed_read(case, previous, current, expected_context):
    """Exercise the contract's documented cases, without executing an application."""
    contracts = architecture(case)[1]
    require("temporal" in contracts["CTR-EMPTY"][-1], "EVENTO_TEMPORALE_NON_RISOLTO")
    require(previous["state"] == "ST-LIST", "VISTA_PRECEDENTE_NON_RISOLTA")
    if current["context"] != expected_context:
        return "MANTIENE_ST_LIST_RISPOSTA_TARDIVA"
    if current["result"] == "empty":
        return "ST_EMPTY_DA_NUOVA_LETTURA"
    if current["result"] == "rest":
        return "RIPOSO_DISTINTO_DAL_VUOTO"
    return "MANTIENE_ST_LIST_ESITO_NON_CONCLUSIVO"


def modeled_write(case, state):
    """Evaluate the documented commit and recovery policy on a finite case."""
    data_architecture(case,*architecture(case))
    require(state in {"valid","partial","reopen","stale"}, "BRANCA_SCRITTURA")
    policy = case["operation"]
    observed = {
        "valid":("commit","atomic","COMMIT_ATOMICO_PIANIFICATO"),
        "partial":("partialRule","last-complete","PARZIALE_CONSERVA_INTERO"),
        "reopen":("partialRule","last-complete","RECUPERO_DA_VERSIONE_INTERA"),
        "stale":("conflictRule","reject-and-reload","CONFLITTO_RIFIUTATO_RILETTURA"),
    }
    key,expected,result = observed[state]
    require(policy[key] == expected, "POLITICA_SCRITTURA_INCOERENTE")
    return result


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
        require(actual == expected, f"S{len(register)+1:02} {name}: atteso {expected}, osservato {actual}")
        register.append({"id":f"S{len(register)+1:02}", "scenario":name, "expected":expected,"observed":actual})

    def gate(p,index):
        return evidence_and_gate(p,checks)[2][index]

    def omit_link(p, edge_type, target):
        p["ets"]["links"] = [edge for edge in p["ets"]["links"]
                            if not (edge["type"] == edge_type and edge["to"].endswith("::" + target))]

    def unknown_decision(p):
        item(p,"tech","DEC-501")[6] = "INDETERMINATE"
        node(p,"DEC-501")["status"] = "INDETERMINATE"
        node(p,"VR-311").update(outcome="INDETERMINATE", validity="UNKNOWN", proof="UNKNOWN")

    def historical_b(p):
        p["adoption"].update(flow=False,ds=False)
        p["versions"].update(flow=p["upstream"]["revision"]["fromFlow"],ds=p["upstream"]["revision"]["fromDs"])
        p["baseline"].update(flow=p["versions"]["flow"],ds=p["versions"]["ds"])

    def preliminary(p):
        p["adoption"].update(flow=False,ds=False)
        p["signals"].update(operations=["studio-P03"],preliminary_limits="Studio opzioni senza consegna ordinaria")

    def profile_conflict(p):
        node(p,"VR-320")["outcome"] = "FAIL"
        node(p,"EV-320")["observation"] = "Scomposizione in più servizi e costi non necessari per il profilo locale."

    def example_read(p,result,context="new"):
        return observed_read(p,{"state":"ST-LIST","context":"old"},
                             {"result":result,"context":context},"new")

    sample("Mandato P03 efficace",a,"A TE01 E1",entry)
    sample("Mandato P03 assente",a,"N E0",entry,lambda p:p["signals"].update(valid=False))
    sample("PRD non adottato",a,"N E0",entry,lambda p:p["adoption"].update(prd=False))
    sample("Flow non adottato, coppia B storica",b,"N E0",entry,historical_b)
    sample("Versione DS incompatibile",a,"N E0",entry,
           lambda p:p["versions"].update(ds=p["versions"]["ds"].rsplit("@",1)[0]+"@1"))
    sample("Requisito privo di responsabilità tecnica",a,"REQUISITO_SENZA_RESPONSABILITA",design_status,
           lambda p:item(p,"req","REQ-001@2").__setitem__(3,""))
    sample("Componente privo di motivazione",a,"COMPONENTE_SENZA_MOTIVO",design_status,
           lambda p:item(p,"components","CMP-UI").__setitem__(2,""))
    sample("Responsabilità duplicate",a,"RESPONSABILITA_DUPLICATA",design_status,
           lambda p:item(p,"components","CMP-DOMAIN").__setitem__(1,item(p,"components","CMP-UI")[1]))
    sample("Contratto completo con prima/evento/dopo",a,"COPPIA_STRUTTURA_VALIDA",design_status)
    sample("Contratto incompleto, rivalutazione assente",a,"CONTRATTO_INCOMPLETO",design_status,
           lambda p:item(p,"contracts","CTR-EDIT").__setitem__(6,""))
    sample("Contratto incompatibile con Flow",b,"NEGATIVO",lambda p:gate(p,"CHK-03"))
    sample("Dipendenza ciclica non gestita",a,"DIPENDENZA_CICLICA",design_status,
           lambda p:item(p,"components","CMP-STORE")[4].append("CMP-UI"))
    sample("Tecnologia motivata su alternative e prova",a,"COPPIA_STRUTTURA_VALIDA",design_status)
    sample("Tecnologia scelta senza alternative",a,"TECNOLOGIA_ARBITRARIA",design_status,
           lambda p:item(p,"tech","DEC-501").__setitem__(2,""))
    sample("Compatibilità determinante indeterminata",a,"DUBBIO",
           lambda p:evidence_and_gate(p,checks,False)[2]["CHK-11"],unknown_decision)
    sample("PoC pianificata con L27 e senza prova",a,"POC_PIANIFICATA",
           lambda p:("POC_PIANIFICATA" if evidence_and_gate(p,checks)[1] == "PASS"
                     and node(p,"VFY-360")["status"] == "PLANNED" else "POC_NON_RISOLTA"))
    sample("PoC dichiarata senza evidenza",a,"PIANO_L08_O_ESITO_INDEBITO",
           lambda p:evidence_and_gate(p,checks),lambda p:node(p,"VFY-360").update(status="EXECUTED"))
    sample("Prestazione senza copertura",a,"PRESTAZIONE_SENZA_COPERTURA",design_status,
           lambda p:p.update(quality=[row for row in p["quality"] if row[0] != "REQ-001@2"]))
    sample("Architettura sproporzionata accertata nella specifica",a,"NEGATIVO",
           lambda p:evidence_and_gate(p,checks,False)[2]["CHK-20"],profile_conflict)
    sample("Entità e identità risolte",a,"COPPIA_STRUTTURA_VALIDA",design_status)
    sample("Identità duplicata nel modello",a,"ID_DUPLICATO",design_status,
           lambda p:p["entities"].append(deepcopy(p["entities"][0])))
    sample("Attributo senza semantica",a,"ATTRIBUTO_AMBIGUO",design_status,
           lambda p:item(p,"entities","ENT-TURNO")[6][1].__setitem__(2,""))
    sample("Relazione incoerente con entità inesistente",a,"RELAZIONE_INCOERENTE",design_status,
           lambda p:item(p,"relations","REL-01").__setitem__(2,"ENT-INESISTENTE"))
    sample("Cardinalità non definita",a,"CARDINALITA_NON_DEFINITA",design_status,
           lambda p:item(p,"relations","REL-01").__setitem__(3,""))
    sample("Invariante assegnata alla sola UI",a,"INVARIANTE_SENZA_RESPONSABILE",design_status,
           lambda p:item(p,"invariants","INV-02").__setitem__(4,"CMP-UI"))
    sample("Dato necessario al Flow mancante",a,"DATO_FLOW_ASSENTE",design_status,
           lambda p:item(p,"entities","ENT-TURNO")[6].pop(4))
    sample("Violazione accertata d’integrità sul ritento",b,"NEGATIVO",lambda p:gate(p,"CHK-13"))
    sample("Aggiornamento atomico pianificato",a,"COMMIT_ATOMICO_PIANIFICATO",lambda p:modeled_write(p,"valid"))
    sample("Scrittura parzialmente completata",a,"PARZIALE_CONSERVA_INTERO",lambda p:modeled_write(p,"partial"))
    sample("Recupero dopo interruzione",a,"RECUPERO_DA_VERSIONE_INTERA",lambda p:modeled_write(p,"reopen"))
    sample("Accesso offline nella specifica",a,"OFFLINE_DICHIARATO",
           lambda p:("OFFLINE_DICHIARATO" if design_status(p)
                     and all("offline" in item(p,"contracts",key)[-1] for key in ("CTR-READ","CTR-EDIT"))
                     else "OFFLINE_NON_RISOLTO"))
    sample("Due aggiornamenti incompatibili",a,"CONFLITTO_RIFIUTATO_RILETTURA",lambda p:modeled_write(p,"stale"))
    sample("Persistenza remota incompatibile con PRD locale",a,"PERSISTENZA_INCOMPATIBILE_CON_PRD",design_status,
           lambda p:item(p,"stores","STORE-LOCAL").__setitem__(3,"external"))
    sample("Migrazione pianificata con custodia",b,"MIGRAZIONE_PIANIFICATA",
           lambda p:("MIGRAZIONE_PIANIFICATA" if design_status(p)
                     and evidence_and_gate(p,checks)[1] == "FAIL"
                     and node(p,"VFY-366")["type"] == "MIGRATION" else "MIGRAZIONE_NON_RISOLTA"))
    sample("Migrazione dichiarata incompatibile",b,"MIGRAZIONE_INCOMPATIBILE",design_status,
           lambda p:item(p,"migrations","MIG-01").__setitem__(3,"incompatibile"))
    sample("Perdita non gestita, rientro di migrazione assente",b,"PERDITA_DATI_NON_GESTITA",design_status,
           lambda p:item(p,"migrations","MIG-01").__setitem__(5,""))
    sample("Dato sensibile senza classificazione",b,"DATO_NON_CLASSIFICATO",design_status,
           lambda p:item(p,"entities","ENT-RICHIESTA")[6][4].__setitem__(4,""))
    sample("Autorizzazione incompatibile, indirizzo in audit",b,"AUTORIZZAZIONE_INCOMPATIBILE",design_status,
           lambda p:item(p,"contracts","CTR-AUDIT")[11].append("ENT-RICHIESTA.address"))
    sample("Segreto in configurazione non protetta",b,"SEGRETO_IN_CONFIGURAZIONE_NON_PROTETTA",design_status,
           lambda p:p["operation"].update(secrets="PLAIN_CONFIGURATION"))
    sample("Mitigazione dichiarata verificata senza prova",b,"MITIGAZIONE_SENZA_PROVA",design_status,
           lambda p:item(p,"security","SEC-01").__setitem__(4,"VERIFICATA"))
    sample("Cambio di contratto e delta TRD",a,"DATA_E_PROVE_DA_RIVALUTARE",lambda p:architecture_impact(p,"trd"))
    sample("Cambio modello dati con coinvolgimento contratti",a,"PROVE_E_CONTRATTI_DA_RIVALUTARE",
           lambda p:architecture_impact(p,"data"))
    sample("Impatto trasversale da PRD a valle",a,"PRD->DATA,DS,FLOW,PLAN,TRD; RIESAME; STORICO_INTEGRO",
           lambda _:module("tools/validate_wp009.py")["clone_change"](
               module("tools/validate_wp009.py")["load_fixtures"]()["A"],"PRD",True))
    sample("Evidenza fuori versione",a,"PROVA_FUORI_VERSIONE",
           lambda p:evidence_and_gate(p,checks),lambda p:node(p,"EV-307").update(objects=[p["versions"]["flow"]]))
    sample("G-003 favorevole",a,"AG07 PASS",lambda p:" ".join(evidence_and_gate(p,checks)[:2]))
    sample("G-003 negativo",b,"AG02 FAIL",lambda p:" ".join(evidence_and_gate(p,checks)[:2]))
    sample("G-003 indeterminato senza difetto accertato",a,"AG04 INDETERMINATE",
           lambda p:" ".join(evidence_and_gate(p,checks,False)[:2]),unknown_decision)
    sample("Reviewer autore, anche con provider diverso",a,"N E3",
           lambda p:lifecycle("TE07","RA","E3",AUT=True,LIB=True,PRO=True,REV=True,RIV=eligible(p,"reviewer"),APR=True),
           lambda p:(p["roles"]["authors"].append("rv"),p["roles"].update(provider="altro")))
    sample("Tentativo P04 senza titolo",a,"N E0",lambda p:entry(p,"P04"))
    sample("Tentativo di implementazione senza titolo",a,"N E0",lambda p:entry(p,"implementation"))
    sample("Studio preliminare autorizzato e consegna negata",a,"A TE01 E1 / N E1",
           lambda p:entry(p,"studio-P03",True) + " / " + delivery(p,True),preliminary)
    sample("Uscita positiva con prove di prodotto, PoC e benchmark futuri",a,
           "E6_POSITIVO_CON_PROVE_FUTURE",lambda p:close(p,checks))
    sample("Annullamento B dopo FAIL e causa registrata",b,
           "E6_ANNULLATO_DOPO_FAIL",lambda p:close(p,checks))
    sample("PO esprime vincoli, IE distinto, RV e AP idonei",a,"A TE07 E4 / A TE09 E5",
           lambda p:lifecycle("TE07","RA","E3",AUT=True,LIB=True,PRO=True,REV=True,
                              RIV=eligible(p,"reviewer"),APR=True) + " / "
           + lifecycle("TE09","AP","E4",AUT=True,LIB=True,PRO=True,RIV=True,APR=True,FAV=eligible(p,"approver")))
    sample("Unico AP umano coinvolto nella redazione",a,"N E4",
           lambda p:lifecycle("TE09","AP","E4",AUT=True,LIB=True,PRO=True,RIV=True,APR=True,FAV=eligible(p,"approver")),
           lambda p:p["roles"]["authors"].append("po"))
    sample("OBS-021, nuova lettura pertinente vuota",a,"ST_EMPTY_DA_NUOVA_LETTURA",lambda p:example_read(p,"empty"))
    sample("OBS-021, risposta vuota precedente e tardiva",a,"MANTIENE_ST_LIST_RISPOSTA_TARDIVA",
           lambda p:example_read(p,"empty","old"))
    sample("OBS-021, riposo esplicito",a,"RIPOSO_DISTINTO_DAL_VUOTO",lambda p:example_read(p,"rest"))
    sample("OBS-021, nuova lettura fallita",a,"MANTIENE_ST_LIST_ESITO_NON_CONCLUSIVO",
           lambda p:example_read(p,"error"))
    sample("ADR senza Decision Snapshot",a,"DECISIONE_SENZA_FONDAMENTO",
           lambda p:evidence_and_gate(p,checks),lambda p:omit_link(p,"L15","DEC-501"))
    sample("Delta d’architettura alla fonte PRD",b,"PROPOSTA_PRD_CON_STORICO_INTEGRO",
           lambda p:("PROPOSTA_PRD_CON_STORICO_INTEGRO" if evidence_and_gate(p,checks)[1] == "FAIL"
                     and node(p,"CHANGE-B-P01")["proposal"] and p["versions"]["prd"] in p["delta"]["targets"]
                     else "PROPOSTA_NON_RISOLTA"))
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

    with TemporaryDirectory(prefix="sdp-wp012-") as directory:
        root = Path(directory).resolve()
        require(root.name.startswith("sdp-wp012-") and root.is_dir(), "COPIA_TEMPORANEA_NON_RISOLTA")

        def inside(relative):
            path = (root / relative).resolve()
            require(path.is_relative_to(root), "PERCORSO_FUORI_COPIA")
            return path

        for relative in sources:
            local = inside(relative)
            local.parent.mkdir(exist_ok=True,parents=True)
            copy2(ROOT / relative,local)
        command = ("tools/validate_wp012.py","--check-fixtures")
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
        reject("M05","protocols/P04-riservato.md",lambda _: "# P04 — Riservato\n","IDENTITA_RISERVATA_OCCUPATA")
        reject("M06","protocols/p03/duplicato.md",lambda _: "# G-003 — Duplicato\n","IDENTITA_DUPLICATA")
        reject("M07",manifest["registry"],replace('"candidate"','"adopted"'),"STATO_IDENTITA_NON_AUTORIZZATO")
        reject("M08",FIXTURES,change_case(lambda p:item(p,"req","REQ-001@2").__setitem__(3,"CTR-NON")),
               "REQUISITO_SENZA_RESPONSABILITA")
        reject("M09",FIXTURES,change_case(lambda p:item(p,"contracts","CTR-EDIT").__setitem__(6,"")),
               "CONTRATTO_INCOMPLETO")
        reject("M10",FIXTURES,change_case(lambda p:item(p,"components","CMP-STORE")[4].append("CMP-UI")),
               "DIPENDENZA_CICLICA")
        reject("M11",FIXTURES,change_case(lambda p:item(p,"entities","ENT-TURNO")[6][1].__setitem__(2,"")),
               "ATTRIBUTO_AMBIGUO")
        reject("M12",FIXTURES,change_case(lambda p:item(p,"relations","REL-01").__setitem__(3,"")),
               "CARDINALITA_NON_DEFINITA")
        reject("M13",FIXTURES,change_case(lambda p:item(p,"invariants","INV-02").__setitem__(4,"CMP-UI")),
               "INVARIANTE_SENZA_RESPONSABILE")
        reject("M14",FIXTURES,change_case(lambda p:item(p,"stores","STORE-LOCAL").__setitem__(3,"external")),
               "PERSISTENZA_INCOMPATIBILE_CON_PRD")
        reject("M15",FIXTURES,change_case(lambda p:item(p,"migrations","MIG-01").__setitem__(5,""),"B"),
               "PERDITA_DATI_NON_GESTITA")
        reject("M16",FIXTURES,change_case(lambda p:p["operation"].update(secrets="PLAIN_CONFIGURATION"),"B"),
               "SEGRETO_IN_CONFIGURAZIONE_NON_PROTETTA")
        reject("M17",FIXTURES,change_case(lambda p:next(edge for edge in p["ets"]["links"]
              if edge["to"].endswith("VFY-360") and edge["type"]=="L27").update(type="L08")),
               "PIANO_L08_O_ESITO_INDEBITO",(0,1))
        reject("M18",FIXTURES,change_case(lambda p:node(p,"GR-301").update(result="FAIL")),
               "AGGREGATO_DIVERGENTE")
        reject("M19",FIXTURES,change_case(lambda p:node(p,"GR-201").update(result="PASS"),"B"),
               "STORICO_G002_B_ALTERATO")
        reject("M20",load(FIXTURES)["A"]["files"]["trd"],
               replace("Commit atomico di orari","Commit parziale di durata"),"TRD_E_FIXTURE_DIVERGENTI")
        reject("M21",FIXTURES,change_case(lambda p:node(p,"EV-307").update(objects=[p["versions"]["flow"]])),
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
            output = wp011_regressions(manifest) | {"identity_count":ids,"development_adoptions":adoptions}
        else:
            DEV["identities"](manifest["registry"],manifest)
            DEV["development_adoptions"](manifest)
            checks = protocol_checks()
            fixtures = load(FIXTURES)
            require(set(fixtures) == {"A","B"}, "ESEMPI_INCOMPLETI")
            examples = {}
            for key,case in fixtures.items():
                design_status(case)
                conclusion = close(case,checks)
                compare_example(case)
                ag,outcome,states = evidence_and_gate(case,checks)
                examples[key] = {"AG":ag,"GR":outcome,"conclusion":conclusion,
                                 "contributions":dict(Counter(states.values()))}
            if args.check_fixtures:
                print("PASS P03/G-003 · struttura, due dossier, prove e modelli")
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
        print(f"FAIL WP-012: {error}",file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
