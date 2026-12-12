"""Round three tally (process tooling, not database code).

Reads every raw response in ballots/round3, parses the JSON ballot, and writes:
  ballots/round3/tally.json   - machine-readable result
  prints a plain summary.
Rules applied (Decision Process 5.3): a reviewer approves a decision if it votes ACCEPT, or
ACCEPT_WITH_CHANGES with blocking == false. A response that does not parse is recorded as spoiled and
approves nothing. A decision is "approved by both" only when both non-author reviewers approve it in
every document where its text was voted on.
"""
import os, re, json, glob, collections

OUT = r"C:\Hypernet\Hypernet Structure\0\0.1 - Hypernet Core\0.1.3 - Database Layer\0.1.3.4 - Decisions\ballots\round3"
FAMS = ["openai", "xai"]


def parse(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    i, j = t.find("{"), t.rfind("}")
    if i < 0 or j < 0:
        return None
    s = t[i:j + 1]
    for attempt in (s, re.sub(r",\s*([}\]])", r"\1", s)):
        try:
            return json.loads(attempt)
        except Exception:
            pass
    return None


def approves(v):
    vote = (v.get("vote") or "").upper()
    return vote == "ACCEPT" or (vote == "ACCEPT_WITH_CHANGES" and not v.get("blocking"))


def main():
    res = {"documents": {}, "decisions": {}, "spoiled": []}
    for fam in FAMS:
        for path in sorted(glob.glob(os.path.join(OUT, fam + "-*.raw.txt"))):
            item = os.path.basename(path)[len(fam) + 1:-8]
            b = parse(path)
            d = res["documents"].setdefault(item, {})
            if b is None:
                res["spoiled"].append(os.path.basename(path)); d[fam] = {"spoiled": True}; continue
            objs = b.get("objections", [])
            sev = collections.Counter((o.get("severity") or "").upper() for o in objs)
            d[fam] = {"overall": b.get("overall"), "confidence": b.get("confidence"),
                      "blocking": sev.get("BLOCKING", 0), "major": sev.get("MAJOR", 0), "minor": sev.get("MINOR", 0),
                      "document": b.get("document")}
            for dr, v in (b.get("votes") or {}).items():
                m = re.match(r"DR-(\d{4})", dr)
                if not m or not isinstance(v, dict):
                    continue
                key = "DR-" + m.group(1)
                res["decisions"].setdefault(key, {}).setdefault(fam, []).append(
                    {"item": item, "vote": v.get("vote"), "blocking": bool(v.get("blocking")), "approves": approves(v)})
    both, one, none, partial = [], [], [], []
    for dr in sorted(res["decisions"]):
        e = res["decisions"][dr]
        st = {f: (all(x["approves"] for x in e[f]) if f in e else None) for f in FAMS}
        e["status"] = st
        if any(v is None for v in st.values()):
            partial.append(dr)
        elif all(st.values()):
            both.append(dr)
        elif any(st.values()):
            one.append(dr)
        else:
            none.append(dr)
    res["summary"] = {"approved_by_both": both, "approved_by_one": one, "approved_by_neither": none, "voted_by_only_one_reviewer_so_far": partial}
    json.dump(res, open(os.path.join(OUT, "tally.json"), "w"), indent=1)
    print("%-9s %-34s %-34s" % ("item", "openai", "xai"))
    for item in sorted(res["documents"]):
        row = []
        for f in FAMS:
            x = res["documents"][item].get(f)
            row.append("-" if x is None else ("SPOILED" if x.get("spoiled") else "%s B%s M%s m%s c%s" % (x["overall"], x["blocking"], x["major"], x["minor"], x["confidence"])))
        print("%-9s %-34s %-34s" % (item, row[0], row[1]))
    for k, v in res["summary"].items():
        print(k, len(v), ":", " ".join(x[3:] for x in v))
    print("spoiled:", res["spoiled"])


if __name__ == "__main__":
    main()
