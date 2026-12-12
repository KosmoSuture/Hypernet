"""The set manifest of the first program's specifications.

One file outside the six specifications, 0.1.3.7 - First Implementation/SET-MANIFEST.txt, holds the
full SHA-256 of each file of the set. The specifications do not pin each other by digest (a pin inside
a file changes that file's digest, so mutual pins never settle); each names its siblings by draft label
and points to this manifest. A review, a model run or a program cites one manifest digest.

    python -I set_manifest.py           write SET-MANIFEST.txt from the files on disk
    python -I set_manifest.py --check   compare the files on disk with SET-MANIFEST.txt; exit 1 on a difference
"""
import datetime, hashlib, os, re, sys

DB = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FI = os.path.join(DB, "0.1.3.7 - First Implementation")
MC = os.path.join(DB, "0.1.3.4 - Decisions", "data-model-reviews", "model-check")
FILES = [
    ("data model", os.path.join(DB, "0.1.3.3 - Design", "0.1.3.3.14 Formal Data Model - Entities Links and Attachments.md")),
    ("plan", os.path.join(DB, "0.1.3.7 Path to Code - The First Implementation.md")),
    ("0.1.3.7.1", os.path.join(FI, "0.1.3.7.1 Canonical Formats and Genesis.md")),
    ("0.1.3.7.2", os.path.join(FI, "0.1.3.7.2 The Range State Machine.md")),
    ("0.1.3.7.3", os.path.join(FI, "0.1.3.7.3 Storage Recovery and Indexes.md")),
    ("0.1.3.7.4", os.path.join(FI, "0.1.3.7.4 Security Decisions.md")),
    ("0.1.3.7.5", os.path.join(FI, "0.1.3.7.5 Read Query and Transaction Contract.md")),
    ("0.1.3.7.6", os.path.join(FI, "0.1.3.7.6 Formal Model and Acceptance Plan.md")),
    ("format tool", os.path.join(FI, "vectors", "compute_vectors.py")),
    ("format vectors", os.path.join(FI, "vectors", "vectors-output.txt")),
    ("security tool", os.path.join(FI, "vectors", "security_vectors.py")),
    ("security vectors", os.path.join(FI, "vectors", "security-vectors-output.txt")),
    ("conformance model", os.path.join(MC, "sm_model.py")),
    ("model manifest", os.path.join(MC, "sm_manifest.txt")),
    ("model README", os.path.join(MC, "README.md")),
]
OUT = os.path.join(FI, "SET-MANIFEST.txt")
STATUS = re.compile(r"^\*\*Status[^\n]*|^Status:[^\n]*|^>\s*\*\*Status[^\n]*", re.M)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def label(p):
    if not p.endswith(".md"):
        return ""
    head = open(p, encoding="utf-8", errors="replace").read(6000)
    m = STATUS.search(head)
    return re.sub(r"\s+", " ", m.group(0))[:110] if m else ""


def rows():
    return [(n, sha(p), os.path.relpath(p, DB).replace("\\", "/"), label(p)) for n, p in FILES]


def main():
    if "--check" in sys.argv:
        want = {}
        for line in open(OUT, encoding="utf-8"):
            m = re.match(r"([0-9a-f]{64})  (.+?)  \|", line)
            if m:
                want[m.group(2)] = m.group(1)
        bad = 0
        for n, d, rel, _ in rows():
            ok = want.get(rel) == d
            bad += not ok
            print("OK      " if ok else "CHANGED ", n, d[:16])
        print("files changed since the manifest:", bad)
        sys.exit(1 if bad else 0)
    today = datetime.date.today().isoformat()
    lines = ["SET MANIFEST of the first program's specifications (0.1.3.7)",
             "Written %s by vectors/set_manifest.py from the files on disk. SHA-256 of each whole file." % today,
             "Paths are relative to 0.1.3 - Database Layer. A review, a model run or a program cites the SHA-256 of THIS file.", ""]
    for n, d, rel, lab in rows():
        lines.append("%s  %s  | %s | %s" % (d, rel, n, lab))
    open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print("manifest SHA-256:", sha(OUT))


main()
