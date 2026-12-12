"""Fourth explicit-state model of 0.1.3.3.14: the rules as DRAFT 23 states them.

This program is a tool for proof. It is not database code.

Difference from dm_model.py, dm_model2.py and dm_model3.py: those programs keep a summary of each
link (its state, its disposition). This program keeps the RECORDS. Each range has a log. Each record
has its causes (D43) and its height (D43). A range decides only from the records that it holds, at
its held cut (D36a). Thus the program can compute cuts, closed cuts and smallest closed cuts (D44),
and it can test a rule "at each closed cut".

Use:   python dm_model4.py list
       python dm_model4.py <scenario> [<scenario> ...]
       python dm_model4.py all
       python dm_model4.py ranks         (D13, D14, D32: arithmetic only)
       python dm_model4.py mutations     (puts nine faults into the rules; each fault must give a violation)

A line "VIOLATION" is a property that is false in a reachable state. The program prints the steps and
the logs. A line "OBSERVATION" is a state that the text permits and that a reader must know. It is not
a violation of a property that the document states.

WHERE EACH RULE IS  (search for the D-number in this file)
  D6a   named version                       named()
  D13, D14, D14a, D21, D41  first version   requests(), part "propose"
  D24   state table                          requests() makes the versions; check_cut() part "D24" tests them
  D29   end by a cause                       d29()  (home range, D36a step 1);  d29_valid() (a receiving range)
  D32   superseded                           sup_def() = the definition;  sup_test() = the test with one cut
  D33, D34, D35, D36  disposition table      seq_rows(), check_cut() part "D34/D36"
  D36a  one record for each position         successors() = one item;  closure() = steps 1 to 3;
                                             step1(), step2(), build_disp() = the table of six items
  D37   count for a hard limit               count_below()
  D38   effective disposition                View.eff()
  D39   a link is active                     View.active()
  D42   move                                 requests(), parts "ready" and "handoff";  View.homehead()
  D43   causes and height                    append()  (height = 1 + largest height of the causes)
  D44   cut, closed cut, smallest closed cut closed(), scc(), check_cut() part "C2"
  INV-DM1 to INV-DM6                         check_cut()

ABSTRACTIONS (each one is a limit of the result; the README lists them)
  - Signatures and keys are not in the model. A request is a record that has each necessary signature.
    The one rule about a keeper that the model keeps: a named version that is "ended" gives no keeper
    (D6a), with the exception of D42.
  - Each link type is a root record of the genesis set (D18). Thus a type version is a cause of
    height 0 and no log contains a version of a type.
  - "The policy permits" (D36) is a table: (participant, number of the named version) -> yes or no.
  - The consent rule is "anchor only" (D25). D26 does not apply.
  - The number of the items that a range took (a part of the state in D36a) is not in the model.
    No rule of the document reads it. Thus a rejected request makes no new state here.
  - No erase record (D40). No payload. No views (D46 to D49).
"""
import sys
import time
from collections import deque
from itertools import product

# ----------------------------------------------------------------------------------------------
# Configuration of one scenario
# ----------------------------------------------------------------------------------------------


class Cfg:
    def __init__(self, name, about):
        self.name = name
        self.about = about
        self.ranges = ("P", "L")
        self.roots = {"T": 0}     # root type -> the first home range that D22 gives for its address
        self.objects = {}         # object -> first home range (D22)
        self.types = {}           # link type -> rules (D17); each link type is also a root record
        self.links = {}           # link -> anchor, type, roles, ranks that a writer can try
        self.maxrank = 2          # the largest rank (0.1.3.3.1 gives it; here a bound)
        self.maxver = {}          # entity -> largest number of versions with the state "active" (bound)
        self.policy = {}          # (participant, version number) -> False where the policy refuses
        self.maxseq = 4           # largest length of a disposition sequence that a keeper input can extend
        self.keeper_seqs = ()     # sequences for which the keeper gives inputs ("withdraw", "accept again")
        self.movers = ()          # entities that can move (D42)
        self.max_handoff = 0
        self.max_ready = 0        # "ready" records for one entity in one range (bound)
        self.track_inputs = False  # keep the set of the items that each range took (for the order study)
        self.no_end = ()          # entities for which the model makes no request "end" (bound)


def ltype(hard=None, ends=False, repl=False, replaces=False, absent_ok=False):
    return dict(hard=hard or {}, ends=ends, repl=repl, replaces=replaces, absent_ok=absent_ok)


def link(anchor, typ, roles, ranks=(1,)):
    return dict(anchor=anchor, type=typ, roles=tuple(roles), ranks=tuple(ranks))


def scenario(name):
    if name == "hard":
        c = Cfg(name, "2 ranges; 1 participant p (2 versions); 2 links with a hard limit of 1; withdraw")
        c.roots.update(AN=1, LT=1)
        c.objects = {"p": 0}
        c.types = {"LT": ltype(hard={"r": 1})}
        c.links = {"l1": link("AN", "LT", [("r", "p")]), "l2": link("AN", "LT", [("r", "p")])}
        c.maxver = {"p": 2}
        c.keeper_seqs = (("p", "l1"), ("p", "l2"))
    elif name == "hard3":
        c = Cfg(name, "2 ranges; 1 participant p (1 version); 3 links with a hard limit of 2; no withdraw; "
                      "no request 'end' for l2, l3 and p")
        c.roots.update(AN=1, LT=1)
        c.objects = {"p": 0}
        c.types = {"LT": ltype(hard={"r": 2})}
        c.links = {"l1": link("AN", "LT", [("r", "p")]), "l2": link("AN", "LT", [("r", "p")]),
                   "l3": link("AN", "LT", [("r", "p")])}
        c.no_end = ("l2", "l3", "p")
    elif name == "hard-ends":
        c = Cfg(name, "as 'hard', 1 version of p; the link type says: the link ends when a participant ends; "
                      "link l1 can have 2 versions 'active'")
        c.roots.update(AN=1, LT=1)
        c.objects = {"p": 0}
        c.types = {"LT": ltype(hard={"r": 1}, ends=True)}
        c.links = {"l1": link("AN", "LT", [("r", "p")]), "l2": link("AN", "LT", [("r", "p")])}
        c.maxver = {"l1": 2}
        c.keeper_seqs = (("p", "l1"), ("p", "l2"))
    elif name == "hard-policy":
        c = Cfg(name, "as 'hard'; the policy of version 1 of p refuses, the policy of version 2 permits")
        c.roots.update(AN=1, LT=1)
        c.objects = {"p": 0}
        c.types = {"LT": ltype(hard={"r": 1})}
        c.links = {"l1": link("AN", "LT", [("r", "p")]), "l2": link("AN", "LT", [("r", "p")])}
        c.maxver = {"p": 2}
        c.policy = {("p", 1): False}
        c.keeper_seqs = (("p", "l1"),)
    elif name == "soft":
        c = Cfg(name, "2 ranges; 1 participant p (2 versions) that can be absent; 2 links with no hard limit, "
                      "role 'any object'; withdraw and 'accept again' for l1; the policy of version 2 of p refuses")
        c.roots.update(AN=1, LT=1)
        c.objects = {"p": 0}
        c.types = {"LT": ltype(absent_ok=True)}
        c.links = {"l1": link("AN", "LT", [("r", "p")]), "l2": link("AN", "LT", [("r", "p")])}
        c.maxver = {"p": 2}
        c.policy = {("p", 2): False}
        c.maxseq = 5
        c.keeper_seqs = (("p", "l1"),)
    elif name in ("repl", "repl-ends", "repl-p", "repl-rank"):
        # o = the old link. R = the "replaces" link: role "new" names the object p, role "old" names o.
        c = Cfg(name, "")
        c.roots.update(AN=1, OT=1, RT=1)
        c.objects = {"p": 0}
        c.types = {"OT": ltype(repl=True, absent_ok=True),
                   "RT": ltype(hard={"new": 1}, replaces=True)}
        c.links = {"o": link("AN", "OT", [("r", "AN")]),
                   "r": link("AN", "RT", [("new", "p"), ("old", "o")], ranks=(2,))}
        c.keeper_seqs = (("p", "r"),)
        c.about = ("2 ranges; old link o and 'replaces' link R in range L; object p in range P fills 'new' "
                   "with a hard limit of 1; the keeper of p can withdraw; largest rank 2")
        if name == "repl-ends":
            c.types["RT"] = ltype(ends=True, replaces=True)
            c.keeper_seqs = ()
            c.about = ("as 'repl', but the type 'replaces' has no hard limit and says: the link ends when a "
                       "participant ends")
        if name == "repl-p":
            c.roots["AP"] = 0
            c.links["r"] = link("AP", "RT", [("new", "p"), ("old", "o")], ranks=(2,))
            c.about = "as 'repl', but the 'replaces' link R is in range P (the range of p), and o is in range L"
        if name == "repl-rank":
            c.maxrank = 3
            c.links["o"] = link("AN", "OT", [("r", "AN")], ranks=(1, 2, 3))
            c.links["r"] = link("AN", "RT", [("new", "p"), ("old", "o")], ranks=(1, 2, 3))
            c.keeper_seqs = ()
            c.no_end = ("p",)
            c.about = ("as 'repl', largest rank 3; the writer tries each rank 1, 2, 3 for o and for R; "
                       "no withdraw, no end of p")
    elif name == "repl-po":
        c = Cfg(name, "2 ranges; object p in P; old link o in L names p with a hard limit of 1; 'replaces' link R "
                      "in L names p as 'new' with a hard limit of 1; the keeper of p can withdraw from R")
        c.roots.update(AN=1, OT=1, RT=1)
        c.objects = {"p": 0}
        c.types = {"OT": ltype(hard={"r": 1}, repl=True), "RT": ltype(hard={"new": 1}, replaces=True)}
        c.links = {"o": link("AN", "OT", [("r", "p")]),
                   "r": link("AN", "RT", [("new", "p"), ("old", "o")], ranks=(2,))}
        c.keeper_seqs = (("p", "r"),)
        c.no_end = ("o",)
    elif name == "repl2":
        c = Cfg(name, "2 ranges; largest rank 3; old link o and 'replaces' link R (rank 2) in L; a second "
                      "'replaces' link R2 (rank 3) in P names R as 'old'; no hard limit; no request 'end' for o")
        c.maxrank = 3
        c.roots.update(AN=1, AP=0, OT=1, RT1=1, RT2=1)
        c.types = {"OT": ltype(repl=True, absent_ok=True),
                   "RT1": ltype(replaces=True, repl=True, absent_ok=True),
                   "RT2": ltype(replaces=True, absent_ok=True)}
        c.links = {"o": link("AN", "OT", [("r", "AN")]),
                   "r": link("AN", "RT1", [("new", "AN"), ("old", "o")], ranks=(2,)),
                   "r2": link("AP", "RT2", [("new", "AP"), ("old", "r")], ranks=(3,))}
        c.no_end = ("o",)
    elif name == "repl3":
        c = Cfg(name, "3 ranges; object p in P; old link o in L; 'replaces' link R in Q with a hard limit of 1 "
                      "on 'new'; the keeper of p can withdraw; no request 'end' for o and R")
        c.ranges = ("P", "L", "Q")
        c.roots.update(AN=1, AQ=2, OT=1, RT=1)
        c.objects = {"p": 0}
        c.types = {"OT": ltype(repl=True, absent_ok=True),
                   "RT": ltype(hard={"new": 1}, replaces=True)}
        c.links = {"o": link("AN", "OT", [("r", "AN")]),
                   "r": link("AQ", "RT", [("new", "p"), ("old", "o")], ranks=(2,))}
        c.keeper_seqs = (("p", "r"),)
        c.no_end = ("o", "r", "p")
    elif name in ("handoff", "handoff2"):
        c = Cfg(name, "2 ranges A, B; entity e starts in A and moves (3 handoff records, 1 'ready' record for "
                      "each range); link l1 below e names e with a hard limit of 1; withdraw")
        c.ranges = ("A", "B")
        c.roots.update(LT=0)
        c.objects = {"e": 0}
        c.types = {"LT": ltype(hard={"r": 1})}
        c.links = {"l1": link("e", "LT", [("r", "e")])}
        c.movers = ("e",)
        c.max_handoff = 3
        c.max_ready = 1
        c.keeper_seqs = (("e", "l1"),)
        if name == "handoff2":
            c.about = ("2 ranges A, B; entity e (2 versions) moves (2 handoff records); 2 links below e, l1 with "
                       "a hard limit names e; l2 has no request 'activate'; no withdraw")
            c.links["l2"] = link("e", "LT", [("r", "e")])
            c.max_handoff = 2
            c.maxver = {"e": 2}
            c.keeper_seqs = ()
            c.no_end = ("l1",)
            c.no_activate = ("l2",)
    elif name == "det":
        c = Cfg(name, "as 'hard' with 1 version of p; the program keeps the set of the items that each range took")
        c.roots.update(AN=1, LT=1)
        c.objects = {"p": 0}
        c.types = {"LT": ltype(hard={"r": 1})}
        c.links = {"l1": link("AN", "LT", [("r", "p")]), "l2": link("AN", "LT", [("r", "p")])}
        c.keeper_seqs = (("p", "l1"),)
        c.track_inputs = True
        c.no_end = ("l2",)
    else:
        raise SystemExit("unknown scenario " + name)
    return c


SCENARIOS = ["hard", "hard3", "hard-ends", "hard-policy", "soft", "repl", "repl-ends", "repl-p", "repl-po",
             "repl-rank", "repl2", "repl3",
             "handoff", "handoff2", "det"]

# ----------------------------------------------------------------------------------------------
# Tables of the current scenario
# ----------------------------------------------------------------------------------------------
# A record is a tuple (kind, entity, a, b, c, causes, height).
#   version      ("V", entity, number, state "P"|"A"|"E", how, causes, height)
#                how: "root" "make" "propose:<rank>" "activate" "cancel" "change" "end" "cause"
#   disposition  ("D", participant, link, value, (item 5, purpose, order number of D36a), causes, height)
#   "ready"      ("R", entity, old home range, None, None, causes, height)
#   handoff      ("H", entity, old home range, new home range, list of link addresses, causes, height)
# The name of a record is (range index, position). A root record has the name (-1, index).

CFG = None
NR = 0
RN = ()
ROOTS = []
ROOTREC = []
ROOTID = {}
OBJS = []
LINKS = {}
LINKNAMES = []
TYPES = {}
PARTS = {}
HARD = {}
SEQS = []
REPL_OF = {}
BELOW = {}
P_LOG = [()]
P_ANC = [(0,)]
PFX = {}
VIEWS = {}
CLOSED = {}
SUPD = {}
SCC = {}
VISITED = set()
DET = {}
EVENTS = []      # (class, detail) of the transition or the check in progress
MUT = set()      # faults that the command "mutations" puts into the rules, to show that the checks can fail
MUTATIONS = [
    # (name, scenario, what the fault is, the start of the class of violation that must come)
    ("nocount", "hard", "D37: a reservation does not test the count", "P1"),
    ("noitem3", "hard", "D36a: no record of item 3 when the link is ended", "P3"),
    ("nostep1", "hard", "D36a: no step 1 (no version 'ended' by a cause)", "P3"),
    ("noreserve", "hard", "D24: 'activate' needs no 'reserved' record", "D24"),
    ("ready-right", "handoff", "D42: a 'ready' record makes the second range the home range", "H1"),
    ("nochain", "handoff", "D42: a handoff record does not cite the handoff record before it", "INV-DM5"),
    ("nolist", "handoff", "D42: a new home range does not use the list of the handoff record", "D1"),
    ("oldtime", "handoff2", "D6a: case 1 also uses a version of an earlier time as home range", "P8"),
    ("sup-version", "repl-p", "D32: a version 'active' of the 'replaces' link is sufficient", "S1"),
]
STATS = {}


def setup(cfg):
    global CFG, NR, RN, ROOTS, ROOTREC, ROOTID, OBJS, LINKS, LINKNAMES, TYPES, PARTS, HARD, SEQS, REPL_OF, BELOW
    global P_LOG, P_ANC, PFX, VIEWS, CLOSED, SUPD, SCC, VISITED, DET, STATS
    CFG = cfg
    RN = cfg.ranges
    NR = len(RN)
    ROOTS = sorted(cfg.roots)
    ROOTREC = [("V", n, 1, "A", "root", (), 0) for n in ROOTS]        # D18: number 1, "active", no cause, height 0
    ROOTID = {n: (-1, i) for i, n in enumerate(ROOTS)}
    OBJS = sorted(cfg.objects)
    LINKS = cfg.links
    LINKNAMES = sorted(LINKS)                                         # the order of addresses (D2) = the order of names
    TYPES = cfg.types
    PARTS = {}
    HARD = {}
    for l in LINKNAMES:
        t = TYPES[LINKS[l]["type"]]
        ps = []
        for role, p in LINKS[l]["roles"]:
            if p not in ps:
                ps.append(p)
            lim = t["hard"].get(role)
            if lim is not None:
                HARD[(p, l)] = (role, lim)
        PARTS[l] = tuple(ps)
    SEQS = [(p, l) for l in LINKNAMES for p in PARTS[l]]              # D33: one sequence for a participant and a link
    REPL_OF = {}
    for l in LINKNAMES:
        if TYPES[LINKS[l]["type"]]["replaces"]:
            old = dict(LINKS[l]["roles"])["old"]
            REPL_OF.setdefault(old, []).append(l)
    BELOW = {}
    for l in LINKNAMES:
        BELOW.setdefault(LINKS[l]["anchor"], []).append(l)
    P_LOG = [()]
    P_ANC = [(0,)]
    PFX = {}
    VIEWS = {}
    CLOSED = {}
    SUPD = {}
    SCC = {}
    VISITED = set()
    DET = {}
    STATS = dict(trans=0, cuts=0, closed=0, maxlog=0, autos=0, maxauto=0)


def push(pid, rec):
    """The log pid with one more record. Each log has one number, thus a state is small."""
    k = (pid, rec)
    q = PFX.get(k)
    if q is None:
        q = len(P_LOG)
        PFX[k] = q
        P_LOG.append(P_LOG[pid] + (rec,))
        P_ANC.append(P_ANC[pid] + (q,))
    return q


def subkey(pids, cut):
    return tuple(P_ANC[pids[s]][cut[s]] for s in range(NR))


def rid_str(rid):
    return "genesis:" + ROOTS[rid[1]] if rid[0] < 0 else "%s:%d" % (RN[rid[0]], rid[1])


def rec_str(rec):
    k = rec[0]
    cs = ",".join(rid_str(c) for c in rec[5])
    if k == "V":
        s = "version %d of %s, state %s (%s)" % (rec[2], rec[1], {"P": "proposed", "A": "active", "E": "ended"}[rec[3]], rec[4])
    elif k == "D":
        s = "disposition of %s for %s: %s (item 5 = %s, purpose %s, D36a item %s)" % (
            rec[1], rec[2], rec[3], rec[4][0], rec[4][1], rec[4][2])
    elif k == "R":
        s = "'ready' for %s, old home range %s" % (rec[1], RN[rec[2]])
    else:
        s = "handoff of %s from %s to %s, list %s" % (rec[1], RN[rec[2]], RN[rec[3]], list(rec[4]))
    return "%s; causes [%s]; height %d" % (s, cs, rec[6])


def event(cls, detail=""):
    EVENTS.append((cls, detail))


def rank_of(rec):
    return int(rec[4].split(":")[1])


# ----------------------------------------------------------------------------------------------
# A view: the definitions of the document at one cut (D6, D34, D38, D39, INV-DM5)
# ----------------------------------------------------------------------------------------------


class View:
    __slots__ = ("key", "logs", "pos", "vers", "disp", "hand", "ready", "_act")

    def __init__(self, key):
        self.key = key
        self.logs = [P_LOG[p] for p in key]
        self.pos = tuple(len(x) for x in self.logs)
        vers = {}
        disp = {}
        hand = {}
        ready = []
        for i, n in enumerate(ROOTS):                 # D44: a root record is at or before each cut
            vers[n] = [((-1, i), ROOTREC[i])]
        for r, log in enumerate(self.logs):
            j = 0
            for rec in log:
                j += 1
                k = rec[0]
                if k == "V":
                    vers.setdefault(rec[1], []).append(((r, j), rec))
                elif k == "D":
                    disp.setdefault((rec[1], rec[2]), []).append(((r, j), rec))
                elif k == "H":
                    hand.setdefault(rec[1], []).append(((r, j), rec))
                else:
                    ready.append(((r, j), rec))
        if NR > 1:
            for v in vers.values():
                if len(v) > 1:
                    v.sort(key=lambda x: x[1][2])     # D4: the order of the numbers
            for d in disp.values():
                if len(d) > 1:
                    d.sort(key=lambda x: x[1][6])     # D34: each record cites the record before it, thus the height increases
        self.vers = vers
        self.disp = disp
        self.hand = hand
        self.ready = ready
        self._act = {}

    def rec(self, rid):
        return ROOTREC[rid[1]] if rid[0] < 0 else self.logs[rid[0]][rid[1] - 1]

    def has(self, rid):
        return rid[0] < 0 or rid[1] <= self.pos[rid[0]]

    # D6: the current version is the version with the largest number at or before the cut
    def cur(self, ent):
        v = self.vers.get(ent)
        return v[-1] if v else None

    def st(self, ent):
        v = self.vers.get(ent)
        return v[-1][1][3] if v else None

    def exists(self, ent):
        return ent in self.vers

    def ended(self, ent):
        v = self.vers.get(ent)
        return bool(v) and v[-1][1][3] == "E"

    # D34: the current disposition is the last record of the sequence at or before the cut
    def seq(self, p, l):
        return self.disp.get((p, l), ())

    def last(self, p, l):
        d = self.disp.get((p, l))
        return d[-1] if d else None

    def cd(self, p, l):
        d = self.disp.get((p, l))
        return d[-1][1][3] if d else "notknown"

    # D38: the effective disposition
    def eff(self, p, l):
        c = self.cd(p, l)
        if self.ended(p):
            if c == "reserved":
                return "released"
            if c == "accepted":
                return "ended" if (p, l) in HARD else "refused"
        return c

    def first_active(self, l):
        for x in self.vers.get(l, ()):
            if x[1][3] == "A":
                return x
        return None

    # D39, item 2
    def item2(self, p, l):
        e = self.eff(p, l)
        if e == "accepted":
            return True
        if e == "reserved":
            fa = self.first_active(l)
            return fa is not None and self.last(p, l)[0] in fa[1][5]
        return False

    # D39: a link is active at a cut
    def active(self, l):
        a = self._act.get(l)
        if a is None:
            a = self.st(l) == "A"                                               # item 1
            if a:
                for p in PARTS[l]:
                    if (p, l) in HARD and not self.item2(p, l):                 # item 2
                        a = False
                        break
            if a and sup_def(self.key, l):                                      # item 3 (D32, the definition)
                a = False
            if a and TYPES[LINKS[l]["type"]]["ends"]:                           # item 4
                a = not any(self.ended(p) for p in PARTS[l])
            self._act[l] = a
        return a

    # INV-DM5: the home range at a cut. Returns (range, last handoff record or None). -2 = more than one.
    def homehead(self, ent):
        hs = self.hand.get(ent)
        if not hs and "ready-right" in MUT:
            for rid, rec in self.ready:
                if rec[1] == ent:
                    return (rid[0], None)
        if not hs:
            if ent in LINKS:
                v = self.vers.get(ent)
                return ((v[0][0][0] if v else None), None)       # D21: the range that committed the first version
            if ent in CFG.objects:
                return (CFG.objects[ent], None)                  # D22
            return (CFG.roots.get(ent), None)                    # D22, a root type
        if len(hs) == 1:
            return (hs[0][1][3], hs[0])
        cited = set()
        for rid, rec in hs:
            for c in rec[5]:
                if c[0] >= 0 and c != rid:
                    rc = self.rec(c) if self.has(c) else None
                    if rc is not None and rc[0] == "H" and rc[1] == ent:
                        cited.add(c)
        heads = [h for h in hs if h[0] not in cited]
        if len(heads) != 1:
            return (-2, None)
        return (heads[0][1][3], heads[0])


def view(key):
    v = VIEWS.get(key)
    if v is None:
        if len(VIEWS) > 120000:
            VIEWS.clear()
        v = VIEWS[key] = View(key)
    return v


# ----------------------------------------------------------------------------------------------
# D44: closed cut, smallest closed cut
# ----------------------------------------------------------------------------------------------


def closed(key):
    """D44: a cut is closed when each cause of each record at or before the cut is at or before the cut."""
    c = CLOSED.get(key)
    if c is None:
        lens = [len(P_LOG[p]) for p in key]
        c = True
        for p in key:
            for rec in P_LOG[p]:
                for s, k in rec[5]:
                    if s >= 0 and k > lens[s]:
                        c = False
                        break
                if not c:
                    break
            if not c:
                break
        CLOSED[key] = c
    return c


def scc(pids, r, k):
    """The smallest closed cut of the record (r, k), in the logs pids: the least fixed point.
    Start with the record. Add each earlier record of each log of the cut, and each cause. D44 says that
    a closed cut contains these. Returns a tuple of positions, or None if a cause is not in the logs."""
    ck = (r, P_ANC[pids[r]][k])
    hit = SCC.get(ck)
    if hit is not None:
        cut, sub = hit
        ok = True
        for s in range(NR):
            a = P_ANC[pids[s]]
            if cut[s] >= len(a) or a[cut[s]] != sub[s]:
                ok = False
                break
        if ok:
            return cut
    cut = [0] * NR
    cut[r] = k
    done = [0] * NR
    change = True
    while change:
        change = False
        for s in range(NR):
            log = P_LOG[pids[s]]
            if cut[s] > len(log):
                return None
            while done[s] < cut[s]:
                rec = log[done[s]]
                done[s] += 1
                for cs, cp in rec[5]:
                    if cs >= 0 and cp > cut[cs]:
                        cut[cs] = cp
                        change = True
    for s in range(NR):
        if cut[s] > len(P_LOG[pids[s]]):
            return None
    cut = tuple(cut)
    SCC[ck] = (cut, subkey(pids, cut))
    return cut


# ----------------------------------------------------------------------------------------------
# D32: superseded
# ----------------------------------------------------------------------------------------------


def sup_def(key, o):
    """D32, the definition: the link o is superseded at the cut C when there is a closed cut B, a part of C,
    at which a "replaces" link that names o as "old" is active (D39). The program tries each cut B."""
    rs = REPL_OF.get(o)
    if not rs:
        return False
    m = SUPD.get((key, o))
    if m is None:
        V = view(key)
        m = False
        if any(V.first_active(R) is not None for R in rs):    # without a version "active", no cut B exists
            if closed(key):
                m = any(V.active(R) for R in rs)
                if "sup-version" in MUT:
                    m = True
            if not m:
                for s in range(NR):
                    p = key[s]
                    if p and sup_def(key[:s] + (P_ANC[p][-2],) + key[s + 1:], o):
                        m = True
                        break
        SUPD[(key, o)] = m
    return m


def m_test(V, R):
    """D32, last part, and D29 case 3: the first version "active" of R is at or before the cut, and R is
    active at the smallest closed cut M of that version."""
    fa = V.first_active(R)
    if fa is None:
        return False
    M = scc(V.key, fa[0][0], fa[0][1])
    if M is None:
        return False
    return view(subkey(V.key, M)).active(R)


def sup_test(V, o):
    return any(m_test(V, R) for R in REPL_OF.get(o, ()))


# ----------------------------------------------------------------------------------------------
# D6a: the named version;  D42: the present time as home range
# ----------------------------------------------------------------------------------------------


def present_start(V, r, ent):
    """The position in the log of r after which r is in its present time as home range of ent.
    CHOICE (finding A3): D6a says "starts at the handoff record that last made this range the home range".
    That record is in the log of a DIFFERENT range. The program uses: after the last handoff record that r
    added for ent, or from the start of the log. r adds no record for ent between the two (D42)."""
    start = 0
    for rid, rec in V.hand.get(ent, ()):
        if rid[0] == r and rid[1] > start:
            start = rid[1]
    return start


def named(V, r, ent):
    """D6a: the named version of ent for a record that range r commits, at the held cut V of r."""
    home, head = V.homehead(ent)
    vs = V.vers.get(ent, ())
    if home == r:
        start = 0 if "oldtime" in MUT else present_start(V, r, ent)
        mine = [x for x in vs if x[0][0] == r and x[0][1] > start]
        if mine:
            return mine[-1]                                    # case 1
        if head is not None:
            for c in head[1][5]:
                rc = V.rec(c)
                if rc[0] == "V" and rc[1] == ent:
                    return (c, rc)                             # case 2: the version that the handoff record cites
            return None
    return vs[-1] if vs else None                              # case 3 (also: a root record)


def new_home_cause(V, r, ent, seq=None):
    """D43, row "the first record in a new home range": the handoff record that made r the home range, if r
    added no version of ent (seq is None) or no record to this sequence (seq) in its present time."""
    home, head = V.homehead(ent)
    if head is None or home != r:
        return None
    start = present_start(V, r, ent)
    items = V.vers.get(ent, ()) if seq is None else V.seq(*seq)
    for rid, _ in items:
        if rid[0] == r and rid[1] > start:
            return None
    return head[0]


def link_list(V, r, a):
    """D21 and D42: the list of the link addresses below the anchor a that the home range r keeps."""
    home, head = V.homehead(a)
    lst = set(head[1][4]) if head is not None and "nolist" not in MUT else set()
    start = present_start(V, r, a)
    for l in BELOW.get(a, ()):
        v = V.vers.get(l)
        if v and v[0][0][0] == r and v[0][0][1] > start:
            lst.add(l)
    return lst


# ----------------------------------------------------------------------------------------------
# D36, D36a, D37: the disposition table
# ----------------------------------------------------------------------------------------------


def policy_permits(V, r, p):
    nv = named(V, r, p)
    if nv is None:
        return False
    return CFG.policy.get((p, nv[1][2]), True)


def count_below(V, p, l):
    """D37: each count for a role with a hard limit that p fills in l is below its limit."""
    role, lim = HARD[(p, l)]
    t = LINKS[l]["type"]
    n = 0
    if "nocount" in MUT:
        return True
    for l2 in LINKNAMES:
        if LINKS[l2]["type"] == t and HARD.get((p, l2), (None,))[0] == role and V.cd(p, l2) in ("reserved", "accepted"):
            n += 1
    return n < lim


def seq_rows(V, r, p, l):
    """The rows of D36 that apply to one sequence with no input of the keeper. Returns a list of
    (new value, order number of D36a). P2 tests that the list gives one new value at most."""
    hard = (p, l) in HARD
    cd = V.cd(p, l)
    ls = V.st(l)
    alive = V.exists(p) and not V.ended(p)          # D36: "not ended" is true only if the participant exists
    pend = V.ended(p)
    rows = []
    if cd == "notknown":
        r1 = ls == "P" and alive and hard and policy_permits(V, r, p) and count_below(V, p, l)
        r2 = ls == "A" and alive and not hard and policy_permits(V, r, p)
        if r1:
            rows.append(("reserved", 5))
        if r2:
            rows.append(("accepted", 5))
        if not r1 and not r2:
            rows.append(("refused", 6))             # "the conditions of the two rows above are false"
    elif cd == "reserved":
        if pend:
            rows.append(("released", 2))
        if ls == "E":
            rows.append(("released", 3))
        if ls == "A" and alive:
            fa = V.first_active(l)
            if V.last(p, l)[0] in fa[1][5]:
                rows.append(("accepted", 4))
            else:
                event("P3 the first version 'active' does not cite the 'reserved' record", "%s %s" % (p, l))
    elif cd == "accepted":
        out = "ended" if hard else "refused"
        if pend:
            rows.append((out, 2))
        if ls == "E":
            rows.append((out, 3))
    elif cd == "refused" and not hard:
        if ls == "A" and alive and V.last(p, l)[1][4][1] != "W" and policy_permits(V, r, p):
            rows.append(("accepted", 5))            # after a withdrawal: only with an input "accept again"
    if "noitem3" in MUT:
        rows = [x for x in rows if x[1] != 3]
    if len(set(v for v, _ in rows)) > 1:
        event("P2 more than one row of D36 applies", "%s %s from %s: %s" % (p, l, cd, rows))
    return rows


def build_disp(V, r, p, l, value, item, purpose=None):
    """The record of one item of the table of D36a: value, item 5 of D33, causes, purpose."""
    last = V.last(p, l)
    lv = V.cur(l)
    nv = named(V, r, p) if V.exists(p) else None
    if V.exists(p) and nv is None:
        event("P4 no named version of the participant (D6a)", "%s %s item %d" % (p, l, item))
    causes = []
    if last is not None:
        causes.append(last[0])                      # D34: the record before it
    if item == 1:
        i5 = last[1][4][0]
        if nv:
            causes.append(nv[0])
    elif item == 2:
        i5 = last[1][4][0]
        pe = V.cur(p)
        causes.append(pe[0])                        # the version "ended" of the participant
        if nv is None or nv[0] != pe[0]:
            event("P8 D36a says that the version 'ended' is the named version, and it is not", "%s %s" % (p, l))
    elif item == 3:
        i5 = last[1][4][0]
        causes.append(lv[0])                        # the version "ended" of the link; no version of the participant
    elif item == 4:
        i5 = last[1][4][0]
        causes.append(V.first_active(l)[0])
        causes.append(lv[0])
        if nv:
            causes.append(nv[0])
    elif item == 5:
        i5 = nv[1][2]
        causes.append(lv[0])
        causes.append(nv[0])
    else:
        i5 = nv[1][2] if nv else "none"
        causes.append(lv[0])
        if nv:
            causes.append(nv[0])
    nh = new_home_cause(V, r, p, (p, l))
    if nh is not None:
        causes.append(nh)
    return ("D", p, l, value, (i5, purpose, item), tuple(sorted(set(causes))))


def d29(V, l):
    """D36a, step 1, for one link whose current version is "active": do the cases of D29 apply at the held
    cut V, and which causes does the version cite? Returns None or the list of the causes of D29."""
    t = TYPES[LINKS[l]["type"]]
    c1 = t["ends"] and any(V.ended(p) for p in PARTS[l])
    bad2 = [p for p in PARTS[l] if (p, l) in HARD and not V.item2(p, l)]
    c3 = sup_def(V.key, l)
    if not (c1 or bad2 or c3):
        return None
    causes = []
    if c1:
        for p in PARTS[l]:
            if V.ended(p):
                causes.append(V.cur(p)[0])
    for p in bad2:
        if V.ended(p):
            causes.append(V.cur(p)[0])
        last = V.last(p, l)
        if last is not None and last[1][3] in ("released", "ended"):
            causes.append(last[0])
    if c3:
        n = 0
        for R in REPL_OF[l]:
            if m_test(V, R):
                causes.append(V.first_active(R)[0])
                n += 1
        if n == 0:
            event("S1 superseded by the definition of D32, but the test of D29 case 3 is true for no 'replaces' link", l)
    if not causes:
        event("P4 a case of D29 applies and the text gives no cause", l)
    return causes


def step1(V, r):
    """D36a, step 1: one version "ended" by a cause, for the link whose address is first."""
    if "nostep1" in MUT:
        return None
    for l in LINKNAMES:
        if V.st(l) == "A" and V.homehead(l)[0] == r:
            causes = d29(V, l)
            if causes is not None:
                cur = V.cur(l)
                return ("V", l, cur[1][2] + 1, "E", "cause", tuple(sorted(set(causes + [cur[0]]))))
    return None


def step2(V, r):
    """D36a, step 2: one disposition record. The order: the order number of the item; the address of the
    participant; the address of the link type; the address of the link."""
    best = None
    for p, l in SEQS:
        if l not in V.vers:
            continue                                # D35: the range holds no version of the link
        if V.homehead(p)[0] != r:
            continue
        rows = seq_rows(V, r, p, l)
        if not rows:
            continue
        value, item = min(rows, key=lambda x: x[1])
        k = (item, p, LINKS[l]["type"], l)
        if best is None or k < best[0]:
            best = (k, value)
        elif k == best[0]:
            event("DET D36a step 2 selects more than one record", str(k))
    if best is None:
        return None
    (item, p, _, l), value = best
    return build_disp(V, r, p, l, value, item)


# ----------------------------------------------------------------------------------------------
# States and steps
# ----------------------------------------------------------------------------------------------
# state = (pids, hcs, extra)
#   pids[r]   the log of range r
#   hcs[r]    the held cut of range r: one position for each range; hcs[r][r] is the length of its log
#   extra     None, or for each range the sorted items that it took (scenario "det")


def view_r(state, r):
    return view(subkey(state[0], state[1][r]))


def append(state, r, rec6):
    """Range r adds one record. D43: the range holds each cause; height = 1 + the largest height of the causes."""
    pids, hcs, extra = state
    hc = hcs[r]
    h = 0
    if not rec6[5]:
        event("INV-DM6 a record that is not a root record has no cause (D43)", rec6[0] + " " + rec6[1])
    for s, k in rec6[5]:
        if s < 0:
            continue
        if k > hc[s]:
            event("P4 the range does not hold a cause that the text requires", "%s of %s" % (rid_str((s, k)), rec6[1]))
        hh = P_LOG[pids[s]][k - 1][6]
        if hh > h:
            h = hh
    # H1 (D22a, D42): the range that adds a record for an entity is the home range by the complete logs
    kind, ent = rec6[0], rec6[1]
    if kind in ("V", "D", "H"):
        if kind == "V" and rec6[2] == 1 and ent in LINKS:
            gl = view(pids).homehead(LINKS[ent]["anchor"])[0]     # D21: the home range of the anchor
        else:
            gl = view(pids).homehead(ent)[0]
        if gl != r:
            event("H1 a range that is not the home range added a record for the entity", "%s in %s" % (ent, RN[r]))
    rec = rec6 + (h + 1,)
    npid = push(pids[r], rec)
    n = len(P_LOG[npid])
    if n > STATS["maxlog"]:
        STATS["maxlog"] = n
    return (pids[:r] + (npid,) + pids[r + 1:], hcs[:r] + (hc[:r] + (n,) + hc[r + 1:],) + hcs[r + 1:], extra)


def closure(state, r):
    """D36a, steps 1 to 3: range r adds each automatic record that applies, one at a time."""
    n = 0
    per_seq = {}
    per_link = {}
    while True:
        V = view_r(state, r)
        rec = step1(V, r)
        if rec is None:
            rec = step2(V, r)
        if rec is None:
            break
        n += 1
        if rec[0] == "V":
            per_link[rec[1]] = per_link.get(rec[1], 0) + 1
            if per_link[rec[1]] > 1:
                event("AUTO step 1 adds more than one version for one link between two items", rec[1])
            if any(V.rec(c)[0] == "V" and V.rec(c)[1] in REPL_OF.get(rec[1], ()) for c in rec[5]):
                for c in rec[5]:
                    rc = V.rec(c)
                    if rc[0] == "V" and rc[1] in REPL_OF.get(rec[1], ()):
                        if not V.active(rc[1]):
                            event("OBS-E D29 case 3 ends the old link when the 'replaces' link is not active at the held cut", "")
                        nxt = [x for x in V.vers[rc[1]] if x[1][2] == rc[2] + 1]
                        if nxt and nxt[0][1][4] == "cause" and nxt[0][0] == (c[0], c[1] + 1):
                            event("OBS-D the old link ends by D29 case 3; the 'replaces' link was not active "
                                  "at the held cut of its home range when that range added its version 'active'", "")
        else:
            k = (rec[1], rec[2])
            per_seq[k] = per_seq.get(k, 0) + 1
            if per_seq[k] > 3:
                event("AUTO one sequence gets more than three automatic records between two items", str(k))
        state = append(state, r, rec)
        if n > 40:
            event("AUTO the steps of D36a do not stop", RN[r])
            break
    STATS["autos"] += n
    if n > STATS["maxauto"]:
        STATS["maxauto"] = n
    return state


def requests(V, r):
    """Each request and each input of a keeper that range r can take at its held cut V and that gives a
    valid record (D36a, items 2 and 3 of the input). Returns a list of (label, record)."""
    out = []
    no_end = CFG.no_end
    # ---- objects: D24 rows "make an object", "change", "end"
    for o in OBJS:
        vs = V.vers.get(o)
        if not vs:
            if CFG.objects[o] == r:                                   # D22: only the first home range
                out.append(("make object %s" % o, ("V", o, 1, "A", "make", (ROOTID["T"],))))   # D43: the type version
            continue
        if V.homehead(o)[0] != r:                                     # D22a: only the home range
            continue
        cur = vs[-1]
        if cur[1][3] != "A":
            continue                                                  # D24: no version after "ended"
        causes = [cur[0]]                                             # D43: the version before it
        nh = new_home_cause(V, r, o)
        if nh is not None:
            causes.append(nh)
        causes = tuple(sorted(causes))
        if sum(1 for x in vs if x[1][3] == "A") < CFG.maxver.get(o, 1):
            out.append(("change %s" % o, ("V", o, cur[1][2] + 1, "A", "change", causes)))
        if o not in no_end:
            out.append(("end %s" % o, ("V", o, cur[1][2] + 1, "E", "end", causes)))
    # ---- links
    for l in LINKNAMES:
        L = LINKS[l]
        t = TYPES[L["type"]]
        vs = V.vers.get(l)
        a = L["anchor"]
        # D21: the home range of the anchor rejects a first version with an address that is in its list.
        # The list decides, and not the versions that the range holds. If the range holds a version of the
        # link and the list does not contain the address, the program reports it (class D21).
        free = V.homehead(a)[0] == r and l not in link_list(V, r, a)
        if vs and free and "nolist" not in MUT:
            event("D21 the home range of the anchor holds a link below the anchor, and its list does not contain the address", l)
            free = False
        if not vs or (free and vs[0][0][0] != r):
            # D24 row "propose a link": D14, D14a and D21; the keeper of the anchor signs
            home, head = V.homehead(a)
            if not free:
                continue                                              # D21: the home range of the anchor; the list
            an = named(V, r, a)
            if an is None or an[1][3] == "E":
                continue                                              # D6a: an "ended" named version gives no keeper; D41
            causes = [ROOTID[L["type"]], an[0]]                       # D43: type version; current version of the anchor
            if head is not None:
                causes.append(head[0])                                # D43: the last handoff record of the anchor
            ok = True
            minrank = 0
            for role, p in L["roles"]:
                if p in LINKS:
                    pv = V.vers.get(p)
                    if not pv:
                        ok = False                                    # D14, item 1: the range holds the identity record
                        break
                    causes.append(pv[0][0])                           # D43: the first version of each participant link
                    minrank = max(minrank, rank_of(pv[0][1]))         # D14, items 3 and 4
                    causes.append(named(V, r, p)[0])                  # D14a: the current version of the participant
                else:
                    must = not (t["absent_ok"] and role not in t["hard"])   # D14a: "any object" and no hard limit
                    if must:
                        nvp = named(V, r, p)
                        if nvp is None:
                            ok = False                                # D14a: the participant must exist
                            break
                        causes.append(nvp[0])
            if ok and t["replaces"]:
                old = dict(L["roles"])["old"]
                if not TYPES[LINKS[old]["type"]]["repl"]:
                    ok = False                                        # D32: no replacement rule, no "replaces" link
                else:
                    causes.append(ROOTID[LINKS[old]["type"]])         # D43: the type version of the old link
            if not ok:
                continue
            for rank in L["ranks"]:
                if not (1 <= rank <= CFG.maxrank):
                    continue                                          # D13: the interval
                if t["repl"] and rank >= CFG.maxrank:
                    continue                                          # D13: a type with a replacement rule
                if rank <= minrank:
                    continue                                          # D14, item 4
                out.append(("propose %s, rank %d" % (l, rank),
                            ("V", l, 1, "P", "propose:%d" % rank, tuple(sorted(set(causes))))))
            continue
        if V.homehead(l)[0] != r:
            continue
        cur = vs[-1]
        st = cur[1][3]
        if st == "P":
            # D24 row "activate": one "reserved" record for each participant in a role with a hard limit,
            # which the home range of the link holds. CHOICE (finding A1): the row does not say that the
            # record is the current disposition. The program permits each "reserved" record that r holds.
            causes = [cur[0]]
            ok = True
            stale = False
            for p in PARTS[l]:
                if (p, l) in HARD:
                    res = [x for x in V.seq(p, l) if x[1][3] == "reserved"]
                    if not res:
                        ok = "noreserve" in MUT
                        break
                    causes.append(res[-1][0])
                    if V.last(p, l)[0] != res[-1][0] or V.ended(p):
                        stale = True
            if ok and l not in getattr(CFG, "no_activate", ()):
                out.append(("activate %s" % l + (" [the range holds a later record or the end of the participant]" if stale else ""),
                            ("V", l, cur[1][2] + 1, "A", "activate", tuple(sorted(causes)))))
            out.append(("cancel %s" % l, ("V", l, cur[1][2] + 1, "E", "cancel", (cur[0],))))
        elif st == "A":
            if sum(1 for x in vs if x[1][3] == "A") < CFG.maxver.get(l, 1):
                out.append(("change %s" % l, ("V", l, cur[1][2] + 1, "A", "change", (cur[0],))))
            if l not in no_end:
                out.append(("end %s" % l, ("V", l, cur[1][2] + 1, "E", "end", (cur[0],))))
    # ---- inputs of a keeper (D36a, item 3 of the input; item 1 and item 5 of the table)
    for p, l in CFG.keeper_seqs:
        if l not in V.vers or V.homehead(p)[0] != r:
            continue
        if not V.exists(p) or V.ended(p):
            continue                                                  # item 1: the participant is not ended
        sq = V.seq(p, l)
        if not sq or len(sq) >= CFG.maxseq:
            continue
        last = sq[-1]
        cd = last[1][3]
        # The keeper signs the digest of the record before it (D30). The model makes the input for the last
        # record of the sequence only: D36a rejects each other input.
        if cd == "reserved":
            out.append(("keeper of %s withdraws from %s" % (p, l), build_disp(V, r, p, l, "released", 1, "W")))
        elif cd == "accepted":
            out.append(("keeper of %s withdraws from %s" % (p, l),
                        build_disp(V, r, p, l, "ended" if (p, l) in HARD else "refused", 1, "W")))
        elif cd == "refused" and last[1][4][1] == "W":
            if V.st(l) == "A" and policy_permits(V, r, p):
                out.append(("keeper of %s accepts %s again" % (p, l), build_disp(V, r, p, l, "accepted", 5, "AA")))
    # ---- D42: "ready" record and handoff record
    for e in CFG.movers:
        vs = V.vers.get(e)
        if not vs:
            continue
        nhand = len(V.hand.get(e, ()))
        # "ready": the second range names the entity and the old home range. Cause: the current version of
        # the entity that the range holds (D43). CHOICE (finding A5): the text gives no other condition.
        mine = sum(1 for rid, rec in V.ready if rid[0] == r and rec[1] == e)
        if mine < CFG.max_ready and nhand < CFG.max_handoff:
            for old in range(NR):
                if old != r:
                    nv = named(V, r, e)
                    out.append(("'ready' record for %s, old home range %s" % (e, RN[old]),
                                ("R", e, old, None, None, (nv[0],))))
        home, head = V.homehead(e)
        if home == r and nhand < CFG.max_handoff:
            nv = named(V, r, e)                                       # the current version of the entity
            for rid, rec in V.ready:
                if rec[1] != e or rec[2] != r or rid[0] == r:
                    continue                                          # same entity, same old home range, a different range
                causes = [rid, nv[0]]
                for p, l in SEQS:
                    if p == e and V.seq(p, l):
                        causes.append(V.last(p, l)[0])                # the last record of each sequence that is not empty
                used = False
                if head is not None:
                    if "nochain" not in MUT:
                        causes.append(head[0])                        # the handoff record before it
                    for hid, hrec in V.hand.get(e, ()):
                        if rid in hrec[5]:
                            used = True
                lst = tuple(sorted(link_list(V, r, e)))               # D42: the list, in the order of addresses
                out.append(("handoff of %s to %s" % (e, RN[rid[0]]) + (" [cites a 'ready' record that an earlier handoff cited]" if used else ""),
                            ("H", e, r, rid[0], lst, tuple(sorted(set(causes))))))
    return out


def successors(state):
    """Each next state: one range takes one item of its input (D36a) and then adds the automatic records.
    Yields (label, new state, events)."""
    pids, hcs, extra = state
    for r in range(NR):
        hc = hcs[r]
        V = view_r(state, r)
        local = (r, V.key)
        items = []
        # item 1 of the input: a record of a different range, with its proof
        for s in range(NR):
            if s == r:
                continue
            for k in range(hc[s] + 1, len(P_LOG[pids[s]]) + 1):
                M = scc(pids, s, k)
                nh = tuple(max(a, b) for a, b in zip(hc, M))          # the range now holds each record at or before M
                items.append(("%s takes the record %s:%d with its proof" % (RN[r], RN[s], k),
                              ("rec", s, k, subkey(pids, M)), nh, None))
        for label, rec in requests(V, r):
            items.append(("%s: %s" % (RN[r], label), ("req", label), None, rec))
        ev_req = EVENTS[:]
        del EVENTS[:]
        for label, item, nh, rec in items:
            if nh is not None:
                st2 = (pids, hcs[:r] + (nh,) + hcs[r + 1:], extra)
            else:
                st2 = append(state, r, rec)
                if "[the range holds a later record" in label:
                    event("OBS-A D24 'activate' is valid when the range holds a later record of the sequence, or the end of the participant", "")
                if "[cites a 'ready' record that an earlier" in label:
                    event("OBS-R a handoff record cites a 'ready' record that an earlier handoff record of the entity cited", "")
            st2 = closure(st2, r)
            if rec is not None and rec[0] == "V" and rec[4] == "activate" and rec[1] in LINKS \
                    and TYPES[LINKS[rec[1]]["type"]]["replaces"]:
                if not view_r(st2, r).active(rec[1]) and view_r(st2, r).st(rec[1]) == "E":
                    event("OBS-C a 'replaces' link gets a version 'active' and, in the same item, a version 'ended' by a cause", "")
            # DET: the next state of a range is a result of its state and of the item only (D36a)
            res = (st2[0][r], subkey(st2[0], st2[1][r]))
            old = DET.setdefault((local, item), res)
            if old != res:
                event("DET one state and one item give two different next states", "%s %s" % (RN[r], label))
            if extra is not None:
                e2 = list(extra)
                e2[r] = tuple(sorted(extra[r] + (str(item),)))
                st2 = (st2[0], st2[1], tuple(e2))
            evs = ev_req + EVENTS
            del EVENTS[:]
            STATS["trans"] += 1
            yield label, st2, evs


# ----------------------------------------------------------------------------------------------
# Checks at one closed cut
# ----------------------------------------------------------------------------------------------

LINK_STEPS = {("P", "A"), ("P", "E"), ("A", "A"), ("A", "E")}          # D24
OBJ_STEPS = {("A", "A"), ("A", "E")}
HOW = {"activate": ("P", "A"), "cancel": ("P", "E"), "change": ("A", "A"), "end": ("A", "E"), "cause": ("A", "E")}
# D36: (from, to) -> None = each role, True = only with a hard limit, False = only with no hard limit
D36 = {("notknown", "reserved"): True, ("notknown", "accepted"): False, ("notknown", "refused"): None,
       ("reserved", "accepted"): None, ("reserved", "released"): None, ("accepted", "ended"): True,
       ("accepted", "refused"): False, ("refused", "accepted"): False}


def d29_valid(V, l, rec, prev):
    """D29, the one condition of validity that a receiving range tests: the version cites one or more causes
    of one or more cases, and each record that it cites for a case is a cause of that case."""
    t = TYPES[LINKS[l]["type"]]
    n = 0
    for c in rec[5]:
        if c == prev:
            continue
        rc = V.rec(c)
        good = False
        if rc[0] == "V" and rc[3] == "E" and rc[1] in PARTS[l] and (t["ends"] or (rc[1], l) in HARD):
            good = True                                               # case 1, or case 2 (end version of a participant)
        elif rc[0] == "D" and rc[2] == l and (rc[1], l) in HARD and rc[3] in ("released", "ended"):
            good = True                                               # case 2
        elif rc[0] == "V" and rc[1] in REPL_OF.get(l, ()) and rc[3] == "A":
            fa = V.first_active(rc[1])
            good = fa is not None and fa[0] == c and m_test(V, rc[1])  # case 3
        if good:
            n += 1
        else:
            return "the version cites %s, which is a cause of no case" % rid_str(c)
    return None if n else "the version cites no cause of a case"


def check_cut(V, bad):
    key = V.key
    pos = V.pos
    # ---- INV-DM6 and D43: the height, computed again
    for r, log in enumerate(V.logs):
        for j, rec in enumerate(log):
            hs = [V.rec(c)[6] for c in rec[5]]
            if not hs or rec[6] != 1 + max(hs) or rec[6] <= max(hs):
                bad("INV-DM6 the height of a record is not 1 plus the largest height of its causes", rid_str((r, j + 1)))
    # ---- C2 (D44): the smallest closed cut of each record
    for r in range(NR):
        for k in range(1, pos[r] + 1):
            M = scc(key, r, k)
            if M is None or not closed(subkey(key, M)) or M[r] < k:
                bad("C2 the smallest closed cut of a record is not a closed cut that contains it", rid_str((r, k)))
            elif any(M[s] > pos[s] for s in range(NR)):
                bad("C2 a closed cut contains a record, and the smallest closed cut of the record is not a part of it", rid_str((r, k)))
        if pos[r]:
            # brute force, with the words of D44: for each range, the smallest position that a closed cut
            # that contains the record gives. Here: each closed cut that is a part of this cut.
            best = None
            others = [range(pos[s] + 1) if s != r else (pos[r],) for s in range(NR)]
            for c in product(*others):
                if closed(subkey(key, c)):
                    best = c if best is None else tuple(min(a, b) for a, b in zip(best, c))
            if best is None or not closed(subkey(key, best)) or best != scc(key, r, pos[r]):
                bad("C2 the smallest positions of D44 are not a closed cut, or are not the fixed point", rid_str((r, pos[r])))
    # ---- D24: the versions of each entity
    for ent, vs in V.vers.items():
        islink = ent in LINKS
        for i, (rid, rec) in enumerate(vs):
            if rec[2] != i + 1:
                bad("D1/D4 two versions with one number, or a number omitted", ent)
                break
            if i == 0:
                if rec[3] != ("P" if islink else "A"):
                    bad("D24 the first version has a state that D5 does not permit", ent)
                continue
            p = vs[i - 1]
            step = (p[1][3], rec[3])
            if step not in (LINK_STEPS if islink else OBJ_STEPS) or HOW[rec[4]] != step:
                bad("D24 a change of state that the table does not permit", "%s %s" % (ent, step))
            if p[0] not in rec[5]:
                bad("D43 a later version does not cite the version before it", ent)
            if rec[4] == "activate":
                for q in PARTS[ent]:
                    if (q, ent) in HARD:
                        n = sum(1 for c in rec[5] if V.rec(c)[0] == "D" and V.rec(c)[1:4] == (q, ent, "reserved"))
                        if n != 1:
                            bad("D24 'activate' does not cite one 'reserved' record of a participant with a hard limit", ent)
            if rec[4] == "cause":
                why = d29_valid(V, ent, rec, p[0])
                if why:
                    bad("D29 a version 'ended' by a cause is not valid", "%s: %s" % (ent, why))
    # ---- D34 / D36 / INV-DM2 / INV-DM3 / P6: each disposition sequence
    for (p, l), sq in V.disp.items():
        hard = (p, l) in HARD
        prev = None
        frm = "notknown"
        for rid, rec in sq:
            value = rec[3]
            i5, purpose, item = rec[4]
            ds = [c for c in rec[5] if c[0] >= 0 and V.rec(c)[0] == "D"]
            if prev is None:
                if ds:
                    bad("D34 the first record of a sequence cites a disposition record", "%s %s" % (p, l))
                # D35, INV-DM2: the first record cites a version of the link
                if not any(c[0] >= 0 and V.rec(c)[0] == "V" and V.rec(c)[1] == l for c in rec[5]):
                    bad("INV-DM2 the first disposition record cites no version of the link", "%s %s" % (p, l))
                if p not in PARTS[l]:
                    bad("INV-DM2 the role map of the link does not name the participant", "%s %s" % (p, l))
            else:
                # D34: one order. P6: one record only after one record (a signed input is good for one record)
                if ds != [prev[0]]:
                    bad("D34/P6 a record does not cite exactly the record before it in the sequence", "%s %s" % (p, l))
            ok = D36.get((frm, value), "no")
            if ok == "no" or (ok is True and not hard) or (ok is False and hard):
                bad("D36 a change of the disposition that the table does not permit", "%s %s: %s to %s" % (p, l, frm, value))
            if purpose == "W" and value not in ("released", "ended", "refused"):
                bad("D36 a withdrawal has a value that D36 does not permit", "%s %s" % (p, l))
            if prev is not None and prev[1][4][1] == "W" and purpose != "AA":
                bad("D36 a record after a withdrawal has no purpose 'accept again'", "%s %s" % (p, l))
            if i5 == "none" and value != "refused":
                bad("D33 a record that is not 'refused' has the value 'none' in item 5", "%s %s" % (p, l))
            # INV-DM3: no reservation and no attachment against the policy, at the version that the record gives
            if value in ("reserved", "accepted"):
                if item == 4:
                    if prev is None or prev[1][3] != "reserved" or prev[1][4][0] != i5:
                        bad("INV-DM3/D36 'accepted' after 'reserved' does not give the same version of the participant", "%s %s" % (p, l))
                elif not CFG.policy.get((p, i5), True) or i5 == "none":
                    bad("INV-DM3 a record 'reserved' or 'accepted' against the policy of the version that it gives", "%s %s" % (p, l))
            prev = (rid, rec)
            frm = value
    # ---- P1: D37 (the count of the dispositions) and INV-DM4 (the count of the active links)
    cnt = {}
    act = {}
    for (p, l), (role, lim) in HARD.items():
        k = (p, LINKS[l]["type"], role)
        if V.cd(p, l) in ("reserved", "accepted"):
            cnt[k] = cnt.get(k, 0) + 1
        if l in V.vers and V.active(l):
            act[k] = act.get(k, 0) + 1
        if cnt.get(k, 0) > lim:
            bad("P1 D37: more dispositions 'reserved' or 'accepted' than the hard limit", str(k))
        if act.get(k, 0) > lim:
            bad("INV-DM4 more active links than the hard limit", str(k))
    # ---- INV-DM1 and D13/D14: the ranks
    rk = {}
    for l in LINKNAMES:
        v = V.vers.get(l)
        if v:
            rk[l] = rank_of(v[0][1])
    for l, x in rk.items():
        t = TYPES[LINKS[l]["type"]]
        if not (1 <= x <= CFG.maxrank) or (t["repl"] and x >= CFG.maxrank):
            bad("D13 a committed link has a rank that D13 does not permit", l)
        for p in PARTS[l]:
            if p in LINKS:
                if p == l or p not in rk or rk[p] >= x:
                    bad("INV-DM1 a link does not have a rank larger than the rank of a participant link", l)
    # ---- INV-DM5 and D42: one home range; who added the records
    for ent in list(V.vers) + [p for (p, l) in V.disp if p not in V.vers]:
        if ent in ROOTID and len(V.vers.get(ent, ())) < 2 and not any(p == ent for (p, l) in V.disp):
            continue
        home, head = V.homehead(ent)
        if home == -2 or home is None:
            bad("INV-DM5 an entity does not have exactly one home range at a closed cut", ent)
            continue
        hs = V.hand.get(ent, ())
        Mh = scc(key, head[0][0], head[0][1]) if head is not None else None
        if hs:
            # one chain: the first handoff has the first home range as old; each other cites the one before it
            n = 0
            for rid, rec in hs:
                prevs = [c for c in rec[5] if c[0] >= 0 and V.rec(c)[0] == "H" and V.rec(c)[1] == ent]
                if not prevs:
                    n += 1
                    if rec[2] != CFG.objects.get(ent, CFG.roots.get(ent)):
                        bad("INV-DM5 the first handoff record does not have the first home range as old home range", ent)
                elif len(prevs) > 1 or V.rec(prevs[0])[3] != rec[2]:
                    bad("INV-DM5/P9 a handoff record does not continue the chain of the handoff records", ent)
                if rid[0] != rec[2] or rec[3] == rec[2]:
                    bad("D42 a handoff record: the old home range is not the writer, or is the new home range", ent)
                # D42: the list of the link addresses
                Mx = scc(key, rid[0], rid[1])
                true_list = tuple(sorted(l for l in BELOW.get(ent, ()) if l in V.vers and V.vers[l][0][0][1] <= Mx[V.vers[l][0][0][0]]))
                if rec[4] != true_list:
                    bad("D42 the list of a handoff record is not the list of the links below the entity", "%s %s" % (rec[4], true_list))
            if n != 1:
                bad("INV-DM5 the handoff records of an entity are not one chain", ent)
        recs = [x[0] for x in V.vers.get(ent, ()) if x[0][0] >= 0] + [x[0] for x in hs]
        for (p, l), sq in V.disp.items():
            if p == ent:
                recs += [x[0] for x in sq]
        for rid in recs:
            if head is not None and (rid == head[0] or rid[1] <= Mh[rid[0]]):
                continue                    # the record is the last handoff record, or it is before it
            if rid[0] != home:
                bad("INV-DM5 a range that is not the home range added a record for the entity after the last handoff record",
                    "%s %s" % (ent, rid_str(rid)))
    # ---- D32: the definition and the test with one cut; superseded stays
    for o in REPL_OF:
        d = sup_def(key, o)
        if d != sup_test(V, o):
            bad("S1 D32: the definition of 'superseded' and the test with the cut M give two answers", o)
        if not d:
            # monotone: a closed part of this cut where o is superseded does not exist (the definition gives
            # this). Test the same for the test with one cut, for each cut one record smaller.
            for s in range(NR):
                if key[s]:
                    sub = key[:s] + (P_ANC[key[s]][-2],) + key[s + 1:]
                    if closed(sub) and sup_test(view(sub), o):
                        bad("S2 a link is superseded at a closed cut and not at a larger closed cut", o)
        if d and V.st(o) == "A" and V.active(o):
            bad("S3 a link is superseded and active at one cut", o)
    # ---- D38: the effective disposition does not change when the range adds the record of item 2
    for (p, l), sq in V.disp.items():
        rid, rec = sq[-1]
        if rec[4][2] == 2 and rid[1] == pos[rid[0]]:
            sub = key[:rid[0]] + (P_ANC[key[rid[0]]][-2],) + key[rid[0] + 1:]
            if closed(sub) and view(sub).eff(p, l) != V.eff(p, l):
                bad("D38 the effective disposition changes when the range adds the record of item 2", "%s %s" % (p, l))


def visit_cuts(full, bad):
    """Test each cut that is a part of the logs of a state. A cut that the program tested before is not
    tested again: the test of a cut uses only the records at or before the cut."""
    stack = [full]
    while stack:
        key = stack.pop()
        if key in VISITED:
            continue
        VISITED.add(key)
        STATS["cuts"] += 1
        if closed(key):
            STATS["closed"] += 1
            check_cut(view(key), lambda c, d="", k=key: bad(c, "%s; cut %s" % (d, cut_str(k))))
        for s in range(NR):
            if key[s]:
                stack.append(key[:s] + (P_ANC[key[s]][-2],) + key[s + 1:])


def cut_str(key):
    return "(" + ", ".join("%s:%d" % (RN[s], len(P_LOG[key[s]])) for s in range(NR)) + ")"


def check_state(state, bad):
    pids, hcs, extra = state
    full = view(pids)
    if not closed(pids):
        bad("C2 the complete logs are not a closed cut")
    views = []
    for r in range(NR):
        k = subkey(pids, hcs[r])
        if not closed(k):
            bad("HELD the held cut of a range is not a closed cut (D36a)", RN[r])
        views.append(view(k))
    # H1 (D42, INV-DM5): at most one range has the right to add a record for an entity.
    # H2: a "ready" record gives no right. P8: the named version in the home range is the last version.
    for e in list(full.vers):
        if e in ROOTID and e not in CFG.movers:
            continue
        writers = [r for r in range(NR) if views[r].exists(e) and views[r].homehead(e)[0] == r]
        if e in LINKS:
            writers = [r for r in writers if views[r].exists(e)]
        if len(writers) > 1:
            bad("H1 more than one range can add a record for one entity", e)
        ghome, ghead = full.homehead(e)
        for r in writers:
            if r != ghome:
                bad("H1 a range that is not the home range by the complete logs can add a record for the entity", e)
            nv = named(views[r], r, e)
            if nv is None or nv[0] != full.cur(e)[0]:
                bad("P8 the named version in the home range is not the last version of the entity", e)
        for r in range(NR):
            if r not in writers and any(rid[0] == r and rec[1] == e for rid, rec in full.ready):
                if views[r].homehead(e)[0] == r:
                    bad("H2 a range with a 'ready' record and no handoff record can add a record for the entity", e)
    # P3: no dead state, when each range holds each record
    if all(hcs[r] == full.pos for r in range(NR)):
        for l in LINKNAMES:
            if l not in full.vers:
                continue
            if full.st(l) == "A" and not full.active(l):
                bad("P3 each range holds each record, and a link with a current version 'active' is not active (D39)", l)
            for p in PARTS[l]:
                c = full.cd(p, l)
                if c in ("reserved", "accepted"):
                    if full.st(l) == "E":
                        bad("P3 an ended link keeps the disposition " + c, l)
                    if full.ended(p):
                        bad("P3 an ended participant keeps the disposition " + c, l)
                if full.st(l) == "A" and (p, l) in HARD and c != "accepted":
                    bad("P3 an active link with a hard limit has the disposition " + c, l)


# ----------------------------------------------------------------------------------------------
# The search
# ----------------------------------------------------------------------------------------------


def run(name, limit=None):
    cfg = scenario(name)
    setup(cfg)
    t0 = time.time()
    zero = tuple(0 for _ in range(NR))
    extra = tuple(() for _ in range(NR)) if cfg.track_inputs else None
    start = (zero, tuple(zero for _ in range(NR)), extra)
    index = {start: 0}
    parent = [(-1, "")]
    states = [start]
    found = {}           # class -> (index of the state before, label, new state, detail)
    todo = deque([0])
    while todo:
        i = todo.popleft()
        s = states[i]
        here = []
        check_state(s, lambda c, d="": here.append((c, d)))
        visit_cuts(s[0], lambda c, d="": here.append((c, d)))
        for c, d in here:
            if c not in found:
                found[c] = (i, None, s, d)
        for label, t, evs in successors(s):
            for c, d in evs:
                if c not in found:
                    found[c] = (i, label, t, d)
            if t not in index:
                index[t] = len(states)
                states.append(t)
                parent.append((i, sys.intern(label)))
                todo.append(index[t])
        if limit and len(states) > limit:
            print("  STOPPED at the limit of %d states: the search is NOT complete" % limit)
            break
    dt = time.time() - t0

    def trace(i):
        out = []
        while parent[i][0] >= 0:
            out.append(parent[i][1])
            i = parent[i][0]
        return list(reversed(out))

    def show(c):
        i, label, t, d = found[c]
        steps = trace(i) + ([label] if label else [])
        print("    detail: %s" % d)
        for n, x in enumerate(steps):
            print("      %2d. %s" % (n + 1, x))
        for r in range(NR):
            print("      log of range %s:" % RN[r])
            for j, rec in enumerate(P_LOG[t[0][r]]):
                print("        %s:%d  %s" % (RN[r], j + 1, rec_str(rec)))
        print("      held cuts: " + "; ".join("%s holds %s" % (RN[r], cut_str(subkey(t[0], t[1][r]))) for r in range(NR)))

    print("=" * 100)
    print("SCENARIO %s: %s" % (name, cfg.about))
    print("  states %d; steps %d; cuts tested %d, of which closed %d; longest log %d records; "
          "largest number of automatic records after one item %d; %.0f seconds"
          % (len(states), STATS["trans"], STATS["cuts"], STATS["closed"], STATS["maxlog"], STATS["maxauto"], dt))
    viol = sorted(c for c in found if not c.startswith("OBS"))
    obs = sorted(c for c in found if c.startswith("OBS"))
    if not viol:
        print("  RESULT: no violation of a property in this bounded model")
    for c in viol:
        print("  VIOLATION: " + c)
        show(c)
    for c in obs:
        print("  OBSERVATION (not a violation of a stated property): " + c)
        show(c)
    if cfg.track_inputs:
        order_study(states)
    return len(states), viol, obs


def order_study(states):
    """The stated property of D36a: one state and one input give one next state. The program tested it at
    each step (class DET). It is NOT the property "each order of the same items gives the same log".
    This study counts the cases where a range took the same set of items in two orders and has two logs."""
    by = {}
    for pids, hcs, extra in states:
        for r in range(NR):
            by.setdefault((r, extra[r]), set()).add(pids[r])
    multi = [(k, v) for k, v in by.items() if len(v) > 1]
    print("  ORDER STUDY: %d pairs (range, set of items); %d of them have more than one log" % (len(by), len(multi)))
    if multi:
        multi.sort(key=lambda kv: (len(kv[0][1]), kv[0]))
        (r, items), logs = multi[0]
        print("    example (not a violation: D36a does not say that the order has no effect): range %s took the items" % RN[r])
        for it in items:
            print("       " + it)
        for n, pid in enumerate(sorted(logs)[:2]):
            print("    log %d:" % (n + 1))
            for j, rec in enumerate(P_LOG[pid]):
                print("        %s:%d  %s" % (RN[r], j + 1, rec_str(rec)))


# ----------------------------------------------------------------------------------------------
# The ranks (D13, D14, D32): arithmetic only, each case for a largest rank of 1 to 5
# ----------------------------------------------------------------------------------------------


def ranks():
    print("=" * 100)
    print("RANKS: D13, D14 and the limits of D32, each case for a largest rank of 1 to 5")
    ok = True
    for mx in range(1, 6):
        def link_ok(rank, repl, parts):          # D13 and D14, item 4. parts = the ranks of the participants
            return 1 <= rank <= mx and (not repl or rank < mx) and all(rank > q for q in parts)

        def repl_ok(rr, rt_repl, ro, rn):        # a "replaces" link of rank rr, old link of rank ro, "new" of rank rn
            return link_ok(rr, rt_repl, (ro, rn))
        olds = [ro for ro in range(1, mx + 1) if link_ok(ro, True, (0,))]      # an old link has a replacement rule (D32)
        news = [0] + list(range(1, mx + 1))                                    # an object (D12), or a link of each rank
        n_none = 0
        other = []
        for ro in olds:
            # D32: "the rank of the old link permits a 'replaces' link that has the largest rank"
            if not repl_ok(mx, False, ro, 0):
                ok = False
                print("  VIOLATION largest rank %d: an old link of rank %d permits no 'replaces' link of the largest rank" % (mx, ro))
            for rn in news:
                for rt_repl in (False, True):
                    valid = [rr for rr in range(1, mx + 1) if repl_ok(rr, rt_repl, ro, rn)]
                    lim1 = rn == mx                                            # limit 1 of D32
                    lim2 = rt_repl and (ro == mx - 1 or rn == mx - 1)          # limit 2 of D32
                    if (lim1 or lim2) and valid:
                        ok = False
                        print("  VIOLATION largest rank %d: a limit of D32 applies and a 'replaces' link is valid" % mx, ro, rn, rt_repl)
                    if not valid:
                        n_none += 1
                        if not (lim1 or lim2):
                            other.append((ro, rn, rt_repl))
        # INV-DM1: the longest sequence of links in which each link is a participant of the link before it
        longest = 0
        stack = [(rk, 1) for rk in range(1, mx + 1)]
        while stack:
            rk, n = stack.pop()
            longest = max(longest, n)
            for q in range(1, rk):
                stack.append((q, n + 1))
        if longest > mx:
            ok = False
            print("  VIOLATION INV-DM1: a sequence of %d links with a largest rank of %d" % (longest, mx))
        print("  largest rank %d: ranks that an old link can have %s; cases with no valid 'replaces' link %d; "
              "of these, cases that the two limits of D32 do not name %d %s; longest sequence of links %d"
              % (mx, olds, n_none, len(other), other if other else "", longest))
    print("  RESULT: " + ("no violation" if ok else "VIOLATION"))
    return ok


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] == "list":
        print("scenarios: ranks " + " ".join(SCENARIOS) + "   (or: all)")
        for n in SCENARIOS:
            print("  %-12s %s" % (n, scenario(n).about))
        sys.exit(0)
    limit = None
    if args[0] == "mutations":
        # Each fault must give a violation. If a fault gives no violation, the checks are too weak.
        okall = True
        for mname, scen, what, expect in MUTATIONS:
            MUT.clear()
            MUT.add(mname)
            out = sys.stdout
            sys.stdout = open(__import__("os").devnull, "w")
            try:
                n, viol, obs = run(scen, 300000)
            finally:
                sys.stdout.close()
                sys.stdout = out
            hit = [v for v in viol if v.startswith(expect)]
            okall = okall and bool(hit)
            print("fault %-12s in scenario %-9s (%s)\n    %s; classes of violation found: %d; first of the expected class: %s"
                  % (mname, scen, what, "FOUND" if hit else "NOT FOUND", len(viol), hit[0] if hit else "-"))
        MUT.clear()
        print("RESULT of the mutations: " + ("each fault gave a violation of the expected class" if okall else "one fault or more gave NO violation"))
        sys.exit(0)
    if args[0].startswith("--limit="):
        limit = int(args[0][8:])
        args = args[1:]
    if args == ["all"]:
        args = ["ranks"] + SCENARIOS
    total = 0
    summary = []
    for a in args:
        if a == "ranks":
            summary.append(("ranks", 0, [] if ranks() else ["ranks"], []))
            continue
        n, viol, obs = run(a, limit)
        total += n
        summary.append((a, n, viol, obs))
    print("=" * 100)
    print("SUMMARY")
    for a, n, viol, obs in summary:
        print("  %-12s states %9d   violations %d   observations %d" % (a, n, len(viol), len(obs)))
    print("A result 'no violation' is a result for the bounded model only. It is not a proof for the data model.")
