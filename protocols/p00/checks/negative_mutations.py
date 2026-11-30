"""Run isolated negative controls against a disposable copy of the P00 inputs."""

import json
from pathlib import Path
import re
from shutil import copytree
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[3]
CHECK = "protocols/p00/checks/validate_p00.py"
PROTOCOL = "protocols/P00-product-initiation.md"
GATE = "protocols/p00/G0-CONCEPT-REVIEW.md"
MAPPING = "protocols/p00/INTEGRATION.md"
A = "protocols/p00/examples/A-TURNI.md"
BUNDLE = "protocols/p00/examples/SCENARIO-INPUTS.json"
CASES = "reports/evidence/WP-007-CASI.json"
OBSERVED = "reports/evidence/WP-007-RISCONTRI.md"


def replace(before, after):
    def change(text):
        assert before in text
        return text.replace(before, after, 1)
    return change


def omit(pattern):
    def change(text):
        result, count = re.subn(pattern, "", text, count=1, flags=re.M)
        assert count == 1
        return result
    return change


def edit_json(key, path, value):
    def change(text):
        data = json.loads(text)
        record = data[key] if isinstance(data, dict) else next(case for case in data if case["id"] == key)
        for component in path[:-1]:
            record = record[component]
        record[path[-1]] = value
        return json.dumps(data, ensure_ascii=False, indent=2)
    return change


def mutations():
    return [
        ("Titolo canonico rimosso", PROTOCOL, omit(r"^## 03 Prerequisiti.*\n"), "Sezioni PS", []),
        ("Metadato obbligatorio assente", PROTOCOL, omit(r"^\| Fonti normative .+\n"), "Metadati O/C", []),
        ("Specifiche EV con ID duplicato", PROTOCOL, replace("| EV-07 Verifica", "| EV-06 Verifica"), "ID duplicato", []),
        ("Condizione IN non compilata", PROTOCOL, replace("C · ridefinizione di un prodotto esistente", "C"), "AssertionError: IN", []),
        ("CHK con criterio inesistente", GATE, replace("| CHK-01 | CA-01", "| CHK-01 | CA-99"), "Riferimento CHK/CA", []),
        ("CHK obbligatorio rimosso dalla definizione", GATE, omit(r"^\| CHK-05 .+\n"), "Insieme G0", []),
        ("Guardia soppressa nella proiezione LC", MAPPING, replace("AUT,LIB,PRO,RIV,APR,FAV", "AUT,LIB,PRO,RIV,APR"), "AssertionError: TE09", []),
        ("Idea originale sostituita", BUNDLE, edit_json("A", ["intake","original"], "Un altro testo."), "Originale", []),
        ("Relazione ETS tra tipi incompatibili", A, replace("| L08 | VFY-A-01", "| L13 | VFY-A-01"), "'L13', 'ART-VISION@r1'", []),
        ("Contributo G0 falsificato", A, replace("| SOSTENUTO |", "| COPERTO |"), "'A', 'CHK-01'", []),
        ("Riscontro valutato su versione diversa", BUNDLE, edit_json("A", ["versions","tested"], "r2"), "'A', 'CHK-01'", []),
        ("Ricevente diverso dall'assegnazione", BUNDLE, edit_json("B", ["handoff","assignment","actor"], "IE D"), "Assegnazione ricevente", ["--handoff"]),
        ("GR storico cancellato", CASES, edit_json("S20", ["changes","versions.archive"], []), "'S20'", []),
        ("Atto favorevole simulato con autorità AI", CASES, edit_json("S27", ["changes","approval.human"], False), "'S27'", []),
        ("Riscontro osservato alterato", OBSERVED, replace("E3 · AG07 PASS · PRO_V", "E3 · AG07 PASS · ALTERATO"), "Registro osservato divergente", []),
    ]


def main():
    with TemporaryDirectory(dir=ROOT, prefix=".p00-mut-") as tmp:
        scratch = Path(tmp).resolve()
        assert scratch.parent == ROOT and scratch.name.startswith(".p00-mut-")
        for directory in ("protocols","lifecycle","quality","evidence","reports/evidence"):
            copytree(ROOT / directory, scratch / directory, ignore=lambda _, names: {"__pycache__"} & set(names))
        for name, relative, edit, diagnostic, argv in mutations():
            path = (scratch / relative).resolve()
            assert path.is_relative_to(scratch) and path.is_file()
            original = path.read_bytes()
            try:
                path.write_text(edit(original.decode("utf-8")), encoding="utf-8", newline="\n")
                test = subprocess.run([sys.executable,CHECK,*argv],cwd=scratch,
                                      capture_output=True,text=True,encoding="utf-8")
                assert test.returncode and diagnostic in test.stderr, (name,test.returncode,test.stderr)
                print(f"{name} · rilevato")
            finally:
                path.write_bytes(original)


if __name__ == "__main__":
    main()
