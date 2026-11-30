"""Read-only checks of the WP-004 Markdown model and abstract scenarios."""

from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations, product
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
MODEL = ROOT / "lifecycle"
EVIDENCE = ROOT / "reports" / "evidence"
PAIRS = (("REV", "NREV"), ("APR", "NAPR"))
VALUES = {"V": True, "F": False, "?": None}


@dataclass(frozen=True)
class Transition:
    id: str
    origins: tuple
    target: str
    event: str
    guards: frozenset
    role: str

    def destination(self, origin):
        return origin if self.target == "=" else self.target


def read(path):
    return path.read_text(encoding="utf-8")


def table(text):
    for line in text.splitlines():
        if line.startswith("| ") and line.endswith(" |"):
            yield [value.strip() for value in line[1:-1].split("|")]


def matched(text, prefix):
    return [row for row in table(text) if re.fullmatch(prefix, row[0])]


def split(value):
    return value.split(",") if value != "—" else []


def reachable(initial, edges):
    found = {initial}
    while True:
        next_set = found | {target for origin, target in edges if origin in found}
        if next_set == found:
            return found
        found = next_set


def model():
    state_doc = read(MODEL / "STATI.md")
    trans_doc = read(MODEL / "TRANSIZIONI.md")
    states = matched(state_doc, r"[MEI]\d+")
    rows = matched(trans_doc, r"T[MEI]\d+")
    assert all(len(row) == 11 and all(row) for row in states)
    assert all(len(row) == 10 and all(row) for row in rows)
    assert len(states) == len({row[0] for row in states})
    assert len(rows) == len({row[0] for row in rows})
    guard_names = {
        row[0] for row in table(trans_doc)
        if len(row) == 2 and row[0].isupper() and row[0] != "ID"
    }
    roles = {row[0] for row in table(state_doc) if len(row) == 2 and row[0].isupper()}
    names = {row[0] for row in states}
    catalog = []
    neighbors = defaultdict(set)
    events = defaultdict(list)
    edges = []
    for ident, origins, target, event, guards, role, _, _, denied, refs in rows:
        item = Transition(ident, tuple(split(origins)), target, event, frozenset(split(guards)), role)
        assert role in roles and item.guards and item.guards <= guard_names, item
        assert denied.startswith("N.") and re.search(r"(MP|PS)-\d+", refs), item
        catalog.append(item)
        family = ident[1]
        for origin in item.origins:
            dest = item.destination(origin)
            assert origin == "NEW" or origin in names and origin[0] == family, item
            assert dest in names and dest[0] == family, item
            edges.append((family, origin, dest, ident))
            neighbors[origin].add(dest)
            events[(family, origin, event)].append(item)

    assert len(edges) == len(set(edges))
    assert set().union(*(t.guards for t in catalog)) == guard_names
    for state, _, _, _, _, _, _, _, _, projected, terminal in states:
        assert neighbors[state] == set(split(projected)), state
        assert terminal in {"Sì", "No"} and (terminal == "Sì") == (not neighbors[state]), state
    for kind in "MEI":
        subgraph = [(src, dst) for family, src, dst, _ in edges if family == kind]
        group = {state for state in names if state.startswith(kind)}
        assert reachable("NEW", subgraph) == group | {"NEW"}, kind
        terminals = {state for state in group if not neighbors[state]}
        assert terminals and all(reachable(s, subgraph) & terminals for s in group), kind

    for key, alternatives in events.items():
        for a, b in combinations(alternatives, 2):
            assert any({x, y} in [{l, r} for l, r in PAIRS]
                       for x in a.guards for y in b.guards), (key, a, b)
        if len(alternatives) > 1:
            for rev, apr in product((True, False, None), repeat=2):
                facts = {"REV": rev, "APR": apr, "AUT": True, "LIB": True,
                         "PRO": True, "RIV": True}
                decisions = [eligible(t, "RA", facts) for t in alternatives]
                assert decisions.count(True) <= 1, (key, facts)
    return states, catalog, edges, guard_names, roles, events


def projections(edges):
    matrices = re.split(r"^## (Mandato|Esecuzione|Impedimento)\n", read(MODEL / "MATRICE-TRANSIZIONI.md"), flags=re.M)
    projected = []
    assert matrices[1::2] == ["Mandato", "Esecuzione", "Impedimento"]
    for name, portion in zip(matrices[1::2], matrices[2::2]):
        family = name[0]
        rows = list(table(portion))
        columns = rows[0][1:]
        assert rows[0][0] == "Origine" and rows[1] == ["---"] * len(rows[0])
        assert len(set(columns)) == len(columns)
        assert [row[0] for row in rows[2:]] == ["NEW", *columns]
        for src, *cells in rows[2:]:
            assert len(cells) == len(columns)
            for dst, cell in zip(columns, cells):
                projected.extend((family, src, dst, ident) for ident in split(cell))
    assert sorted(projected) == sorted(edges), "Matrice diversa dal catalogo"

    diagrams = re.findall(r"^~~~mermaid\n(.*?)^~~~", read(MODEL / "DIAGRAMMI.md").replace(chr(96)*3, "~~~"), re.M | re.S)
    assert len(diagrams) == 3
    drawn = []
    for family, diagram in zip("MEI", diagrams):
        nodes = set(re.findall(r'^\s+(NEW|[MEI]\d+)\["[^"]+"\]$', diagram, re.M))
        assert nodes == {s for k, a, b, _ in edges if k == family for s in (a, b)}
        for line in diagram.splitlines():
            if "-->" in line:
                match = re.fullmatch(r"\s+(NEW|[MEI]\d+) -->\|([^|]+)\| ([MEI]\d+)", line)
                assert match, line
                src, ids, dst = match.groups()
                drawn.extend((family, src, dst, ident) for ident in split(ids))
    assert sorted(drawn) == sorted(edges), "Diagrammi diversi dal catalogo"


def normative_refs():
    master = read(ROOT / "MASTER-PROTOCOL.md")
    ps = read(ROOT / "protocols" / "PROTOCOL-STANDARD.md")
    source_ids = set(re.findall(r"^## (MP-\d{2}) ", master, re.M))
    source_ids.update(re.findall(r"^\*\*(MP-\d{2}\.\d+) —", master, re.M))
    source_ids.update(re.findall(r"^## (PS-\d{2}) —", ps, re.M))
    for path in [*MODEL.glob("*.md"), EVIDENCE / "WP-004-SCENARI.md"]:
        refs = set(re.findall(r"\b(?:MP|PS)-\d{2}(?:\.\d+)?\b", read(path)))
        assert refs <= source_ids, (path, refs - source_ids)


def invariants(catalog):
    all_ids = {t.id: t for t in catalog}
    declared = matched(read(MODEL / "INVARIANTI.md"), r"INV\d{2}")
    assert [row[0] for row in declared] == [f"INV{i:02}" for i in range(1, 14)]
    assert all(len(row) == 4 and re.match(r"MP-\d", row[-1]) for row in declared)
    assert {(t.id, t.role) for t in catalog if t.target == "M1"} == {("TM01","PO"), ("TM03","PO")}
    assert {t.id for t in catalog if "M0" in t.origins and t.target == "M1"} == {"TM01"}
    for t in catalog:
        if t.target in {"E2", "E3", "E4"} and t.target not in t.origins:
            assert {"AUT", "LIB"} <= t.guards, t
        if t.target == "E1":
            assert "AUT" in t.guards and ("LIB" in t.guards or "COR" in t.guards), t
        if t.target in {"E3", "E4"} and t.target not in t.origins:
            assert "PRO" in t.guards, t
    assert all_ids["TE09"].role == "AP"
    assert {"AUT", "LIB", "PRO", "RIV", "APR", "FAV"} <= all_ids["TE09"].guards
    assert {t.id for t in catalog if t.target == "E6"} == {"TE12", "TE13"}
    assert {"AUT", "LIB", "PRO", "RIV", "APP", "POS"} <= all_ids["TE12"].guards
    assert "NEG" in all_ids["TE13"].guards and "POS" not in all_ids["TE13"].guards
    assert {"COL", "APER"} <= all_ids["TE16"].guards and all_ids["TE16"].target == "="
    assert {"AUT", "RIP", "APER"} <= all_ids["TE17"].guards and all_ids["TE17"].target == "="
    assert all_ids["TI03"].role == "RA" and "ECC" in all_ids["TI03"].guards
    assert all_ids["TI02"].role == "RA" and "ORD" in all_ids["TI02"].guards
    assert all(t.target.startswith(t.id[1]) or t.target == "=" for t in catalog)
    execs = [t for t in catalog if t.id.startswith("TE")]

    def effect(start, false_guards):
        filtered = [t for t in execs if not t.guards & false_guards]
        seen = reachable(start, [(s, t.destination(s)) for t in filtered for s in t.origins])
        return {t.id for t in filtered if any(s in seen for s in t.origins)}

    assert not (effect("E0", {"AUT","COL"}) & {"TE01","TE02","TE03","TE04","TE09","TE12","TE15","TE17"})
    assert not (effect("E2", {"PRO"}) & {"TE03","TE04","TE05","TE07","TE08","TE09","TE12"})
    assert not (effect("E2", {"NREV","RIV"}) & {"TE04","TE05","TE07","TE08","TE09","TE12"})
    assert not (effect("E2", {"LIB","RIP"}) & {"TE03","TE04","TE05","TE09","TE12","TE17"})


def guard_value(guard, facts):
    if guard in facts:
        return facts[guard]
    for pos, neg in PAIRS:
        if guard == pos and facts.get(neg) is not None:
            return not facts[neg]
        if guard == neg and facts.get(pos) is not None:
            return not facts[pos]
    return None


def eligible(item, actor, facts):
    conditions = [guard_value(guard, facts) for guard in item.guards]
    conditions.append(facts.get("BASE", True))
    if actor != item.role or False in conditions:
        return False
    return None if None in conditions else True


def decide(options, actor, facts, current):
    if not options or all(t.role != actor for t in options):
        return f"N {current}"
    consulted = set().union(*(t.guards for t in options))
    for pos, neg in PAIRS:
        if {pos, neg} & consulted and facts.get(pos) is not None and facts.get(pos) == facts.get(neg):
            return f"W {current}"
    results = [(eligible(t, actor, facts), t) for t in options]
    allowed = [item for outcome, item in results if outcome is True]
    if len(allowed) == 1 and all(o is not None for o, _ in results):
        item = allowed[0]
        return f"A {item.id} {item.destination(current)}"
    if len(allowed) > 1 or any(outcome is None for outcome, _ in results):
        return f"W {current}"
    return f"N {current}"


def run_scenarios(events, names, known_guards, roles, catalog):
    source = read(EVIDENCE / "WP-004-SCENARI.md")
    scenarios = re.split(r"^## (S\d{2}) — [^\n]+\n", source, flags=re.M)
    assert scenarios[1::2] == [f"S{i:02}" for i in range(1,31)]
    seen = set()
    entered = set()
    totals = {"A":0, "N":0, "W":0}
    summary = []
    for case, text in zip(scenarios[1::2], scenarios[2::2]):
        init = re.search(r"^\*\*Stato iniziale\*\* (.+)$", text, re.M).group(1)
        instances = dict(item.split(":") for item in init.split(","))
        assert set(instances.values()) <= set(names) | {"NEW"}
        observed = []
        headers, divider, *steps = table(text)
        assert headers == ["Istanza", "Evento", "Attore", "V", "F", "?", "Atteso"]
        assert divider == ["---"] * len(headers) and steps
        for instance, event_request, actor, yes, no, unknown, expected in steps:
            assert instance in instances and actor in roles
            current = instances[instance]
            event, explicit, target_id = event_request.partition("@")
            options = [item for (kind, s, name), matches in events.items()
                       if s == current and name == event and (s == "NEW" or s[0] == kind)
                       for item in matches if not explicit or item.id == target_id]
            facts = {}
            for mark, keywords in zip(VALUES, (yes, no, unknown)):
                for word in split(keywords):
                    assert word not in facts and word in known_guards | {"BASE"}, (case, word)
                    facts[word] = VALUES[mark]
            result = decide(options, actor, facts, current)
            assert result == expected, (case, instance, event, result, expected)
            tokens = result.split()
            totals[tokens[0]] += 1
            if tokens[0] == "A":
                seen.add(tokens[1])
                entered.add(tokens[2])
            instances[instance] = tokens[-1]
            observed.append(f"{instance} {result}")
        summary.append((case, ", ".join(observed)))
    assert seen == {t.id for t in catalog}, "Passaggi mai ammessi nello scenario"
    assert entered == set(names), "Stati senza ingresso osservato"
    report = EVIDENCE / "WP-004-RISCONTRI.md"
    if report.is_file():
        recorded = matched(read(report), r"S\d{2}")
        assert recorded == [list(row) for row in summary], "Riscontri registrati diversi"
    return summary, totals


def main():
    states, catalog, edges, guards, roles, events = model()
    projections(edges)
    normative_refs()
    invariants(catalog)
    summary, totals = run_scenarios(events, [row[0] for row in states], guards, roles, catalog)
    print(f"Struttura: {len(states)} stati, {len(catalog)} transizioni, "
          f"{len(edges)} archi, {len(guards)} guardie, 13 invarianti dichiarate.")
    print("Raggiungibilita, uscite, riferimenti, disgiunzione, vincoli e proiezioni: OK")
    print(f"Scenari: {len(summary)}, {sum(totals.values())} passi, "
          f"{totals['A']} ammessi, {totals['N']} negati, {totals['W']} in attesa.")
    for case, results in summary:
        print(f"| {case} | {results} |")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Eseguire Python senza ottimizzazione per abilitare le verifiche.")
    main()
