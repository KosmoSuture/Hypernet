"""Explicit-state model of the link and disposition state tables of 0.1.3.3.14.

This program is a tool for proof. It is not database code.

The model has one participant and N links that name the participant in one role.
It makes each reachable state and examines these properties:

  P1  hard limit      The number of links with the disposition "reserved" or "accepted"
                      is not larger than the hard limit (D37, INV-DM4).
  P2  one row         For one current disposition, a maximum of one row of D36 applies.
  P3  no dead state   In a state in which no range can do a step by itself:
                      a) an ended link has no "reserved" or "accepted" disposition;
                      b) an active link with a hard limit has the disposition "accepted";
                      c) an ended participant has no "reserved" or "accepted" disposition.

Use:  python dm_model.py [draft6|draft7]
"""
import sys
from collections import deque

RULES = sys.argv[1] if len(sys.argv) > 1 else "draft7"
N = 2          # links
LIMIT = 1      # hard limit of the role
ORDER = {"none": 0, "proposed": 1, "active1": 2, "active2": 3, "ended": 4}
ACTIVE = ("active1", "active2")

# A state: (participant, links, hard)
#   participant: "absent" | "alive" | "ended"
#   link: (L, seenL, D, seenD)
#     L      state of the link in its home range. "active1" is the first active version.
#     seenL  the last version of the link that the range of the participant holds
#     D      the current disposition
#     seenD  the last disposition that the home range of the link holds


def rows(link, part, hard, count, withdraw):
    """The rows of D36 that apply. Each item is (new value, name)."""
    L, seenL, D, seenD = link
    alive = part == "alive"
    out = []
    if D == "notknown":
        r1 = seenL == "proposed" and alive and hard and count < LIMIT
        r2 = seenL in ACTIVE and alive and not hard
        # the policy can permit or not; the two cases are made separately
        if r1:
            out.append(("reserved", "permit"))
        if r2:
            out.append(("accepted", "permit"))
        if seenL != "none":
            # refused: the conditions of the two rows above are false
            out.append(("refused", "deny" if (r1 or r2) else "always"))
    elif D == "reserved":
        if RULES == "draft6":
            ok = seenL == "active1"          # the current version cites the record
        else:
            ok = seenL in ACTIVE             # the first active version cites the record
        if ok and alive and not withdraw:
            out.append(("accepted", "always"))
        if seenL == "ended" or withdraw or part == "ended":
            out.append(("released", "always"))
    elif D == "accepted":
        if withdraw or part == "ended" or seenL == "ended":
            out.append(("ended" if hard else "refused", "always"))
    elif D == "refused":
        if not hard and seenL in ACTIVE and alive:
            out.append(("accepted", "permit"))
    return out


def count_of(links, hard):
    return sum(1 for l in links if hard and l[2] in ("reserved", "accepted"))


def steps(state):
    """Yield (kind, label, new state). kind is "self" (a range does it with no new
    request of a person) or "request" (a person or a keeper asks)."""
    part, links, hard = state

    def put(i, link, p=part):
        ls = list(links)
        ls[i] = link
        return (p, tuple(ls), hard)

    if part == "absent":
        yield "request", "make participant", ("alive", links, hard)
    if part == "alive":
        yield "request", "end participant", ("ended", links, hard)
    for i, link in enumerate(links):
        L, seenL, D, seenD = link
        # the home range of the link
        if L == "none":
            # D14a (draft 7): with a hard limit, the participant must exist
            if not hard or part != "absent" or RULES == "draft6":
                yield "request", "propose", put(i, ("proposed", seenL, D, seenD))
        if L == "proposed":
            if not hard or seenD == "reserved":
                yield "request", "activate", put(i, ("active1", seenL, D, seenD))
            yield "request", "cancel", put(i, ("ended", seenL, D, seenD))
        if L in ACTIVE:
            if L == "active1":
                yield "request", "change", put(i, ("active2", seenL, D, seenD))
            yield "request", "end", put(i, ("ended", seenL, D, seenD))
            # D29 case 2: item 2 of D39 is false
            if hard and (seenD in ("released", "ended", "refused") or part == "ended"):
                yield "self", "end by a cause", put(i, ("ended", seenL, D, seenD))
        # delivery of records between the two ranges
        for v in ORDER:
            if ORDER[seenL] < ORDER[v] <= ORDER[L] and not (v == "active1" and L != "active1" and False):
                yield "self", "deliver link " + v, put(i, (L, v, D, seenD))
        if seenD != D:
            yield "self", "deliver disposition", put(i, (L, seenL, D, D))
        # the home range of the participant
        c = count_of(links, hard)
        for new, how in rows(link, part, hard, c, False):
            yield "self", "D36 " + D + " to " + new + " (" + how + ")", put(i, (L, seenL, new, seenD))
        if D in ("reserved", "accepted") and part == "alive":
            for new, how in rows(link, part, hard, c, True):
                if new != "accepted":
                    yield "request", "withdraw", put(i, (L, seenL, new, seenD))


def check(state, self_steps):
    part, links, hard = state
    bad = []
    if count_of(links, hard) > LIMIT:
        bad.append("P1 hard limit exceeded")
    c = count_of(links, hard)
    for link in links:
        for w in (False, True):
            r = rows(link, part, hard, c, w)
            sure = [x for x in r if x[1] == "always"]
            permit = [x for x in r if x[1] == "permit"]
            deny = [x for x in r if x[1] == "deny"]
            if len(sure) > 1 or len(permit) > 1 or len(deny) > 1 or (sure and (permit or deny)):
                bad.append("P2 two rows apply: %s" % (r,))
    if not self_steps:
        for L, seenL, D, seenD in links:
            if L == "ended" and D in ("reserved", "accepted"):
                bad.append("P3a ended link keeps " + D)
            if L in ACTIVE and hard and D != "accepted":
                bad.append("P3b active link with hard limit has disposition " + D)
            if part == "ended" and D in ("reserved", "accepted"):
                bad.append("P3c ended participant keeps " + D)
    return bad


def run(hard):
    start = ("absent", tuple(("none", "none", "notknown", "notknown") for _ in range(N)), hard)
    seen = {start: None}
    todo = deque([start])
    found = {}
    while todo:
        s = todo.popleft()
        nxt = list(steps(s))
        for b in check(s, [n for n in nxt if n[0] == "self"]):
            found.setdefault(b.split(":")[0], s)
        for kind, label, t in nxt:
            if t not in seen:
                seen[t] = (s, label)
                todo.append(t)
    return seen, found


def trace(seen, s):
    out = []
    while seen[s] is not None:
        s, label = seen[s]
        out.append(label)
    return list(reversed(out))


if __name__ == "__main__":
    total = 0
    fail = False
    for hard in (True, False):
        seen, found = run(hard)
        total += len(seen)
        print("rules=%s hard limit=%s links=%d states=%d" % (RULES, hard, N, len(seen)))
        for b, s in sorted(found.items()):
            fail = True
            print("  VIOLATION", b)
            print("    state:", s)
            print("    steps:", " > ".join(trace(seen, s)))
        if not found:
            print("  P1, P2, P3: no violation")
    print("RESULT:", "VIOLATION" if fail else "no violation in %d states" % total)
