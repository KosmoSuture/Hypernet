"""Verifier for a Vote Gateway round, version 0.3 (process tooling; specification 0.1.3.2.4, section 4).

    python vote_verify.py <round-file.json> [--as <family>]

Involves no model. Three results:

  FAILED                       the record is inconsistent with the round file or with itself
  CONSISTENT_NOT_QUALIFYING    the record is internally consistent, but one or more conditions for a round that
                               counts toward a decision are missing; each is listed
  VERIFIED                     consistent, run by reviewed component versions, and anchored on the remote

Exit status is 0 only for VERIFIED. In stage 0 even VERIFIED means: consistent, reviewed code, anchored, and
ONLY as trustworthy as whoever launched the gateway. It is not proof that a named model produced a ballot.
The --as value is recorded as a claim and is not authenticated in stage 0.
"""
import sys, os, json, subprocess, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:                    # python -I does not add the script's folder
    sys.path.insert(0, HERE)
import votelib as V

GIT = os.environ.get("HN_GIT") or "git"
REGISTRY = os.path.join(HERE, "roster-registry.json")
KEYGEN = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "System32", "OpenSSH", "ssh-keygen.exe")   # the Windows copy, by full path
APPROVED = os.path.join(HERE, "gateway-approved.json")
ANCHOR_REPO = os.environ.get("HN_ANCHOR_REPO", r"C:\Hypernet-audit-anchors")
PUBKEYS = os.path.join(HERE, "gateway-allowed-signers")   # public half of the gateway's signing key, installed by an administrator


def git(*a):
    try:
        return subprocess.run([GIT, "-C", ANCHOR_REPO] + list(a), stdin=subprocess.DEVNULL, capture_output=True, text=True, shell=False, timeout=180,
                              env=dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never"))
    except Exception as ex:                  # git missing or hung: reported as "could not be reached", never as success
        return subprocess.CompletedProcess(a, 1, "", repr(ex))


def main(argv):
    round_file = argv[1]; claimed = argv[argv.index("--as") + 1] if "--as" in argv else "unstated"
    fails, missing = [], []
    rnd = json.load(open(round_file, encoding="utf-8")); registry = json.load(open(REGISTRY, encoding="utf-8"))
    rdir = os.path.dirname(os.path.abspath(round_file)); out = os.path.join(rdir, str(rnd.get("round_id"))); lp = os.path.join(out, "ballot-log.jsonl")
    entries, err, torn = V.read_log(lp)
    if err:
        fails.append("log chain: " + err)
    if torn:
        fails.append("the log ends in a torn line")
    if not entries:
        print("FAILED\n - no log"); return 1
    for b in V.check_round(rnd, rdir, registry, rdir):
        fails.append("round file: " + b)
    if fails:
        print("FAILED"); [print(" -", f) for f in fails]; return 1
    o = entries[0]["data"] if entries[0]["type"] == "round_opened" else None
    if o is None or sum(1 for e in entries if e["type"] == "round_opened") != 1:
        fails.append("the log does not begin with exactly one round_opened entry")
    else:
        if o["round_sha256"] != V.round_hash(rnd):
            fails.append("the round file is not the one the round was opened with")
        if o.get("roster") != rnd["roster"] or o.get("author_family") != rnd["author_family"]:
            fails.append("roster or author in the log differ from the round file")
        comp = {k: o.get(k) for k in ("gateway_sha256", "votelib_sha256", "registry_sha256")}
        for e in entries:
            if e["type"] == "round_resumed" and any(e["data"].get(k) != comp[k] for k in comp):
                fails.append("a resumed run used different component versions from the opening run")
        if comp["registry_sha256"] != V.sha_file(REGISTRY) or comp["votelib_sha256"] != V.sha_file(os.path.join(HERE, "votelib.py")):
            fails.append("this verifier is running with a different registry or rule library from the round's; use the versions the round recorded")
        approved = json.load(open(APPROVED)) if os.path.exists(APPROVED) else {}
        for k, name in (("gateway_sha256", "gateway"), ("votelib_sha256", "votelib"), ("registry_sha256", "registry")):
            if comp[k] not in approved.get(name, []):
                missing.append("%s version %s is not on the reviewed list" % (name, str(comp[k])[:12]))
        if V.sha_file(os.path.abspath(__file__)) not in approved.get("verifier", []):
            missing.append("verifier version %s is not on the reviewed list" % V.sha_file(os.path.abspath(__file__))[:12])
    members = {m["family"]: m for m in V.members(rnd, registry)}; items = {i["id"]: i for i in rnd["items"]}
    state, problems = V.ballot_state(entries)
    fails += problems
    ballots = {}
    for f in members:
        for i in items:
            att = state.get((f, i), [])
            if not att:
                fails.append("no request was ever issued for %s/%s" % (f, i)); continue
            if len(att) > 2:
                fails.append("more than two attempts for %s/%s" % (f, i))
            expect = V.sha_bytes(V.build_request(rnd, rdir, rdir, items[i], members[f]).encode("utf-8"))
            good = None
            for a in att:
                rp = os.path.join(out, a.get("request_path") or "")
                if a["request_sha256"] != expect or not os.path.isfile(rp) or V.sha_file(rp) != expect:
                    fails.append("request %s/%s attempt %d is not what the round file produces, or its stored copy is missing or altered" % (f, i, a["attempt"]))
                if a["outcome"] is None:
                    fails.append("request %s/%s attempt %d has no recorded outcome" % (f, i, a["attempt"])); continue
                d = a["data"]
                if d.get("raw_path"):
                    tp = os.path.join(out, d["raw_path"])
                    if not os.path.isfile(tp) or V.sha_file(tp) != d.get("transport_sha256"):
                        fails.append("stored transport bytes for %s/%s attempt %d are missing or altered" % (f, i, a["attempt"]))
                if a["outcome"] == "response_recorded":
                    bp = os.path.join(out, d["ballot_path"])
                    if not os.path.isfile(bp) or V.sha_file(bp) != d["ballot_sha256"]:
                        fails.append("stored ballot for %s/%s is missing or altered" % (f, i)); continue
                    tp = os.path.join(out, d["raw_path"])
                    if os.path.isfile(tp):                 # the ballot text must be what the stored transport bytes yield (review GW-2: R4)
                        tb = open(tp, "rb").read()
                        if members[f]["adapter"] in ("codex", "grok"):
                            derived = tb.decode("utf-8", "replace")
                        else:
                            try:
                                j = json.loads(tb); derived = (j.get("response") if members[f]["adapter"] == "ollama" else j["choices"][0]["message"].get("content")) or ""
                            except Exception:
                                derived = None
                        if derived is None or derived.encode("utf-8") != open(bp, "rb").read():
                            fails.append("the ballot text for %s/%s is not what its stored transport bytes yield" % (f, i))
                    parsed = V.parse_ballot(open(bp, encoding="utf-8", errors="replace").read(), items[i]["decisions"])
                    if (parsed is not None) != bool(d.get("valid")):
                        fails.append("validity of the ballot for %s/%s differs from the log" % (f, i))
                    if a is not att[-1]:
                        fails.append("a request was issued after an answer had been recorded for %s/%s" % (f, i))
                    good = parsed
            ballots[(f, i)] = good
    for k in state:
        if k[0] not in members or k[1] not in items:
            fails.append("a request was issued outside the roster or the item list: %s/%s" % k)
    tallies = [e for e in entries if e["type"] == "tally"]
    if len(tallies) != 1 or V.canonical(V.tally(rnd, ballots)) != V.canonical(tallies[0]["data"]):
        fails.append("no single tally entry, or re-running the tally gives a different result")
    if entries[-1]["type"] != "round_closed" or sum(1 for e in entries if e["type"] == "round_closed") != 1:
        fails.append("the round is not closed exactly once at the end of the log")
    head = entries[-1]["hash"]
    rel = "vote-log/%s.json" % rnd["round_id"]
    fetched = git("fetch", "origin").returncode == 0
    branch = git("rev-parse", "--abbrev-ref", "origin/HEAD").stdout.strip() or "origin/main"
    add = git("log", branch, "--diff-filter=A", "--format=%H", "--", rel).stdout.strip().split("\n")[-1].strip() if fetched else ""
    if not fetched:
        missing.append("the anchor repository's remote could not be reached, so no anchor can be confirmed")
    elif not add:
        missing.append("no anchor for this round exists on the remote")
    else:
        try:
            a = json.loads(git("show", "%s:%s" % (add, rel)).stdout)
            want = {"round_id": rnd["round_id"], "log_head": head, "entries": len(entries), "gateway_sha256": o["gateway_sha256"],
                    "votelib_sha256": o["votelib_sha256"], "registry_sha256": o["registry_sha256"]}
            for k, v in want.items():
                if a.get(k) != v:
                    fails.append("the anchor first published on the remote disagrees with the round on '%s'" % k)
        except Exception:
            fails.append("the published anchor is unreadable")
    headf, sigf = os.path.join(out, "log-head.txt"), os.path.join(out, "log-head.txt.sig")
    if not (os.path.isfile(headf) and os.path.isfile(sigf) and os.path.isfile(PUBKEYS)):
        missing.append("the log head is not signed by the gateway's key (or the public key is not installed)")
    else:
        want_head = "hn-vote-log-head v1\nround_id %s\nentries %d\nlog_head %s\n" % (rnd["round_id"], len(entries), head)
        if open(headf, encoding="utf-8").read() != want_head:
            fails.append("the signed head file does not describe this log")
        else:
            try:
                rc = subprocess.run([KEYGEN, "-Y", "verify", "-f", PUBKEYS, "-I", "hn-gateway", "-n", "hn-vote", "-s", sigf], input=open(headf, "rb").read(), capture_output=True, shell=False, timeout=60).returncode
            except Exception:
                rc = 1
            if rc != 0:
                fails.append("the signature on the log head does not verify against the gateway's public key")
    if not (o or {}).get("author_authenticated"):
        missing.append("the author's family is not authenticated (all AI sessions share one login), so this round counts toward no decision")
    result = "FAILED" if fails else ("CONSISTENT_NOT_QUALIFYING" if missing else "VERIFIED")
    print("round:", rnd["round_id"], "| entries:", len(entries), "| log head:", head)
    print(result)
    for f in fails:
        print(" - fail:", f)
    for m in missing:
        print(" - missing:", m)
    try:
        with open(os.path.join(out, "verifications.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "log_head": head, "result": result,
                                "fails": fails, "missing": missing, "verifier_sha256": V.sha_file(os.path.abspath(__file__)),
                                "run_by_claimed": claimed, "authenticated": False}, sort_keys=True) + "\n")
    except OSError:                          # a reader without write access to the round folder can still verify it
        print(" - note: this verification was not recorded beside the round (no write access)")
    return 0 if result == "VERIFIED" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
