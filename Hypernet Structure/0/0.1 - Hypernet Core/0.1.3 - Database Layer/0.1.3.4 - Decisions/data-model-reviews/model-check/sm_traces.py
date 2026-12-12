"""sm_traces.py: the trace runner and the named review cases for sm_model.py.

It feeds the TEST chain of 0.1.3.7.1 (FMT) 12.10 and 12.12 (items 1 to 23, positions 1 to 41), the applications of
0.1.3.7.5 (RQ) section 9 (items 24 to 46, positions 42 to 62), and the three worked traces of 0.1.3.7.2 (SM)
section 13. It compares each record, cause set, height, `pver`, position and rejection code with the values that
those documents write (and, for FMT positions 1 to 18, the values that the FMT vector tool compute_vectors.py
builds). Then it runs the cases of SM section 19.3.

Use:  python sm_traces.py            (rule "new" = SEC 14.1, and then rule "old"; the differences)
      python sm_traces.py old|new    (one rule)
      python sm_traces.py cases      (the cases of SM 19.3 only)
      python sm_traces.py selfcheck  (two faults in sm_model.py; each must give a mismatch)
"""
import hashlib
import re
import sys

import sm_model as sm
from sm_model import (A, H, Hdr, IdRec, Occ, Ver, Disp, Erase, GroupEnv, Request, KeeperInput, OtherItem,
                      IdPayload, LinkPayload, Role, LinkType, K1, State, Config, Party, step, abytes, atext,
                      rec_digest, payload_digest, id_digest, group_digest)


def trand(label, n=16):
    return hashlib.sha256(b"hn/db/TEST-RANDOM/" + label.encode()).digest()[:n]


# ---------------------------------------------------------------------------------------------------------------
# The TEST genesis manifest (FMT 12.4, 9.3)
# ---------------------------------------------------------------------------------------------------------------

K991, K992 = A("0.99.1"), A("0.99.2")
T_ID, T_OBJ, T_REL, T_NAME = A("0.4.1"), A("0.4.2"), A("0.6.1"), A("0.6.2")
KEY1, KEY2, KEY3 = (1, "pub1"), (1, "pub2"), (1, "pub3")          # TEST keys (FMT 12.3, 12.11), abstract

REL_ROLES = (Role("from", 1, 1, "any object", 1, None), Role("to", 1, 1, "any entity", 2, None))
NAME_ROLES = (Role("holder", 1, 1, "any object", 1, None), Role("name", 1, 1, ("types", (T_OBJ,)), 1, 1))
LT_REL = LinkType(REL_ROLES, (1,), None, False, None, False, True)
LT_NAME = LinkType(NAME_ROLES, (1,), None, False, None, True, True)


def test_genesis(extra_roots=(), extra_keepers=None):
    roots = [(T_ID, "identity", "identity", K991, b"identity type"),
             (T_OBJ, "object", "object", K991, b"object type"),
             (T_REL, "relates", "link", K992, LT_REL),
             (T_NAME, "holds-name", "link", K992, LT_NAME)] + list(extra_roots)
    keepers = {K991: {KEY1}, K992: {KEY2}}
    keepers.update(extra_keepers or {})
    return sm.Genesis(roots, keepers)


# ---------------------------------------------------------------------------------------------------------------
# A party that makes items against the state of the range (it computes digests and heights)
# ---------------------------------------------------------------------------------------------------------------


class World:
    def __init__(self, G, cfg, names=None, keep=True):
        self.keep = keep
        self.G = G
        self.cfg = cfg
        self.S = State(G)
        self.party = Party(G)
        self.names = dict(names or {})        # short name -> address
        self.results = []

    def ad(self, x):
        if isinstance(x, tuple):
            return x
        return self.names[x] if x in self.names else A(x)

    def name_of(self, a):
        for k, v in self.names.items():
            if v == a:
                return k
        return atext(a)

    # ---- causes: "root(0.4.2)", "#q", "#q.k", "G1" (an earlier member, form 3)
    def cause(self, spec, members=()):
        S = self.S
        if spec.startswith("root("):
            a = A(spec[5:-1])
            return (("R", a), S.G.roots[a].digest), 0
        if spec.startswith("G"):
            k = int(spec[1:])
            m = members[k - 1]
            return (("G", k), rec_digest(m)), m.height
        q = spec[1:]
        if "." in q:
            p, k = q.split(".")
            rec = S.get((int(p), int(k)))
            return (("M", int(p), int(k)), rec_digest(rec)), rec.height
        rec = S.get((int(q), 0))
        return (("P", int(q)), rec_digest(rec)), rec.height

    def causes(self, specs, members=()):
        cs, hs = [], []
        for s in specs:
            c, h = self.cause(s, members)
            cs.append(c)
            hs.append(h)
        return frozenset(cs), 1 + max(hs, default=0)

    def tref(self, taddr, tn):
        S = self.S
        ref = sm.version_n(S, taddr, tn)
        return (taddr, tn, rec_digest(S.get(ref)))

    def version(self, addr, n, state, keeper, causes, payload=None, salt=None, typ=None, tn=1, link=None,
                height=None, members=(), idrec_over=None):
        """typ: the type of a first version; link: dict(roles=[(name, q)], signers=[...], rank=r)."""
        S = self.S
        a = self.ad(addr)
        keeper = self.ad(keeper)
        cs, h = self.causes(causes, members) if causes else (frozenset(), 1)
        if height is not None:
            h = height
        if payload is not None:
            salt = salt or H("salt", a, n)
            pd = payload_digest(salt, payload)
        else:
            same = [m for m in members if m.addr == a]
            if same:
                pd = same[-1].hdr.pd                      # an earlier member of the same group
            else:
                cur = sm.named_version(S, a)
                pd = S.get(cur).hdr.pd
        hdr = Hdr(n, state, keeper, K1, pd, 1)
        if n == 1:
            tr_ = self.tref(self.ad(typ), tn)
            if link:
                occs = []
                for name, q in link["roles"]:
                    q = self.ad(q)
                    if sm.is_link_addr(q):
                        occs.append(Occ(name, 0, q, S.ent[q].idd, S.ent[q].rank))
                    else:
                        occs.append(Occ(name, 0, q, None, None))
                sg = tuple(sorted((self.ad(x) for x in link["signers"]), key=abytes))
                ir = IdRec(a, tr_, sg, keeper, pd, tuple(occs), None, link.get("rank", 1))
            else:
                ir = IdRec(a, tr_, None, keeper, pd, None, None, None)
            if idrec_over:
                ir = ir._replace(**idrec_over)
            idd = id_digest(ir)
        else:
            ir = None
            same = [m for m in members if m.addr == a]
            idd = same[-1].idd if same else S.ent[a].idd
        v = Ver(a, idd, hdr, cs, h, (), ir, None, None)
        return v, ((salt, payload) if payload is not None else None)

    def sign(self, v, signers):
        return self.party.sign_version(v, [(self.ad(s), k) for s, k in signers])

    def request(self, addr, n, state, keeper, causes, signers, **kw):
        v, pl = self.version(addr, n, state, keeper, causes, **kw)
        v = self.sign(v, signers)
        return Request((v,), None, ((1,) + pl,) if pl else ())

    def group(self, conds, members):
        """members: list of dicts with the arguments of version() and 'signers'. Causes may use "G<k>"."""
        conds = tuple((c[0], self.ad(c[1])) + tuple(c[2:]) for c in conds)
        # first pass: idd and hdr of each member (the envelope does not cover causes)
        pre = []
        for m in members:
            kw = dict(m)
            sg = kw.pop("signers")
            v, pl = self.version(kw.pop("addr"), kw.pop("n"), kw.pop("state"), kw.pop("keeper"), [], height=0,
                                 members=[x for x, _ in pre], **{k: x for k, x in kw.items() if k != "causes"})
            pre.append((v, pl))
        env = GroupEnv(1, conds, tuple((v.idd, v.hdr) for v, _ in pre))
        gd = group_digest(env)
        built = []
        payloads = []
        for k, m in enumerate(members, 1):
            kw = dict(m)
            sg = kw.pop("signers")
            causes = kw.pop("causes")
            v, pl = self.version(kw.pop("addr"), kw.pop("n"), kw.pop("state"), kw.pop("keeper"), causes,
                                 members=built, **kw)
            v = v._replace(gd=gd, place=k)
            v = self.sign(v, sg)
            built.append(v)
            if pl:
                payloads.append((k,) + pl)
        return Request(tuple(built), env, tuple(payloads))

    def erase(self, addr, causes):
        a = self.ad(addr)
        cs, h = self.causes(causes)
        return Request((Erase(a, self.S.ent[a].idd, cs, h),), None, ())

    def keeper_input(self, part, link, value, pver, purpose, signer, key, prev=None):
        S = self.S
        p, l = self.ad(part), self.ad(link)
        last = S.seq[(p, l)][-1]
        prev = prev if prev is not None else rec_digest(S.get(last))
        ki = KeeperInput(p, l, S.ent[l].idd, value, pver, purpose, None, prev)
        return self.party.sign_input(ki, self.ad(signer), key)

    def submit(self, item):
        r = step(self.S, item, self.cfg)
        self.S = r.state
        if self.keep:
            self.results.append(r)
        return r

    # ---- a printable form of a record, for the comparison
    def cstr(self, cz):
        f = cz[0]
        if f[0] == "R":
            return "root(%s)" % atext(f[1])
        if f[0] == "P":
            return "#%d" % f[1]
        if f[0] == "M":
            return "#%d.%d" % (f[1], f[2])
        return "G%d" % f[1]

    def describe(self, rec):
        if isinstance(rec, Ver):
            return ("V", self.name_of(rec.addr), rec.hdr.n, rec.hdr.state, frozenset(self.cstr(c) for c in rec.causes),
                    rec.height)
        if isinstance(rec, Disp):
            return ("D", self.name_of(rec.part), self.name_of(rec.link), rec.value, rec.pver, rec.purpose,
                    frozenset(self.cstr(c) for c in rec.causes), rec.height)
        if isinstance(rec, Erase):
            return ("X", self.name_of(rec.addr), frozenset(self.cstr(c) for c in rec.causes), rec.height)
        return ("G", tuple(self.describe(m) for m in rec))


# expected-value helpers: positions and records as the documents write them
def EV(pos, ent, n, st, causes, h):
    return (pos, ("V", ent, n, st, frozenset(causes), h))


def ED(pos, part, link, value, pver, causes, h, purpose=None):
    return (pos, ("D", part, link, value, pver, purpose, frozenset(causes), h))


def EX(pos, ent, causes, h):
    return (pos, ("X", ent, frozenset(causes), h))


def EG(pos, members):
    return (pos, ("G", tuple(("V", e, n, st, frozenset(c), h) for e, n, st, c, h in members)))


def compare(w, no, r, expected, source, out):
    """Compare one item: expected is a list of (pos, description) or ("rej", code)."""
    if isinstance(expected, tuple) and expected[0] == "rej":
        if r.accepted:
            got = [(p, w.describe(rec)) for p, _, rec in r.positions]
            out.append("item %s (%s): expected rejection %s; the step ACCEPTED: %s" % (no, source, expected[1], got))
        elif r.code != expected[1]:
            out.append("item %s (%s): expected code %s; the step gave %s" % (no, source, expected[1], r.code))
        return
    if not r.accepted:
        out.append("item %s (%s): expected positions %s; the step REJECTED with %s"
                   % (no, source, [p for p, _ in expected], r.code))
        return
    got = [(p, w.describe(rec)) for p, _, rec in r.positions]
    if len(got) != len(expected):
        out.append("item %s (%s): expected %d positions %s; the step gave %d: %s"
                   % (no, source, len(expected), [p for p, _ in expected], len(got), got))
        return
    for (pe, de), (pg, dg) in zip(expected, got):
        if pe != pg or de != dg:
            out.append("item %s (%s), position %s: expected %s; the step gave position %s %s"
                       % (no, source, pe, fmt(de), pg, fmt(dg)))


def fmt(d):
    if d[0] == "G":
        return "group[" + "; ".join(fmt(m) for m in d[1]) + "]"
    return "(" + ", ".join(sorted(x) and "{" + ", ".join(sorted(x)) + "}" if isinstance(x, frozenset) else str(x)
                           for x in d) + ")"


# ---------------------------------------------------------------------------------------------------------------
# FMT 12.10 / 12.12 (items 1 to 23) and RQ 9 (items 24 to 46)
# ---------------------------------------------------------------------------------------------------------------

LT_REL2 = LinkType(REL_ROLES, (2,), None, False, None, False, True)       # relates v2: "each participant"
LT_REL3 = LinkType(REL_ROLES, (2,), 1, False, None, False, True)          # relates v3: sign_n 1
N_ALICE = A("7.3159282601090220207.1882437791190049705.2780730640508628047.10641849630321372816")


def chain_names():
    return {"L": A("1.5") + (trand("link-1"),), "P": A("1.8") + (trand("link-P"),),
            "M": A("1.8") + (trand("link-M"),), "M2": A("1.8") + (trand("link-M2"),),
            "M3": A("1.8") + (trand("link-M3"),), "N(alice)": N_ALICE,
            "L1": A("1.40") + (trand("link-L1"),), "L2": A("1.42") + (trand("link-L2"),),
            "P2": A("1.8") + (trand("link-P2"),)}


def s1(k):
    return [(K991, KEY1)] if k == 1 else [(K992, KEY2)]


def run_chain(cfg, out, upto=46, d16=False):
    """Items 1 to 46. d16: item 15 is signed also by 0.99.2 (SEC vector D16)."""
    w = World(test_genesis(), cfg, chain_names())
    R = "root(0.4.2)"
    items = []

    def I(no, build, expected, source):
        items.append((no, build, expected, source))

    F, Q = "FMT 12.5/12.10 and compute_vectors.py", "RQ 9"
    I(1, lambda: w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"account-a v1", typ=T_OBJ),
      [EV(1, "1.5", 1, "A", [R], 1)], F + "; SM 13.1 item 1")
    I(2, lambda: w.request("1.6", 1, "A", K991, [R], s1(1), payload=b"name: example", typ=T_OBJ),
      [EV(2, "1.6", 1, "A", [R], 1)], F)
    I(3, lambda: w.request("1.5", 2, "A", K991, ["#1"], s1(1), payload=b"account-a v2"),
      [EV(3, "1.5", 2, "A", ["#1"], 2)], F)
    I(4, lambda: w.request("L", 1, "P", K991, ["root(0.6.2)", "#2", "#3"], s1(1), payload=LinkPayload((("since", 2026),)),
                           typ=T_NAME, link=dict(roles=[("holder", "1.5"), ("name", "1.6")], signers=[K991])),
      [EV(4, "L", 1, "P", ["root(0.6.2)", "#2", "#3"], 3), ED(5, "1.6", "L", "reserved", 1, ["#4", "#2"], 4),
       ED(6, "1.5", "L", "refused", 2, ["#4", "#3"], 4)], F + "; SM 13.1 item 4")
    I(5, lambda: w.request("L", 2, "A", K991, ["#4", "#5"], s1(1)),
      [EV(7, "L", 2, "A", ["#4", "#5"], 5), ED(8, "1.6", "L", "accepted", 1, ["#5", "#7", "#2"], 6),
       ED(9, "1.5", "L", "accepted", 2, ["#6", "#7", "#3"], 6)], F + "; SM 13.1 item 5")
    I(6, lambda: w.keeper_input("1.6", "L", "ended", 1, "withdraw", K991, KEY1),
      [ED(10, "1.6", "L", "ended", 1, ["#8", "#2"], 7, "withdraw"), EV(11, "L", 3, "E", ["#7", "#10"], 8),
       ED(12, "1.5", "L", "refused", 2, ["#9", "#11"], 9)], F + "; SM 13.1 item 6")
    I(7, lambda: w.request("1.5", 3, "E", K991, ["#3"], s1(1)), [EV(13, "1.5", 3, "E", ["#3"], 3)], F)
    I(8, lambda: w.erase("1.5", ["#13"]), [EX(14, "1.5", ["#13"], 4)], F + " (12.5, the erase record of position 14)")
    I(9, lambda: w.group([("version", "1.6", 1), ("absent", "1.8")],
                         [dict(addr="1.8", n=1, state="A", keeper=K991, causes=[R, "#2"], signers=s1(1),
                               payload=b"account-b v1", typ=T_OBJ),
                          dict(addr="1.6", n=2, state="A", keeper=K991, causes=["#2"], signers=s1(1),
                               payload=b"name: example 2")]),
      [EG(15, [("1.8", 1, "A", [R, "#2"], 2), ("1.6", 2, "A", ["#2"], 2)])], F)
    I(10, lambda: OtherItem(66, None), ("rej", "unsupported-foreign-record"), "FMT 12.10")
    I(11, lambda: w.request("1.9", 1, "A", K991, ["root(0.4.1)"], s1(1),
                            payload=IdPayload((KEY3,), b"identity 1.9: profile text", True), typ=T_ID),
      [EV(16, "1.9", 1, "A", ["root(0.4.1)"], 1)], "FMT 12.11")
    I(12, lambda: w.request("1.9", 2, "E", K991, ["#16"], s1(1)), [EV(17, "1.9", 2, "E", ["#16"], 2)], "FMT 12.11")
    I(13, lambda: w.erase("1.9", ["#17"]), [EX(18, "1.9", ["#17"], 3)], "FMT 12.11")
    I(14, lambda: w.request("1.11", 1, "A", K992, [R], s1(2), payload=b"object of 0.99.2", typ=T_OBJ),
      [EV(19, "1.11", 1, "A", [R], 1)], "FMT 12.12; SM 19.5")
    p_signers = s1(1) + (s1(2) if d16 else [])
    I(15, lambda: w.request("P", 1, "P", K991, ["root(0.6.2)", "#15.1", "#19"], p_signers, payload=LinkPayload(()),
                            typ=T_NAME, link=dict(roles=[("holder", "1.8"), ("name", "1.11")], signers=[K991])),
      [EV(20, "P", 1, "P", ["root(0.6.2)", "#15.1", "#19"], 3), ED(21, "1.8", "P", "refused", 1, ["#20", "#15.1"], 4),
       ED(22, "1.11", "P", "refused", 1, ["#20", "#19"], 4)], "FMT 12.12; SM 19.5")
    I(16, lambda: w.request("0.6.1", 2, "A", K992, ["root(0.6.1)"], s1(2), payload=LT_REL2),
      [EV(23, "0.6.1", 2, "A", ["root(0.6.1)"], 1)], "FMT 12.12; SM 19.5")
    I(17, lambda: w.request("M", 1, "P", K991, ["#23", "#15.1", "#19"], s1(1), payload=LinkPayload(()), typ=T_REL,
                            tn=2, link=dict(roles=[("from", "1.8"), ("to", "1.11")], signers=[K991, K992])),
      [EV(24, "M", 1, "P", ["#23", "#15.1", "#19"], 3), ED(25, "1.8", "M", "refused", 1, ["#24", "#15.1"], 4),
       ED(26, "1.11", "M", "refused", 1, ["#24", "#19"], 4)], "FMT 12.12; SM 19.5")
    I(18, lambda: w.request("M", 2, "A", K991, ["#24"], s1(1) + s1(2)),
      [EV(27, "M", 2, "A", ["#24"], 4), ED(28, "1.8", "M", "accepted", 1, ["#25", "#27", "#15.1"], 5),
       ED(29, "1.11", "M", "accepted", 1, ["#26", "#27", "#19"], 5)], "FMT 12.12; SM 19.5")
    I(19, lambda: w.request("0.6.1", 3, "A", K992, ["#23"], s1(2), payload=LT_REL3),
      [EV(30, "0.6.1", 3, "A", ["#23"], 2)], "FMT 12.12; SM 19.5")
    for no, ln, p0 in ((20, "M2", 31), (22, "M3", 36)):
        I(no, (lambda ln=ln: w.request(ln, 1, "P", K991, ["#30", "#15.1", "#19"], s1(1), payload=LinkPayload(()),
                                       typ=T_REL, tn=3,
                                       link=dict(roles=[("from", "1.8"), ("to", "1.11")], signers=[K991, K992]))),
          [EV(p0, ln, 1, "P", ["#30", "#15.1", "#19"], 3), ED(p0 + 1, "1.8", ln, "refused", 1, ["#%d" % p0, "#15.1"], 4),
           ED(p0 + 2, "1.11", ln, "refused", 1, ["#%d" % p0, "#19"], 4)], "FMT 12.12; SM 19.5")
        if no == 20:
            I(21, lambda: w.request("M2", 2, "A", K991, ["#31"], s1(1)),
              [EV(34, "M2", 2, "A", ["#31"], 4), ED(35, "1.8", "M2", "accepted", 1, ["#32", "#34", "#15.1"], 5)],
              "FMT 12.12; SM 19.5")
    I(23, lambda: w.request("M3", 2, "A", K991, ["#36"], s1(1) + s1(2)),
      [EV(39, "M3", 2, "A", ["#36"], 4), ED(40, "1.8", "M3", "accepted", 1, ["#37", "#39", "#15.1"], 5),
       ED(41, "1.11", "M3", "accepted", 1, ["#38", "#39", "#19"], 5)], "FMT 12.12; SM 19.5")
    # ---- RQ 9.2
    I(24, lambda: w.request("1.20", 1, "A", K991, [R], s1(1), payload=b"count 3", typ=T_OBJ),
      [EV(42, "1.20", 1, "A", [R], 1)], Q)
    I(25, lambda: w.group([("version", "1.20", 1)],
                          [dict(addr="1.21.7", n=1, state="A", keeper=K991, causes=[R, "#42"], signers=s1(1),
                                payload=b"2 of 1.20", typ=T_OBJ),
                           dict(addr="1.20", n=2, state="A", keeper=K991, causes=["#42"], signers=s1(1),
                                payload=b"count 1")]),
      [EG(43, [("1.21.7", 1, "A", [R, "#42"], 2), ("1.20", 2, "A", ["#42"], 2)])], Q)
    stash = {}

    def item26():          # C2 read at 42 also; built in the state after 42 (it is the same as the state at 43 for 1.21.8)
        return stash["g26"]
    I(26, item26, ("rej", "condition-false"), Q)
    I(27, lambda: w.group([("version", "1.20", 2)],
                          [dict(addr="1.21.9", n=1, state="A", keeper=K991, causes=[R, "#43.2"], signers=s1(1),
                                payload=b"2 of 1.20", typ=T_OBJ),
                           dict(addr="1.20", n=3, state="A", keeper=K991, causes=["#43.2"], signers=s1(1),
                                payload=b"count -1")]),
      [EG(44, [("1.21.9", 1, "A", [R, "#43.2"], 3), ("1.20", 3, "A", ["#43.2"], 3)])], Q)

    def item28():          # a client that read at 43: version 3 of 1.20 that cites #43.2
        return stash["g28"]
    I(28, item28, ("rej", "version-number"), Q)
    # ---- RQ 9.3
    I(29, lambda: w.request("1.30", 1, "A", K991, [R], s1(1), payload=b"balance 100", typ=T_OBJ),
      [EV(45, "1.30", 1, "A", [R], 1)], Q)
    I(30, lambda: w.request("1.31", 1, "A", K992, [R], s1(2), payload=b"balance 30", typ=T_OBJ),
      [EV(46, "1.31", 1, "A", [R], 1)], Q)

    def g31():
        g = w.group([("version", "1.30", 1), ("version", "1.31", 1)],
                    [dict(addr="1.30", n=2, state="A", keeper=K991, causes=["#45", "#46"], signers=s1(1),
                          payload=b"balance 75"),
                     dict(addr="1.31", n=2, state="A", keeper=K992, causes=["#46"], signers=s1(2),
                          payload=b"balance 55")])
        stash["g31"] = g
        return g
    I(31, g31, [EG(47, [("1.30", 2, "A", ["#45", "#46"], 2), ("1.31", 2, "A", ["#46"], 2)])], Q)
    I(32, lambda: stash["g31"], ("rej", "condition-false"), Q)
    I(33, lambda: w.request("1.30", 3, "A", K991, ["#47.1"], s1(1), payload=b"balance 65"),
      [EV(48, "1.30", 3, "A", ["#47.1"], 3)], Q)
    I(34, lambda: stash["g34"], ("rej", "condition-false"), Q)
    I(35, lambda: w.group([("version", "1.30", 3), ("version", "1.31", 2)],
                          [dict(addr="1.30", n=4, state="A", keeper=K991, causes=["#48", "#47.2"], signers=s1(1),
                                payload=b"balance 40"),
                           dict(addr="1.31", n=3, state="A", keeper=K992, causes=["#47.2"], signers=s1(2),
                                payload=b"balance 80")]),
      [EG(49, [("1.30", 4, "A", ["#48", "#47.2"], 4), ("1.31", 3, "A", ["#47.2"], 3)])], Q)
    # ---- RQ 9.4, form A
    I(36, lambda: w.group([("absent", "N(alice)")],
                          [dict(addr="1.40", n=1, state="A", keeper=K991, causes=[R], signers=s1(1),
                                payload=b"account U1", typ=T_OBJ),
                           dict(addr="N(alice)", n=1, state="A", keeper=K991, causes=[R], signers=s1(1),
                                payload=b"alice; 1.40", typ=T_OBJ)]),
      [EG(50, [("1.40", 1, "A", [R], 1), ("N(alice)", 1, "A", [R], 1)])], Q)

    def g37():
        g = w.group([("absent", "N(alice)")],
                    [dict(addr="1.41", n=1, state="A", keeper=K992, causes=[R], signers=s1(2),
                          payload=b"account U2", typ=T_OBJ),
                     dict(addr="N(alice)", n=1, state="A", keeper=K992, causes=[R], signers=s1(2),
                          payload=b"alice; 1.41", typ=T_OBJ)])
        stash["g37"] = g
        return g
    I(37, g37, ("rej", "condition-false"), Q)
    I(38, lambda: w.group([],
                          [dict(addr="1.41", n=1, state="A", keeper=K992, causes=[R], signers=s1(2),
                                payload=b"account U2", typ=T_OBJ),
                           dict(addr="N(alice)", n=1, state="A", keeper=K992, causes=[R], signers=s1(2),
                                payload=b"alice; 1.41", typ=T_OBJ)]),
      ("rej", "address-used"), Q)
    I(39, lambda: w.request("N(alice)", 2, "E", K991, ["#50.2"], s1(1)), [EV(51, "N(alice)", 2, "E", ["#50.2"], 2)], Q)
    I(40, lambda: stash["g37"], ("rej", "condition-false"), Q)
    # ---- RQ 9.4, form B
    I(41, lambda: w.request("1.50", 1, "A", K991, [R], s1(1), payload=b"name: alice", typ=T_OBJ),
      [EV(52, "1.50", 1, "A", [R], 1)], Q)
    I(42, lambda: w.request("1.42", 1, "A", K991, [R], s1(1), payload=b"account 1.42", typ=T_OBJ),
      [EV(53, "1.42", 1, "A", [R], 1)], Q)
    I(43, lambda: w.request("L1", 1, "P", K991, ["root(0.6.2)", "#52", "#50.1"], s1(1), payload=LinkPayload(()),
                            typ=T_NAME, link=dict(roles=[("holder", "1.40"), ("name", "1.50")], signers=[K991])),
      [EV(54, "L1", 1, "P", ["root(0.6.2)", "#52", "#50.1"], 2), ED(55, "1.50", "L1", "reserved", 1, ["#54", "#52"], 3),
       ED(56, "1.40", "L1", "refused", 1, ["#54", "#50.1"], 3)], Q)
    I(44, lambda: w.request("L2", 1, "P", K991, ["root(0.6.2)", "#52", "#53"], s1(1), payload=LinkPayload(()),
                            typ=T_NAME, link=dict(roles=[("holder", "1.42"), ("name", "1.50")], signers=[K991])),
      [EV(57, "L2", 1, "P", ["root(0.6.2)", "#52", "#53"], 2), ED(58, "1.42", "L2", "refused", 1, ["#57", "#53"], 3),
       ED(59, "1.50", "L2", "refused", 1, ["#57", "#52"], 3)], Q)
    I(45, lambda: w.request("L1", 2, "A", K991, ["#54", "#55"], s1(1)),
      [EV(60, "L1", 2, "A", ["#54", "#55"], 4), ED(61, "1.50", "L1", "accepted", 1, ["#55", "#60", "#52"], 5),
       ED(62, "1.40", "L1", "accepted", 1, ["#56", "#60", "#50.1"], 5)], Q)
    I(46, lambda: w.request("L2", 2, "A", K991, ["#57"], s1(1)), ("rej", "reservation-missing"), Q)
    # ---- RQ 9.6 (draft 5): cancel and make again. RQ gives the positions, values and items; the causes and heights
    # are derived here (RQ: "Causes and heights are for the vector tool")
    Q6 = "RQ 9.6 (causes, heights derived)"
    I(47, lambda: w.group([("version", "P", 1)],
                          [dict(addr="P", n=2, state="E", keeper=K991, causes=["#20"], signers=s1(1)),
                           dict(addr="P2", n=1, state="P", keeper=K991, causes=["root(0.6.2)", "#15.1", "#19"],
                                signers=s1(1) + s1(2), payload=LinkPayload(()), typ=T_NAME,
                                link=dict(roles=[("holder", "1.8"), ("name", "1.11")], signers=[K991]))]),
      [EG(63, [("P", 2, "E", ["#20"], 4), ("P2", 1, "P", ["root(0.6.2)", "#15.1", "#19"], 3)]),
       ED(64, "1.11", "P2", "reserved", 1, ["#63.2", "#19"], 4), ED(65, "1.8", "P2", "refused", 1, ["#63.2", "#15.1"], 4)],
      Q6)
    I(48, lambda: w.request("P2", 2, "A", K991, ["#63.2", "#64"], s1(1)),
      [EV(66, "P2", 2, "A", ["#63.2", "#64"], 5), ED(67, "1.11", "P2", "accepted", 1, ["#64", "#66", "#19"], 6),
       ED(68, "1.8", "P2", "accepted", 1, ["#65", "#66", "#15.1"], 6)], Q6)

    log = []
    for no, build, expected, source in items:
        if no > upto:
            break
        if no == 25:          # item 26 is made by C2 at 42, before item 25 (the race)
            stash["g26"] = w.group([("version", "1.20", 1)],
                                   [dict(addr="1.21.8", n=1, state="A", keeper=K991, causes=[R, "#42"], signers=s1(1),
                                         payload=b"2 of 1.20", typ=T_OBJ),
                                    dict(addr="1.20", n=2, state="A", keeper=K991, causes=["#42"], signers=s1(1),
                                         payload=b"count 1")])
        if no == 28:          # read at 43 (before item 27): version 3 of 1.20 that cites #43.2
            pass
        if no == 27:
            stash["g28"] = w.group([],
                                   [dict(addr="1.21.10", n=1, state="A", keeper=K991, causes=[R], signers=s1(1),
                                         payload=b"2 of 1.20", typ=T_OBJ),
                                    dict(addr="1.20", n=3, state="A", keeper=K991, causes=["#43.2"], signers=s1(1),
                                         payload=b"count 1")])
        if no == 34:          # computed at cut 47 (before item 33)
            pass
        if no == 33:
            stash["g34"] = w.group([("version", "1.30", 2), ("version", "1.31", 2)],
                                   [dict(addr="1.30", n=3, state="A", keeper=K991, causes=["#47.1", "#47.2"],
                                         signers=s1(1), payload=b"balance 50"),
                                    dict(addr="1.31", n=3, state="A", keeper=K992, causes=["#47.2"], signers=s1(2),
                                         payload=b"balance 80")])
        try:
            item = build()
        except Exception as e:                      # a builder fault is an error of this program
            log.append("item %d: the runner could not build the item: %r" % (no, e))
            break
        r = w.submit(item)
        compare(w, no, r, expected, source, log)
        bad = sm.invariant_R26(w.S, cfg) + sm.halt_invariants(w.S, cfg, r)
        if bad:
            log.append("item %d: R26 or a halt invariant fails: %s" % (no, bad))
    return w, log


# ---------------------------------------------------------------------------------------------------------------
# SM 13.1 items 7, 8; 13.2; 13.3
# ---------------------------------------------------------------------------------------------------------------


def run_trace1(cfg, out):
    w, log = run_chain(cfg, out, upto=6)
    ki = w.keeper_input("1.6", "L", "ended", 1, "withdraw", K991, KEY1,
                        prev=rec_digest(w.S.get((8, 0))))
    r = w.submit(ki)
    compare(w, 7, r, ("rej", "disposition-prev-stale"), "SM 13.1 item 7", log)
    # item 8: the request of item 5 again (built against the state after item 4)
    w2 = World(test_genesis(), cfg, chain_names())
    w2.S = w.results[3].state
    item5 = w2.request("L", 2, "A", K991, ["#4", "#5"], s1(1))
    r = w.submit(item5)
    compare(w, 8, r, ("rej", "version-number"), "SM 13.1 item 8", log)
    if w.S.last != 12 or w.S.items != 8:
        log.append("SM 13.1: expected 12 positions after 8 items; the step gave %d positions, %d items"
                   % (w.S.last, w.S.items))
    return log


KA, KB = (1, "Ka"), (1, "Kb")


def run_trace2(cfg, out):
    names = {"I": A("1.1"), "A": A("1.5"), "B": A("1.6"), "M": A("1.5") + (trand("link-M-trace2"),)}
    w = World(test_genesis(), cfg, names)
    R = "root(0.4.2)"
    log = []
    src = "SM 13.2"

    def go(no, item, expected):
        r = w.submit(item)
        compare(w, no, r, expected, src, log)
        bad = sm.invariant_R26(w.S, cfg)
        if bad:
            log.append("item %d: R26 fails: %s" % (no, bad))
        return r

    I_ = "I"
    go(1, w.request(I_, 1, "A", K991, ["root(0.4.1)"], s1(1), payload=IdPayload((KA,), b"I", True), typ=T_ID),
       [EV(1, "I", 1, "A", ["root(0.4.1)"], 1)])
    go(2, w.request(I_, 2, "A", I_, ["#1"], s1(1) + [(I_, KA)]), [EV(2, "I", 2, "A", ["#1"], 2)])
    go(3, w.request("A", 1, "A", I_, [R, "#2"], [(I_, KA)], payload=b"A", typ=T_OBJ), [EV(3, "A", 1, "A", [R, "#2"], 3)])
    go(4, w.request("B", 1, "A", K992, [R], s1(2), payload=b"B", typ=T_OBJ), [EV(4, "B", 1, "A", [R], 1)])
    g5 = w.group([("version", "A", 1), ("version", "B", 1)],
                 [dict(addr="A", n=2, state="A", keeper=I_, causes=["#2", "#3", "#4"], signers=[(I_, KA)], payload=b"A2"),
                  dict(addr="B", n=2, state="A", keeper=K992, causes=["#4"], signers=s1(2), payload=b"B2")])
    go(5, g5, [EG(5, [("A", 2, "A", ["#2", "#3", "#4"], 4), ("B", 2, "A", ["#4"], 2)])])
    go(6, g5, ("rej", "condition-false"))
    old8 = w.request("A", 3, "A", I_, ["#5.1", "#2"], [(I_, KA)], payload=b"A3")   # signed before item 7
    go(7, w.request(I_, 3, "A", I_, ["#2"], [(I_, KA)], payload=IdPayload((KB,), b"I", True)),
       [EV(6, "I", 3, "A", ["#2"], 3)])
    go(8, old8, ("rej", "signature-identity-not-named"))
    go(9, w.request("A", 3, "A", I_, ["#5.1", "#6"], [(I_, KB)], payload=b"A3"), [EV(7, "A", 3, "A", ["#5.1", "#6"], 5)])
    g10 = w.group([], [dict(addr="M", n=1, state="P", keeper=I_, causes=["root(0.6.1)", "#7", "#6"], signers=[(I_, KB)],
                            payload=LinkPayload(()), typ=T_REL, link=dict(roles=[("from", "A"), ("to", "B")], signers=[I_])),
                       dict(addr="A", n=4, state="E", keeper=I_, causes=["#7", "#6"], signers=[(I_, KB)])])
    go(10, g10, ("rej", "group-anchor-ended"))
    g11 = w.group([], [dict(addr="M", n=1, state="P", keeper=I_, causes=["root(0.6.1)", "#7", "#6"], signers=[(I_, KB)],
                            payload=LinkPayload(()), typ=T_REL, link=dict(roles=[("from", "A"), ("to", "B")], signers=[I_])),
                       dict(addr="M", n=2, state="A", keeper=I_, causes=["G1", "#6"], signers=[(I_, KB)]),
                       dict(addr="M", n=3, state="E", keeper=I_, causes=["G2", "#6"], signers=[(I_, KB)])])
    go(11, g11, ("rej", "group-activate-not-in-force"))
    go(12, w.request(I_, 4, "E", I_, ["#6"], [(I_, KB)]), [EV(8, "I", 4, "E", ["#6"], 4)])
    go(13, w.request("A", 4, "A", I_, ["#7", "#8"], [(I_, KB)], payload=b"A4"), ("rej", "signature-identity-ended"))
    go(14, w.request("A", 4, "A", K992, ["#7", "#8"], [(I_, KB)] + s1(2)), [EV(9, "A", 4, "A", ["#7", "#8"], 6)])
    if w.S.last != 9 or w.S.items != 14:
        log.append("SM 13.2: expected 14 items and 9 positions; the step gave %d items, %d positions"
                   % (w.S.items, w.S.last))
    # the notes of 13.2: item 9 signed with Ka gives signature-key-not-in-version (checked in the state before item 9)
    return log, w


def run_trace3(cfg, out, log=None):
    names = {"L": A("1.5") + (trand("link-1"),), "L2": A("1.7") + (trand("link-2"),)}
    w = World(test_genesis(), cfg, names)
    R = "root(0.4.2)"
    log = [] if log is None else log
    src = "SM 13.3"

    def go(no, item, expected):
        r = w.submit(item)
        compare(w, no, r, expected, src, log)
        bad = sm.invariant_R26(w.S, cfg)
        if bad:
            log.append("item %d: R26 fails: %s" % (no, bad))

    go(1, w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ), [EV(1, "1.5", 1, "A", [R], 1)])
    go(2, w.request("1.6", 1, "A", K991, [R], s1(1), payload=b"n", typ=T_OBJ), [EV(2, "1.6", 1, "A", [R], 1)])
    go(3, w.request("L", 1, "P", K991, ["root(0.6.2)", "#2", "#1"], s1(1), payload=LinkPayload(()), typ=T_NAME,
                    link=dict(roles=[("holder", "1.5"), ("name", "1.6")], signers=[K991])),
       [EV(3, "L", 1, "P", ["root(0.6.2)", "#2", "#1"], 2), ED(4, "1.6", "L", "reserved", 1, ["#3", "#2"], 3),
        ED(5, "1.5", "L", "refused", 1, ["#3", "#1"], 3)])
    go(4, w.request("1.5", 2, "E", K991, ["#1"], s1(1)),
       [EV(6, "1.5", 2, "E", ["#1"], 2), ED(7, "1.6", "L", "released", 1, ["#4", "#6"], 4)])
    go(5, w.request("L", 2, "A", K991, ["#3", "#4"], s1(1)), ("rej", "activate-not-in-force"))
    go(6, w.request("1.7", 1, "A", K991, [R], s1(1), payload=b"o", typ=T_OBJ), [EV(8, "1.7", 1, "A", [R], 1)])
    go(7, w.request("L2", 1, "P", K991, ["root(0.6.2)", "#2", "#8"], s1(1), payload=LinkPayload(()), typ=T_NAME,
                    link=dict(roles=[("holder", "1.7"), ("name", "1.6")], signers=[K991])),
       [EV(9, "L2", 1, "P", ["root(0.6.2)", "#2", "#8"], 2), ED(10, "1.6", "L2", "reserved", 1, ["#9", "#2"], 3),
        ED(11, "1.7", "L2", "refused", 1, ["#9", "#8"], 3)])
    go(8, w.request("L", 2, "E", K991, ["#3"], s1(1)), [EV(12, "L", 2, "E", ["#3"], 3)])
    return log


# ---------------------------------------------------------------------------------------------------------------
# Main: the traces under one rule
# ---------------------------------------------------------------------------------------------------------------


MODE = "full"


def run_all_traces(rule):
    cfg = Config(rule, auto_mode=MODE, auto_check=(MODE in ("dirty", "list", "list9")))
    res = {}
    w, log = run_chain(cfg, None)
    res["chain items 1-46 (FMT 12.10, 12.12; RQ 9)"] = log
    if rule == "new":
        w48, log48 = run_chain(cfg, None, upto=48)
        res["RQ 9.6 items 47-48 (positions 63-68)"] = [x for x in log48 if re.match(r"item (47|48)", x)]
        n48 = (w48.S.items, w48.S.last, sum(1 for e in w48.S.log if e[0] == "rej"))
        if n48 != (48, 68, 9):
            res["RQ 9.6 items 47-48 (positions 63-68)"].append("after item 48: expected 48 items, last 68, 9 rejections;"
                                                              " got %s" % (n48,))
    else:
        w48, log48 = run_chain(cfg, None, upto=47)
        r = w48.results[-1]
        res["RQ 9.6 item 47 under the old rule (no co-signature: S1)"] = [] if r.code == "signature-not-permitted"             else ["item 47 under the old rule: expected signature-not-permitted (P11 of draft 6); got %s" % r.code]
    diff = sm.replay(w.G, w.S)
    if diff:
        log.append("replay from S0 (SM 3.2) gives other derived fields: %s" % diff)
    if w.S.head == w.G.db:
        log.append("S.head did not change from the database digest")
    nent = len(w.S.log)
    npos = sum(1 for e in w.S.log if e[0] == "pos")
    nrej = sum(1 for e in w.S.log if e[0] == "rej")
    if (w.S.items, w.S.last, npos, nrej) != (46, 62, 62, 9):
        log.append("state after item 46: expected 46 items, last position 62, 62 position entries and 9 rejection "
                   "entries (RQ 9.4); the step gave %d items, last %d, %d position entries, %d rejection entries"
                   % (w.S.items, w.S.last, npos, nrej))
    if (sum(1 for e in w.S.log if e[0] == "pos" and e[1] <= 23) + sum(1 for e in w.S.log if e[0] == "rej" and e[1] <= 23)) != 42:
        log.append("FMT 12.10: the chain of items 1-23 must have 42 entries")
    res["SM 13.1 trace 1 (items 1-8)"] = run_trace1(cfg, None)
    log2, _ = run_trace2(cfg, None)
    res["SM 13.2 trace 2 (14 items)"] = log2
    log3 = []
    try:
        run_trace3(cfg, None, log3)
    except Exception as e:
        log3.append("the runner could not build the next item after a mismatch (%s: %s)" % (type(e).__name__, e))
    res["SM 13.3 trace 3 (8 items)"] = log3
    return res, w


def positions_of(w):
    return [(p, w.describe(w.S.get((p, 0)) if not sm.is_group(w.S.rec[p]) else w.S.rec[p])) for p in sorted(w.S.rec)]


def main_traces(rules):
    allw = {}
    for rule in rules:
        print("=" * 100)
        print("TRACES under rule %r (%s)" % (rule, {"new": "SEC draft 6, the working rule",
                                                   "old": "SEC draft 3 / early draft 4"}[rule]))
        res, w = run_all_traces(rule)
        allw[rule] = w
        for name, log in res.items():
            print("  %-50s %s" % (name, "all values agree" if not log else "%d MISMATCH(ES)" % len(log)))
            for x in log:
                print("      " + x)
    if len(rules) == 2:
        a, b = positions_of(allw["new"]), positions_of(allw["old"])
        diff = [(x, y) for x, y in zip(a, b) if x != y]
        print("  rule 'new' against rule 'old' on items 1-46: %s" % ("no position differs" if not diff and len(a) == len(b)
                                                                    else "%d positions differ" % len(diff)))
        for x, y in diff:
            print("      new %s / old %s" % (x, y))
        # SEC vector D16: item 15 signed also by 0.99.2
        for rule in rules:
            w, log = run_chain(Config(rule), None, upto=15, d16=True)
            r = w.results[-1]
            if r.accepted:
                got = [(p, w.describe(rec)) for p, _, rec in r.positions]
                print("  SEC D16 under rule %r: item 15 signed by 0.99.1 and 0.99.2 is ACCEPTED: %s"
                      % (rule, "; ".join("%d %s" % (p, fmt(d)) for p, d in got)))
            else:
                print("  SEC D16 under rule %r: item 15 signed by 0.99.1 and 0.99.2 is REJECTED: %s" % (rule, r.code))
        # SEC D17: after D16, version 2 of P "active", signed by 0.99.1, citing the "reserved" record
        w, log = run_chain(Config("new"), None, upto=15, d16=True)
        r = w.submit(w.request("P", 2, "A", K991, ["#20", "#21"], s1(1)))
        got = [w.describe(rec) for p, _, rec in r.positions] if r.accepted else r.code
        exp = [("V", "P", 2, "A", frozenset({"#20", "#21"}), 5),
               ("D", "1.11", "P", "accepted", 1, None, frozenset({"#21", "#23", "#19"}), 6),
               ("D", "1.8", "P", "accepted", 1, None, frozenset({"#22", "#23", "#15.1"}), 6)]
        print("  SEC D17 under rule 'new' (after D16, P activated by 0.99.1): %s" %
              ("as SEC states: (1.11, P) accepted by Q15, (1.8, P) accepted by Q18" if got == exp else
               "MISMATCH: got %s" % got))
        # SEC D19: as D16, but 1.11 is ended before item 15
        for draft in (7, 6):
            w, log = run_chain(Config("new", draft=draft), None, upto=14)
            assert w.submit(w.request("1.11", 2, "E", K992, ["#19"], s1(2))).accepted
            r = w.submit(w.request("P", 1, "P", K991, ["root(0.6.2)", "#15.1", "#20"], s1(1) + s1(2),
                                   payload=LinkPayload(()), typ=T_NAME,
                                   link=dict(roles=[("holder", "1.8"), ("name", "1.11")], signers=[K991])))
            print("  SEC D19 (draft %d of SM): version 1 of P co-signed by the keeper of the ended 1.11: %s%s"
                  % (draft, "accepted" if r.accepted else r.code,
                     ("  (as SEC states)" if r.code == "signature-not-permitted" else "  MISMATCH") if draft == 7
                     else "  (draft 6 had no such test)"))


def selfcheck():
    """The comparison can fail: two faults in sm_model.py must give mismatches."""
    print("SELF-CHECK of the trace runner (each fault must give a mismatch)")
    keep = dict(sm.ITEM_RANK)
    sm.ITEM_RANK[4], sm.ITEM_RANK[6] = 7, 5
    w, log = run_chain(Config("new"), None)
    print("  fault 'item 4 after item 6 in A9': %d mismatches; first: %s" % (len(log), log[0] if log else "-"))
    sm.ITEM_RANK.clear()
    sm.ITEM_RANK.update(keep)
    orig = sm.count_below
    sm.count_below = lambda S, p, l: True
    w, log = run_chain(Config("new"), None)
    print("  fault 'count_below always true': %d mismatches; first: %s" % (len(log), log[0] if log else "-"))
    sm.count_below = orig


if __name__ == "__main__":
    ORIG_ARGV = list(sys.argv)
    import sm_pin
    sm_pin.start(ORIG_ARGV)
    for x in list(sys.argv):
        if x.startswith("mode="):
            MODE = x[5:]
            sys.argv.remove(x)
    sm.DEFAULTS["auto_mode"] = MODE
    sm.DEFAULTS["auto_check"] = MODE in ("dirty", "list", "list9")
    arg = sys.argv[1] if len(sys.argv) > 1 else "both"
    if arg == "selfcheck":
        selfcheck()
    elif arg in ("old", "new"):
        main_traces([arg])
    elif arg == "cases":
        import sm_cases
        sm_cases.main()
    else:
        main_traces(["new", "old"])
        import sm_cases
        sm_cases.main()
    sm_pin.finish("sm_traces " + arg + ("" if MODE == "full" else " mode=" + MODE))
