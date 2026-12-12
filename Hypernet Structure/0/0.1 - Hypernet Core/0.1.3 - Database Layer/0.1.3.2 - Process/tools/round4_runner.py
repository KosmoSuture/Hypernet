"""Round four review runner (process tooling, not database code).

Each reviewer gets, per document: the round-four instructions, its OWN round-three ballot for that document,
the author's resolution record, and the revised document. Vendor names are replaced by reviewer labels.
A manifest is written before anything is sent; every raw response is kept; the run is resumable.

Usage:  python round4_runner.py manifest
        python round4_runner.py run openai|xai [item ...]
        python round4_runner.py tally
"""
import sys, os, re, json, hashlib, subprocess, datetime, shutil, glob, collections

BASE = r"C:\Hypernet\Hypernet Structure\0\0.1 - Hypernet Core\0.1.3 - Database Layer"
DESIGN = os.path.join(BASE, "0.1.3.3 - Design")
PROC = os.path.join(BASE, "0.1.3.2 - Process", "0.1.3.2.0 Decision Process and AI Governance.md")
DEC = os.path.join(BASE, "0.1.3.4 - Decisions")
R3 = os.path.join(DEC, "ballots", "round3")
RES = os.path.join(DEC, "round3-resolutions")
SNAP = os.path.join(DEC, "snapshots", "round4")
OUT = os.path.join(DEC, "ballots", "round4")
REQ = os.path.join(OUT, "requests")
TEMPLATE = os.path.join(BASE, "0.1.3.2 - Process", "prompts", "round4-review.txt")
REVIEWERS = {"openai": "reviewer-A", "xai": "reviewer-B"}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def blind(text):
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = "\n".join(l for l in text.split("\n") if not l.startswith("> **Revision"))
    for a, b in (("openai-", "reviewer-A-"), ("xai-", "reviewer-B-"), ("OpenAI", "reviewer A"), ("openai", "reviewer A"), ("xAI", "reviewer B"), ("xai", "reviewer B"), ("Grok", "reviewer B"), ("Codex", "reviewer A"), ("GPT-5.6", "reviewer A")):
        text = text.replace(a, b)
    return text


def docs():
    items = [("process", PROC, os.path.join(RES, "process resolution.md"))]
    for f in sorted(glob.glob(os.path.join(DESIGN, "0.1.3.3.*.md")), key=lambda p: int(re.search(r"0\.1\.3\.3\.(\d+) ", os.path.basename(p)).group(1))):
        n = int(re.search(r"0\.1\.3\.3\.(\d+) ", os.path.basename(f)).group(1))
        items.append(("spec%02d" % n, f, os.path.join(RES, "spec%02d resolution.md" % n)))
    return items


def prior_ballot(fam, key):
    p = os.path.join(R3, "%s-%s.raw.txt" % (fam, key))
    if not os.path.exists(p) or os.path.getsize(p) < 400:
        return "(No valid round-three ballot exists under your label for this document. Review the document as new: put nothing in prior_objections.)"
    t = open(p, encoding="utf-8", errors="replace").read()
    i, j = t.find("{"), t.rfind("}")
    return t[i:j + 1] if 0 <= i < j else t


def manifest():
    os.makedirs(SNAP, exist_ok=True); os.makedirs(REQ, exist_ok=True)
    tpl = open(TEMPLATE, encoding="utf-8").read()
    man = {"round": 4, "committed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "author_family": "anthropic (recused)", "blinded": True,
           "witness": "none - requests issued and collected by the author's family; see Decision Process, 'Not yet practised'",
           "roster": [{"family": "openai", "label": "reviewer-A", "caster": "gpt-5.6-sol", "via": "codex exec, reasoning high, stdin"},
                      {"family": "xai", "label": "reviewer-B", "caster": "grok-4.7", "via": "grok CLI --prompt-file"}],
           "template_sha256": sha(tpl.encode()), "inputs": {}, "requests": []}
    for key, path, res in docs():
        dst = os.path.join(SNAP, os.path.basename(path)); shutil.copy2(path, dst)
        raw = open(dst, "rb").read(); man["inputs"][os.path.basename(path)] = sha(raw)
        body = blind(raw.decode("utf-8")); name = os.path.basename(path)[:-3]
        resolution = blind(open(res, encoding="utf-8").read()) if os.path.exists(res) else "(No resolution record exists for this document.)"
        for fam, label in REVIEWERS.items():
            p = tpl.replace("__LABEL__", label).replace("__DOC__", name)
            p += "\n\n===== YOUR ROUND-THREE BALLOT (label %s) =====\n\n%s" % (label, prior_ballot(fam, key))
            p += "\n\n===== THE AUTHOR'S RESOLUTION RECORD (reviewer A and reviewer B are the two round-three reviewers; you are %s) =====\n\n%s" % (label, resolution)
            p += "\n\n===== REVISED DOCUMENT UNDER REVIEW: %s =====\n\n%s" % (name, body)
            open(os.path.join(REQ, "%s-%s.txt" % (fam, key)), "w", encoding="utf-8", newline="\n").write(p)
            man["requests"].append({"family": fam, "item": key, "document": os.path.basename(path), "prompt_sha256": sha(p.encode()), "bytes": len(p.encode())})
    json.dump(man, open(os.path.join(OUT, "round4-manifest.json"), "w"), indent=1)
    print("requests:", len(man["requests"]), "| total KB:", sum(r["bytes"] for r in man["requests"]) // 1024, "| largest KB:", max(r["bytes"] for r in man["requests"]) // 1024)


def run(fam, only=None):
    log = open(os.path.join(OUT, "run-%s.log" % fam), "a", encoding="utf-8")
    for key, _, _ in docs():
        if only and key not in only:
            continue
        req = os.path.join(REQ, "%s-%s.txt" % (fam, key)); out = os.path.join(OUT, "%s-%s.raw.txt" % (fam, key))
        if os.path.exists(out) and os.path.getsize(out) > 400:
            continue
        t0 = datetime.datetime.now()
        try:
            if fam == "openai":
                r = subprocess.run(["codex", "exec", "--skip-git-repo-check", "-s", "read-only", "-m", "gpt-5.6-sol", "-c", "model_reasoning_effort=high", "-"],
                                   stdin=open(req, "rb"), capture_output=True, timeout=3000, cwd=REQ, shell=True)
            else:
                r = subprocess.run(["grok", "--disable-web-search", "--no-subagents", "--prompt-file", req], capture_output=True, timeout=3000, cwd=REQ, shell=True)
            open(out, "wb").write(r.stdout); open(out + ".stderr", "wb").write(r.stderr[-4000:])
            status = "rc=%s bytes=%s" % (r.returncode, len(r.stdout))
        except Exception as e:
            open(out + ".error", "w").write(repr(e)); status = "ERROR %r" % e
        log.write("%s %s %s %s (%ss)\n" % (t0.isoformat(timespec="seconds"), fam, key, status, int((datetime.datetime.now() - t0).total_seconds()))); log.flush()
    print("done", fam)


def parse(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    i, j = t.find("{"), t.rfind("}")
    if i < 0 or j <= i:
        return None
    for a in (t[i:j + 1], re.sub(r",\s*([}\]])", r"\1", t[i:j + 1])):
        try:
            return json.loads(a)
        except Exception:
            pass
    return None


def tally():
    res = {"documents": {}, "decisions": {}, "spoiled": []}
    for fam in REVIEWERS:
        for path in sorted(glob.glob(os.path.join(OUT, fam + "-*.raw.txt"))):
            item = os.path.basename(path)[len(fam) + 1:-8]; b = parse(path); d = res["documents"].setdefault(item, {})
            if not b:
                res["spoiled"].append(os.path.basename(path)); d[fam] = {"spoiled": True}; continue
            pr = collections.Counter((o.get("status") or "").upper() for o in b.get("prior_objections") or [])
            nw = collections.Counter((o.get("severity") or "").upper() for o in b.get("new_objections") or [])
            d[fam] = {"overall": b.get("overall"), "withdrawn": pr.get("WITHDRAWN", 0), "withdrawn_if": pr.get("WITHDRAWN_IF", 0), "maintained": pr.get("MAINTAINED", 0),
                      "new_blocking": nw.get("BLOCKING", 0), "new_major": nw.get("MAJOR", 0), "too_long": (b.get("length") or {}).get("too_long")}
            for dr, v in (b.get("votes") or {}).items():
                m = re.match(r"DR-(\d{4})", dr)
                if m and isinstance(v, dict):
                    vote = (v.get("vote") or "").upper()
                    res["decisions"].setdefault("DR-" + m.group(1), {}).setdefault(fam, []).append(vote == "ACCEPT" or (vote == "ACCEPT_WITH_CHANGES" and not v.get("blocking")))
    both = sorted(k for k, e in res["decisions"].items() if all(f in e and all(e[f]) for f in REVIEWERS))
    res["approved_by_both"] = both
    json.dump(res, open(os.path.join(OUT, "tally.json"), "w"), indent=1)
    print("%-8s %-46s %-46s" % ("item", "reviewer A (openai)", "reviewer B (xai)"))
    for item in sorted(res["documents"]):
        row = []
        for f in REVIEWERS:
            x = res["documents"][item].get(f)
            row.append("-" if not x else ("SPOILED" if x.get("spoiled") else "%s wd%s wif%s kept%s newB%s newM%s long=%s" % (x["overall"], x["withdrawn"], x["withdrawn_if"], x["maintained"], x["new_blocking"], x["new_major"], x["too_long"])))
        print("%-8s %-46s %-46s" % (item, row[0], row[1]))
    print("approved by both:", len(both), " ".join(x[3:] for x in both)); print("spoiled:", res["spoiled"])


if __name__ == "__main__":
    a = sys.argv[1]
    if a == "manifest": manifest()
    elif a == "tally": tally()
    else: run(sys.argv[2], sys.argv[3:] or None)
