"""Validate the SDP v0.2.0 candidate locally, with optional Git history checks."""

import argparse
import json
import os
from pathlib import Path
from runpy import run_path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "release/MANIFEST-v0.2.0.json"
DEV = run_path(str(ROOT / "tools/validate_development.py"))
REQUIRE = DEV["require"]
STABLE = "0373072a1fe3a911189e23bff93e6a60da3add40"
TAG = "bd814f172ad1c6bd9bc74ba919e029b3560d2951"
HISTORY = {
    "Foundation": (STABLE, 152),
    "WP-009": ("953ec9645b2a9bcfb042c6acfc41bae62a4dada6", 28),
    "WP-010": ("bd27e8f7eb042c34fa3ff625d14b8337f109a0a2", 38),
    "WP-011": ("2ba92517a9a638ce0ca57715bf7e3b1e70c022fd", 51),
    "WP-012": ("33cecd499abb18c3c6dd2f845ad346001614070c", 61),
    "WP-013": ("d42e9c3d63931deafff87b1296d4003811eaf632", 57),
}
SECTIONS = ("integrated", "foundation", "regressions", "historical", "security")
ENV = os.environ | {"PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1",
                    "PYTHON_COLORS": "0", "NO_COLOR": "1", "GIT_TERMINAL_PROMPT": "0"}
ENV.pop("FORCE_COLOR", None)


def command(root, *arguments):
    result = subprocess.run(arguments, cwd=root, env=ENV, capture_output=True,
                            text=True, encoding="utf-8")
    REQUIRE(result.returncode == 0, f"{arguments[-1]} ({result.returncode}): "
            f"{result.stderr.strip() or result.stdout.strip()}")
    return result.stdout.strip()


def python(root, path, *arguments):
    return json.loads(command(root, sys.executable, path, *arguments, "--json"))


def current_foundation(manifest):
    rows = python(ROOT, "tools/validate_development.py", "--manifest", MANIFEST, "--foundation")
    REQUIRE(not any(row["state"] == "FAIL" for row in rows), "Foundation del candidato")
    return {"operative_identities": DEV["identities"](manifest["registry"], manifest),
            "development_adoptions": DEV["development_adoptions"](manifest), "checks": rows}


def current_regressions(manifest):
    wp = DEV["module"]("tools/validate_wp013.py")
    results = wp["wp012_regressions"](manifest)
    prefixes = ("artifacts/planning/", "protocols/p04/", "protocols/P04-", "tools/validate_wp013.py",
                "reports/evidence/WP-013-", "reports/REPORT-013-", "work-packages/WP-013-")
    archive = "development/MANIFEST-WP-013.json"
    protected = [name for name in DEV["load"](archive)["files"] if name.startswith(prefixes)]
    DEV["check_preserved"](archive, protected)
    checks = wp["protocol_checks"]()
    fixtures = wp["load"](wp["FIXTURES"])
    for case in fixtures.values():
        wp["plan_model"](case)
        wp["obs022"](case)
        wp["handoff"](case)
        wp["close"](case, checks)
        wp["compare_example"](case)
    observed = wp["scenarios"](fixtures, checks)
    REQUIRE(observed == wp["load"](wp["OBSERVED"]), "REGRESSIONE_WP013")
    return results | {"WP-013": len(observed), "WP-013_files": len(protected)}


def full_git():
    return DEV["module"]("tools/validate_foundation.py")["environment_git"]() and DEV["git"](
        "rev-parse", "--is-shallow-repository") == "false"


def historical(selected):
    """Use a disposable local clone. Run the exact original inventories and harnesses."""
    REQUIRE(DEV["git"]("rev-parse", "v0.1.0") == TAG and
            DEV["git"]("rev-parse", "v0.1.0^{commit}") == STABLE, "TAG_FOUNDATION_DIVERGENTE")
    result = {}
    with TemporaryDirectory(prefix="sdp-storia-") as temporary:
        clone = Path(temporary) / "SDP révision"
        command(ROOT, "git", "clone", "--no-hardlinks", "--no-checkout", str(ROOT), str(clone))
        for label in selected:
            revision, expected = HISTORY[label]
            command(clone, "git", "-c", "core.autocrlf=false", "checkout", "--detach", revision)
            REQUIRE(command(clone, "git", "rev-parse", "HEAD") == revision, label)
            if label == "Foundation":
                rows = python(clone, "tools/validate_foundation.py")
                REQUIRE(len([r for r in rows if r["state"] == "PASS"]) == 12, "Foundation storica")
                result[label] = {"commit": revision, "scenarios": expected, "checks": rows}
                continue
            number = label[-3:]
            validator = f"tools/validate_wp{number}.py"
            observed = python(clone, validator)
            scenarios = observed if label == "WP-009" else observed["scenarios"]
            reference = clone / f"reports/evidence/{label}-ESITI.json"
            REQUIRE(len(scenarios) == expected and scenarios == json.loads(reference.read_text(encoding="utf-8")),
                    f"REGRESSIONE_STORICA {label}")
            mutations = {} if label == "WP-009" else python(clone, validator, "--negative")
            if label in {"WP-009", "WP-010"}:
                checks = python(clone, validator, "--foundation")
            else:
                manifest = f"development/MANIFEST-{label}.json"
                checks = python(clone, "tools/validate_development.py", "--manifest", manifest, "--foundation")
            inventory = next(row for row in checks if row["check"] == "Manifest")
            REQUIRE(inventory["state"] == "PASS", "MANIFEST_STORICO " + label)
            result[label] = {"commit": revision, "scenarios": len(scenarios), "manifest": inventory} | mutations
    return result


def historical_selection(chosen):
    results = historical(chosen or HISTORY)
    if chosen:
        results["not_executed"] = [label for label in HISTORY if label not in chosen]
    return results


def security():
    report = json.loads(command(ROOT, sys.executable, "tools/audit_history.py", "--private-repository",
                                "geeksbro/Sdp"))
    REQUIRE(report["publication"] == "DA_DECIDERE", "Audit di pubblicabilità")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--section", action="append", choices=SECTIONS, help="Ripetibile. Default: tutte")
    parser.add_argument("--historical-wp", choices=HISTORY, action="append", help="Solo in sezione historical")
    parser.add_argument("--require-git", action="store_true", help="Termina con codice 2 se manca la storia completa")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    selected = args.section or SECTIONS
    if args.historical_wp and "historical" not in selected:
        parser.error("--historical-wp richiede la sezione historical")
    report = {}
    history_available = full_git()
    if args.require_git and not history_available:
        print("Serve un clone Git con cronologia completa.", file=sys.stderr)
        return 2
    operations = {
        "integrated": lambda: python(ROOT, "tools/validate_wp014.py"),
        "foundation": lambda: current_foundation(DEV["load"](MANIFEST)),
        "regressions": lambda: current_regressions(DEV["load"](MANIFEST)),
        "historical": lambda: historical_selection(args.historical_wp),
        "security": security,
    }
    for name in SECTIONS:
        if name not in selected or (name in {"historical", "security"} and not history_available):
            cause = "fuori dal profilo" if name not in selected else "serve cronologia Git completa"
            report[name] = {"state": "NON_ESEGUITO", "detail": cause}
            continue
        try:
            details = operations[name]()
            partial = (name == "foundation" and any(row["state"] == "NON_ESEGUITO"
                                                   for row in details["checks"]))
            report[name] = {"state": "PARZIALE" if partial else "PASS", "detail": details}
        except (OSError, ValueError, KeyError, AssertionError, TypeError, subprocess.SubprocessError) as error:
            report[name] = {"state": "FAIL", "detail": str(error) or type(error).__name__}
    if args.json:
        print(json.dumps(report, ensure_ascii=True, sort_keys=True))
    else:
        for name, result in report.items():
            print(f"{result['state']:14} {name} — {json.dumps(result['detail'], ensure_ascii=True)}")
    return int(any(result["state"] == "FAIL" for result in report.values()))


if __name__ == "__main__":
    sys.exit(main())
