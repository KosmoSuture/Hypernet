"""Third explicit-state model (two moves, with a return to the first range).

Added to the second model:
  P8  true named version  The named version of the participant for a record of its home range
                          is the last version of the participant.
  P9  handoff in the past Each handoff record has the handoff record before it in its past. An
                          erase record that a new home range adds has the handoff in its past.
The rules are those of draft 11 or draft 12. The home range goes from A to B, and then to A or to C.

Text of the second explicit-state model of 0.1.3.3.14: dispositions with a move, a change of keeper,
signed inputs of the keeper, and the named version.

This program is a tool for proof. It is not database code.

The model has one participant P, with a home range that can move one time from A to B, and
N links in a third range that name P in one role. It makes each reachable state.

  P1  hard limit      Not more than LIMIT links have "reserved" or "accepted" (D37, INV-DM4).
  P3  no dead state   When no range can do a step by itself: an ended link and an ended
                      participant keep no "reserved" or "accepted"; an active link with a
                      hard limit has "accepted".
  P4  record exists   When a case of D36a applies, a valid record for it exists: it has a
                      writer, a value for item 5 of D33, and causes that the rules permit.
  P6  no replay       A signed input of the keeper is good for one record only.
  P7  one signer list The first version of a link has one possible named version of P.

Use:  python dm_model3.py [draft11|draft12]
"""
import sys
from collections import deque

RULES = sys.argv[1] if len(sys.argv) > 1 else "draft12"
D10 = False
D11 = RULES == "draft11"
LIMIT = 1
MAXIDX = 4      # largest number of records in one disposition sequence
ORDER = {"none": 0, "proposed": 1, "active": 2, "ended": 3}

# state = (part, pv, home, ready, hasver, held, links, hard)
#   part    "absent" | "alive" | "ended"
#   pv      number of versions of P that are not the end version (1 or 2); the keeper of version n is n
#   home    "A" | "B" | "stuck"      the range that can write for P
#   ready   B added a "ready" record
#   hasver  the log of the home range contains a version of P
#   held    the largest version of P that the range of the links holds
#   link    (L, seenL, D, seenD, idx, wd, i5, hp, toks)
#     L, seenL   state of the link; the last state that the home range of P holds
#     D, seenD   current disposition; the last disposition that the range of the link holds
#     idx        number of records in the sequence
#     wd         the last record is a withdrawal
#     i5         item 5 of the last record (0 = none)
#     hp         the handoff is in the past of the last record, or P did not move
#     toks       signed "withdraw" inputs that the keeper made


def tok_key(D, i5, idx):
    # what the signature of a withdrawal covers
    if D10:
        return (D, i5)          # value, item 5 and purpose only (D30 of draft 10)
    return (D, i5, idx)         # also the record before it (D30 of draft 11)


def write(state, i, new, case, wd=False, newtok=None):
    """Return (new state, None) or (None, reason) if no valid record exists."""
    part, pv, home, ready, hasver, held, links, hard, moves, alog = state
    L, seenL, D, seenD, idx, _, i5, hp, toks = links[i]
    if home == "stuck":
        return None, "no range can write for the participant"
    # item 5 of D33
    if case in (5, 6):
        if part == "absent":
            n5 = 0
        elif D10 and not hasver:
            return None, "item 5 has no value: the new home range has no version of the participant in its log"
        else:
            n5 = pv
    else:
        n5 = i5
    # the cause that is a version of the link
    if case in (3, 6) and seenL == "ended" and D10:
        return None, "the cause is an ended version of a link in a different range, which D6a forbids"
    # the handoff as a cause
    if not hp:
        if D10 and idx > 0:
            return None, "the first record after the move must cite the handoff, and a later disposition record cites no other cause"
        hp = True
    if newtok is not None:
        toks = toks | {newtok}
    ls = list(links)
    ls[i] = (L, seenL, new, seenD, min(idx + 1, MAXIDX), wd, n5, hp, toks)
    return (part, pv, home, ready, hasver, held, tuple(ls), hard, moves, alog), None


def cases(state, i):
    """The case of D36a that the range does by itself. Returns a list of (new, case)."""
    part, pv, home, ready, hasver, held, links, hard, moves, alog = state
    L, seenL, D, seenD, idx, wd, i5, hp, toks = links[i]
    alive = part == "alive"
    out_of = {"reserved": "released", "accepted": "ended" if hard else "refused"}
    if D in out_of:
        if part == "ended":
            return [(out_of[D], 2)]
        if seenL == "ended":
            return [(out_of[D], 3)]
        if D == "reserved" and seenL == "active" and alive:
            return [("accepted", 4)]
        return []
    count = sum(1 for l in links if hard and l[2] in ("reserved", "accepted"))
    if D == "notknown":
        r = []
        if seenL == "proposed" and alive and hard and count < LIMIT:
            r.append(("reserved", 5))
        if seenL == "active" and alive and not hard:
            r.append(("accepted", 5))
        if seenL != "none":
            r.append(("refused", 6))      # the policy does not permit, or no row above applies
        return r
    if D == "refused" and not hard and not wd and seenL == "active" and alive and idx < MAXIDX:
        return [("accepted", 5)]
    return []


def steps(state):
    """Yield (kind, label, new state or None, reason)."""
    part, pv, home, ready, hasver, held, links, hard, moves, alog = state

    def st(**kw):
        d = dict(part=part, pv=pv, home=home, ready=ready, hasver=hasver, held=held, links=links, hard=hard,
                 moves=moves, alog=alog)
        d.update(kw)
        return (d["part"], d["pv"], d["home"], d["ready"], d["hasver"], d["held"], d["links"], d["hard"],
                d["moves"], d["alog"])

    def put(i, link):
        ls = list(links)
        ls[i] = link
        return st(links=tuple(ls))

    # the participant
    if part == "absent":
        yield "request", "make participant", st(part="alive", pv=1, hasver=True), None
    if part == "alive" and home != "stuck":
        yield "request", "end participant", st(part="ended", hasver=True), None
        if pv == 1:
            yield "request", "change keeper", st(pv=2, hasver=True), None
    # the moves: A to B, and then B to A or B to C
    if part != "absent" and moves < 2 and home in ("A", "B"):
        if not ready:
            yield "request", "ready record", st(ready=True), None
        else:
            moved = tuple(l[:7] + (False,) + l[8:] for l in links)
            if moves == 0:
                yield "request", "handoff A to B", st(home="B", hasver=False, links=moved, moves=1, alog=pv,
                                                      ready=False), None
            else:
                # is the first handoff in the past of the second handoff?
                chained = (not D11) or hasver or any(l[4] > 0 and l[7] for l in links)
                if not chained:
                    yield "viol", "P9 the second handoff does not have the first handoff in its past", None, None
                for target in ("A", "C"):
                    yield "request", "handoff B to " + target, st(home=target, hasver=False, links=moved,
                                                                  moves=2, ready=False), None
    # the named version of the participant for a record of the home range (D6a)
    if part != "absent" and moves == 2 and home == "A" and not hasver:
        named = alog if D11 else pv      # draft 11: the last version in the log of A. draft 12: the handoff
        if named != pv:
            yield "viol", "P8 the named version is version %d, and the last version is version %d" % (named, pv), None, None
    # an erase record as the first record of a new home range
    if part == "ended" and moves > 0 and not hasver and D11:
        yield "viol", "P9 an erase record of the new home range does not have the handoff in its past", None, None
    if held < pv and part != "absent":
        yield "self", "deliver participant version", st(held=held + 1), None

    for i, link in enumerate(links):
        L, seenL, D, seenD, idx, wd, i5, hp, toks = link
        # the home range of the link
        if L == "none" and held >= 1:
            choices = range(1, held + 1) if D10 else [held]
            for c in choices:
                yield "request", "propose, named version %d" % c, put(i, ("proposed",) + link[1:]), None
        if L == "proposed":
            if not hard or seenD == "reserved":
                yield "request", "activate", put(i, ("active",) + link[1:]), None
            yield "request", "cancel", put(i, ("cancelled",) + link[1:]), None
        if L == "active":
            yield "request", "end", put(i, ("ended",) + link[1:]), None
            if hard and (seenD in ("released", "ended", "refused") or part == "ended"):
                yield "self", "end by a cause", put(i, ("ended",) + link[1:]), None
        true_l = "ended" if L == "cancelled" else L
        for v in ORDER:
            if v == "active" and L == "cancelled":
                continue        # a cancelled link had no active version
            if ORDER[seenL] < ORDER[v] <= ORDER[true_l]:
                yield "self", "deliver link " + v, put(i, (L, v) + link[2:]), None
        if seenD != D:
            yield "self", "deliver disposition", put(i, (L, seenL, D, D) + link[4:]), None
        # the home range of the participant
        for new, case in cases(state, i):
            s, why = write(state, i, new, case)
            yield "self", "D36a case %d: %s to %s" % (case, D, new), s, why
        out_of = {"reserved": "released", "accepted": "ended" if hard else "refused"}
        if D in out_of and part == "alive":
            k = tok_key(D, i5, idx)
            s, why = write(state, i, out_of[D], 1, wd=True, newtok=k)
            yield "request", "withdraw", s, why
            if k in toks:
                yield "replay", "old withdrawal used again", s, why
        if D == "refused" and wd and not hard and seenL == "active" and part == "alive" and idx < MAXIDX:
            s, why = write(state, i, "accepted", 5)
            yield "request", "accept again", s, why


def run(hard, n):
    link = ("none", "none", "notknown", "notknown", 0, False, 0, True, frozenset())
    start = ("absent", 1, "A", False, False, 0, tuple(link for _ in range(n)), hard, 0, 0)
    seen = {start: None}
    todo = deque([start])
    found = {}
    while todo:
        s = todo.popleft()
        part, pv, home, ready, hasver, held, links, _, moves, alog = s
        nxt = list(steps(s))
        bad = []
        if sum(1 for l in links if hard and l[2] in ("reserved", "accepted")) > LIMIT:
            bad.append("P1 hard limit exceeded")
        names = [x[1] for x in nxt if x[1].startswith("propose")]
        if len(set(names)) > 1:
            bad.append("P7 more than one possible named version for one first version")
        for kind, label, t, why in nxt:
            if t is None and kind in ("self", "request"):
                bad.append("P4 no valid record (%s): %s" % (label.split(":")[0], why))
            if kind == "viol":
                bad.append(label)
            if kind == "replay" and t is not None:
                bad.append("P6 a signed withdrawal is valid for a second record")
        selfs = [x for x in nxt if x[0] == "self" and x[2] is not None]
        if not selfs:
            for l in links:
                if l[0] in ("ended", "cancelled") and l[1] == "ended" and l[2] in ("reserved", "accepted"):
                    bad.append("P3 ended link keeps " + l[2])
                if l[0] == "active" and hard and l[2] != "accepted":
                    bad.append("P3 active link with hard limit has disposition " + l[2])
                if part == "ended" and l[2] in ("reserved", "accepted"):
                    bad.append("P3 ended participant keeps " + l[2])
        for b in bad:
            found.setdefault(b, s)
        for kind, label, t, why in nxt:
            if t is not None and kind not in ("replay", "viol") and t not in seen:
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
    for hard, n in ((True, 2), (False, 1)):
        seen, found = run(hard, n)
        total += len(seen)
        print("rules=%s hard limit=%s links=%d states=%d" % (RULES, hard, n, len(seen)))
        for b, s in sorted(found.items()):
            fail = True
            print("  VIOLATION", b)
            print("    steps:", " > ".join(trace(seen, s)))
        if not found:
            print("  P1, P3, P4, P6, P7, P8, P9: no violation")
    print("RESULT:", "VIOLATION" if fail else "no violation in %d states" % total)
