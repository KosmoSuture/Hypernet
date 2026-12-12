"""Shared rules for the Vote Gateway and its verifier (process tooling; specification 0.1.3.2.4).

Version 0.5 (0.5: an assembled request has a size limit), revised after two cross-vendor reviews (rounds GW-1 and GW-2). Everything here is deterministic.
No model is called from this file. 0.4: the tally no longer states a stage; the stage is recorded once, in the
round_opened entry, by the program that knows how it was run.
"""
import os, re, json, math, hashlib

VERSION = "0.5"
MAX_REQUEST_BYTES = 16 * 1024 * 1024      # one assembled request; a round may not exceed it by repeating references
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
VOTES = ("ACCEPT", "ACCEPT_WITH_CHANGES", "REJECT")
TIERS = ("T1", "T2", "T3")
BLIND_PAIRS = (("openai-", "reviewer-A-"), ("xai-", "reviewer-B-"), ("OpenAI", "reviewer A"), ("openai", "reviewer A"),
               ("xAI", "reviewer B"), ("xai", "reviewer B"), ("Grok", "reviewer B"), ("Codex", "reviewer A"), ("GPT-5.6", "reviewer A"))


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(path):
    return sha_bytes(open(path, "rb").read())


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def blind(text):
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = "\n".join(l for l in text.split("\n") if not l.startswith("> **Revision"))
    for a, b in BLIND_PAIRS:
        text = text.replace(a, b)
    return text


def safe_path(root, round_dir, p):
    """Inputs must be relative, and must resolve inside the approved root. Returns the real path or None."""
    if not isinstance(p, str) or os.path.isabs(p) or ":" in p:
        return None
    real = os.path.realpath(os.path.join(round_dir, p)); rootr = os.path.realpath(root)
    return real if os.path.commonpath([real, rootr]) == rootr and os.path.isfile(real) else None


def round_hash(rnd):
    return sha_bytes(canonical(rnd))


def members(rnd, registry):
    """The roster comes from the reviewed registry, never from the round file (review GW-1: R5/R3)."""
    return [dict(registry["families"][f], family=f) for f in rnd.get("roster", [])]


def check_round(rnd, round_dir, registry, root):
    """Returns reasons to refuse; empty means acceptable."""
    bad = []
    if not ID_RE.match(str(rnd.get("round_id", ""))):
        bad.append("round_id is missing or not a safe identifier")
    if rnd.get("tier") not in TIERS:
        bad.append("unknown tier")
    fams = rnd.get("roster", [])
    known = registry.get("families", {})
    if not isinstance(fams, list) or not fams or any(f not in known for f in fams):
        bad.append("the roster names a family that is not in the reviewed registry")
        return bad
    if rnd.get("author_family") not in registry.get("author_families", []):
        bad.append("author_family is missing or not in the reviewed registry")
    if rnd.get("author_family") in fams or known.get(rnd.get("author_family"), {}).get("vendor") in [known[f].get("vendor") for f in fams]:
        bad.append("the author's vendor family is on the voting roster")
    if len(set(fams)) != len(fams):
        bad.append("a family appears twice on the roster")
    if [f for f in fams if not known[f].get("votes")]:
        bad.append("the roster includes a family the registry marks as advisory")
    if rnd.get("tier") in ("T2", "T3") and len(fams) < 2:
        bad.append("tier %s needs at least two non-author families" % rnd.get("tier"))
    t = rnd.get("template", {})
    tp = safe_path(root, round_dir, t.get("path"))
    if not tp or sha_file(tp) != t.get("sha256"):
        bad.append("template missing, outside the approved root, or hash mismatch")
    ids = set()
    for it in rnd.get("items", []):
        iid = str(it.get("id", ""))
        if not ID_RE.match(iid) or iid in ids:
            bad.append("item id unsafe or duplicated: " + iid)
        ids.add(iid)
        decl = it.get("decisions")
        if not isinstance(decl, list) or any(not re.match(r"^DR-\d{4}$", str(d)) for d in decl) or len(set(decl)) != len(decl):
            bad.append("item %s: 'decisions' must list the exact decision identifiers put to a vote" % iid)
        for s in it.get("sections", []):
            if s.get("kind") == "own_prior_ballot":
                if "path" in s or set(s.get("per_family", {})) != set(fams) or set(s.get("per_family_sha256", {})) != set(fams):
                    bad.append("item %s: an own-prior-ballot section must give exactly one file and hash per roster family and no common path" % iid); continue
                pairs = [(s["per_family"][f], s["per_family_sha256"][f]) for f in fams]
            elif "path" in s and "per_family" not in s:
                pairs = [(s.get("path"), s.get("sha256"))]
            else:
                bad.append("item %s: a section is neither a common file nor a complete per-family set of own prior ballots" % iid); continue
            for p, h in pairs:
                fp = safe_path(root, round_dir, p)
                if not fp:
                    bad.append("input missing or outside the approved root: %s" % p)
                elif sha_file(fp) != h:
                    bad.append("hash mismatch for %s" % p)
    if not rnd.get("items"):
        bad.append("the round has no items")
    if not bad:                                    # every request this round would send must fit the size limit
        for it in rnd["items"]:
            for m in members(rnd, registry):
                try:
                    build_request(rnd, round_dir, root, it, m)
                except ValueError as ex:
                    bad.append("item %s for %s: %s" % (it["id"], m["family"], ex)); break
    return bad


def build_request(rnd, round_dir, root, item, member):
    """The gateway assembles what a voter sees. The template is the author's text: it is hashed, public and
    reviewable, and it is not blinded. Common sections are identical for every voter. The only per-voter
    content permitted is that voter's own earlier ballot."""
    parts, size = [], 0

    def add(chunk):
        nonlocal size
        size += len(chunk.encode("utf-8"))
        if size > MAX_REQUEST_BYTES:               # measured before the chunk is kept: nothing larger is ever assembled
            raise ValueError("the assembled request would exceed %d bytes" % MAX_REQUEST_BYTES)
        parts.append(chunk)

    tpl = open(safe_path(root, round_dir, rnd["template"]["path"]), encoding="utf-8").read()
    add(tpl.replace("__LABEL__", member["label"]).replace("__DOC__", str(item.get("title", item["id"]))))
    for s in item["sections"]:
        p = s["path"] if "path" in s else s["per_family"][member["family"]]
        fp = safe_path(root, round_dir, p)
        if os.path.getsize(fp) > MAX_REQUEST_BYTES:
            raise ValueError("the assembled request would exceed %d bytes" % MAX_REQUEST_BYTES)
        raw = open(fp, encoding="utf-8", errors="replace").read()
        if s.get("kind") == "own_prior_ballot":
            b = extract_object(raw)
            raw = json.dumps(b, indent=1, ensure_ascii=False) if b is not None else "(No valid earlier ballot exists under your label for this item. Put nothing in prior_objections.)"
        if s.get("blind", True):
            raw = blind(raw)
        add("\n\n===== %s =====\n\n%s" % (str(s.get("heading", "SECTION")).replace("__LABEL__", member["label"]), raw))
    return "".join(parts)


def extract_object(text):
    """The ballot is the one top-level JSON object in the answer that carries a "votes" field. If the answer
    holds none, or more than one, there is no ballot (reviews GW-1 R10, GW-2 R11)."""
    text = re.sub(r"(?s)<think>.*?</think>", "", text)
    dec = json.JSONDecoder(); i = text.find("{"); found = []
    while i != -1:
        try:
            obj, end = dec.raw_decode(text, i)
            if isinstance(obj, dict) and "votes" in obj:
                found.append(obj)
            i = text.find("{", end)          # skip past the object just read, so nested objects are not re-read
            continue
        except Exception:
            pass
        i = text.find("{", i + 1)
    return found[0] if len(found) == 1 else None


def parse_ballot(text, declared=None):
    """Returns a ballot reduced to validated fields, or None. A malformed ballot is unusable; it never crashes
    the tally and never approves anything. Votes on decisions the round did not declare are not counted and are
    reported (reviews GW-1 R15, GW-2 R3 and R8)."""
    b = extract_object(text)
    if b is None or not isinstance(b.get("votes"), dict):
        return None
    votes, ignored = {}, []
    for k, v in b["votes"].items():
        m = re.match(r"^DR-(\d{4})$", str(k).strip())
        if not m or not isinstance(v, dict) or str(v.get("vote", "")).upper() not in VOTES or not isinstance(v.get("blocking", False), bool):
            return None
        d = "DR-" + m.group(1)
        if declared is not None and d not in declared:
            ignored.append(d); continue
        votes[d] = {"vote": str(v["vote"]).upper(), "blocking": v.get("blocking")}
    bad_shape = []
    def sev(lst, key):
        if lst is None:
            return []
        if not isinstance(lst, list) or any(not isinstance(o, dict) for o in lst):
            bad_shape.append(key); return []
        return [str(o.get(key, "")).upper() for o in lst]
    prior = sev(b.get("prior_objections"), "status")
    new = sev(b.get("new_objections") if "new_objections" in b else b.get("objections"), "severity")
    if bad_shape:
        return None
    length = b.get("length") if isinstance(b.get("length"), dict) else {}
    return {"overall": str(b.get("overall", "")).upper() if str(b.get("overall", "")).upper() in VOTES else None, "votes": votes,
            "withdrawn": prior.count("WITHDRAWN"), "withdrawn_if": prior.count("WITHDRAWN_IF"), "maintained": prior.count("MAINTAINED"),
            "new_blocking": new.count("BLOCKING"), "new_major": new.count("MAJOR"), "too_long": length.get("too_long") if isinstance(length.get("too_long"), bool) else None,
            "ignored_votes": sorted(ignored)}


def approves(v):
    """ACCEPT approves. ACCEPT_WITH_CHANGES approves only when the ballot says explicitly that the change is
    not blocking (review GW-1: R8). Anything else does not."""
    return v["vote"] == "ACCEPT" or (v["vote"] == "ACCEPT_WITH_CHANGES" and v.get("blocking") is False)


def threshold(tier, n):
    return (n // 2) + 1 if tier == "T1" else max(math.ceil(2 * n / 3), 2)


def tally(rnd, ballots):
    """ballots: {(family, item_id): validated ballot or None}. Deterministic."""
    fams = list(rnd["roster"]); need = threshold(rnd["tier"], len(fams))
    docs, dec, blocked = {}, {}, {}
    for it in rnd["items"]:
        row = {}
        for f in fams:
            b = ballots.get((f, it["id"]))
            for d in it["decisions"]:                      # a declared decision with no usable vote is a non-approval
                dec.setdefault(d, {}).setdefault(f, [])
            if b is None:
                row[f] = {"ballot": "none"}
                for d in it["decisions"]:
                    dec[d][f].append(False)
                continue
            row[f] = dict({k: b[k] for k in ("overall", "withdrawn", "withdrawn_if", "maintained", "new_blocking", "new_major", "too_long", "ignored_votes")}, ballot="valid")
            listed_block = (b["maintained"] + b["withdrawn_if"] + b["new_blocking"]) > 0
            for d in it["decisions"]:
                v = b["votes"].get(d)
                dec[d][f].append(bool(v) and approves(v))
                # A family blocks only by listing a blocking objection or by marking its vote as blocking.
                # A plain non-approval withholds that family's vote and does nothing more (review GW-2: R3).
                if listed_block or (v and v.get("blocking") is True):
                    blocked.setdefault(d, set()).add(f)
        docs[it["id"]] = row
    decisions = {}
    for d in sorted(dec):
        ok = sorted(f for f in fams if dec[d].get(f) and all(dec[d][f]))
        decisions[d] = {"approving_families": ok, "approvals": len(ok), "vote_threshold_met": len(ok) >= need,
                        "families_with_open_blocking_objections": sorted(blocked.get(d, [])),
                        "passes_vote_stage": len(ok) >= need and not blocked.get(d)}
    return {"votelib_version": VERSION, "counts_toward_a_decision": False, "eligible_families": fams, "threshold": need, "tier": rnd["tier"], "documents": docs, "decisions": decisions,
            "passing_vote_stage": sorted(d for d, e in decisions.items() if e["passes_vote_stage"]),
            "note": "Passing the vote stage is necessary and not sufficient. A decision also needs a round that qualifies as VERIFIED, every blocking objection closed by its objector or the founder, and the founder's signature where its tier requires one."}


def chain_hash(prev, body):
    return sha_bytes(prev.encode("ascii") + canonical(body))


def read_log(path):
    """Returns (entries, error, torn_tail). A final line that is not complete JSON is a torn write from a crash:
    it is reported, not treated as an entry (review GW-1: R7)."""
    entries, prev, torn = [], "0" * 64, False
    if not os.path.exists(path):
        return entries, None, False
    lines = open(path, encoding="utf-8").read().split("\n")
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            e = json.loads(line)
        except Exception:
            if n >= len([l for l in lines if l.strip()]):
                torn = True; break
            return entries, "line %d is not valid JSON" % n, False
        body = {k: v for k, v in e.items() if k != "hash"}
        if e.get("prev") != prev or e.get("seq") != len(entries) + 1 or chain_hash(prev, body) != e.get("hash"):
            return entries, "chain broken at entry %d" % n, False
        entries.append(e); prev = e["hash"]
    return entries, None, torn


def ballot_state(entries):
    """Per (family, item): attempts, each with exactly one terminal outcome. Returns (state, problems)."""
    st, problems = {}, []
    for e in entries:
        d = e["data"]
        if e["type"] == "request_issued":
            k = (d["family"], d["item"]); a = st.setdefault(k, [])
            if d["attempt"] != len(a) + 1 or (a and a[-1]["outcome"] is None):
                problems.append("attempt numbering or missing outcome before a new request: %s/%s" % k)
            a.append({"attempt": d["attempt"], "request_sha256": d["request_sha256"], "request_path": d.get("request_path"), "outcome": None})
        elif e["type"] in ("response_recorded", "request_failed"):
            k = (d["family"], d["item"]); a = st.get(k, [])
            if not a or a[-1]["attempt"] != d["attempt"] or a[-1]["outcome"] is not None:
                problems.append("an outcome was recorded with no open request before it: %s/%s" % k); continue
            a[-1]["outcome"] = e["type"]; a[-1]["data"] = d
    return st, problems
