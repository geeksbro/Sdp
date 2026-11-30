"""Run the SDP Foundation verification suite from a clone or release archive."""

import argparse
import ast
from hashlib import sha1, sha256
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import subprocess
import sys
import unicodedata
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "release/MANIFEST.json"
VALIDATORS = (
    ("LC", "lifecycle/checks/validate_model.py", 3),
    ("QG", "quality/checks/validate_model.py", 2),
    ("ETS", "evidence/checks/validate_model.py", 2),
    ("P00", "protocols/p00/checks/validate_p00.py", 2),
    ("Mutazioni P00", "protocols/p00/checks/negative_mutations.py", 1),
)
RESERVED = re.compile(r"(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)", re.I)
FENCE = re.compile(r"^[ \t]*(?:\x60{3}|~{3})[^\n]*\n.*?^[ \t]*(?:\x60{3}|~{3})[ \t]*$", re.M | re.S)


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def read(path):
    return path.read_text(encoding="utf-8")


def portable(relative):
    path = PurePosixPath(relative)
    return (path.as_posix() == relative and not path.is_absolute()
            and all(part not in {".",".."} and not part.endswith((" ","."))
                    and not re.search(r'[<>:"\\|?*\x00-\x1f]', part)
                    and not RESERVED.match(part) and part == unicodedata.normalize("NFC", part)
                    for part in path.parts))


def inventory(manifest):
    items = manifest["files"]
    paths = list(items)
    require(paths == sorted(paths), "L’inventario deve essere ordinato")
    require(len({p.casefold() for p in paths}) == len(paths), "Collisioni tra maiuscole e minuscole")
    require(MANIFEST not in paths, "Il manifest ha un’autoreferenza")
    bodies = {}
    for relative, expected in items.items():
        require(portable(relative), f"Nome non portabile: {relative}")
        path = ROOT / relative
        require(path.resolve().is_relative_to(ROOT) and path.is_file() and not path.is_symlink(), relative)
        contents = path.read_bytes()
        require(sha256(contents).hexdigest() == expected, f"Digest divergente: {relative}")
        require(b"\r" not in contents and not contents.startswith(b"\xef\xbb\xbf"), f"Testo non LF/UTF-8: {relative}")
        bodies[relative] = contents.decode("utf-8")
    return bodies


def slug(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def check_links(bodies):
    markdown = {name:FENCE.sub("", body) for name, body in bodies.items() if name.endswith(".md")}
    anchors = {}
    for name, body in markdown.items():
        headings = [slug(heading.strip()) for heading in re.findall(r"^#{1,6} (.+)$",body,re.M)]
        allocated = set()
        for heading in headings:
            anchor, suffix = heading, 0
            while anchor in allocated:
                suffix += 1
                anchor = f"{heading}-{suffix}"
            allocated.add(anchor)
        anchors[name] = allocated
    known = set(bodies) | {MANIFEST}
    count = fragments = 0
    for source, body in markdown.items():
        for literal in re.findall(r"\]\(([^)\n]+)\)",body):
            uri = urlsplit(literal)
            if uri.scheme or uri.netloc:
                require(uri.scheme in {"http","https","mailto"}, f"Schema non portabile: {source}")
                continue
            relative = posixpath.normpath(posixpath.join(posixpath.dirname(source),unquote(uri.path))) if uri.path else source
            target = (ROOT / relative).resolve()
            require(target.is_relative_to(ROOT), f"Riferimento fuori perimetro: {source} → {literal}")
            # Resolve exact spelling even on case-insensitive filesystems.
            require(relative in known, f"Collegamento non risolto: {source} → {literal}")
            if uri.fragment:
                require(unquote(uri.fragment) in anchors.get(relative,set()),
                        f"Ancora non risolta: {source} → {literal}")
                fragments += 1
            count += 1
    return count, fragments


def normative_ids(bodies):
    domains = (
        ("MASTER-PROTOCOL.md","MP",12,"## "),
        ("protocols/PROTOCOL-STANDARD.md","PS",9,"## "),
        ("lifecycle/LIFECYCLE.md","LC",7,"## "),
        ("quality/QUALITY-GATE-SYSTEM.md","QG",7,"## "),
        ("evidence/EVIDENCE-TRACEABILITY-SYSTEM.md","ETS",8,"## "),
        ("protocols/P00-product-initiation.md","P00",8,"### "),
    )
    total = 0
    for source, prefix, count, level in domains:
        separator, digits = (r"\.",1) if prefix == "P00" else ("-",2)
        actual = re.findall(rf"^{level}{prefix}{separator}(\d+) ",bodies[source],re.M)
        expected = [f"{i:0{digits}d}" for i in range(1,count + 1)]
        require(actual == expected, f"Sequenza normativa divergente: {source}")
        total += len(actual)
    ids = re.findall(r"^\| (DEC-\d+) \|",bodies["DECISIONS.md"],re.M)
    require(ids == [f"DEC-{i:03d}" for i in range(1,len(ids)+1)], "Registro decisioni non sequenziale")
    return total, len(ids)


def adopted(manifest, bodies, git_root):
    aids = manifest["adopted"]
    require(len(aids) == 7 and len({entry["path"] for entry in aids}) == len(aids), "Inventario baseline")
    registry = bodies["DECISIONS.md"]
    for entry in aids:
        path = entry["path"]
        blob = entry["blob"]
        row = next((line for line in registry.splitlines() if line.startswith(f"| {entry['decision']} |")), "")
        identity_in_registry = entry["tree"]["id"] if "tree" in entry else blob
        require(row and identity_in_registry in row and entry["commit"] in row, f"Atto non risolto: {path}")
        contents = (ROOT / path).read_bytes()
        fingerprint = sha1(f"blob {len(contents)}\0".encode("ascii") + contents).hexdigest()
        require(fingerprint == blob, f"Documento revisionato modificato: {path}")
        if git_root:
            git = ["git","-C",str(ROOT),"rev-parse"]
            actual = subprocess.check_output([*git,f"{entry['commit']}:{path}"],
                                             encoding="utf-8",stderr=subprocess.PIPE).strip()
            require(actual == blob, f"Atto Git e blob non concordi: {path}")
            if "tree" in entry:
                tree = entry["tree"]
                for ref in (entry["commit"],"HEAD"):
                    actual = subprocess.check_output([*git,f"{ref}:{tree['path']}"],
                                                     encoding="utf-8",stderr=subprocess.PIPE).strip()
                    require(actual == tree["id"], f"Albero adottato divergente: {tree['path']}")
    for path in ("protocols/P00-product-initiation.md","protocols/p00/G0-CONCEPT-REVIEW.md"):
        require("Per revisione" in bodies[path] and any(entry["decision"] == "DEC-047"
                and path == entry["path"] for entry in aids), f"Edizione storica o adozione assente: {path}")
    require("DEC-047" in bodies["docs/QUICK-START.md"] and "adottat" in bodies["README.md"].lower(),
            "Quick Start e README non risolvono l’adozione")
    return len(aids)


def python_sources(bodies):
    files = {name:body for name,body in bodies.items() if name.endswith(".py")}
    for name, body in files.items():
        tree = ast.parse(body, filename=name, feature_version=(3,10))
        imports = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.update(alias.name.split(".")[0] for alias in node.names)
            if isinstance(node, ast.ImportFrom):
                imports.add((node.module or "").split(".")[0])
        require(imports <= sys.stdlib_module_names, f"Dipendenza esterna: {name}")
        require(not re.search(r"[A-Za-z]:[\\/][A-Za-z]",body), f"Percorso operativo assoluto: {name}")
    return len(files)


def environment_git():
    if not shutil.which("git"):
        return False
    result = subprocess.run(["git","-C",str(ROOT),"rev-parse","--show-toplevel"],
                            text=True,encoding="utf-8",capture_output=True)
    return result.returncode == 0 and Path(result.stdout.strip()).resolve() == ROOT


def child(relative, arguments=()):
    return subprocess.run([sys.executable,str(ROOT / relative),*arguments],cwd=ROOT,
                          env=os.environ | {"PYTHONIOENCODING":"utf-8","PYTHONDONTWRITEBYTECODE":"1"},
                          text=True,encoding="utf-8",capture_output=True)


def harness(label, relative, lines):
    process = child(relative)
    require(process.returncode == 0, f"{label} termina con {process.returncode}\n{process.stderr}")
    output = process.stdout.splitlines()
    require(output, f"{label}: nessun esito")
    return output[:lines] if label != "Mutazioni P00" else [f"{len(output)} difetti rilevati"]


def exercises():
    process = child("tools/foundation_exercises.py")
    require(process.returncode == 0, f"Esercizi terminano con {process.returncode}\n{process.stderr}")
    observed = json.loads(process.stdout)
    expected = json.loads(read(ROOT / "reports/evidence/WP-008-ESITI.json"))
    require(observed == expected, "Esiti integrati diversi dal registro osservato")
    return ["3 percorsi integrati, 25 scenari avversariali, 5 giudizi di autorità",
            "Ricevente E2E-003 in un processo distinto"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json",action="store_true",help="Emette gli esiti JSON")
    options = parser.parse_args()
    if sys.version_info < (3,10):
        print("Serve Python 3.10 o successivo.",file=sys.stderr)
        return 2
    results = []

    def record(label,state,detail):
        results.append({"check":label,"state":state,"detail":detail})

    def check(label, operation):
        try:
            values = operation()
            record(label,"PASS",values)
            return True
        except (OSError, ValueError, AssertionError, KeyError, SyntaxError, subprocess.SubprocessError) as error:
            record(label,"FAIL",[str(error) or type(error).__name__])
            return False

    try:
        manifest = json.loads(read(ROOT / MANIFEST))
        require(manifest["release"] == "v0.1.0 Foundation","Release non riconosciuta")
        bodies = inventory(manifest)
        git_root = environment_git()
        if git_root:
            tracked = subprocess.check_output(["git","-C",str(ROOT),"ls-files","--cached","-z"],
                                             stderr=subprocess.PIPE).decode("utf-8").split("\0")
            require(set(tracked) - {""} == set(bodies) | {MANIFEST}, "Inventario Git divergente dal manifest")
        record("Manifest","PASS",[f"{len(bodies)} digest e voci di inventario verificati"])
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        record("Manifest","FAIL",[str(error)])
        bodies = None
    if bodies is not None:
        check("Riferimenti",lambda: [f"{n} collegamenti interni, {a} con ancora" for n,a in [check_links(bodies)]])
        check("Struttura",lambda: [f"{n} ID normativi, {d} decisioni" for n,d in [normative_ids(bodies)]])
        identity_ok = check("Adozioni",lambda: [f"{adopted(manifest,bodies,git_root)} identità adottate"])
        if not git_root:
            record("Storia Git","NON_ESEGUITO",["Copia senza cronologia, verifica byte e blob eseguita"])
        elif identity_ok:
            record("Storia Git","PASS",["Commit di adozione e alberi applicabili confrontati"])
        else:
            record("Storia Git","INDETERMINATO",["Accertamento dipendente dalla verifica delle adozioni"])
        check("Python 3.10",lambda: [f"{python_sources(bodies)} file, sintassi e libreria standard"])
    else:
        for label in ("Riferimenti","Struttura","Adozioni","Storia Git","Python 3.10"):
            record(label,"NON_ESEGUITO",["Manifest non verificato"])
    if bodies is None:
        for label in [entry[0] for entry in VALIDATORS] + ["Integrazioni"]:
            record(label,"NON_ESEGUITO",["Integrità dei file da eseguire non verificata"])
    else:
        for label, path, lines in VALIDATORS:
            check(label,lambda: harness(label,path,lines))
        check("Integrazioni",exercises)
    record("Atti reali e piattaforme aggiuntive","INDETERMINATO",
           ["Gli esercizi sono simulati. Gli atti umani e le piattaforme senza esecuzione richiedono riscontro proprio"])
    if options.json:
        print(json.dumps(results,ensure_ascii=True,sort_keys=True))
    else:
        for row in results:
            print(f"{row['state']:14} {row['check']} — {' / '.join(row['detail'])}")
    return 1 if any(row["state"] == "FAIL" for row in results) else 0


if __name__ == "__main__":
    sys.exit(main())
