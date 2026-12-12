"""Round three review runner (process tooling, not database code).

Builds one blinded request per (reviewer, document), records a manifest before any request is sent,
runs the requests one at a time, and stores every raw response, including failures.
Resumable: a request whose response file already exists and is non-empty is skipped.

Usage:  python round3_runner.py manifest          # freeze snapshots, write prompts and manifest, send nothing
        python round3_runner.py run openai|xai    # issue that reviewer's requests in order
"""
import sys, os, re, json, hashlib, subprocess, datetime, shutil, glob

BASE = r"C:\Hypernet\Hypernet Structure\0\0.1 - Hypernet Core\0.1.3 - Database Layer"
DESIGN = os.path.join(BASE, "0.1.3.3 - Design")
PROC = os.path.join(BASE, "0.1.3.2 - Process", "0.1.3.2.0 Decision Process and AI Governance.md")
DEC = os.path.join(BASE, "0.1.3.4 - Decisions")
SNAP = os.path.join(DEC, "snapshots", "round3")
OUT = os.path.join(DEC, "ballots", "round3")
REQ = os.path.join(OUT, "requests")
TEMPLATE = os.path.join(BASE, "0.1.3.2 - Process", "prompts", "round3-review.txt")
REVIEWERS = {"openai": "reviewer-A", "xai": "reviewer-B"}   # label shown to the model; no vendor names in the pack


def sha(b):
    return hashlib.sha256(b).hexdigest()


def blind(text):
    """Remove author identity, revision notes that name reviewers or vote counts, and frontmatter."""
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = "\n".join(l for l in text.split("\n") if not l.startswith("> **Revision"))
    return text


def docs():
    items = [("process", PROC)]
    for f in sorted(glob.glob(os.path.join(DESIGN, "0.1.3.3.*.md")),
                    key=lambda p: int(re.search(r"0\.1\.3\.3\.(\d+) ", os.path.basename(p)).group(1))):
        n = re.search(r"0\.1\.3\.3\.(\d+) ", os.path.basename(f)).group(1)
        items.append(("spec%02d" % int(n), f))
    return items


def manifest():
    os.makedirs(SNAP, exist_ok=True); os.makedirs(REQ, exist_ok=True)
    tpl = open(TEMPLATE, encoding="utf-8").read()
    man = {"round": 3, "committed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
           "author_family": "anthropic (recused)", "blinded": True,
           "witness": "none - self-collected by the author's family; see Decision Process 7.1",
           "roster": [{"family": "openai", "label": "reviewer-A", "caster": "gpt-5.6-sol", "via": "codex exec, reasoning high, stdin", "votes": True},
                      {"family": "xai", "label": "reviewer-B", "caster": "grok-4.7", "via": "grok CLI --prompt-file", "votes": True},
                      {"family": "google", "votes": False, "reason": "Gemini API credits depleted"},
                      {"family": "local qwen / gemma", "votes": False, "reason": "advisory, uncalibrated; context too small for these packs"}],
           "template_sha256": sha(tpl.encode()), "inputs": {}, "requests": []}
    snap = {}
    for key, path in docs():
        dst = os.path.join(SNAP, os.path.basename(path))
        shutil.copy2(path, dst)
        raw = open(dst, "rb").read()
        man["inputs"][os.path.basename(path)] = sha(raw)
        snap[key] = (os.path.basename(path), blind(raw.decode("utf-8")))
    overview = snap["spec00"][1]
    for fam, label in REVIEWERS.items():
        for key, (name, body) in snap.items():
            p = tpl.replace("__LABEL__", label).replace("__DOC__", name[:-3])
            if key not in ("process", "spec00"):
                p += "\n\n===== CONTEXT (authority, already reviewed separately): 0.1.3.3.0 Architecture Overview =====\n\n" + overview
            p += "\n\n===== DOCUMENT UNDER REVIEW: " + name[:-3] + " =====\n\n" + body
            fn = os.path.join(REQ, "%s-%s.txt" % (fam, key))
            open(fn, "w", encoding="utf-8", newline="\n").write(p)
            man["requests"].append({"family": fam, "item": key, "document": name, "prompt_sha256": sha(p.encode()), "bytes": len(p.encode())})
    json.dump(man, open(os.path.join(OUT, "round3-manifest.json"), "w"), indent=1)
    print("manifest written:", len(man["requests"]), "requests,", sum(r["bytes"] for r in man["requests"]) // 1024, "KB total")


def run(fam):
    log = open(os.path.join(OUT, "run-%s.log" % fam), "a", encoding="utf-8")
    for key, _ in docs():
        req = os.path.join(REQ, "%s-%s.txt" % (fam, key))
        out = os.path.join(OUT, "%s-%s.raw.txt" % (fam, key))
        if os.path.exists(out) and os.path.getsize(out) > 200:
            continue
        t0 = datetime.datetime.now()
        try:
            if fam == "openai":
                cmd = ["codex", "exec", "--skip-git-repo-check", "-s", "read-only", "-m", "gpt-5.6-sol", "-c", "model_reasoning_effort=high", "-"]
                r = subprocess.run(cmd, stdin=open(req, "rb"), capture_output=True, timeout=2400, cwd=REQ, shell=True)
            else:
                cmd = ["grok", "--disable-web-search", "--no-subagents", "--prompt-file", req]
                r = subprocess.run(cmd, capture_output=True, timeout=2400, cwd=REQ, shell=True)
            open(out, "wb").write(r.stdout)
            open(out + ".stderr", "wb").write(r.stderr[-4000:])
            status = "rc=%s bytes=%s" % (r.returncode, len(r.stdout))
        except Exception as e:
            open(out + ".error", "w").write(repr(e))
            status = "ERROR %r" % e
        log.write("%s %s %s %s (%ss)\n" % (t0.isoformat(timespec="seconds"), fam, key, status, int((datetime.datetime.now() - t0).total_seconds())))
        log.flush()
    print("done", fam)


if __name__ == "__main__":
    if sys.argv[1] == "manifest":
        manifest()
    else:
        run(sys.argv[2])
