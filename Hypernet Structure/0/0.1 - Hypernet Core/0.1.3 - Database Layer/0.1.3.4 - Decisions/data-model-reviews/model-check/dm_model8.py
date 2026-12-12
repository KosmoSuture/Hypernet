"""Eighth explicit-state model of 0.1.3.3.14: the rules as DRAFT 33 states them.

This program is a tool for proof. It is not database code.

It is a copy of dm_model7.py (the rules of draft 30) with the changes of drafts 32 and 33. dm_model4.py to
dm_model7.py did not change. Thus their results stay repeatable.

NEW IN THIS PROGRAM (drafts 32 and 33: D18b, made class and class)
  - A type has a MADE CLASS (item 7 of its identity record, D7): "object", "link", "identity" or "type-making".
    A root type gets it from the genesis set (Cfg.root_class). A type that a type-making root type made has its
    made class in its first version (the item "how" = "make:<type>:<version>:<made class>").
  - The CLASS of an entity: "object" for a root type; else the made class of the type that its type reference
    names (class_of()). The type reference is in the first version ("how" = "make:<type>:<version>").
  - D18b item 2 and item 3 (the maker rule), D14a (a link type has the made class "link"), D24 "make an object"
    (the made class of the type is not "link"), the link address of a class "link": first_version_ok().
  - D30: the cited version is of an entity with the class "identity": sig_status().
  - D18, the new paragraph of draft 33 (the keeper address of a root record): first_version_ok(), part "SQUAT".
  - D40: an erase is only for an entity with the class "identity": requests(), part "erase".
  - A root type can get later versions (Cfg.root_changes): a version of a type-making root type gives the class of
    the types that name that version (Cfg.tm_classes).
  WHERE: made_class(), class_of(), first_version_ok(); checks CLS1 to CLS3 (check_cut(), check_state()).

THE RULES OF DRAFT 30 (from dm_model7.py)

NEW IN THIS PROGRAM (drafts 27 to 30). No earlier model contained signatures.
  - A signature is abstract: (signer identity, key, digest of the items that it covers). There is no
    cryptography. Each version of an identity has a small set of abstract keys in its header (field x[1]).
    Each version has a keeper in its header (field x[0]). A root record names a keeper (D18).
  - Each scenario has the identity K. A root record names K as a keeper, K has the keys of D18, condition 4,
    and K has no version. In the scenarios of dm_model6, K is the keeper of each entity. Thus each old
    scenario runs under the rules of draft 30, and each record that a party makes has a signature.

WHERE EACH RULE IS  (search for the D-number in this file)
  D4, D40   erase keeps the keys of an identity      requests() part "erase"; keys_at() (the fault "erase-keys")
  D6a   named version                                named()
  D18   condition 4: the keys of a root keeper        GENKEYS, setup(); sig_status() branch "no cited version"
  D24   who signs for each row                        reqs_of()  (the requirements of a record)
  D27, D28  signature rule, end rule                  reqs_of(), sig_check()
  D29   end by a cause, ONE cause (draft 30)          d29_one() (home range, D36a step 1); d29_valid() (a receiving range)
  D30   the test of a signature                       sig_status() (one signature), sig_check() (each requirement),
                                                      the waiver for the keeper: sig_check(); the cited version:
                                                      cited_versions(); what a signature covers: covered()
  D30   one answer (property SIG1)                    check_state() part "SIG1"
  D30   staleness (section 15, item 21)               successors() part "STALE-SIG" (STALE1, STALE2)
  D31   change of keeper                              requests() (new keeper differs); reqs_of(); check_cut() part "D31"
  D36a  item 3a, ONE cause (draft 30)                 cause3a()
  D36a  the inputs of a keeper cite the identity      finish()
  D36b  group digest and place                        build_group(), group_digest(); check_cut() part "G8"
  D36b  member signature: earlier member, never later sig_status(), same_or_later()
  D43   the cited version of each signature;          finish();  at most five causes for an automatic record:
        no automatic record cites more than five      check_cut() part "AUTO"
  Section 15, item 11: the two frozen cases           freeze_check() (FROZEN, F11)
  D4, D40   no test changes when an erase comes       successors() part "ERASE"
  (and each rule of dm_model6, below)
  D13, D14, D14a, D21, D41  first version   requests(), part "propose"
  D24   state table                          requests() makes the versions; check_cut() part "D24" tests them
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

Use:   python dm_model8.py list
       python dm_model8.py <scenario>
       python dm_model8.py ranks         (D13, D14, D32: arithmetic only)
       python dm_model8.py mutations     (the list of the faults)
       python dm_model8.py mutation <name>   (puts one fault into the rules; the fault must give a violation)
       python dm_model8.py mutation <name> show   (the same, with the complete report and the traces)
Run ONE scenario in one process, one at a time. Do not use "all" on this computer.

A line "VIOLATION" is a property that is false in a reachable state. The program prints the steps and
the logs. A line "TWO ANSWERS IN THE TEXT" is a state in which two sentences of the document give two
results. A line "OBSERVATION" is a state that the text permits and that a reader must know.

ABSTRACTIONS (each one is a limit of the result; the README lists them)
  - A signature is (identity, key, digest). A key "signs" a record when the party holds the key. The scenario
    gives the keys that no party holds (Cfg.lost). The digest is the Python hash of the covered items.
  - "A key in that version" (D30) is: the key is in the set of keys of the header of the version.
  - The list of signers of a link is its first keeper (consent rule "anchor only"). For a "replaces" link, the
    list of D32 is also the first keeper. The signature rule is "each signer"; the end rule is "one signer".
  - Each link type is a root record of the genesis set (D18). Thus a type version is a cause of
    height 0 and no log contains a version of a type.
  - "The policy permits" (D36) is a table: (participant, number of the named version) -> yes or no.
  - The consent rule is "anchor only" (D25). D26 does not apply.
  - The number of the items that a range took (a part of the state in D36a) is not in the model.
    No rule of the document reads it. Thus a rejected request makes no new state here.
  - The erase record is only for an identity, and it has no signature (D40; section 15, item 23). No payload
    other than the keys. No views (D46 to D49).
  - The kind of a group (D36d) has one value. The mark "any link" (D17) is not in the model.
  - A request is always made for the present state of the range. A request that became old is rejected
    (D30, D43) and adds no record. The part "STALE-SIG" of successors() tests this for one other item.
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
        # ---- signatures (drafts 27 to 30)
        self.root_keeper = "K"    # the keeper that each root record names, if root_keepers does not name one
        self.root_keepers = {}    # root -> identity that the header of the root record names as keeper (D18)
        self.genesis = {"K": ("k",)}   # identity -> its keys of D18, condition 4 (a root record names it as keeper)
        self.idents = {}          # identity that is an entity (an object) -> its sets of keys; "make" uses the first
        self.first_keeper = {}    # object -> its first keeper (D7, item 4); default: root_keeper
        self.keeper_change = ()   # entities that can get a new keeper (D31)
        self.keeper_targets = ()  # identities that can be a new keeper
        self.end_nokey = ()       # identities that can end with a version that has no key
        self.end_keysets = ()     # identities that can end with each of their sets of keys
        self.erasable = ()        # identities that the home range can erase after the end (D40)
        self.lost = ()            # keys that no party holds
        self.freeze = False       # test section 15, item 11 (FROZEN, F11) in each state
        self.sig_stale = False    # test the staleness of signed requests (D30; section 15, item 21)
        # ---- classes (drafts 32 and 33, D18b)
        self.root_class = {}      # root type -> its made class (D18b item 1); default: "link" for a link type, else "object"
        self.tm = None            # the root type with the made class "type-making" (or None)
        self.tm_classes = {}      # number of a version of that root type -> the class that it gives (D18b item 3)
        self.made_types = ()      # entities that are types made by the type-making root type
        self.obj_types = {}       # object -> the types that a party can name in its type reference; default ("T",)
        self.root_changes = {}    # root type -> largest number of its versions (the home range adds the later ones)
        self.squat = {}           # keeper address of a root record -> identities that try to make its first version
        self.first_keepers = {}   # object -> other first keepers that a party can try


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
    # ---- scenarios for the signatures of drafts 27 to 30
    elif name == "sig-key":
        c = Cfg(name, "2 ranges P, L; identity i in L (a root record names i as keeper, keys of D18: k0; version 1 "
                      "has the keys k1; a change of keys to k2; end; erase); object f in P, kept by i (2 versions, "
                      "end); i keeps itself")
        c.roots.update(TI=1)
        c.root_keepers = {"TI": "i"}
        c.genesis = {"K": ("k",), "i": ("k0",)}
        c.objects = {"f": 0, "i": 1}
        c.idents = {"i": (("k1",), ("k2",))}
        c.first_keeper = {"f": "i", "i": "i"}
        c.maxver = {"f": 2, "i": 2}
        c.erasable = ("i",)
        c.sig_stale = True
    elif name == "sig-end":
        c = Cfg(name, "2 ranges P, L; identity i in L (keys of D18: k0; version 1 has k1; end with k1, with k2 "
                      "(no party holds k2) or with no key); identity j (keys of D18: kj, no version); object e in P, "
                      "kept by i, can get the keeper j; link l below e names e (no hard limit), can get a new keeper")
        c.roots.update(TI=1, TJ=1, ST=0)
        c.root_keepers = {"TI": "i", "TJ": "j"}
        c.genesis = {"K": ("k",), "i": ("k0",), "j": ("kj",)}
        c.objects = {"e": 0, "i": 1}
        c.idents = {"i": (("k1",), ("k2",))}
        c.first_keeper = {"e": "i", "i": "i"}
        c.types = {"ST": ltype()}
        c.links = {"l": link("e", "ST", [("r", "e")])}
        c.maxver = {"e": 2, "i": 1, "l": 2}
        c.keeper_change = ("e", "l")
        c.keeper_targets = ("i", "j")
        c.end_nokey = ("i",)
        c.end_keysets = ("i",)
        c.lost = ("k2",)
        c.freeze = True
        c.sig_stale = True
    elif name == "sig-end3":
        c = Cfg(name, "as 'sig-end' without the link; e has 3 versions (for the fault 'self-handover')")
        c.roots.update(TI=1, TJ=1)
        c.root_keepers = {"TI": "i", "TJ": "j"}
        c.genesis = {"K": ("k",), "i": ("k0",), "j": ("kj",)}
        c.objects = {"e": 0, "i": 1}
        c.idents = {"i": (("k1",),)}
        c.first_keeper = {"e": "i", "i": "i"}
        c.maxver = {"e": 3, "i": 1}
        c.keeper_change = ("e",)
        c.keeper_targets = ("i", "j")
        c.freeze = True
    elif name == "sig-self":
        c = Cfg(name, "2 ranges A, B; identity i keeps itself (keys of D18: k0; version 1 has k1); i moves (2 handoff "
                      "records, 1 'ready' record for each range); i can end with k1 or with no key")
        c.ranges = ("A", "B")
        c.roots.update(TI=0)
        c.root_keepers = {"TI": "i"}
        c.genesis = {"K": ("k",), "i": ("k0",)}
        c.objects = {"i": 0}
        c.idents = {"i": (("k1",),)}
        c.first_keeper = {"i": "i"}
        c.movers = ("i",)
        c.max_handoff = 2
        c.max_ready = 1
        c.end_nokey = ("i",)
        c.freeze = True
    elif name == "sig-group":
        c = Cfg(name, "range P is the home range of identity i (keeps itself; keys of D18: k0; sets k1, k2) and of "
                      "object f (kept by i); GK1 = [change i to k2, change f]; GK2 = [change f, change i to k2]; "
                      "GK3 = [change i to k2, change i to k1]; GK4 = [make i, make f]; GK5 = [make f, make i]; "
                      "range L only takes records")
        c.roots.update(TI=0)
        c.root_keepers = {"TI": "i"}
        c.genesis = {"K": ("k",), "i": ("k0",)}
        c.objects = {"f": 0, "i": 0}
        c.idents = {"i": (("k1",), ("k2",))}
        c.first_keeper = {"f": "i", "i": "i"}
        c.maxver = {"f": 2, "i": 3}
        c.no_end = ("f", "i")
        c.groups = {0: [("GK1", (), ("change i, keys k2", "change f")),
                        ("GK2", (), ("change f", "change i, keys k2")),
                        ("GK3", (), ("change i, keys k2", "change i, keys k1")),
                        ("GK4", (), ("make object i", "make object f")),
                        ("GK5", (), ("make object f", "make object i"))]}
    elif name == "sig-keeper":
        c = Cfg(name, "2 ranges P, L; identity i in L (keys of D18: k0; sets k1, k2; can end); object p in P kept "
                      "by i; link l1 in L names p with a hard limit of 1; the keeper of p can withdraw")
        c.roots.update(AN=1, LT=1, TI=1)
        c.root_keepers = {"TI": "i"}
        c.genesis = {"K": ("k",), "i": ("k0",)}
        c.objects = {"p": 0, "i": 1}
        c.idents = {"i": (("k1",), ("k2",))}
        c.first_keeper = {"p": "i", "i": "i"}
        c.types = {"LT": ltype(hard={"r": 1})}
        c.links = {"l1": link("AN", "LT", [("r", "p")])}
        c.maxver = {"i": 2}
        c.no_end = ("p", "l1")
        c.keeper_seqs = (("p", "l1"),)
        c.sig_stale = True
    elif name == "cls":
        c = Cfg(name, "2 ranges P, L; type-making root type TM in L (version 1 gives 'identity', version 2 gives "
                      "'link'); made types MI and ML in L; identity i in P at the keeper address of root TI (type MI or "
                      "T); identity j tries to make i (squatting); object g (class object, with a key kg in its "
                      "payload); object e (type T or ML) can get the keeper g or i; object h with the first keeper MI; "
                      "link lm (type ML) and link lx (type MI) below AN")
        c.roots.update(TM=1, TI=0, TJ=0, AN=1)
        c.root_keepers = {"TI": "i", "TJ": "j"}
        c.genesis = {"K": ("k",), "i": ("k0",), "j": ("kj",)}
        c.root_class = {"TM": "type-making"}
        c.tm = "TM"
        c.tm_classes = {1: "identity", 2: "link"}
        c.root_changes = {"TM": 2}
        c.made_types = ("MI", "ML")
        c.objects = {"MI": 1, "ML": 1, "i": 0, "g": 0, "e": 0, "h": 0}
        c.idents = {"i": (("k1",),), "g": (("kg",),), "MI": (("km",),)}
        c.obj_types = {"i": ("MI", "T"), "g": ("T",), "e": ("T", "ML"), "h": ("T",)}
        c.first_keeper = {"i": "i", "h": "MI"}
        c.squat = {"i": ("j",)}
        c.maxver = {"e": 2}
        c.keeper_change = ("e",)
        c.keeper_targets = ("g", "i")
        c.no_end = ("MI", "ML", "i", "g", "e", "h", "lm", "lx")
        c.types = {"ML": ltype(absent_ok=True), "MI": ltype(absent_ok=True)}
        c.links = {"lm": link("AN", "ML", [("r", "g")]), "lx": link("AN", "MI", [("r", "g")])}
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
    # D18b: an identity that is an entity names a type with the made class "identity" (the root type IT), unless
    # the scenario gives its types
    for o in c.idents:
        if o not in c.obj_types and o not in c.made_types:
            c.obj_types[o] = ("IT",)
            c.roots.setdefault("IT", 0)
            c.root_class.setdefault("IT", "identity")
    if name in ("hard", "hard3", "soft", "handoff2"):
        c.stale = False          # MEMORY: the four large scenarios do not study the requests that became old
    return c


SCENARIOS = ["hard", "hard3", "hard-ends", "hard-policy", "soft", "repl", "repl-ends", "repl-p", "repl-po",
             "repl-rank", "repl2", "repl3", "hard-two", "hard-pair", "g-transfer", "g-absent", "g-link", "g-repl", "g-two", "g-move", "g-cond", "g-anchor", "g-ends",
             "handoff", "handoff2", "det",
             "sig-key", "sig-end", "sig-end3", "sig-self", "sig-group", "sig-keeper", "cls"]

# ----------------------------------------------------------------------------------------------
# Tables of the current scenario
# ----------------------------------------------------------------------------------------------
# A record is a tuple (kind, entity, a, b, c, causes, height).
#   version      ("V", entity, number, state "P"|"A"|"E", how, causes, height)
#                how: "root" "make:<type>:<version of the type>[:<made class>]" "propose:<rank>" "activate"
#                     "cancel" "change" "end" "cause"
#   disposition  ("D", participant, link, value, (item 5, purpose, order number of D36a), causes, height)
#   "ready"      ("R", entity, old home range, None, None, causes, height)
#   handoff      ("H", entity, old home range, new home range, list of link addresses, causes, height)
#   erase        ("X", identity, None, None, None, causes, height)            (D40)
# Each record also has the items 7 (the group of a member, or None) and 8 (x):
#   x = (keeper, keys, signatures, group)   keeper and keys: the header of a version (None for other records);
#        signatures: a tuple of (identity, key, digest of the covered items) (D30);
#        group: None, or (group digest, place) for a member (D36b)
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
NOX = (None, None, (), None)   # the item x of a record with no header and no signature
ROOTCLASS = {}       # root type -> its made class (D18b, item 1)
ROOTSET = set()
CLASSSEEN = {}       # (entity, its first version) -> its class at the first closed cut that the program tested
GENKEYS = {}         # identity -> keys of D18, condition 4
KEYSETS = {}         # identity entity -> its sets of keys
CANDKEYS = {}        # identity -> the keys that a party can try for it (each key that the scenario gives, but the lost keys)
MULTI = False        # True if a label must name the keys (more than one key in the scenario)
SIGDONE = set()      # held cuts at which the test SIG1 was done
PRIST = {}           # (key of the smallest closed cut, name of a record) -> result of the test of D30
SIGSTATS = {}        # name of a case -> set of records (for the counts of the README)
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
    # drafts 27 to 30 (signatures, one cause)
    ("d27-key", "sig-key", "D30 of draft 27: the key is judged by what the evaluating range holds; no cited version", "SIG1"),
    ("d28-none", "sig-key", "D30 of draft 28: 'the identity has no version' read as 'the range holds none'", "SIG1"),
    ("erase-keys", "sig-key", "D40 of draft 28: an erase removes the keys of an identity", "ERASE"),
    ("waiver29", "sig-end", "D30 of draft 29: the waiver is a property of the signature; it counts for D27, D28, D31 too", "D30W"),
    ("self-handover", "sig-end3", "D31 without 'the new keeper is a different identity'", "D31"),
    ("self-handover+waiver29", "sig-end3", "D31 without the difference, with the waiver of draft 29", "D31"),
    ("auto-all", "hard-two", "D36a of draft 29: an automatic record cites each cause of each case and each fact", "AUTO1"),
    ("no-waiver", "sig-self", "D30 of draft 28: no waiver; an ended identity can not sign as keeper", "FROZEN"),
    ("keeper-covers-causes", "sig-keeper", "D30: the signature of an input of a keeper covers the causes", "STALE2"),
    ("rewrite-stale", "sig-key", "D30: the range takes a stale signed version and gives it the new causes", "SIGC"),
    ("later-member", "sig-group", "D30: the exception does not exclude a later member of the group", "SIG1"),
    ("gd-place", "sig-group", "D36b: each member gives the place 0", "G8"),
]
MUTATIONS += [
    # drafts 32 and 33 (D18b)
    ("d32-class", "cls", "D18b of draft 32: the class of a type is its own item 7 (MI, made class 'identity', signs)", "D30"),
    ("no-squat", "cls", "D18 of draft 33 without the rule for the keeper address of a root record", "SQUAT"),
    ("no-class-test", "cls", "D30 without the test that the cited version is of the class 'identity'", "D30"),
    ("maker-current", "cls", "D18b item 3 read with D6a: the class of the last version of TM that the range holds", "MAKER"),
]
VIEWDEP = ("d27-key", "d28-none", "erase-keys", "maker-current")   # faults with which the test of a signature reads the evaluating range
STATS = {}


def setup(cfg):
    global CFG, NR, RN, ROOTS, ROOTREC, ROOTID, OBJS, LINKS, LINKNAMES, TYPES, PARTS, HARD, SEQS, REPL_OF, BELOW
    global P_LOG, P_ANC, PFX, VIEWS, CLOSED, SUPD, SCC, VISITED, DET, STATS, REQC, STALE
    global GENKEYS, KEYSETS, CANDKEYS, MULTI, SIGDONE, PRIST, SIGSTATS
    REQC = {}
    STALE = {}
    GCOUNT.clear()
    MEMBER_IDS.clear()
    CFG = cfg
    RN = cfg.ranges
    NR = len(RN)
    ROOTS = sorted(cfg.roots)
    # D18: number 1, "active", no cause, height 0, no signature; the header names a keeper
    ROOTREC = [("V", n, 1, "A", "root", (), 0, None, (cfg.root_keepers.get(n, cfg.root_keeper), None, (), None))
               for n in ROOTS]
    # D18, condition 4: an identity that a root record names as keeper has keys with no earlier record
    named_keepers = set(x[8][0] for x in ROOTREC)
    GENKEYS = {i: tuple(k) for i, k in cfg.genesis.items() if i in named_keepers}
    KEYSETS = {i: tuple(tuple(s) for s in ks) for i, ks in cfg.idents.items()}
    CANDKEYS = {}
    for i in set(GENKEYS) | set(KEYSETS) | set(cfg.keeper_targets):
        ks = set(GENKEYS.get(i, ()))
        for s in KEYSETS.get(i, ()):
            ks |= set(s)
        CANDKEYS[i] = tuple(sorted(k for k in ks if k not in cfg.lost))
    MULTI = len(set(k for ks in CANDKEYS.values() for k in ks)) > 1
    SIGDONE = set()
    PRIST = {}
    SIGSTATS = {}
    global ROOTCLASS, ROOTSET, CLASSSEEN
    ROOTSET = set(cfg.roots)
    ROOTCLASS = {}
    for n in cfg.roots:
        ROOTCLASS[n] = cfg.root_class.get(n, "link" if n in cfg.types else "object")
    CLASSSEEN = {}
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
    STATS = dict(trans=0, cuts=0, closed=0, maxlog=0, autos=0, maxauto=0, sig1=0, maxcauses_auto=0,
                 stale1=0, stale2_ok=0, stale2_rej=0, frozen_checked=0, frozen_allowed=0, frozen_link=0, erase_checked=0)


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
    elif k == "X":
        s = "erase of %s" % rec[1]
    else:
        s = "handoff of %s from %s to %s, list %s" % (rec[1], RN[rec[2]], RN[rec[3]], list(rec[4]))
    g = ""
    if rec[7] is not None:
        g = "; member %d of %d of group %s, conditions %s" % (rec[7][2] + 1, rec[7][1], rec[7][0], list(rec[7][3]))
    x = rec[8]
    h = ""
    if k == "V":
        h = "; keeper %s" % x[0] + ("; keys %s" % list(x[1]) if x[1] else "")
    if x[2]:
        h += "; signed by " + ", ".join("%s with %s" % (sg[0], sg[1]) for sg in x[2])
    return "%s%s; causes [%s]; height %d%s" % (s, h, cs, rec[6], g)


def event(cls, detail=""):
    EVENTS.append((cls, detail))


def rank_of(rec):
    return int(rec[4].split(":")[1])


# ----------------------------------------------------------------------------------------------
# A view: the definitions of the document at one cut (D6, D34, D38, D39, INV-DM5)
# ----------------------------------------------------------------------------------------------


class View:
    __slots__ = ("key", "logs", "pos", "vers", "disp", "hand", "ready", "erase", "_act")

    def __init__(self, key):
        self.key = key
        self.logs = [P_LOG[p] for p in key]
        self.pos = tuple(len(x) for x in self.logs)
        vers = {}
        disp = {}
        hand = {}
        ready = []
        erase = {}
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
                    elif k == "X":
                        erase[rec[1]] = (r, j, i)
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
        self.erase = erase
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


def cause3a(V, r, p, l):
    """D36a, item 3a (draft 30): the record cites exactly ONE record of the list "no activation": a record of the
    first fact of the list that is true; in that fact, the record of the entity whose address is first (D2): the
    "replaces" link for fact 1, the participant for facts 2 and 3; for fact 3, the end version of that
    participant if it is ended at the held cut, and if not, its current disposition.
    The fault "auto-all" gives the rule of draft 29 (each record of each fact that is true)."""
    full = facts3a(V, r, p, l)
    if full is None:
        return None
    if "auto-all" in MUT or "3a-d25" in MUT:
        return full
    t = TYPES[LINKS[l]["type"]]
    if sup_def(V.key, l):                                             # fact 1
        for R in sorted(REPL_OF[l]):
            if m_test(V, R):
                return [V.first_active(R)[0]]
    if t["ends"]:                                                     # fact 2
        for q in sorted(PARTS[l]):
            if V.ended(q):
                return [V.cur(q)[0]]
    for q in sorted(PARTS[l]):                                        # fact 3
        if q == p or (q, l) not in HARD:
            continue
        if V.ended(q):
            return [V.cur(q)[0]]
        last = V.last(q, l)
        if last is not None and last[1][3] in ("released", "refused"):
            return [last[0]]
    event("P4 a fact of item 3a is true and the text gives no record for it (draft 30)", "%s %s" % (p, l))
    return []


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
        causes.extend(cause3a(V, r, p, l))          # item 3a (draft 30): exactly one record of a fact that is true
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


def d29_one(V, l):
    """D36a, step 1 (draft 30): the ONE cause of the version "ended" by a cause: the record that the first item of
    the list gives, of the items that apply: case 1, then case 2, then case 3; in one case, the participant or the
    "replaces" link whose address is first (D2); in case 2, the end version if the participant is ended, and if
    not, its current disposition ("released" or "ended"). The fault "auto-all" gives the rule of draft 29."""
    full = d29(V, l)
    if full is None:
        return None
    if "auto-all" in MUT:
        return full
    t = TYPES[LINKS[l]["type"]]
    if t["ends"]:                                                     # case 1
        for p in sorted(PARTS[l]):
            if V.ended(p):
                return [V.cur(p)[0]]
    for p in sorted(PARTS[l]):                                        # case 2
        if (p, l) in HARD and not V.item2(p, l):
            if V.ended(p):
                return [V.cur(p)[0]]
            last = V.last(p, l)
            if last is not None and last[1][3] in ("released", "ended"):
                return [last[0]]
            event("P4 D36a step 1, case 2: the participant is not ended, and its current disposition is not "
                  "'released' or 'ended'", "%s %s" % (p, l))
            break
    if sup_def(V.key, l):                                             # case 3
        for R in sorted(REPL_OF[l]):
            if m_test(V, R):
                return [V.first_active(R)[0]]
    event("P4 a case of D29 applies and step 1 of D36a gives no cause (draft 30)", l)
    return []


def step1(V, r):
    """D36a, step 1: one version "ended" by a cause, for the link whose address is first. D29: the header (the
    keeper; the keys) is that of the version before it, and the version has no signature."""
    if "nostep1" in MUT:
        return None
    for l in LINKNAMES:
        if V.st(l) == "A" and V.homehead(l)[0] == r:
            causes = d29_one(V, l)
            if causes is not None:
                cur = V.cur(l)
                x = cur[1][8]
                return ("V", l, cur[1][2] + 1, "E", "cause", tuple(sorted(set(causes + [cur[0]]))),
                        (x[0], x[1], (), None))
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
    """D43: the height is 1 plus the largest height of the causes. V is a view that contains each cause.
    rec6 has 6 items, or 7 items with x (the header and the signatures) as item 7."""
    h = 0
    for c in rec6[5]:
        hh = V.rec(c)[6]
        if hh > h:
            h = hh
    return rec6[:6] + (h + 1, grp, rec6[6] if len(rec6) > 6 else NOX)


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
        entry = (rec6 if len(rec6) == 9 else mkrec(view_r(state, r), rec6),)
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
        if kind in ("V", "D", "H", "X"):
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


# ----------------------------------------------------------------------------------------------
# D30: signatures (drafts 27 to 30)
# ----------------------------------------------------------------------------------------------


def cited_versions(V, rec, ent):
    """The causes of rec that are versions of the entity at the address ent (D30: "the cited version is the
    cause that is a version of the entity at the address of that identity")."""
    out = []
    for c in rec[5]:
        rc = V.rec(c)                                  # a root record can be the cited version of a root type
        if rc[0] == "V" and rc[1] == ent:
            out.append((c, rc))
    return out


def cited_num(V, rec, ent, num):
    for c in rec[5]:
        rc = V.rec(c)
        if rc[0] == "V" and rc[1] == ent and rc[2] == num:
            return rc
    return None


def signers(V, l):
    """D25 (consent rule "anchor only"): the list of signers is the first keeper of the link, in the header of
    its first version (D7, D23). For a "replaces" link the model uses the same list (a limit, see the header)."""
    vs = V.vers.get(l)
    return (vs[0][1][8][0],) if vs else (None,)


def reqs_of(V, rec, rule):
    """D24, D27, D28, D30, D31, D33 item 6, D42: the requirements of a signature for one record.
    Returns a tuple of (name, identity, waiver): the waiver of D30 applies to that requirement only.
    For "D28", identity is the list of signers, and one of them is sufficient.
    rule = True: with the faults of the command "mutation" (the home range and the property SIG1);
    rule = False: the words of draft 30 only (the checks D30, D30W)."""
    k = rec[0]
    if k == "V":
        ent, num, st, how = rec[1], rec[2], rec[3], rec[4]
        if how in ("root", "cause"):
            return ()                                                 # D18; D24 "end by a cause": no signature
        hk = rec[8][0]
        if num == 1:
            if ent in LINKS:                                          # D24 "propose a link": the keeper of the anchor
                av = None
                for c, rc in cited_versions(V, rec, LINKS[ent]["anchor"]):
                    av = rc
                return (("keeper of the anchor", av[8][0] if av else None, False),)
            return (("first keeper", hk, False),)                     # D24 "make an object"
        prev = cited_num(V, rec, ent, num - 1)                        # the named version of the entity (D43)
        pk = prev[8][0] if prev is not None else None
        kc = st == "A" and (hk != pk or (rule and "self-handover" in MUT))   # D31: a change of keeper
        if ent in LINKS:
            if how == "cancel":
                return (("keeper", pk, True),)                        # D24 "cancel": the current keeper; waiver
            sg = signers(V, ent)
            if how == "end":
                return (("D28", sg, False),)                          # D28: one signer of the list; no waiver
            out = tuple(("D27", s, False) for s in sg)                # D27: each signer; no waiver
            if kc:
                out += (("keeper", pk, True), ("new keeper", hk, False))   # D31; waiver for the current keeper only
            return out
        if st == "E":
            return (("keeper", pk, True),)                            # D24 "end" of an object; waiver
        if kc:
            return (("keeper", pk, True), ("new keeper", hk, False))  # D31
        return (("keeper", pk, False),)                               # D24 "change" of an object
    if k == "D" and rec[4][1] in ("W", "AA"):
        nv = None
        for c, rc in cited_versions(V, rec, rec[1]):
            nv = rc
        return (("keeper of the participant", nv[8][0] if nv else None, False),)   # D33 item 6; no waiver
    if k == "H":
        cv = None
        for c, rc in cited_versions(V, rec, rec[1]):
            cv = rc
        return (("keeper", cv[8][0] if cv else None, True),)          # D42: the keeper, also of an ended entity; waiver
    return ()                                                         # "ready", erase, automatic disposition record


def made_class(V, t):
    """D18b: the made class of the type t (item 7 of its identity record). None if V holds no version of t."""
    if t in ROOTSET:
        return ROOTCLASS[t]
    vs = V.vers.get(t)
    if not vs:
        return None
    parts = vs[0][1][4].split(":")
    return parts[3] if len(parts) == 4 else None


def class_of(V, ent, rule=False):
    """D18b (draft 33): the class of an entity: "object" for a root type; else the made class of the type that its
    type reference names. The fault "d32-class" gives the reading of draft 32: a type has its own item 7 as its
    class."""
    if ent in ROOTSET:
        return "object"
    vs = V.vers.get(ent)
    if not vs:
        return None
    if ent in LINKS:
        return made_class(V, LINKS[ent]["type"])
    parts = vs[0][1][4].split(":")
    if parts[0] != "make":
        return None
    if rule and "d32-class" in MUT and len(parts) == 4:
        return parts[3]
    return made_class(V, parts[1])


def first_version_ok(V, rec, rule):
    """The rules of drafts 32 and 33 for a first version (a test of the home range, rule = True, and a check of
    the words of draft 33, rule = False). V holds the causes of rec. Returns None or "CLASS reason".
    D14a: a link names a link type with the made class "link". D24 "make an object": the made class of the type is
    not "link". D18a/D18b: the type reference names a type; a type made by the type-making root type has a made
    class that is not "type-making" and that is the class that the version of the root type that its type
    reference names gives (item 3). D18b: an entity of the class "link" has a link address. D18 (draft 33): the
    first version at a keeper address of a root record has that address as first keeper, the class "identity", and
    a signature of that address with a key of D18, condition 4, and no cited version."""
    if rec[0] != "V" or rec[2] != 1 or rec[4] == "root":
        return None
    ent = rec[1]
    if ent in LINKS:
        if made_class(V, LINKS[ent]["type"]) != "link":
            return "D14a the type reference of a link names a type whose made class is not 'link'"
        return None
    parts = rec[4].split(":")
    t, n = parts[1], int(parts[2])
    tc = made_class(V, t)
    if tc is None:
        return "D18a the type reference names no type that the range holds"
    if tc == "link":
        return "D24 'make an object': the made class of the type is 'link'"
    cls = tc
    if len(parts) == 4:
        mc = parts[3]
        if tc != "type-making" or t not in ROOTSET:
            return "D18a an entity with an item 7 is not made by a type-making root type"
        if mc == "type-making":
            return "D18b item 2: a type that is not a root type has the made class 'type-making'"
        num = n
        if rule and "maker-current" in MUT:
            num = V.vers[t][-1][1][2]                 # FAULT: the last version that the range holds (D6a)
        if mc != CFG.tm_classes.get(num):
            return "MAKER D18b item 3: the made class is not the class that the named version of the type-making root type gives"
        if rule and "d32-class" in MUT:
            cls = mc
    elif tc == "type-making":
        return "D18b: an entity whose type is type-making has no item 7"
    if cls == "link":
        return "CLS3 an entity with the class 'link' has an object address (D18b, D3)"
    if ent in GENKEYS and not (rule and "no-squat" in MUT):
        sigs = rec[8][2]
        if rec[8][0] != ent or cls != "identity" or cited_versions(V, rec, ent) or \
                not any(sg[0] == ent and sg[1] in GENKEYS[ent] for sg in sigs):
            return ("SQUAT the first version at the keeper address %s of a root record: first keeper %s, class %s"
                    % (ent, rec[8][0], cls))
    return None


def same_or_later(x, rid, rule):
    """D30, the exception: "other than the record itself and a later member of its group"."""
    if x == rid:
        return True
    if rule and "later-member" in MUT:
        return False
    return x[0] == rid[0] and x[1] == rid[1] and x[2] > rid[2]


def keys_at(V, ident, v, rule):
    """D40 (draft 29): an erase record does not remove the keys of an identity. The fault "erase-keys" (draft 28)
    removes them at each cut that contains the erase record."""
    if rule and "erase-keys" in MUT and ident in V.erase:
        return ()
    return v[8][1] or ()


def sig_status(Vc, rid, rec, sig, scc_fn, rule):
    """D30: the test of ONE signature. Returns "ok", "ended" (valid key, cited version "ended"), or a reason.
    Vc: a view that holds the record and its causes (the evaluating range). scc_fn(): the view of the records
    at or before the smallest closed cut of the record."""
    ident, key = sig[0], sig[1]
    if rule and "d27-key" in MUT:
        # draft 27: "a valid key of that identity when the home range committed the record"; the second range
        # uses "the keys of that identity that are valid by the records that the range holds"
        vs = [x for x in Vc.vers.get(ident, ()) if not same_or_later(x[0], rid, rule)]
        if vs:
            v = vs[-1][1]
            if key not in keys_at(Vc, ident, v, rule):
                return "K the key is not a key of the last version that the range holds"
            return "ended" if v[3] == "E" else "ok"
        return "ok" if key in GENKEYS.get(ident, ()) else "K the key is not a key of D18, condition 4"
    cited = cited_versions(Vc, rec, ident)
    if len(cited) > 1:
        return "C the record cites two versions of the identity"
    if cited:
        v = cited[0][1]
        # D30 (draft 32): the cited version is a version of an entity with the class "identity" (D18b)
        if not (rule and "no-class-test" in MUT) and class_of(Vc, ident, rule) != "identity":
            return "C the cited version is not of an entity with the class 'identity'"
        if key not in keys_at(Vc, ident, v, rule):
            return "K the key is not a key of the cited version"
        return "ended" if v[3] == "E" else "ok"
    # the exception: the record cites no version of the identity
    if ident not in GENKEYS:
        return "C no cited version, and no root record names the identity as a keeper"
    if ident in CFG.objects:                    # an identity with no address of an entity has no version
        pool = Vc.vers.get(ident, ()) if (rule and "d28-none" in MUT) else scc_fn().vers.get(ident, ())
        if any(not same_or_later(x[0], rid, rule) for x in pool):
            return "C no cited version, and a version of the identity is at or before the smallest closed cut"
    return "ok" if key in GENKEYS[ident] else "K the key is not a key of D18, condition 4"


def sig_check(Vc, rid, rec, scc_fn, rule):
    """D30: the test of the signatures of one record, for each requirement (draft 30: the waiver is a property of
    a requirement). Returns None (valid) or "CLASS reason"."""
    sigs = rec[8][2]
    reqs = reqs_of(Vc, rec, rule)
    if not reqs:
        return "SIGX a record that needs no signature has a signature" if sigs else None
    ids = [s[0] for s in sigs]
    if len(set(ids)) != len(ids):
        return "D30 one identity gives two signatures on one record"
    st = {}
    for s in sigs:
        st[s[0]] = sig_status(Vc, rid, rec, s, scc_fn, rule)
    for name, who, waiv in reqs:
        whos = who if name == "D28" else (who,)
        ok = False
        why = []
        for w in whos:
            s = st.get(w, "no signature of this identity")
            if s == "ok":
                ok = True
            elif s == "ended":
                if waiv and not (rule and "no-waiver" in MUT):
                    ok = True                                         # the waiver, for this requirement only
                elif rule and "waiver29" in MUT and any(wv and w2 == w for _, w2, wv in reqs):
                    ok = True                                         # draft 29: a property of the signature
                else:
                    why.append("the cited version is 'ended'")
            else:
                why.append(s)
        if not ok:
            cls = "D30W" if "the cited version is 'ended'" in why else "D30"
            return "%s requirement '%s' of %s is not met: %s" % (cls, name, list(whos), "; ".join(why))
    return None


def new_scc(V, r, causes):
    """The view of the records at or before the smallest closed cut of a record that range r adds now at the next
    position (or, for a member, at the position of the group): the log of r before it, and the smallest closed
    cut of each cause (D44). The record itself is not in the view; earlier members are."""
    key = V.key
    M = [0] * NR
    n = V.pos[r]
    M[r] = n
    if n:
        m0 = scc(key, r, n)
        for s in range(NR):
            if m0[s] > M[s]:
                M[s] = m0[s]
    for c in causes:
        if c[0] >= 0 and c[0] != r:
            ms = scc(key, c[0], c[1])
            for s in range(NR):
                if ms[s] > M[s]:
                    M[s] = ms[s]
    return view(subkey(key, M))


def covered(V, rid, rec):
    """D30: the items that a signature covers. A cause at the position of the record (an earlier member) has the
    name ("member", place): the party does not know the position (D43). V holds the causes."""
    k = rec[0]
    x = rec[8]
    nc = tuple(sorted((-2, c[2], 0) if (c[0] == rid[0] and c[1] == rid[1]) else c for c in rec[5]))
    if k == "V":                     # the identity digest (the entity), the header, the causes, the height; the group digest
        return ("V", rec[1], rec[2], rec[3], rec[4], x[0], x[1], nc, rec[6], x[3])
    if k == "D":                     # items 1, 2, 3 and 5 of D33, the purpose, the digest of the record before it
        prev = tuple(sorted((c, hash(V.rec(c))) for c in rec[5]
                            if c[0] >= 0 and V.rec(c)[0] == "D" and V.rec(c)[1:3] == rec[1:3]))
        items = ("D", rec[1], rec[2], rec[3], rec[4][0], rec[4][1], prev)
        if "keeper-covers-causes" in MUT:
            items += (nc, rec[6])
        return items
    if k == "H":                     # each item: entity, old and new home range, causes, height, the list
        return ("H", rec[1], rec[2], rec[3], rec[4], nc, rec[6])
    return None


def sig_digest(ident, items):
    """Each signature also covers the address of the identity that signs (D30)."""
    return hash((ident, items))


def seal(V, rid, rec, gd=None):
    """Set the group digest (a member) and compute the digest of each signature."""
    x = rec[8]
    if not x[2] and gd is None:
        return rec
    rec1 = rec[:8] + ((x[0], x[1], x[2], gd),)
    items = covered(V, rid, rec1)
    sigs = tuple((s[0], s[1], sig_digest(s[0], items)) for s in x[2])
    return rec[:8] + ((x[0], x[1], sigs, gd),)


def group_digest(conds, members):
    """D36b: the digest of the kind, the conditions, and, for each member in the order of the list, the identity
    digest of its entity and its header. No signature, no cause, no height, no position."""
    return hash(("one range", conds, tuple((m[1], m[2], m[3], m[4], m[8][0], m[8][1]) for m in members)))


def accept(V, r, rid, rec):
    """The test of the home range for the signatures of a record that it adds now (D30, D36a). V is the state of
    the test (with the earlier members of a group)."""
    if first_version_ok(V, rec, True) is not None:
        return False
    return sig_check(V, rid, rec, lambda: new_scc(V, r, rec[5]), True) is None


def finish(V, r, base, entry, label, rec6, hdr):
    """D30, D43: a party makes the record. It adds, as a cause, the named version (D6a) of the identity of each
    signature, and of the new keeper (D31). It signs. The home range keeps the record only if its test gives yes.
    Returns a list of (label, record). hdr = (keeper, keys) for a version, or None."""
    x0 = (hdr[0], hdr[1], (), None) if hdr else NOX
    tmp = rec6[:6] + (0, None, x0)
    reqs = reqs_of(V, tmp, True)
    pos = len(P_LOG[base]) + 1
    rid = (r, pos, len(entry))
    if not reqs:
        return [(label, mkrec(V, rec6[:6] + (x0,)))]
    fixed = []
    alts = []
    for name, who, w in reqs:
        if name == "D28":
            alts.append(who)
        elif who not in fixed and who is not None:
            fixed.append(who)
    sets = []
    for combo in (product(*alts) if alts else [()]):
        s = list(fixed)
        for w in combo:
            if w is not None and w not in s:
                s.append(w)
        s = tuple(sorted(s))
        if s not in sets:
            sets.append(s)
    out = []
    for ids in sets:
        causes = set(rec6[5])
        cite = {}
        for w in ids:
            if w in CFG.objects and "d27-key" not in MUT:
                nv = named(V, r, w)
                if nv is not None:
                    causes.add(nv[0])                                 # D30, D43: the named version of the identity
                    cite[w] = nv
        causes = tuple(sorted(causes))
        for keys in product(*[CANDKEYS.get(w, ()) for w in ids]):
            sigs = tuple((w, kk, None) for w, kk in zip(ids, keys))
            rec = mkrec(V, rec6[:5] + (causes, (x0[0], x0[1], sigs, None)))
            rec = seal(V, rid, rec)
            if not accept(V, r, rid, rec):
                continue
            suffix = (" [" + ",".join("%s:%s" % (w, kk) for w, kk in zip(ids, keys)) + "]") if MULTI else ""
            out.append((label + suffix, rec))
            if "rewrite-stale" in MUT and rec[0] == "V":
                # FAULT: the party signed when the range held an older version of the identity; the range gives the
                # record the new causes and keeps the old signatures
                for w, nv in cite.items():
                    older = [x for x in V.vers.get(w, ()) if x[1][2] == nv[1][2] - 1]
                    if not older:
                        continue
                    oc = tuple(sorted((set(causes) - {nv[0]}) | {older[0][0]}))
                    old = seal(V, rid, mkrec(V, rec6[:5] + (oc, (x0[0], x0[1], sigs, None))))
                    out.append((label + suffix + " (rewritten)", rec[:8] + ((x0[0], x0[1], old[8][2], None),)))
    return out


def can_sign(V, r, j):
    """Section 15, item 11: can the identity j give a signature that counts with no waiver at the range r?"""
    nv = named(V, r, j) if j in CFG.objects else None
    if nv is None:
        return bool(set(GENKEYS.get(j, ())) & set(CANDKEYS.get(j, ())))
    return nv[1][3] != "E" and class_of(V, j) == "identity" and bool(set(nv[1][8][1] or ()) & set(CANDKEYS.get(j, ())))


def requests(V, r, base=None, entry=(), member=False):
    """Each request for ONE record and each input of a keeper that range r can take at its held cut V and
    that gives a valid record (D36a, items 2 and 3 of the input). Returns a list of (label, record).
    D30, D43 (draft 24): a party makes the version with its causes before the range takes the request. The
    record here is the one record that is valid in this state: it has exactly the causes of the table of D43.
    For a member of a group (D36b), V contains the earlier members: base is the log before the group, and
    entry is the list of the earlier members. finish() adds the signatures (D30)."""
    out = []
    if base is None:
        base = V.key[r]
    no_end = CFG.no_end

    def add(label, rec6, hdr):
        out.extend(finish(V, r, base, entry, label, rec6, hdr))

    # ---- objects: D24 rows "make an object", "change", "end"; D31; D40 "erase"
    for o in OBJS:
        vs = V.vers.get(o)
        if not vs:
            if CFG.objects[o] == r:                                   # D22: only the first home range
                keys = KEYSETS[o][0] if o in KEYSETS else None
                fk = CFG.first_keeper.get(o, CFG.root_keeper)
                if o in CFG.made_types:
                    # D18b: a type made by the type-making root type; the party names one version of it and a made
                    # class; the home range tests it (first_version_ok())
                    for tid, tv in V.vers.get(CFG.tm, ()):
                        for mc in ("object", "link", "identity", "type-making"):
                            add("make object %s from %s %d, made class %s" % (o, CFG.tm, tv[2], mc),
                                ("V", o, 1, "A", "make:%s:%d:%s" % (CFG.tm, tv[2], mc), (tid,)), (fk, keys))
                    continue
                tys = CFG.obj_types.get(o, ("T",))
                for t in tys:
                    if t in ROOTSET:
                        tc = (ROOTID[t], 1)                           # D43: the version of the type (a root record)
                    else:
                        nt = named(V, r, t)
                        if nt is None:
                            continue
                        tc = (nt[0], nt[1][2])
                    lab = "make object %s" % o + ("" if len(tys) == 1 else ", type %s" % t)
                    add(lab, ("V", o, 1, "A", "make:%s:%d" % (t, tc[1]), (tc[0],)), (fk, keys))
                    for s2 in CFG.squat.get(o, ()) + CFG.first_keepers.get(o, ()):
                        # D18 (draft 33): a different party tries to make the first version at a keeper address
                        add(lab + ", keeper %s" % s2, ("V", o, 1, "A", "make:%s:%d" % (t, tc[1]), (tc[0],)),
                            (s2, GENKEYS.get(s2) or (KEYSETS[s2][0] if s2 in KEYSETS else None)))
            continue
        if V.homehead(o)[0] != r:                                     # D22a: only the home range
            continue
        cur = vs[-1]
        if cur[1][3] != "A":
            # D40: the home range erases an identity after its version "ended"; the erase record cites that version
            if cur[1][3] == "E" and o in CFG.erasable and o not in V.erase and class_of(V, o) == "identity":
                add("erase %s" % o, ("X", o, None, None, None, (cur[0],)), None)
            continue                                                  # D24: no version after "ended"
        causes = [cur[0]]                                             # D43: the version before it
        nh = new_home_cause(V, r, o)
        if nh is not None:
            causes.append(nh)
        causes = tuple(sorted(causes))
        ck, ckeys = cur[1][8][0], cur[1][8][1]
        if sum(1 for x in vs if x[1][3] == "A") < CFG.maxver.get(o, 1):
            add("change %s" % o, ("V", o, cur[1][2] + 1, "A", "change", causes), (ck, ckeys))
            for ks in KEYSETS.get(o, ()):
                if ks != ckeys:                                       # a change of the keys of an identity
                    add("change %s, keys %s" % (o, ",".join(ks)), ("V", o, cur[1][2] + 1, "A", "change", causes), (ck, ks))
            if o in CFG.keeper_change:
                for nk in CFG.keeper_targets:
                    if nk != ck:                                      # D31 (draft 30): a different identity
                        add("change %s, new keeper %s" % (o, nk), ("V", o, cur[1][2] + 1, "A", "change", causes), (nk, ckeys))
        if o not in no_end:
            add("end %s" % o, ("V", o, cur[1][2] + 1, "E", "end", causes), (ck, ckeys))
            if o in CFG.end_keysets:
                for ks in KEYSETS.get(o, ()):
                    if ks != ckeys:
                        add("end %s, keys %s" % (o, ",".join(ks)), ("V", o, cur[1][2] + 1, "E", "end", causes), (ck, ks))
            if o in CFG.end_nokey and ckeys:
                add("end %s, no key" % o, ("V", o, cur[1][2] + 1, "E", "end", causes), (ck, ()))
    # ---- later versions of a root type (D18: the home range of the root type adds them)
    for t, mx in CFG.root_changes.items():
        vs = V.vers[t]
        if V.homehead(t)[0] != r or len(vs) >= mx:
            continue
        cur = vs[-1]
        add("change %s" % t, ("V", t, cur[1][2] + 1, "A", "change", (cur[0],)), (cur[1][8][0], None))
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
            if L["type"] in ROOTSET:
                tcause = ROOTID[L["type"]]
            else:
                ntv = named(V, r, L["type"])                          # a link type that a type-making root type made
                if ntv is None:
                    continue
                tcause = ntv[0]
            causes = [tcause, an[0]]                                  # D43: type version; current version of the anchor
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
                # D23: the first keeper of the link is the keeper of its anchor
                add("propose %s, rank %d" % (l, rank),
                    ("V", l, 1, "P", "propose:%d" % rank, tuple(sorted(set(causes)))), (an[1][8][0], None))
            continue
        if V.homehead(l)[0] != r:
            continue
        cur = vs[-1]
        st = cur[1][3]
        ck = cur[1][8][0]
        if st == "P":
            # D24 row "activate" (draft 24): one "reserved" record for each participant in a role with a hard
            # limit, which the home range of the link holds. The home range adds the version only if each item
            # of D39 is true for the link at its held cut with the version added.
            causes = [cur[0]]
            ok = True
            for p in PARTS[l]:
                if (p, l) in HARD:
                    res = [x for x in V.seq(p, l) if x[1][3] == "reserved"]
                    if not res:
                        ok = "noreserve" in MUT
                        break
                    causes.append(res[-1][0])
            if ok and l not in getattr(CFG, "no_activate", ()):
                rec6 = ("V", l, cur[1][2] + 1, "A", "activate", tuple(sorted(causes)))
                # For a member of a group, the test of the home range is test 3 of D36b (build_group()).
                if member and "old-test3" not in MUT:
                    add("activate %s" % l, rec6, (ck, None))
                elif "old-activate" in MUT or with_entry(V, r, base, entry + (mkrec(V, rec6),)).active(l):
                    add("activate %s" % l, rec6, (ck, None))
            add("cancel %s" % l, ("V", l, cur[1][2] + 1, "E", "cancel", (cur[0],)), (ck, None))
        elif st == "A":
            if sum(1 for x in vs if x[1][3] == "A") < CFG.maxver.get(l, 1):
                add("change %s" % l, ("V", l, cur[1][2] + 1, "A", "change", (cur[0],)), (ck, None))
                if l in CFG.keeper_change:
                    for nk in CFG.keeper_targets:
                        if nk != ck:                                  # D31 (draft 30): a different identity
                            add("change %s, new keeper %s" % (l, nk), ("V", l, cur[1][2] + 1, "A", "change", (cur[0],)), (nk, None))
            if l not in no_end:
                add("end %s" % l, ("V", l, cur[1][2] + 1, "E", "end", (cur[0],)), (ck, None))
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
        # record of the sequence only: D36a rejects each other input. finish() adds the named version of the
        # identity of the keeper as a cause (D36a: "the range selects that cause").
        if cd == "reserved":
            add("keeper of %s withdraws from %s" % (p, l), build_disp(V, r, p, l, "released", 1, "W"), None)
        elif cd == "accepted":
            add("keeper of %s withdraws from %s" % (p, l),
                build_disp(V, r, p, l, "ended" if (p, l) in HARD else "refused", 1, "W"), None)
        elif cd == "refused" and last[1][4][1] == "W":
            if V.st(l) == "A" and policy_permits(V, r, p):
                add("keeper of %s accepts %s again" % (p, l), build_disp(V, r, p, l, "accepted", 5, "AA"), None)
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
                    add("'ready' record for %s, old home range %s" % (e, RN[old]),
                        ("R", e, old, None, None, (nv[0],)), None)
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
                # D42, D30: the keeper in the named version of the entity signs, also if it is "ended"
                add("handoff of %s to %s, with %s" % (e, RN[rid[0]], rid_str(rid)),
                    ("H", e, r, rid[0], lst, tuple(sorted(set(causes)))), None)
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
    Returns a list of (names of the keys, members); one entry for one position. An empty list: the range rejects
    each such request."""
    name, conds, labels = g
    assert len(labels) > 1 or conds                   # D36b: a group with one member has one condition or more
    # D36c: the addresses that a condition can name
    extra = []                                        # D43, row "the first member of a group"
    for c in conds:
        ent = c[1]
        if c[0] == "version":
            if V.homehead(ent)[0] != r:
                return []                             # this range is the home range of the entity
        elif ent in LINKS:
            a = LINKS[ent]["anchor"]
            if not V.exists(a) or V.homehead(a)[0] != r:
                return []                             # the anchor exists before the group; this range is its home range
        elif CFG.objects.get(ent) != r:
            return []                                 # the range that D22 gives for the address
    base = V.key[r]
    pos = len(P_LOG[base]) + 1
    results = []
    # test 1: each condition is true in the state before the group ("cond-after": after the first member)
    if "cond-after" not in MUT:
        for c in conds:
            if not cond_true(V, r, c):
                return results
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

    def step(i, entry, Vp, keys):
        if i == len(labels):
            done(entry, Vp, keys)
            return
        if i == 1 and "cond-after" in MUT:
            for c in conds:
                if not cond_true(Vp, r, c):
                    return
        # test 2: each member is valid in the state that the earlier members give (the state for the test of
        # member k: the members 1 to k-1 are in the log at the position of the group). D30, D36b: the signature
        # of a member is tested in that state, against the version of the identity that the member cites (an
        # earlier member, never a later member). Each set of keys is one request.
        for lab, rec in requests(Vp, r, base, entry, True):
            if lab.split(" [")[0] != labels[i]:
                continue
            if i == 0 and extra:
                causes = tuple(sorted(set(rec[5]) | set(extra)))
                if causes != rec[5]:
                    rec = mkrec(Vp, rec[:5] + (causes, rec[8]))
                    if not accept(Vp, r, (r, pos, 0), rec):
                        continue
            rec = rec[:7] + ((name, len(labels), i, conds),) + rec[8:]
            e2 = entry + (rec,)
            step(i + 1, e2, with_entry(V, r, base, e2), keys + (lab[len(labels[i]):],))

    def done(entry, Vp, keys):
        for m in entry:
            # test 3: for each member "activate": D39 is true at the held cut with the complete group added
            if m[4] == "activate" and "old-test3" not in MUT and not Vp.active(m[1]):
                return
            # test 4: for each member that is the first version of a link: the anchor is not ended at the held cut
            # with the complete group added (D41)
            if m[1] in LINKS and m[2] == 1 and "no-test4" not in MUT and Vp.ended(LINKS[m[1]]["anchor"]):
                return
        # D36b: each member gives the group digest and its place; each signature of a member covers the group digest
        gd = group_digest(conds, entry)
        out = tuple(seal(Vp, (r, pos, i), m, (gd, 0 if "gd-place" in MUT else i)) for i, m in enumerate(entry))
        results.append(("".join(keys), out))

    step(0, (), V, ())
    return results


def all_requests(V, r):
    """Each valid request of range r at V: for one record, or for one group. label -> record or members."""
    k = (r, V.key)
    res = REQC.get(k)
    if res is None:
        if len(REQC) > 30000:
            REQC.clear()
        res = {}
        for label, rec in requests(V, r):
            res[label] = rec
        for g in CFG.groups.get(r, ()):
            for keys, entry in build_group(V, r, g):
                res["group %s %s%s" % (g[0], list(g[2]), keys)] = entry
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


def stale_sig(V, Vn, r, reqs, item, nh):
    """STALE-SIG (D30, draft 30; section 15, item 21). A party made each request of reqs in the state V. Range r
    takes one other item first and is then in the state Vn.
    STALE1: a signed version, member or handoff record whose signer has a newer version that r now holds is old
            (its signature covers the causes): the range must not take it.
    STALE2: a signed input of a keeper does not become old for that reason alone (its signature does not cover the
            causes; the range selects the causes): the range takes it if its key is in the newer version and that
            version is not "ended"; else it rejects it."""
    reqs2 = all_requests(Vn, r)
    pos = len(P_LOG[V.key[r]]) + 1
    pos2 = len(P_LOG[Vn.key[r]]) + 1

    def cited_old(m, w):
        out = []
        for c in m[5]:
            if c[0] == r and c[1] == pos:
                continue                                  # an earlier member of the group (not a newer version)
            if c[0] >= 0:
                rc = V.rec(c)
                if rc[0] == "V" and rc[1] == w:
                    out.append(c)
        return out

    for lab, val in reqs.items():
        if lab == item[1]:
            continue
        single = isinstance(val[0], str)
        mem = (val,) if single else val
        if single and val[0] == "D":
            sg = val[8][2]
            if not sg or sg[0][0] not in CFG.objects:
                continue
            w, key = sg[0][0], sg[0][1]
            cv = cited_old(val, w)
            nv2 = named(Vn, r, w)
            if nv2 is None or (cv and nv2[0] == cv[0]):
                continue
            p, l = val[1], val[2]
            if Vn.last(p, l) != V.last(p, l) or named(Vn, r, p) != named(V, r, p) or Vn.st(l) != V.st(l):
                continue                                  # the record before it, item 5 or the link changed (D36a)
            expect = key in (nv2[1][8][1] or ()) and nv2[1][3] != "E"
            v2 = reqs2.get(lab)
            got = v2 is not None and v2[8][2] == val[8][2]
            STATS["stale2_ok" if expect else "stale2_rej"] += 1
            if expect != got:
                event("STALE2 a signed input of a keeper: the identity of the keeper has a newer version; the text says "
                      "that the range %s it, and the program %s it" % ("takes" if expect else "rejects",
                                                                        "takes" if got else "rejects"), lab)
            continue
        changed = False
        for idx, m in enumerate(mem):
            for sg in m[8][2]:
                w = sg[0]
                if w not in CFG.objects:
                    continue
                if any(mm[0] == "V" and mm[1] == w for mm in mem[:idx]):
                    continue                              # the cited version is an earlier member of the group
                cv = cited_old(m, w)
                nv2 = named(Vn, r, w)
                if nv2 is not None and (not cv or nv2[0] != cv[0]):
                    changed = True
        if not changed:
            continue
        STATS["stale1"] += 1
        v2 = reqs2.get(lab)
        if v2 is not None and norm(v2, r, pos2) == norm(val, r, pos):
            event("STALE1 a signed request whose signer has a newer version that the range holds is still taken "
                  "(D30: it is old)", lab)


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
                    st2 = append(st2, r, None, (mkrec(Vx, rec6[:5] + (fixed, lab[8]), lab[7]),))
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
            # ERASE (D4, D40, draft 29): when range r now holds an erase record of an identity, each test of a signature
            # of that identity that was true before is true after it
            Vn = view_r(st2, r)
            for ident in Vn.erase:
                if ident in V.erase:
                    continue
                for s in range(NR):
                    for j, ent_ in enumerate(V.logs[s]):
                        for i, rc in enumerate(ent_):
                            if not any(sg[0] == ident for sg in rc[8][2]):
                                continue
                            rid = (s, j + 1, i)
                            STATS["erase_checked"] += 1
                            before = sig_check(V, rid, rc, lambda: view(subkey(V.key, scc(V.key, s, j + 1))), True)
                            after = sig_check(Vn, rid, rc, lambda: view(subkey(Vn.key, scc(Vn.key, s, j + 1))), True)
                            if before is None and after is not None:
                                event("ERASE a test of a signature was true before the erase of the identity and is false "
                                      "after it, in range %s (D4, D40)" % RN[r], "%s: %s" % (rid_str(rid), after))
            if CFG.sig_stale:
                stale_sig(V, Vn, r, reqs, item, nh)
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


def prist(key, rid, rec):
    """The test of D30 with the words of draft 30 (no fault), from the record and the records at or before its
    smallest closed cut only. Also SIGC: each signature covers the items that D30 gives. Returns a list of
    classes with reasons (empty: valid). The result is a function of that cut and the record: it is kept."""
    M = scc(key, rid[0], rid[1])
    mk = subkey(key, M)
    k = (mk, rid)
    res = PRIST.get(k)
    if res is not None:
        return res
    if len(PRIST) > 500000:
        PRIST.clear()
    Vm = view(mk)
    res = []
    why = sig_check(Vm, rid, rec, lambda: Vm, False)
    if why:
        res.append(why)
    sigs = rec[8][2]
    if sigs:
        items = covered(Vm, rid, rec)
        for sg in sigs:
            if sg[2] != sig_digest(sg[0], items):
                res.append("SIGC a signature does not cover the items of the record as it is in the log (D30)")
                break
        # counts for the README (one record = one smallest closed cut and one name)
        h = hash(k)
        SIGSTATS.setdefault("signed records", set()).add(h)
        for sg in sigs:
            st = sig_status(Vm, rid, rec, sg, lambda: Vm, False)
            cv = cited_versions(Vm, rec, sg[0])
            if not cv:
                SIGSTATS.setdefault("a signature with no cited version (keys of D18, condition 4)", set()).add(h)
            else:
                if cv[0][0][0] != rid[0]:
                    SIGSTATS.setdefault("a signature whose cited version is in the log of a different range", set()).add(h)
                if cv[0][0][0] == rid[0] and cv[0][0][1] == rid[1]:
                    SIGSTATS.setdefault("a member whose cited version is an earlier member of its group", set()).add(h)
            if st == "ended":
                SIGSTATS.setdefault("a signature whose cited version is 'ended' (the waiver of D30)", set()).add(h)
        if rec[0] == "V" and rec[4] == "change" and rec[8][0] != cited_num(Vm, rec, rec[1], rec[2] - 1)[8][0]:
            SIGSTATS.setdefault("a change of keeper (D31)", set()).add(h)
    PRIST[k] = res
    return res


def freeze_check(views, bad):
    """Section 15, item 11 (draft 30). For each entity whose keeper's cited version (the named version of the
    identity of the keeper at the home range) is "ended": the waiver of D30 must permit the end of an object, the
    cancel of a "proposed" link, a change of keeper (to an identity that can sign) and the move, except in the two
    cases that item 11 states (the cited version contains no key; no party holds a key of it). In these two cases,
    no such request may be valid. An active link is the stated link case: it is only counted."""
    for r in range(NR):
        V = views[r]
        labs = set(k.split(" [")[0] for k in all_requests(V, r) if not k.startswith("group"))
        for e in OBJS + LINKNAMES:
            if not V.exists(e) or V.homehead(e)[0] != r:
                continue
            nv = named(V, r, e)
            if nv is None:
                continue
            kid = nv[1][8][0]
            if kid not in CFG.objects:
                continue
            kv = named(V, r, kid)
            if kv is None or kv[1][3] != "E":
                continue
            keys = kv[1][8][1] or ()
            stuck = not keys or all(k in CFG.lost for k in keys)
            st = nv[1][3]
            want = []
            if e in LINKS and st == "A":
                STATS["frozen_link"] += 1
                continue
            if e in OBJS and st == "A":
                if e not in CFG.no_end:
                    want.append("end %s" % e)
                if e in CFG.keeper_change and sum(1 for x in V.vers[e] if x[1][3] == "A") < CFG.maxver.get(e, 1):
                    for j in CFG.keeper_targets:
                        if j != kid and can_sign(V, r, j):
                            want.append("change %s, new keeper %s" % (e, j))
            if e in LINKS and st == "P":
                want.append("cancel %s" % e)
            if e in CFG.movers and len(V.hand.get(e, ())) < CFG.max_handoff:
                for rid, rec in V.ready:
                    if rec[1] == e and rec[2] == r and rid[0] != r and \
                            not any(rid in h[1][5] for h in V.hand.get(e, ())):
                        want.append("handoff of %s to %s, with %s" % (e, RN[rid[0]], rid_str(rid)))
            if not want:
                continue
            STATS["frozen_allowed" if stuck else "frozen_checked"] += 1
            for w in want:
                if stuck and w in labs:
                    bad("F11 section 15, item 11: the cited version of the keeper has no key that a party holds, and a "
                        "request is still valid", "%s at %s: %s" % (e, RN[r], w))
                if not stuck and w not in labs:
                    bad("FROZEN section 15, item 11: an entity whose keeper ended can not do what the waiver of D30 "
                        "permits", "%s at %s: %s" % (e, RN[r], w))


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
                # AUTO5 (D43, draft 30): no automatic record of D36a cites more than five causes
                if (rec[0] == "V" and rec[4] == "cause") or (rec[0] == "D" and rec[4][1] is None):
                    if len(rec[5]) > STATS["maxcauses_auto"]:
                        STATS["maxcauses_auto"] = len(rec[5])
                    if len(rec[5]) > 5:
                        bad("AUTO5 an automatic record cites more than five causes (D43)", rid_str((r, j + 1, i)))
                # D30 (the words of draft 30, no fault): the test of each signature, from the record and the records
                # at or before its smallest closed cut; SIGC: each signature covers the items of the record
                for c in prist(key, (r, j + 1, i), rec):
                    bad(c, rid_str((r, j + 1, i)))
                # drafts 32 and 33: the rules of a first version, by the words of draft 33, at its smallest closed cut
                if rec[0] == "V" and rec[2] == 1:
                    Mf = scc(key, r, j + 1)
                    why = first_version_ok(view(subkey(key, Mf)), rec, False)
                    if why:
                        bad(why, "%s %s" % (rec[1], rid_str((r, j + 1, i))))
            # G8 (D36b): each member gives the group digest and its place, computed from the complete group
            if entry[0][7] is not None:
                gd = group_digest(entry[0][7][3], entry)
                for i, m in enumerate(entry):
                    if m[8][3] != (gd, i):
                        bad("G8 a member gives a group digest or a place that is not computed from the complete group (D36b)",
                            entry[0][7][0])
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
    # ---- CLS1 to CLS3 (D18b, draft 33): exactly one class; it does not change; a type is never a link or an
    # identity; the class "link" and a link address
    for ent, vs in V.vers.items():
        c = class_of(V, ent)
        if c is None:
            bad("CLS1 an entity has no class at a closed cut", ent)
            continue
        k = (ent, vs[0][1])
        c0 = CLASSSEEN.setdefault(k, c)
        if c0 != c:
            bad("CLS1 the class of an entity changes between two closed cuts", "%s: %s and %s" % (ent, c0, c))
        is_type = ent in ROOTSET or c == "type-making"
        if is_type and c in ("link", "identity"):
            bad("CLS2 a type is a link or an identity", ent)
        if ent in ROOTSET and c != "object":
            bad("CLS2 the class of a root type is not 'object'", ent)
        if (c == "link") != (ent in LINKS):
            bad("CLS3 the class 'link' and a link address do not agree (D18b, D3)", ent)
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
                # AUTO1 (D29, D36a step 1, draft 30): the home range cites exactly ONE cause of the cases
                if len([c for c in rec[5] if c != p[0]]) != 1:
                    bad("AUTO1 an automatic version 'ended' by a cause cites more or less than one cause of D29 "
                        "(D36a, step 1)", ent)
                if rec[8][:2] != p[1][8][:2]:
                    bad("D29 the header of a version 'ended' by a cause is not the header of the version before it", ent)
            # D31 (draft 30): an identity whose cited version is "ended" gives, as the current keeper, a change of
            # keeper one time for each entity at most
            if rec[3] == "A" and rec[4] == "change":
                pk = p[1][8][0]
                if pk in CFG.objects and any(sg[0] == pk for sg in rec[8][2]):
                    cv = cited_versions(V, rec, pk)
                    if cv and cv[0][1][3] == "E":
                        n31 = sum(1 for _, rr in vs[:i] if rr[3] == "A" and rr[4] == "change" and
                                  any(c[1][3] == "E" for c in cited_versions(V, rr, pk)) and
                                  any(sg[0] == pk for sg in rr[8][2]))
                        if n31 >= 1:
                            bad("D31 an identity whose cited version is 'ended' gives, as the keeper, more than one "
                                "change of keeper (or change) of one entity", "%s by %s" % (ent, pk))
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
                elif n3 > 1:
                    bad("AUTO1 a record of item 3a cites more than one record of the list 'no activation' (draft 30)",
                        "%s %s" % (p, l))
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
    # SIG1 (D30, draft 30: one answer). The home range added each signed record only when its test gave "yes" at that
    # time. Each range that holds the record (also the home range, later) must give "yes" with the same test. The
    # test of one held cut is done one time (the result is a function of the held cut).
    for r in range(NR):
        Vr = views[r]
        if Vr.key in SIGDONE:
            continue
        if len(SIGDONE) > 1000000:
            SIGDONE.clear()
        SIGDONE.add(Vr.key)
        for s in range(NR):
            for j, entry in enumerate(Vr.logs[s]):
                for i, rec in enumerate(entry):
                    if not rec[8][2]:
                        continue
                    rid = (s, j + 1, i)
                    STATS["sig1"] += 1
                    res = sig_check(Vr, rid, rec, lambda: view(subkey(Vr.key, scc(Vr.key, s, j + 1))), True)
                    if res is not None:
                        bad("SIG1 range %s tests a signature of a record that the home range added; the home range gave "
                            "'yes' and this range gives 'no' (D30: one answer)" % RN[r], "%s: %s" % (rid_str(rid), res))
    if CFG.freeze:
        freeze_check(views, bad)
    # CLS1 (D18b): each range that holds an entity gives it the class that the complete logs give
    for e in full.vers:
        cf = class_of(full, e)
        for r in range(NR):
            if e in views[r].vers and class_of(views[r], e) != cf:
                bad("CLS1 two ranges give one entity two classes", "%s at %s" % (e, RN[r]))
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
    print("  signatures: tests of SIG1 %d; signed records (one smallest closed cut each) %d; largest number of causes "
          "of an automatic record %d" % (STATS["sig1"], len(SIGSTATS.get("signed records", ())), STATS["maxcauses_auto"]))
    for k in sorted(SIGSTATS):
        if k != "signed records":
            print("    %-80s %d" % (k, len(SIGSTATS[k])))
    if CFG.sig_stale:
        print("  STALE-SIG: signed requests made old by a newer version of a signer %d; inputs of a keeper with a newer "
              "version of the keeper: still good %d, made old %d" % (STATS["stale1"], STATS["stale2_ok"], STATS["stale2_rej"]))
    if CFG.freeze:
        print("  FREEZE (section 15, item 11): states x entities tested %d; in the two frozen cases %d; active links of an "
              "ended keeper (the stated link case) %d" % (STATS["frozen_checked"], STATS["frozen_allowed"], STATS["frozen_link"]))
    if CFG.made_types or CFG.squat:
        print("  CLASSES: (entity, first version, class) seen at closed cuts %d; %s" % (
            len(CLASSSEEN), ", ".join("%s %s" % (c, sum(1 for v in CLASSSEEN.values() if v == c))
                                      for c in ("object", "link", "identity", "type-making"))))
    if STATS["erase_checked"]:
        print("  ERASE: tests of a signature before and after an erase %d" % STATS["erase_checked"])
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
            if args[2:] == ["show"]:
                run(scen, 150000)              # the complete report with the traces
                sys.exit(0)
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
