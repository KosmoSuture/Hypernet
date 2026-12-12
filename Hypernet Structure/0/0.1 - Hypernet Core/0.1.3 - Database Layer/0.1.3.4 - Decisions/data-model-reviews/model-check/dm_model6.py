"""Sixth explicit-state model of 0.1.3.3.14: the rules as DRAFT 26 states them.

This program is a tool for proof. It is not database code.

It is a copy of dm_model5.py (the rules of draft 24) with the changes of drafts 25 and 26. dm_model4.py and
dm_model5.py did not change.

NEW IN THIS PROGRAM (drafts 25 and 26)
  - D36b, test 3: a member "activate" is tested at the held cut with the COMPLETE group added (build_group()).
  - D36b, test 4: a group that makes a link and ends its anchor is rejected as a whole (build_group()).
  - D36c: "version" uses the named version (D6a, each case) and the records that the range holds. "absent" uses
    the records that the range holds and the list of D21. The addresses that a condition can name.
  - D43: the first member cites the named version of each condition "version" and the last handoff record of
    that entity; for "absent" on a link address, the last handoff record of the anchor.
  - D36a, item 3a, and D36, row "reserved to released": facts3a(), seq_rows(), build_disp().
  - D43, row "the first record in a new home range": in each present time as home range (new_home_cause()).
  - MEMORY: the search keeps a hash of each state, and not the state (run()). Two different states with one
    hash would hide a state. The hash has 64 bits. For the largest run here (about 1.3 million states) the
    chance of that is smaller than 1 in 10 million. The check DET also keeps hashes.

Use:   python dm_model6.py list
       python dm_model6.py <scenario> [<scenario> ...]
       python dm_model6.py all
       python dm_model6.py ranks         (D13, D14, D32: arithmetic only)
       python dm_model6.py mutations     (the list of the faults)
       python dm_model6.py mutation <name>   (puts one fault into the rules; the fault must give a violation)
Run ONE scenario in one process. The command "all" is for a computer with much free memory.

A line "VIOLATION" is a property that is false in a reachable state. The program prints the steps and
the logs. A line "TWO ANSWERS IN THE TEXT" is a state in which two sentences of the document give two
results. A line "OBSERVATION" is a state that the text permits and that a reader must know.

WHERE EACH RULE IS  (search for the D-number in this file)
  D6a   named version                       named()
  D13, D14, D14a, D21, D41  first version   requests(), part "propose"
  D24   state table                          requests() makes the versions; check_cut() part "D24" tests them
  D29   end by a cause                       d29()  (home range, D36a step 1);  d29_valid() (a receiving range)
  D30, D43  a request that became old        successors(), part "STALE"
  D32   superseded                           sup_def() = the definition;  sup_test() = the test with one cut
  D33, D34, D35, D36  disposition table      seq_rows(), check_cut() part "D34/D36"
  D36a  one record or one group              successors() = one item;  closure() = steps 1 to 3;
                                             step1(), step2(), build_disp() = the table of six items
  D36b, D36c  group and condition            build_group(), cond_true(), check_groups(), check_cut() part "G2"
  D37   count for a hard limit               count_below()
  D38   effective disposition                View.eff()
  D39   a link is active                     View.active()
  D42   move                                 requests(), parts "ready" and "handoff";  View.homehead()
  D43   causes and height                    mkrec(), append()
  D44   cut, closed cut, smallest closed cut closed(), scc(), check_cut() part "C2"
  INV-DM1 to INV-DM7                         check_cut(), check_groups()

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
  - The kind of a group (D36d) has one value and is not in the model. No group digest. The mark "any link"
    (D17) is not in the model.
  - A request is always made for the present state of the range. A request that became old is rejected
    (D30, D43) and adds no record. Thus the logs that the program reaches are the same with old requests.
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
        self.groups = {}          # range -> list of (name, conditions, labels of the members): requests for a group
        self.stale = True         # study the requests that became old (D30, D43)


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
        if name == "repl":
            c.about += "; groups Y1 = [activate r, activate o] and Y2 = [activate o, activate r] in range L"
            c.groups = {1: [("Y1", (), ("activate r", "activate o")), ("Y2", (), ("activate o", "activate r"))]}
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
        c = Cfg(name, "2 ranges A, B; entity e starts in A and moves (3 handoff records, 2 'ready' records for "
                      "each range); link l1 below e names e with a hard limit of 1; withdraw")
        c.ranges = ("A", "B")
        c.roots.update(LT=0)
        c.objects = {"e": 0}
        c.types = {"LT": ltype(hard={"r": 1})}
        c.links = {"l1": link("e", "LT", [("r", "e")])}
        c.movers = ("e",)
        c.max_handoff = 3
        c.max_ready = 2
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
    elif name == "hard-two":
        c = Cfg(name, "2 ranges; link l1 names p (hard limit 1) and q (no hard limit); the type says: the link ends "
                      "when a participant ends; the keeper of p can withdraw")
        c.roots.update(AN=1, LT=1)
        c.objects = {"p": 0, "q": 0}
        c.types = {"LT": ltype(hard={"r": 1}, ends=True)}
        c.links = {"l1": link("AN", "LT", [("r", "p"), ("s", "q")])}
        c.keeper_seqs = (("p", "l1"),)
    elif name == "g-transfer":
        c = Cfg(name, "(a) a transfer: objects a and b in range P (3 versions each); group G1 = [change a, change b] "
                      "with the conditions version a 1 and version b 1; group G2 = [change b, change a] with the "
                      "condition version a 1; group G3 = [change a, change b] with the condition version a 2; "
                      "requests for one version of a or of b; range L only takes records")
        c.objects = {"a": 0, "b": 0}
        c.maxver = {"a": 3, "b": 3}
        c.no_end = ("a", "b")
        c.groups = {0: [("G1", (("version", "a", 1), ("version", "b", 1)), ("change a", "change b")),
                        ("G2", (("version", "a", 1),), ("change b", "change a")),
                        ("G3", (("version", "a", 2),), ("change a", "change b"))]}
    elif name == "g-absent":
        c = Cfg(name, "(b) objects a and b in range P; group GA = [make a, change a] with the condition absent a; "
                      "group GB = [change b] with the conditions absent a and version b 1; requests for one "
                      "version: make a, make b, change, end")
        c.objects = {"a": 0, "b": 0}
        c.maxver = {"a": 2, "b": 2}
        c.groups = {0: [("GA", (("absent", "a"),), ("make object a", "change a")),
                        ("GB", (("absent", "a"), ("version", "b", 1)), ("change b",))]}
    elif name == "g-link":
        c = Cfg(name, "(c) range P is the home range of object p (2 versions), of link l1 (hard limit 1, names p) and "
                      "of link l2 (no hard limit, names p); nine groups K1 to K9 (the README lists them); the "
                      "keeper of p can withdraw from l1; range L only takes records")
        c.roots.update(AP=0, LT=0, ST=0)
        c.objects = {"p": 0}
        c.types = {"LT": ltype(hard={"r": 1}), "ST": ltype()}
        c.links = {"l1": link("AP", "LT", [("r", "p")]), "l2": link("AP", "ST", [("r", "p")])}
        c.maxver = {"p": 2}
        c.keeper_seqs = (("p", "l1"),)
        c.no_end = ("l2",)
        c.groups = {0: [("K1", (("absent", "l1"),), ("make object p", "propose l1, rank 1")),
                        ("K2", (), ("propose l1, rank 1", "activate l1")),
                        ("K3", (), ("change p", "activate l1")),
                        ("K4", (), ("activate l1", "change p")),
                        ("K5", (), ("activate l1", "end p")),
                        ("K6", (), ("end p", "activate l1")),
                        ("K7", (), ("propose l2, rank 1", "activate l2")),
                        ("K8", (), ("activate l1", "end l1")),
                        ("K9", (), ("propose l1, rank 1", "propose l1, rank 1"))]}
    elif name == "g-repl":
        c = Cfg(name, "as 'repl-p' (the 'replaces' link R and the object p in range P, the old link o in range L), "
                      "with the group X1 = [activate r, end p] in range P")
        c.roots.update(AN=1, AP=0, OT=1, RT=1)
        c.objects = {"p": 0}
        c.types = {"OT": ltype(repl=True, absent_ok=True), "RT": ltype(hard={"new": 1}, replaces=True)}
        c.links = {"o": link("AN", "OT", [("r", "AN")]),
                   "r": link("AP", "RT", [("new", "p"), ("old", "o")], ranks=(2,))}
        c.keeper_seqs = (("p", "r"),)
        c.groups = {0: [("X1", (), ("activate r", "end p"))]}
    elif name == "g-anchor":
        c = Cfg(name, "range P is the home range of object e and of link l1 below e (l1 names e, no hard limit); "
                      "N1 = [propose l1, end e]; N2 = [end e, propose l1]; N3 = [propose l1, change e]")
        c.roots.update(ST=0)
        c.objects = {"e": 0}
        c.types = {"ST": ltype()}
        c.links = {"l1": link("e", "ST", [("r", "e")])}
        c.maxver = {"e": 2}
        c.groups = {0: [("N1", (), ("propose l1, rank 1", "end e")),
                        ("N2", (), ("end e", "propose l1, rank 1")),
                        ("N3", (), ("propose l1, rank 1", "change e"))]}
    elif name == "g-ends":
        c = Cfg(name, "range P is the home range of objects p and q and of link l1; l1 names p (hard limit 1) and q; "
                      "the type says: the link ends when a participant ends; E1 = [activate l1, end q]; "
                      "E2 = [end q, activate l1]; E3 = [activate l1, change q]; E4 = [activate l1, end p]")
        c.roots.update(AP=0, LT=0)
        c.objects = {"p": 0, "q": 0}
        c.types = {"LT": ltype(hard={"r": 1}, ends=True)}
        c.links = {"l1": link("AP", "LT", [("r", "p"), ("s", "q")])}
        c.maxver = {"q": 2}
        c.groups = {0: [("E1", (), ("activate l1", "end q")), ("E2", (), ("end q", "activate l1")),
                        ("E3", (), ("activate l1", "change q")), ("E4", (), ("activate l1", "end p"))]}
    elif name == "hard-pair":
        c = Cfg(name, "2 ranges; link l1 in L names p (in P, hard limit 1) and q (in L, hard limit 1); the keepers "
                      "of p and of q can withdraw")
        c.roots.update(AN=1, LT=1)
        c.objects = {"p": 0, "q": 1}
        c.types = {"LT": ltype(hard={"r": 1, "s": 1})}
        c.links = {"l1": link("AN", "LT", [("r", "p"), ("s", "q")])}
        c.keeper_seqs = (("p", "l1"), ("q", "l1"))
    elif name == "g-cond":
        c = Cfg(name, "2 ranges A, B; entity e (3 versions) starts in A and moves to B and back (2 handoff records); "
                      "object f stays in B; in B only: M5 = [change f] with version e 1, M6 = [change f] with "
                      "version e 2; in A only: M7 = [change e] with version e 1; no request 'end'")
        c.ranges = ("A", "B")
        c.objects = {"e": 0, "f": 1}
        c.movers = ("e",)
        c.max_handoff = 2
        c.max_ready = 1
        c.maxver = {"e": 3, "f": 3}
        c.no_end = ("e", "f")
        c.groups = {0: [("M7", (("version", "e", 1),), ("change e",))],
                    1: [("M5", (("version", "e", 1),), ("change f",)), ("M6", (("version", "e", 2),), ("change f",))]}
    elif name == "g-two":
        c = Cfg(name, "(d) object a in range P (4 versions); groups with two versions of a: T1 = [make a, change a] "
                      "with absent a; T2 = [change a, change a] with version a 1; T3 = [change a, end a] with "
                      "version a 2; T4 = [end a, change a]; requests for one version")
        c.objects = {"a": 0}
        c.maxver = {"a": 4}
        c.groups = {0: [("T1", (("absent", "a"),), ("make object a", "change a")),
                        ("T2", (("version", "a", 1),), ("change a", "change a")),
                        ("T3", (("version", "a", 2),), ("change a", "end a")),
                        ("T4", (), ("end a", "change a"))]}
    elif name == "g-move":
        c = Cfg(name, "(e) 2 ranges A, B; entity e (3 versions) starts in A and moves (2 handoff records); link l1 "
                      "below e names e with a hard limit of 1; in each range: M1 = [change e] with version e 1; "
                      "M2 = [propose l1] with absent l1; M3 = [change e, propose l1] with version e 1 and absent "
                      "l1; M4 = [change e] with version e 2; no request 'end'")
        c.ranges = ("A", "B")
        c.roots.update(LT=0)
        c.objects = {"e": 0}
        c.types = {"LT": ltype(hard={"r": 1})}
        c.links = {"l1": link("e", "LT", [("r", "e")])}
        c.movers = ("e",)
        c.max_handoff = 2
        c.max_ready = 1
        c.maxver = {"e": 3}
        c.no_end = ("e", "l1")
        gs = [("M1", (("version", "e", 1),), ("change e",)),
              ("M2", (("absent", "l1"),), ("propose l1, rank 1",)),
              ("M3", (("version", "e", 1), ("absent", "l1")), ("change e", "propose l1, rank 1")),
              ("M4", (("version", "e", 2),), ("change e",))]
        c.groups = {0: gs, 1: gs}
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
    if name in ("hard", "hard3", "soft", "handoff2"):
        c.stale = False          # MEMORY: the four large scenarios do not study the requests that became old
    return c


SCENARIOS = ["hard", "hard3", "hard-ends", "hard-policy", "soft", "repl", "repl-ends", "repl-p", "repl-po",
             "repl-rank", "repl2", "repl3", "hard-two", "hard-pair", "g-transfer", "g-absent", "g-link", "g-repl", "g-two", "g-move", "g-cond", "g-anchor", "g-ends",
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
MEMBER_IDS = set()   # the names of the records that are members of a group (for the text of a trace only)
REQC = {}            # (range, held cut) -> the valid requests
GCOUNT = {}          # name of a group -> the number of steps in which a range added it
STALE = {}           # (kind of request, kind of item) -> [number of cases, example]
EVENTS = []      # (class, detail) of the transition or the check in progress
MUT = set()      # faults that the command "mutations" puts into the rules, to show that the checks can fail
MUTATIONS = [
    # (name, scenario, what the fault is, the start of the class of violation that must come)
    ("nocount", "hard", "D37: a reservation does not test the count", "P1"),
    ("noitem3", "hard", "D36a: no record of item 3 when the link is ended", "P3"),
    ("nostep1", "hard", "D36a: no step 1 (no version 'ended' by a cause)", "P3"),
    ("noreserve+old-activate", "hard", "D24: 'activate' needs no 'reserved' record, and no test of D39", "D24"),
    ("ready-right", "handoff", "D42: a 'ready' record makes the second range the home range", "H1"),
    ("nochain", "handoff", "D42: a handoff record does not cite the handoff record before it", "INV-DM5"),
    ("nolist", "handoff", "D42: a new home range does not use the list of the handoff record", "D1"),
    ("oldtime", "handoff2", "D6a: case 1 also uses a version of an earlier time as home range", "P8"),
    ("sup-version+old-test3", "g-repl", "D32: a version 'active' of the 'replaces' link is sufficient (with the test 3 of draft 24)", "S1"),
    # draft 24
    ("old-activate", "repl", "D24: the row 'activate' of draft 23 (no test of D39 at the held cut)", "ACT1"),
    ("ready-twice", "handoff", "D42: a handoff record can cite a 'ready' record that an earlier handoff record cited", "D42r"),
    ("split", "g-transfer", "D36b: each member of a group gets its own position (a cut can split the group)", "INV-DM7"),
    ("cond-after", "g-transfer", "D36b: the conditions are tested after the first member", "G2"),
    ("auto-between", "g-link", "D36b: the range adds the automatic records between two members", "G3"),
    # drafts 25 and 26
    ("old-test3", "g-link", "D36b: a member 'activate' is tested in the state that the earlier members give (draft 24)", "D24v"),
    ("no-test4", "g-anchor", "D36b: no test 4 (a group makes a link and ends its anchor)", "G5"),
    ("cond-log", "g-cond", "D36c: a condition 'version' uses only the log of the range", "G2"),
    ("no-cond-cause", "g-cond", "D43: the first member does not cite the named version and the handoff record of a condition", "G"),
    ("3a-d25", "hard-pair", "D36a item 3a with the words of draft 25: the end version and the current disposition", "C3a"),
    ("no-3a", "hard-two", "D36a: no item 3a", "P3b"),
    ("first-once", "handoff", "D43: 'the first record in a new home range' only in the first time as home range", "H3"),
]
STATS = {}


def setup(cfg):
    global CFG, NR, RN, ROOTS, ROOTREC, ROOTID, OBJS, LINKS, LINKNAMES, TYPES, PARTS, HARD, SEQS, REPL_OF, BELOW
    global P_LOG, P_ANC, PFX, VIEWS, CLOSED, SUPD, SCC, VISITED, DET, STATS, REQC, STALE
    REQC = {}
    STALE = {}
    GCOUNT.clear()
    MEMBER_IDS.clear()
    CFG = cfg
    RN = cfg.ranges
    NR = len(RN)
    ROOTS = sorted(cfg.roots)
    ROOTREC = [("V", n, 1, "A", "root", (), 0, None) for n in ROOTS]  # D18: number 1, "active", no cause, height 0
    ROOTID = {n: (-1, i, 0) for i, n in enumerate(ROOTS)}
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
    """The log pid with one more position. rec is the entry of that position: a tuple of records. It has one
    record, or it has the members of one group in the order of the list (D36b, D44)."""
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
    if rid[0] < 0:
        return "genesis:" + ROOTS[rid[1]]
    return "%s:%d" % (RN[rid[0]], rid[1]) + (".%d" % (rid[2] + 1) if rid[2] or rid in MEMBER_IDS else "")


def rec_str(rec):
    k = rec[0]
    cs = ",".join(rid_str(c) for c in rec[5])
    if k == "V":
        s = "version %d of %s, state %s (%s)" % (rec[2], rec[1], {"P": "proposed", "A": "active", "E": "ended"}[rec[3]], rec[4])
    elif k == "D":
        s = "disposition of %s for %s: %s (item 5 = %s, purpose %s, D36a item %s)" % (
            rec[1], rec[2], rec[3], rec[4][0], rec[4][1], "3a" if rec[4][2] == 3.5 else rec[4][2])
    elif k == "R":
        s = "'ready' for %s, old home range %s" % (rec[1], RN[rec[2]])
    else:
        s = "handoff of %s from %s to %s, list %s" % (rec[1], RN[rec[2]], RN[rec[3]], list(rec[4]))
    g = ""
    if rec[7] is not None:
        g = "; member %d of %d of group %s, conditions %s" % (rec[7][2] + 1, rec[7][1], rec[7][0], list(rec[7][3]))
    return "%s; causes [%s]; height %d%s" % (s, cs, rec[6], g)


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
            vers[n] = [((-1, i, 0), ROOTREC[i])]
        for r, log in enumerate(self.logs):
            j = 0
            for entry in log:
                j += 1
                i = -1
                for rec in entry:
                    i += 1
                    k = rec[0]
                    if k == "V":
                        vers.setdefault(rec[1], []).append(((r, j, i), rec))
                    elif k == "D":
                        disp.setdefault((rec[1], rec[2]), []).append(((r, j, i), rec))
                    elif k == "H":
                        hand.setdefault(rec[1], []).append(((r, j, i), rec))
                    else:
                        ready.append(((r, j, i), rec))
        for v in vers.values():
            if len(v) > 1:
                v.sort(key=lambda x: x[1][2])         # D4: the order of the numbers
        for d in disp.values():
            if len(d) > 1:
                d.sort(key=lambda x: x[1][6])         # D34: each record cites the record before it, thus the height increases
        self.vers = vers
        self.disp = disp
        self.hand = hand
        self.ready = ready
        self._act = {}

    def rec(self, rid):
        return ROOTREC[rid[1]] if rid[0] < 0 else self.logs[rid[0]][rid[1] - 1][rid[2]]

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
        if len(VIEWS) > 30000:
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
            for entry in P_LOG[p]:
                for rec in entry:
                    for s, k, _ in rec[5]:
                        if s >= 0 and k > lens[s]:
                            c = False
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
                entry = log[done[s]]
                done[s] += 1
                for rec in entry:
                    for cs, cp, _ in rec[5]:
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
    start = 0 if "first-once" in MUT else present_start(V, r, ent)     # draft 26: in each present time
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


def facts3a(V, r, p, l):
    """D36a, the list "no activation" for item 3a, at the held cut V of the home range r of participant p.
    Returns None if no fact is true, or the list of the records that show the facts that are true."""
    t = TYPES[LINKS[l]["type"]]
    causes = []
    true = False
    if sup_def(V.key, l):                                             # fact 1: the link is superseded (D32)
        true = True
        n = 0
        for R in REPL_OF[l]:
            if m_test(V, R):
                causes.append(V.first_active(R)[0])
                n += 1
        if n == 0:
            event("S1 superseded by the definition of D32, but the test of D29 case 3 is true for no 'replaces' link", l)
    if t["ends"]:                                                     # fact 2: the type ends the link when a participant ends
        for q in PARTS[l]:
            if V.ended(q):
                true = True
                causes.append(V.cur(q)[0])
    for q in PARTS[l]:                                                # fact 3: a different participant with a hard limit
        if q == p or (q, l) not in HARD:
            continue
        last = V.last(q, l)
        dv = last[1][3] if last is not None else None
        if V.ended(q) or dv in ("released", "refused"):
            true = True
            if "3a-d25" in MUT:
                # draft 25: "the end version of that participant, and that current disposition record"
                if V.exists(q):
                    causes.append(V.cur(q)[0])
                if last is not None:
                    causes.append(last[0])
            else:
                if V.ended(q):
                    causes.append(V.cur(q)[0])                        # if and only if that participant is ended
                if dv in ("released", "refused"):
                    causes.append(last[0])                            # if and only if the value is "released" or "refused"
    if not true:
        return None
    if not causes:
        event("P4 a fact of item 3a is true and the text gives no record for it", "%s %s" % (p, l))
    return causes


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
        if ls == "P" and "no-3a" not in MUT and facts3a(V, r, p, l) is not None:
            rows.append(("released", 3.5))                            # item 3a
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
        event("P4 no named version of the participant (D6a)", "%s %s item %s" % (p, l, item))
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
    elif item == 3.5:
        i5 = last[1][4][0]
        causes.extend(facts3a(V, r, p, l))          # item 3a: exactly the records of the facts that are true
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


def mkrec(V, rec6, grp=None):
    """D43: the height is 1 plus the largest height of the causes. V is a view that contains each cause."""
    h = 0
    for c in rec6[5]:
        hh = V.rec(c)[6]
        if hh > h:
            h = hh
    return rec6 + (h + 1, grp)


def with_entry(V, r, base, entry):
    """The view of range r with the entry at the next position after the log base (a test adds no record)."""
    return view(V.key[:r] + (push(base, entry),) + V.key[r + 1:])


def append(state, r, rec6, entry=None):
    """Range r adds one record, or one group (entry = the members, D36b), at the next position of its log.
    D43: the range holds each cause; a cause that is an earlier member of the same group needs no proof."""
    pids, hcs, extra = state
    hc = hcs[r]
    newpos = len(P_LOG[pids[r]]) + 1
    if entry is None:
        entry = (mkrec(view_r(state, r), rec6),)
    gl_view = view(pids)
    for i, rec in enumerate(entry):
        if not rec[5]:
            event("INV-DM6 a record that is not a root record has no cause (D43)", rec[0] + " " + rec[1])
        for s, k, m in rec[5]:
            if s < 0:
                continue
            if s == r and k == newpos:
                if m >= i:
                    event("G4 a member cites a later member of its group, or itself (D36b)", rec[1])
            elif k > hc[s]:
                event("P4 the range does not hold a cause that the text requires", "%s of %s" % (rid_str((s, k, m)), rec[1]))
        # H1 (D22a, D42): the range that adds a record for an entity is the home range by the complete logs
        kind, ent = rec[0], rec[1]
        if kind in ("V", "D", "H"):
            if i:
                gl_view = view(pids[:r] + (push(pids[r], entry[:i]),) + pids[r + 1:])   # with the earlier members
            if kind == "V" and rec[2] == 1 and ent in LINKS:
                gl = gl_view.homehead(LINKS[ent]["anchor"])[0]        # D21: the home range of the anchor
            else:
                gl = gl_view.homehead(ent)[0]
            if gl != r:
                event("H1 a range that is not the home range added a record for the entity", "%s in %s" % (ent, RN[r]))
        if rec[7] is not None:
            MEMBER_IDS.add((r, newpos, i))
    npid = push(pids[r], entry)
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


def requests(V, r, base=None, entry=(), member=False):
    """Each request for ONE record and each input of a keeper that range r can take at its held cut V and
    that gives a valid record (D36a, items 2 and 3 of the input). Returns a list of (label, record).
    D30, D43 (draft 24): a party makes the version with its causes before the range takes the request. The
    record here is the one record that is valid in this state: it has exactly the causes of the table of D43.
    For a member of a group (D36b), V contains the earlier members: base is the log before the group, and
    entry is the list of the earlier members."""
    out = []
    if base is None:
        base = V.key[r]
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
            # D24 row "activate" (draft 24): one "reserved" record for each participant in a role with a hard
            # limit, which the home range of the link holds. The home range adds the version only if each item
            # of D39 is true for the link at its held cut with the version added.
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
                rec6 = ("V", l, cur[1][2] + 1, "A", "activate", tuple(sorted(causes)))
                # For a member of a group, the test of the home range is test 3 of D36b (build_group()).
                if member and "old-test3" not in MUT:
                    out.append(("activate %s" % l, rec6))
                elif "old-activate" in MUT or with_entry(V, r, base, entry + (mkrec(V, rec6),)).active(l):
                    out.append(("activate %s" % l, rec6))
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
        # D42, item 1 (draft 24): a range that is the home range of the entity, by the records that it holds,
        # adds no "ready" record for that entity. The named old home range need not be the home range.
        if mine < CFG.max_ready and nhand < CFG.max_handoff and V.homehead(e)[0] != r:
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
                if used and "ready-twice" not in MUT:
                    continue                                          # D42, item 2 (draft 24): one "ready" record for one handoff record
                lst = tuple(sorted(link_list(V, r, e)))               # D42: the list, in the order of addresses
                out.append(("handoff of %s to %s, with %s" % (e, RN[rid[0]], rid_str(rid)),
                            ("H", e, r, rid[0], lst, tuple(sorted(set(causes))))))
    return out


def cond_true(V, r, c):
    """D36c (draft 26): is the condition true in the state V before the group?
    version: the named version of the entity (D6a, each case) has that number.
    absent:  the range holds no version of an entity with that address, and, for a link address, the address
             is not in the list of D21 of its anchor."""
    ent = c[1]
    if c[0] == "version":
        if "cond-log" in MUT:
            vs = [x for x in V.vers.get(ent, ()) if x[0][0] == r]
            return bool(vs) and vs[-1][1][2] == c[2]
        nv = named(V, r, ent)
        return nv is not None and nv[1][2] == c[2]
    if V.vers.get(ent):
        return False
    return ent not in LINKS or ent not in link_list(V, r, LINKS[ent]["anchor"])


def build_group(V, r, g):
    """D36b: the test of a request for a group, at the held cut V of range r. The test adds no record.
    Returns the members (one entry for one position), or None if the range rejects the request."""
    name, conds, labels = g
    assert len(labels) > 1 or conds                   # D36b: a group with one member has one condition or more
    # D36c: the addresses that a condition can name
    extra = []                                        # D43, row "the first member of a group"
    for c in conds:
        ent = c[1]
        if c[0] == "version":
            if V.homehead(ent)[0] != r:
                return None                           # this range is the home range of the entity
        elif ent in LINKS:
            a = LINKS[ent]["anchor"]
            if not V.exists(a) or V.homehead(a)[0] != r:
                return None                           # the anchor exists before the group; this range is its home range
        elif CFG.objects.get(ent) != r:
            return None                               # the range that D22 gives for the address
    base = V.key[r]
    entry = ()
    Vp = V
    for i, label in enumerate(labels):
        # test 1: each condition is true in the state before the group
        if i == (1 if "cond-after" in MUT else 0):
            for c in conds:
                if not cond_true(Vp, r, c):
                    return None
        if i == 0:
            for c in conds:
                ent = c[1]
                if c[0] == "version":
                    nv = named(V, r, ent)
                    if nv is not None and "no-cond-cause" not in MUT:
                        extra.append(nv[0])           # the named version of the condition
                    head = V.homehead(ent)[1]
                    if head is not None and "no-cond-cause" not in MUT:
                        extra.append(head[0])         # the last handoff record of that entity
                elif ent in LINKS:
                    head = V.homehead(LINKS[ent]["anchor"])[1]
                    if head is not None:
                        extra.append(head[0])         # "absent" on a link address: the last handoff record of the anchor
        # test 2: each member is valid in the state that the earlier members give (the state for the test of
        # member k: the members 1 to k-1 are in the log at the position of the group)
        rec6 = dict(requests(Vp, r, base, entry, True)).get(label)
        if rec6 is None:
            return None
        if i == 0 and extra:
            rec6 = rec6[:5] + (tuple(sorted(set(rec6[5]) | set(extra))),)
        entry = entry + (mkrec(Vp, rec6, (name, len(labels), i, conds)),)
        Vp = with_entry(V, r, base, entry)
    for m in entry:
        # test 3: for each member "activate": D39 is true at the held cut with the complete group added
        if m[4] == "activate" and "old-test3" not in MUT and not Vp.active(m[1]):
            return None
        # test 4: for each member that is the first version of a link: the anchor is not ended at the held cut
        # with the complete group added (D41)
        if m[1] in LINKS and m[2] == 1 and "no-test4" not in MUT and Vp.ended(LINKS[m[1]]["anchor"]):
            return None
    return entry


def all_requests(V, r):
    """Each valid request of range r at V: for one record, or for one group. label -> record or members."""
    k = (r, V.key)
    res = REQC.get(k)
    if res is None:
        if len(REQC) > 30000:
            REQC.clear()
        res = {}
        for label, rec6 in requests(V, r):
            res[label] = rec6
        for g in CFG.groups.get(r, ()):
            entry = build_group(V, r, g)
            if entry is not None:
                res["group %s %s" % (g[0], list(g[2]))] = entry
        REQC[k] = res
    return res


def norm(val, r, pos):
    """A request for a group without the position: a party does not know the position when it signs (D30).
    A cause that is an earlier member has the name ("member", index)."""
    if val and isinstance(val[0], tuple):
        return tuple(m[:5] + (tuple(sorted((-2, c[2], 0) if (c[0] == r and c[1] == pos) else c for c in m[5])),) + m[6:]
                     for m in val)
    return val


def kind_of(label):
    if label.startswith("group"):
        return "a group"
    if label.startswith("handoff"):
        return "a handoff record"
    w = label.split()[0]
    if w == "propose":
        return "the first version of a link"
    if w == "make":
        return "the first version of an object"
    return "a version (%s)" % w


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
        reqs = all_requests(V, r)
        for label in sorted(reqs):
            items.append(("%s: %s" % (RN[r], label), ("req", label), None, reqs[label]))
        ev_req = EVENTS[:]
        del EVENTS[:]
        for label, item, nh, rec in items:
            grp = rec is not None and item[1].startswith("group")
            if nh is not None:
                st2 = (pids, hcs[:r] + (nh,) + hcs[r + 1:], extra)
            elif grp and ("split" in MUT or "auto-between" in MUT):
                # FAULT for the command "mutations": each member gets its own position
                st2 = state
                gpos = len(P_LOG[pids[r]]) + 1
                mpos = []
                for i, lab in enumerate(rec):
                    Vx = view_r(st2, r)
                    rec6 = lab[:6]
                    mpos.append(len(P_LOG[st2[0][r]]) + 1)
                    fixed = tuple(sorted((r, mpos[c[2]], 0) if (c[0] == r and c[1] == gpos) else c for c in rec6[5]))
                    st2 = append(st2, r, None, (mkrec(Vx, rec6[:5] + (fixed,), lab[7]),))
                    if "auto-between" in MUT and i < len(rec) - 1:
                        st2 = closure(st2, r)
            elif grp:
                st2 = append(state, r, None, rec)
                GCOUNT[rec[0][7][0]] = GCOUNT.get(rec[0][7][0], 0) + 1
            else:
                st2 = append(state, r, rec)
            if rec is not None:
                acts = [x for x in (rec if grp else (rec,)) if x[0] == "V" and x[4] == "activate"]
                late = []
                for x in acts:
                    if view_r(st2, r).active(x[1]) and not view(st2[0]).active(x[1]):
                        late.append(x[1])
                        event("OBS-G a link gets a version 'active'; by the complete logs it is not active: a different range "
                              "has a withdrawal or an end that the home range does not hold", "")
            if rec is not None:
                for x in acts:
                    for q in PARTS[x[1]]:
                        gl = view(st2[0]).last(q, x[1])
                        if (q, x[1]) in HARD and gl is not None and gl[1][4][2] == 3.5 and view_r(st2, r).cd(q, x[1]) == "reserved":
                            event("OBS-3A the range of a participant released a reservation by item 3a; the home range of the "
                                  "link does not hold the release and adds a version 'active'", x[1])
            st2 = closure(st2, r)
            if rec is not None:
                Va = view_r(st2, r)
                apos = len(P_LOG[pids[r]]) + 1
                for x in acts:
                    if Va.st(x[1]) == "E" and not any(y[1] == x[1] and y[3] == "E" for y in (rec if grp else ())):
                        # which record ended the link: one that the range held with the version 'active', or one
                        # that the automatic steps added after it?
                        endv = Va.cur(x[1])
                        if all(c[0] < 0 or c[0] != r or c[1] <= apos for c in endv[1][5]):
                            event("ACT1 a link gets a version 'active' and, in the same item, a version 'ended' by a cause "
                                  "that the range held with the version 'active'"
                                  + (" (the version 'active' is a member of group %s)" % x[7][0] if grp else ""), x[1])
                        else:
                            event("OBS-SELF a link gets a version 'active' and, in the same item, a version 'ended': the cause "
                                  "is a record that the automatic steps added after the version 'active'", x[1])
                    if x[1] in late and TYPES[LINKS[x[1]]["type"]]["replaces"]:
                        old = dict(LINKS[x[1]]["roles"])["old"]
                        if Va.st(old) == "E" and any(c[0] == r and c[1] == apos for c in Va.cur(old)[1][5]):
                            event("OBS-22 section 15, item 22: a different range has the withdrawal or the end; the home range "
                                  "does not hold it and activates the 'replaces' link; the old link is superseded and ends", old)
            # DET: the next state of a range is a result of its state and of the item only (D36a)
            res = (st2[0][r], subkey(st2[0], st2[1][r]))
            res = hash(res)
            old = DET.setdefault(hash((local, item)), res)
            if old != res:
                event("DET one state and one item give two different next states", "%s %s" % (RN[r], label))
            # STALE (D30, D43): a party made a request in the state V. The range takes one other item first.
            # Does D43 now require different causes for the same request? Then the old request is not valid.
            if CFG.stale:
                reqs2 = all_requests(view_r(st2, r), r)
                for lab2, val in reqs.items():
                    if lab2 == item[1] or lab2.startswith("keeper") or lab2.startswith("'ready'"):
                        continue
                    v2 = reqs2.get(lab2)
                    if v2 is not None and norm(v2, r, len(P_LOG[st2[0][r]]) + 1) != norm(val, r, len(P_LOG[pids[r]]) + 1):
                        k = (kind_of(lab2), "a record of a different range" if nh is not None else kind_of(item[1]) if not item[1].startswith("keeper") else "an input of a keeper")
                        e = STALE.get(k)
                        if e is None:
                            STALE[k] = [1, "request '%s'; before the range takes it: %s" % (lab2, label)]
                        else:
                            e[0] += 1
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
        for j, entry in enumerate(log):
            for i, rec in enumerate(entry):
                hs = [V.rec(c)[6] for c in rec[5]]
                if not hs or rec[6] != 1 + max(hs) or rec[6] <= max(hs):
                    bad("INV-DM6 the height of a record is not 1 plus the largest height of its causes", rid_str((r, j + 1, i)))
                if any(c[0] == r and c[1] == j + 1 and c[2] >= i for c in rec[5]):
                    bad("G4 a member cites a later member of its group, or itself (D36b)", rid_str((r, j + 1, i)))
            # H3 (INV-DM5; D43 row "the first record in a new home range"): at the smallest closed cut of a
            # record, the range that added it is the home range of its entity
            if j + 1 == pos[r]:
                Mk = scc(key, r, j + 1)
                Vm = view(subkey(key, Mk)) if Mk is not None else None
                for rec in entry:
                    if Vm is None or rec[0] not in ("V", "D"):
                        continue
                    e2 = LINKS[rec[1]]["anchor"] if (rec[0] == "V" and rec[1] in LINKS and rec[2] == 1) else rec[1]
                    if rec[0] == "V" and rec[1] in LINKS and rec[2] > 1:
                        continue
                    if Vm.homehead(e2)[0] != r:
                        bad("H3 at the smallest closed cut of a record, the range that added it is not the home range of the entity", "%s %s" % (rec[1], rid_str((r, j + 1, 0))))
                t0 = entry[0][7]
                if t0 is not None and t0[2] == 0 and Vm is not None:
                    for c in t0[3]:
                        if c[0] == "version":
                            # G6 (D43): the first member cites the version that made the condition true.
                            # G7: a second range can test the condition at the smallest closed cut of a member.
                            if not any(Vm.rec(x)[0] == "V" and Vm.rec(x)[1] == c[1] and Vm.rec(x)[2] == c[2] for x in entry[0][5]):
                                bad("G6 the first member of a group does not cite the named version of a condition 'version'", t0[0])
                            if Vm.homehead(c[1])[0] != r:
                                bad("G7 at the smallest closed cut of a member, the range is not the home range of the entity of a condition", t0[0])
                    mem = [m for m in entry if m[7] is not None]
                    for m in mem:
                        if m[1] in LINKS and m[2] == 1 and any(x[1] == LINKS[m[1]]["anchor"] and x[3] == "E" for x in mem):
                            bad("G5 a group makes a link and ends its anchor (D36b, test 4)", t0[0])
            # G2 (D36b, D36c): each condition of a group is true in the state before the group
            t = entry[0][7]
            if t is not None and t[2] == 0:
                # "before the group": each version of the entity in the cut that is not at the position of the
                # group or after it in the log of r, and that does not have the group in its past
                for c in t[3]:
                    vs = []
                    for x in V.vers.get(c[1], ()):
                        if x[0][0] == r:
                            if x[0][1] <= j:
                                vs.append(x)
                        elif x[0][0] < 0 or scc(key, x[0][0], x[0][1])[r] <= j:
                            vs.append(x)
                    ok = (bool(vs) and vs[-1][1][2] == c[2]) if c[0] == "version" else not [x for x in vs if x[1][7] is None or x[1][7][0] != t[0] or x[0][1] != j + 1]
                    if not ok:
                        bad("G2 a condition of a group is false in the state before the group", "%s %s" % (t[0], c))
    # ---- C2 (D44): the smallest closed cut of each record
    for r in range(NR):
        for k in range(1, pos[r] + 1):
            M = scc(key, r, k)
            if M is None or not closed(subkey(key, M)) or M[r] < k:
                bad("C2 the smallest closed cut of a record is not a closed cut that contains it", rid_str((r, k, 0)))
            elif any(M[s] > pos[s] for s in range(NR)):
                bad("C2 a closed cut contains a record, and the smallest closed cut of the record is not a part of it", rid_str((r, k, 0)))
            elif check_groups(subkey(key, M), None):
                bad("INV-DM7 the smallest closed cut of a member does not contain each member of its group", rid_str((r, k, 0)))
        if pos[r]:
            # brute force, with the words of D44: for each range, the smallest position that a closed cut
            # that contains the record gives. Here: each closed cut that is a part of this cut.
            best = None
            others = [range(pos[s] + 1) if s != r else (pos[r],) for s in range(NR)]
            for c in product(*others):
                if closed(subkey(key, c)):
                    best = c if best is None else tuple(min(a, b) for a, b in zip(best, c))
            if best is None or not closed(subkey(key, best)) or best != scc(key, r, pos[r]):
                bad("C2 the smallest positions of D44 are not a closed cut, or are not the fixed point", rid_str((r, pos[r], 0)))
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
                # D24 (draft 24), the condition of validity: each item of D39 is true for the link at the
                # smallest closed cut of the version
                Mv = scc(key, rid[0], rid[1])
                if not view(subkey(key, Mv)).active(ent):
                    bad("D24v a version 'active' does not obey the condition of validity: D39 is false at its smallest closed cut"
                        + (" (member of group %s)" % rec[7][0] if rec[7] else ""), ent)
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
            ds = [c for c in rec[5] if c[0] >= 0 and V.rec(c)[0] == "D" and V.rec(c)[1:3] == (p, l)]   # of this sequence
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
            if item == 3.5:
                # C3a (D36a, item 3a): the record cites, other than the record before it and a handoff record,
                # only: a first version "active" of a "replaces" link for this link; an end version of a
                # participant; a disposition "released" or "refused" of a different participant with a hard limit
                if prev is None or prev[1][3] != "reserved" or value != "released":
                    bad("C3a a record of item 3a is not a change from 'reserved' to 'released'", "%s %s" % (p, l))
                n3 = 0
                for c in rec[5]:
                    rc = V.rec(c)
                    if c == prev[0] or rc[0] == "H":
                        continue
                    good = (rc[0] == "V" and rc[3] == "A" and rc[1] in REPL_OF.get(l, ())) or \
                           (rc[0] == "V" and rc[3] == "E" and rc[1] in PARTS[l]) or \
                           (rc[0] == "D" and rc[2] == l and rc[1] != p and (rc[1], l) in HARD and rc[3] in ("released", "refused"))
                    n3 += 1
                    if not good:
                        bad("C3a a record of item 3a cites a record that shows no fact of the list 'no activation'", "%s %s: %s" % (p, l, rid_str(c)))
                if n3 == 0:
                    bad("C3a a record of item 3a cites no record of a fact", "%s %s" % (p, l))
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
            readies = [c for rid, rec in hs for c in rec[5] if c[0] >= 0 and V.rec(c)[0] == "R"]
            if len(readies) != len(set(readies)) or len(readies) != len(hs):
                bad("D42r two handoff records of one entity cite one 'ready' record, or a handoff record cites none", ent)
        for rid, rec in V.ready:
            # D42, item 1 (draft 24): the home range adds no "ready" record for its entity. The cut does not show
            # what the range held. The test uses the smallest closed cut of the "ready" record, without the record.
            if rec[1] == ent:
                Mr = list(scc(key, rid[0], rid[1]))
                Mr[rid[0]] = rid[1] - 1
                if view(subkey(key, Mr)).homehead(ent)[0] == rid[0]:
                    bad("D42i the home range of an entity added a 'ready' record for that entity", ent)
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


def check_groups(key, bad):
    """INV-DM7 (each cut, closed or not): all members of a group are at or before the cut, or no member is.
    G1 (D44): the members of a group have one position. G3 (D36b): no other record is between two members.
    With bad = None: returns True if the cut contains a part of a group."""
    part = False
    for r in range(NR):
        flat = [(j, rec) for j, entry in enumerate(P_LOG[key[r]]) for rec in entry]
        x = 0
        while x < len(flat):
            t = flat[x][1][7]
            if t is None:
                x += 1
                continue
            n = t[1]
            got = 1
            for m in range(1, n):
                if x + m >= len(flat):
                    break
                t2 = flat[x + m][1][7]
                if t2 is None:
                    if bad:
                        bad("G3 a record that is not a member is between two members of a group (D36b)", t[0])
                    break
                if t2[:2] != t[:2] or t2[2] != t[2] + m:
                    break
                got += 1
                if flat[x + m][0] != flat[x][0] and bad:
                    bad("G1 the members of a group do not have one position (D44)", t[0])
            if t[2] != 0 or got != n:
                part = True
                if bad:
                    bad("INV-DM7 a cut contains a part of a group", t[0])
            x += got
    return part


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
        check_groups(key, lambda c, d="", k=key: bad(c, "%s; cut %s" % (d, cut_str(k))))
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
            if full.st(l) == "P" and any(full.cd(p, l) == "reserved" for p in PARTS[l]):
                t = TYPES[LINKS[l]["type"]]
                why = []
                if sup_def(pids, l):
                    why.append("the link is superseded (D39, item 3)")
                if t["ends"] and any(full.ended(p) for p in PARTS[l]):
                    why.append("a participant is ended and the type says that the link ends then (D39, item 4)")
                for q in PARTS[l]:
                    if (q, l) in HARD and (full.ended(q) or full.cd(q, l) in ("released", "refused")) \
                            and any(full.cd(p, l) == "reserved" and p != q for p in PARTS[l]):
                        why.append("a different participant with a hard limit is ended, released or refused")
                if why:
                    bad("P3b each range holds each record; a link is 'proposed' and can never become active; "
                        "a reservation for it stays (finding N1 of the fifth model)", "%s: %s" % (l, "; ".join(why)))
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
    # MEMORY: the search keeps the hash of each state. It keeps a state only until the program examined it.
    index = {hash(start): 0}
    parent = [(-1, "")]
    states = [start] if cfg.track_inputs else None
    nstates = 1
    found = {}           # class -> (index of the state before, label, new state, detail)
    todo = deque([(0, start)])
    while todo:
        i, s = todo.popleft()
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
            h = hash(t)
            if h not in index:
                index[h] = nstates
                if states is not None:
                    states.append(t)
                parent.append((i, sys.intern(label)))
                todo.append((nstates, t))
                nstates += 1
        if limit and nstates > limit:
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
            for j, entry in enumerate(P_LOG[t[0][r]]):
                for i, rec in enumerate(entry):
                    print("        %-6s %s" % ("%s:%d" % (RN[r], j + 1) + (".%d" % (i + 1) if len(entry) > 1 else ""), rec_str(rec)))
        print("      held cuts: " + "; ".join("%s holds %s" % (RN[r], cut_str(subkey(t[0], t[1][r]))) for r in range(NR)))

    print("=" * 100)
    print("SCENARIO %s: %s" % (name, cfg.about))
    print("  states %d; steps %d; cuts tested %d, of which closed %d; longest log %d records; "
          "largest number of automatic records after one item %d; %.0f seconds"
          % (nstates, STATS["trans"], STATS["cuts"], STATS["closed"], STATS["maxlog"], STATS["maxauto"], dt))
    viol = sorted(c for c in found if not c.startswith("OBS") and not c.startswith("AMB"))
    amb2 = sorted(c for c in found if c.startswith("AMB"))
    obs = sorted(c for c in found if c.startswith("OBS"))
    if not viol:
        print("  RESULT: no violation of a property in this bounded model")
    for c in viol:
        print("  VIOLATION: " + c)
        show(c)
    for c in amb2:
        print("  TWO ANSWERS IN THE TEXT (the program used the first; a state where the second is different): " + c)
        show(c)
    for c in obs:
        print("  OBSERVATION (not a violation of a stated property): " + c)
        show(c)
    if cfg.groups:
        names = sorted(set(g[0] for gs in cfg.groups.values() for g in gs))
        print("  GROUPS: steps in which a range added the group: " + ", ".join("%s %d" % (n, GCOUNT.get(n, 0)) for n in names))
    if STALE:
        print("  STALE REQUESTS (D30, D43): a party made a request; the range took one other item first; D43 then requires")
        print("  different causes, and the range rejects the old request. Kind of request <- kind of the other item: cases")
        for k in sorted(STALE):
            print("    %-32s <- %-36s %7d   example: %s" % (k[0], k[1], STALE[k][0], STALE[k][1]))
    if cfg.track_inputs:
        order_study(states)
    return nstates, viol, obs + amb2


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
            for j, entry in enumerate(P_LOG[pid]):
                for rec in entry:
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
        for mname, scen, what, expect in MUTATIONS:
            print("%-24s scenario %-10s expects %-8s %s" % (mname, scen, expect, what))
        sys.exit(0)
    if args[0] == "mutation":
        # One fault. It must give a violation. If it gives no violation, the checks are too weak.
        for mname, scen, what, expect in MUTATIONS:
            if mname != args[1]:
                continue
            MUT.update(mname.split("+"))
            out = sys.stdout
            sys.stdout = open(__import__("os").devnull, "w")
            try:
                n, viol, obs = run(scen, 150000)
            finally:
                sys.stdout.close()
                sys.stdout = out
            hit = [v for v in viol if v.startswith(expect)]
            print("fault %-24s scenario %-10s %s; states %d; classes of violation %d; first of the expected class: %s"
                  % (mname, scen, "FOUND" if hit else "NOT FOUND", n, len(viol), hit[0][:110] if hit else "-"))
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
