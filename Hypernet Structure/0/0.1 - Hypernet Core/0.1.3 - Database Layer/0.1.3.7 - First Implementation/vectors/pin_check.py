"""Pin check for the six specifications of 0.1.3.7 (pin sync, 2026-12-08).

SUPERSEDED on 2026-12-08 by set_manifest.py and SET-MANIFEST.txt. The specifications no longer pin each
other by digest; they name the files of the manifest by draft label only. This file is kept as the record of the
earlier method. Do not use it to check the current pins.

Method: a sibling specification (0.1.3.7.1 to 0.1.3.7.6) is pinned by the SHA-256 of its file with its pin table
removed. The pin table is the first Markdown table in the file that has a row whose last cell is a full SHA-256 in
backticks; "removed" means: the file bytes are split at each LF, each line of that table (each consecutive line that
starts with "|") is dropped, and the rest is joined with LF again. Each other file is pinned by the SHA-256 of the
whole file.

Usage: python pin_check.py            (check; prints one line per pin row)
       python pin_check.py --apply    (write the current digest into each sibling and data-model row)
"""
import hashlib, re, sys, os

DB = "C:/Hypernet/Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/"
IMP = DB + "0.1.3.7 - First Implementation/"
SIB = {
    "1": IMP + "0.1.3.7.1 Canonical Formats and Genesis.md",
    "2": IMP + "0.1.3.7.2 The Range State Machine.md",
    "3": IMP + "0.1.3.7.3 Storage Recovery and Indexes.md",
    "4": IMP + "0.1.3.7.4 Security Decisions.md",
    "5": IMP + "0.1.3.7.5 Read Query and Transaction Contract.md",
    "6": IMP + "0.1.3.7.6 Formal Model and Acceptance Plan.md",
}
DM = DB + "0.1.3.3 - Design/0.1.3.3.14 Formal Data Model - Entities Links and Attachments.md"
DEC = DB + "0.1.3.4 - Decisions/"
MC = DEC + "data-model-reviews/model-check/"
# other files, found by a key text in the row (the first key that matches is taken)
OTHER = [
    ("acceptance-reviews\\0.1.3.7.6-draft4.md", DEC + "acceptance-reviews/0.1.3.7.6-draft4.md"),
    ("acceptance-reviews\\draft4\\B-openai.md", DEC + "acceptance-reviews/draft4/B-openai.md"),
    ("acceptance-reviews\\draft4\\B-qwen.md", DEC + "acceptance-reviews/draft4/B-qwen.md"),
    ("acceptance-reviews\\draft4\\B-gemini.md", DEC + "acceptance-reviews/draft4/B-gemini.md"),
    ("0.1.3.7.3-draft5-amended2.md", DEC + "storage-reviews/0.1.3.7.3-draft5-amended2.md"),
    ("storage-reviews/draft5/B-openai.md", DEC + "storage-reviews/draft5/B-openai.md"),
    ("storage-reviews/draft5/B-qwen.md", DEC + "storage-reviews/draft5/B-qwen.md"),
    ("storage-reviews/draft5/B-gemini.md", DEC + "storage-reviews/draft5/B-gemini.md"),
    ("read-contract-reviews/draft5/B-openai.md", DEC + "read-contract-reviews/draft5/B-openai.md"),
    ("read-contract-reviews/draft5/B-qwen.md", DEC + "read-contract-reviews/draft5/B-qwen.md"),
    ("read-contract-reviews/draft5/B-gemini.md", DEC + "read-contract-reviews/draft5/B-gemini.md"),
    ("formats-reviews/draft6/xai-formats.md", DEC + "formats-reviews/draft6/xai-formats.md"),
    ("address-grammar/proposal-3.md", DEC + "address-grammar/proposal-3.md"),
    ("Path to Code", DB + "0.1.3.7 Path to Code - The First Implementation.md"),
    ("The plan, 0.1.3.7", DB + "0.1.3.7 Path to Code - The First Implementation.md"),
    ("Plan, 0.1.3.7", DB + "0.1.3.7 Path to Code - The First Implementation.md"),
    ("Object model, 0.1.3.3.1", DB + "0.1.3.3 - Design/0.1.3.3.1 Object Model and Capsule Format.md"),
    ("0.1.3.3.3 Storage Engine", DB + "0.1.3.3 - Design/0.1.3.3.3 Storage Engine.md"),
    ("Workspace companion, 0.1.3.3.9", DB + "0.1.3.3 - Design/0.1.3.3.9 Rust Workspace Testing Roadmap and Contributing - Companion.md"),
    ("0.1.3.3.9 Rust Workspace Testing Roadmap and Contributing.md", DB + "0.1.3.3 - Design/0.1.3.3.9 Rust Workspace Testing Roadmap and Contributing.md"),
    ("gap-inventory-1", DEC + "path-to-code/gap-inventory-1.md"),
    ("Gap inventory 1", DEC + "path-to-code/gap-inventory-1.md"),
    ("panel-1-digest", DEC + "path-to-code/panel-1-digest.md"),
    ("Panel 1 digest", DEC + "path-to-code/panel-1-digest.md"),
    ("Panel 2 digest", DEC + "path-to-code/panel-2-digest.md"),
    ("README", MC + "README.md"),
    ("compute_vectors.py", IMP + "vectors/compute_vectors.py"),
    ("security-vectors-output.txt", IMP + "vectors/security-vectors-output.txt"),
    ("vectors-output.txt", IMP + "vectors/vectors-output.txt"),
    ("vectors-section.txt", IMP + "vectors/vectors-section.txt"),
    ("security_vectors.py", IMP + "vectors/security_vectors.py"),
]
for n in ["dm_model.py", "dm_model2.py", "dm_model3.py", "dm_model4.py", "dm_model5.py", "dm_model6.py",
          "dm_model7.py", "dm_model8.py", "sm_model.py", "sm_traces.py", "sm_cases.py", "sm_probes.py",
          "sm_harness.py", "sm_pin.py", "sm_manifest.txt"]:
    OTHER.insert(0, ("model-check\\" + n, MC + n))

ROW = re.compile(rb'^\|.*\|\s*`([0-9a-f]{64})`\s*\|\s*\r?$')
SIBREF = re.compile(r'0\.1\.3\.7\.([1-6])(?![\d-])')

def table_span(lines):
    i = next((k for k, l in enumerate(lines) if ROW.match(l)), None)
    if i is None:
        return None
    a = i
    while a > 0 and lines[a - 1].startswith(b'|'):
        a -= 1
    b = i
    while b + 1 < len(lines) and lines[b + 1].startswith(b'|'):
        b += 1
    return a, b

def pin_digest(path):
    lines = open(path, 'rb').read().split(b'\n')
    a, b = table_span(lines)
    return hashlib.sha256(b'\n'.join(lines[:a] + lines[b + 1:])).hexdigest()

def whole_digest(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()

def target(row, own):
    if '-draft' not in row:
        m = SIBREF.search(row)
        if m and m.group(1) != own:
            return SIB[m.group(1)], "sibling 0.1.3.7." + m.group(1), True
    if '0.1.3.3.14' in row:
        return DM, "data model", False
    for key, p in OTHER:
        if key in row:
            return p, os.path.basename(p), False
    return None, "UNRESOLVED", False

def main():
    apply = '--apply' in sys.argv
    bad = 0
    for own, path in SIB.items():
        raw = open(path, 'rb').read()
        lines = raw.split(b'\n')
        a, b = table_span(lines)
        changed = False
        for k in range(a, b + 1):
            m = ROW.match(lines[k])
            if not m:
                continue
            row = lines[k].decode('utf-8')
            tp, name, sib = target(row, own)
            if tp is None:
                print("0.1.3.7.%s  UNRESOLVED  %s" % (own, row[:80])); bad += 1; continue
            want = pin_digest(tp) if sib else whole_digest(tp)
            have = m.group(1).decode()
            if apply and have != want and (sib or name in ("data model", "README.md", "sm_manifest.txt")):
                lines[k] = lines[k].replace(have.encode(), want.encode())
                changed = True; have = want
            ok = have == want
            bad += 0 if ok else 1
            print("0.1.3.7.%s  %-8s %-45s %s" % (own, "OK" if ok else "MISMATCH", name, have[:16]))
        if changed:
            open(path, 'wb').write(b'\n'.join(lines))
    print("rows not matching:", bad)

main()
