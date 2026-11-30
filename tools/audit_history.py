"""Audit repository content and Git history without printing matching contents."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SIGNATURES = {
    "chiave privata": re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----"),
    "token con prefisso": re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-(?:proj-)?[A-Za-z0-9_-]{32,}|AKIA[A-Z0-9]{16}|xox[baprs]-[A-Za-z0-9-]{20,})\b"),
    "assegnazione o bearer": re.compile(rb"(?im)(?:\b(?:api[_-]?key|secret[_-]?key|access[_-]?token|password)\b\s*[:=]\s*['\"]?|\bBearer +)[A-Za-z0-9+_.=-]{16,}"),
    "credenziale in URL": re.compile(rb"(?i)\b(?:https?|postgres|mysql)://[A-Za-z0-9._-]+:[^/\s@]{4,}@"),
    "percorso profilo utente": re.compile(rb"(?i)(?:[A-Z]:[\\/]Users[\\/]|/Users/|/home/)[\w.-]{2,}"),
    "percorso workspace": re.compile(rb"(?i)\b[A-Z]:[\\/]Brain(?:[\\/]|[^\w]|$)"),
    "contatto nel testo": re.compile(rb"(?i)\b[\w.%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b"),
}
NAME_BLOCK = re.compile(r"(?i)(?:^|/)(?:\.env(?:[.-].*)?|id_(?:rsa|ed25519)|credentials(?:\.[^/]*)?|[^/]+\.(?:pem|p12|pfx|key|log))$")
ARTIFACT = re.compile(r"(?i)\.(?:zip|exe|dmg|dll|o|pyc|sqlite|xlsx|mp[34])$")
PSEUDONYM = re.compile(rb"(?i)(?:\.invalid|@users\.noreply\.github\.com)$")
MAIL = re.compile(rb"^(?:author|committer|tagger) .+ <([^<>]+)> \d+ [+-]\d{4}$",re.M)
# DEC-053 covers only the metadata already reachable from the reviewed commit.
PRIVATE_REPOSITORY = "geeksbro/Sdp"
REVIEWED_HISTORY = "67809ba6fe4967e39a507317dea87dd2f901c568"


def git(*args):
    return subprocess.check_output(["git","--no-replace-objects","-C",str(ROOT),*args],stderr=subprocess.PIPE)


def git_paths(*args):
    return [name.decode("utf-8") for name in git(*args).split(b"\0") if name]


def categories(data):
    return {label for label, pattern in SIGNATURES.items() if pattern.search(data)}


def classify_name(name):
    return {"nome sensibile"} if NAME_BLOCK.search(name) else {"artefatto"} if ARTIFACT.search(name) else set()


def redact_paths(paths):
    # Do not echo paths that themselves look like sensitive values.
    return sorted(name for name in paths if not categories(name.encode("utf-8")) and "\n" not in name)


def scan_history(private_candidate=False):
    # The reviewed transfer concerns HEAD and its ancestors, never other refs or reflogs.
    revisions = ("HEAD",) if private_candidate else ("--all","--reflog","HEAD")
    commits = git("rev-list",*revisions).decode("ascii").splitlines()
    approved = set(git("rev-list",REVIEWED_HISTORY).decode("ascii").splitlines()) if private_candidate else set()
    objects = defaultdict(set)
    metadata_commits = approved_metadata_commits = 0
    contacts = set()
    uncovered_contacts = set()
    message_categories = Counter()
    for commit in commits:
        commit_contents = git("cat-file","commit",commit)
        headers, _, message = commit_contents.partition(b"\n\n")
        emails = {value for value in MAIL.findall(headers) if not PSEUDONYM.search(value)}
        if emails:
            metadata_commits += 1
            contacts.update(emails)
            if commit in approved:
                approved_metadata_commits += 1
            else:
                uncovered_contacts.update(emails)
        message_categories.update(categories(message))
        for record in git("ls-tree","-r","-z",commit).split(b"\0"):
            if record:
                prefix, _, name = record.partition(b"\t")
                mode, kind, oid = prefix.split()
                objects[(kind,oid,mode)].add(name.decode("utf-8"))
    tags = [] if private_candidate else git("for-each-ref","--format=%(objecttype) %(objectname)","refs/tags").splitlines()
    for line in tags:
        kind, oid = line.split()
        if kind == b"tag":
            header, _, message = git("cat-file","tag",oid.decode("ascii")).partition(b"\n\n")
            emails = {value for value in MAIL.findall(header) if not PSEUDONYM.search(value)}
            contacts.update(emails)
            uncovered_contacts.update(emails)
            message_categories.update(categories(message))
    findings = defaultdict(set)
    counts = Counter()
    for (kind,oid,mode), names in objects.items():
        marks = set().union(*(classify_name(name) for name in names))
        if kind != b"blob" or mode not in {b"100644",b"100755"}:
            marks.add("tipo speciale")
        else:
            contents = git("cat-file","blob",oid.decode("ascii"))
            marks.update(categories(contents))
            if b"\0" in contents:
                marks.add("binario")
        for mark in marks:
            findings[mark].update(names)
            counts[mark] += 1
    return {"commits":len(commits),"objects":len(objects),"metadata_commits":metadata_commits,
            "approved_metadata_commits":approved_metadata_commits,"uncovered_identity_count":len(uncovered_contacts),
            "identity_count":len(contacts),"tag_count":len(tags),"message_categories":dict(message_categories),
            "findings":{mark:{"objects":count,"path_count":len(findings[mark]),
                              "paths":redact_paths(findings[mark])} for mark,count in sorted(counts.items())}}


def scan_current():
    tracked = set(git_paths("ls-files","-z","--cached"))
    extra = set(git_paths("ls-files","-z","--others","--exclude-standard"))
    ignored = set(git_paths("ls-files","-z","--others","--ignored","--exclude-standard"))
    marks = defaultdict(set)
    for name in sorted(tracked | extra | ignored):
        path = ROOT / PurePosixPath(name)
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
            marks["tipo speciale"].add(name)
            continue
        for finding in classify_name(name):
            key = "artefatto locale escluso" if name in ignored and finding == "artefatto" else finding
            marks[key].add(name)
        if path.is_file() and name not in ignored:
            contents = path.read_bytes()
            for finding in categories(contents):
                marks[finding].add(name)
            if b"\0" in contents:
                marks["binario"].add(name)
    return {"tracked":len(tracked),"untracked":len(extra),"ignored":len(ignored),
            "findings":{mark:{"path_count":len(paths),"paths":redact_paths(paths)}
                        for mark,paths in sorted(marks.items())}}


def self_test():
    # Synthetic signatures assembled at runtime so they cannot be confused with repository findings.
    fake = (b"gh" + b"p_" + b"x"*35 + b"\n"
            + b"pass" + b"word=" + b"x"*20 + b"\n"
            + b"C" + b":\\Users\\" + b"placeholder\\file.txt" + b"\n"
            + b"test" + b"@fixture.invalid")
    assert categories(fake) == {"token con prefisso","assegnazione o bearer",
                                "percorso profilo utente","contatto nel testo"}
    assert classify_name(".env") == {"nome sensibile"}
    assert not redact_paths({fake.decode("ascii")})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--private-repository",choices=[PRIVATE_REPOSITORY],
                        help="Applica DEC-053 ai soli antenati di HEAD per la destinazione privata indicata.")
    args = parser.parse_args()
    self_test()
    if args.self_test:
        print("Audit su firme finte: PASS")
        return 0
    if Path(git("rev-parse","--show-toplevel").decode("utf-8").strip()).resolve() != ROOT:
        print("Audit della cronologia non eseguito: usare il clone del repository.",file=sys.stderr)
        return 2
    if args.private_repository and git("rev-parse","--is-shallow-repository").strip() != b"false":
        print("Audit mirato non eseguito: serve una cronologia Git completa.",file=sys.stderr)
        return 2
    try:
        if args.private_repository:
            git("merge-base","--is-ancestor",REVIEWED_HISTORY,"HEAD")
        history, current = scan_history(bool(args.private_repository)), scan_current()
    except subprocess.CalledProcessError:
        print("Audit non eseguito: riferimenti Git necessari indisponibili.",file=sys.stderr)
        return 2
    private = set(SIGNATURES) - {"percorso workspace"}
    private |= {"nome sensibile","tipo speciale","binario","artefatto"}
    blocking = (history["uncovered_identity_count"] or set(history["findings"]) & private
                or set(history["message_categories"]) & private or set(current["findings"]) & private)
    result = {"history":history,"current":current,"private_repository":args.private_repository,
              "publication":"BLOCCATA" if blocking else "DA_DECIDERE"}
    print(json.dumps(result,ensure_ascii=True,sort_keys=True))
    return 3 if blocking else 0


if __name__ == "__main__":
    sys.exit(main())
