"""Shared validator for a manifest and identity register on the SDP development line."""

import argparse
from hashlib import sha1, sha256
from functools import lru_cache
import json
import os
from pathlib import Path
import re
from runpy import run_path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TITLE = re.compile(r"^# (P\d{2,}|G-\d{3,})\b", re.M)
HISTORICAL_DOCS = {
    "protocols/p00/INDEX.md", "protocols/examples/P90-dossier-documentale.md",
    "protocols/examples/P91-verifica-pacchetto.md", "quality/examples/G-901-DOSSIER.md",
    "quality/examples/G-902-ARCHIVIO.md",
}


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


def table(relative, pattern):
    return module("evidence/checks/validate_model.py")["tabular"](read(relative), pattern)


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args],
                                   encoding="utf-8", stderr=subprocess.PIPE).strip()


def identities(path, manifest):
    registry = load(path)
    require(registry.keys() == manifest["identity_policy"].keys(), "REGISTRO_IDENTITA_INCOMPLETO")
    require({name: row["state"] for name, row in registry.items()} == manifest["identity_policy"],
            "STATO_IDENTITA_NON_AUTORIZZATO")
    declarations = {}
    for folder in ("protocols", "quality"):
        for path in sorted((ROOT / folder).rglob("*.md")):
            relative = path.relative_to(ROOT).as_posix()
            if relative in HISTORICAL_DOCS:
                continue
            content = read(relative)
            names = TITLE.findall(content)
            filename = re.match(r"(P\d{2,}|G-\d{3,})-", path.name)
            require(not filename or names == [filename.group(1)], "NOME_IDENTITA_INCOERENTE")
            for name in names:
                require(name not in declarations, f"IDENTITA_DUPLICATA {name}")
                declarations[name] = relative
    unknown = declarations.keys() - registry.keys()
    require(not unknown, "IDENTITA_NON_AUTORIZZATA " + ", ".join(sorted(unknown)))
    decisions = read("DECISIONS.md")
    recognised = {item["id"]: item for item in manifest["adopted"] + manifest["development_adoptions"]}
    active = manifest["candidate"]
    for name, row in registry.items():
        state = row["state"]
        if state == "reserved":
            require(name not in declarations and name in read(row["source"]),
                    f"IDENTITA_RISERVATA_OCCUPATA {name}")
            continue
        path, act = row["path"], row["decision"]
        require(declarations.get(name) == path and row["revision"] in read(path)
                and re.search(rf"^\| {act} \|", decisions, re.M), f"IDENTITA_SENZA_ATTO {name}")
        if state == "adopted":
            require(name in recognised and (recognised[name]["path"], recognised[name]["decision"],
                    recognised[name]["revision"]) == (path, act, row["revision"]),
                    f"IDENTITA_ADOTTATA_NON_RISOLTA {name}")
        else:
            require(state == "candidate" and name in (active["protocol"], active["gate"])
                    and act == active["authority"] and row["revision"] == active["revision"]
                    and "Per revisione" in read(path), f"IDENTITA_CANDIDATA_NON_RISOLTA {name}")
    return len(declarations)


def development_adoptions(manifest):
    source = read("DECISIONS.md")
    git_history = module("tools/validate_foundation.py")["environment_git"]()
    items = manifest["development_adoptions"]
    require(len({item["id"] for item in items}) == len(items), "ADOZIONE_DUPLICATA")
    for item in items:
        path = item["path"]
        body = (ROOT / path).read_bytes()
        blob = sha1(f"blob {len(body)}\0".encode("ascii") + body).hexdigest()
        row = next((line for line in source.splitlines() if line.startswith(f"| {item['decision']} |")), "")
        require(blob == item["blob"] and all(item[key] in row for key in ("blob", "commit", "zip_sha256")),
                f"ADOZIONE_SVILUPPO_NON_RISOLTA {path}")
        if git_history:
            require(git("rev-parse", f"{item['commit']}:{path}") == blob, f"ADOZIONE_GIT {path}")
    return len(items)


def check_preserved(historical, paths):
    before = load(historical)["files"]
    require(all(path in before for path in paths), "INVENTARIO_STORICO_INCOMPLETO")
    for path in paths:
        require(sha256((ROOT / path).read_bytes()).hexdigest() == before[path], f"FONTE_STORICA_MODIFICATA {path}")


def regressions(manifest):
    wp010 = module("tools/validate_wp010.py")
    old10 = load("development/MANIFEST-WP-010.json")
    protected = ("artifacts/prd/", "protocols/p01/", "protocols/P01-", "reports/evidence/WP-010-",
                 "reports/REPORT-010-", "tools/validate_wp010.py")
    paths = [name for name in old10["files"] if name.startswith(protected)]
    check_preserved("development/MANIFEST-WP-010.json", paths)

    old9 = load("development/MANIFEST-WP-009.json")
    protections = ("artifacts/", "tools/validate_wp009.py", "reports/evidence/WP-009-",
                   "reports/REPORT-009-", "work-packages/WP-009-")
    files9 = [name for name in old9["files"] if name.startswith(protections)]
    check_preserved("development/MANIFEST-WP-009.json", files9)
    old_identity = manifest["wp009_adoption"]
    require(all(old_identity[key] in read("DECISIONS.md")
                for key in ("commit", "artifacts_tree", "zip_sha256")), "ATTO_WP009")
    if module("tools/validate_foundation.py")["environment_git"]():
        require(git("rev-parse", old_identity["commit"] + ":artifacts") == old_identity["artifacts_tree"],
                "ALBERO_STORICO_WP009")

    wp009 = module("tools/validate_wp009.py")
    nine = wp009["execute_scenarios"](wp009["load_fixtures"]())
    require(nine == load("reports/evidence/WP-009-ESITI.json"), "REGRESSIONE_WP009")
    checks = wp010["validate_structure"]()
    fixtures = wp010["load"](wp010["FIXTURES"])
    for case in fixtures.values():
        wp010["evaluate_gate"](case, checks)
        wp010["check_example_text"](case)
    wp010["positive"](fixtures["A"], checks)
    wp010["negative_path"](fixtures["B"], checks)
    ten = wp010["scenario_results"](fixtures, checks)
    require(ten == load("reports/evidence/WP-010-ESITI.json"), "REGRESSIONE_WP010")
    return {"WP-009":len(nine), "WP-010":len(ten), "archived_files":len(paths) + len(files9)}


def foundation(path, as_json):
    # The published runner and mutation harness stay unchanged.
    os.environ["PYTHON_COLORS"] = "0"
    os.environ["NO_COLOR"] = "1"
    os.environ.pop("FORCE_COLOR", None)
    historical = module("tools/validate_foundation.py")["main"]
    historical.__globals__["MANIFEST"] = path
    sys.argv = [sys.argv[0], *(["--json"] if as_json else [])]
    return historical()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, help="Inventario di sviluppo relativo alla radice")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--foundation", action="store_true")
    mode.add_argument("--regressions", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        require((ROOT / args.manifest).resolve().is_relative_to(ROOT), "MANIFEST_FUORI_REPOSITORY")
        manifest = load(args.manifest)
        identity_count = identities(manifest["registry"], manifest)
        adopted_count = development_adoptions(manifest)
        if args.foundation:
            return foundation(args.manifest, args.json)
        result = regressions(manifest) | {"identity_count":identity_count, "development_adoptions":adopted_count}
        print(json.dumps(result, ensure_ascii=True, sort_keys=True))
        return 0
    except (OSError, ValueError, KeyError, AssertionError, subprocess.SubprocessError) as error:
        print(f"FAIL sviluppo: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
