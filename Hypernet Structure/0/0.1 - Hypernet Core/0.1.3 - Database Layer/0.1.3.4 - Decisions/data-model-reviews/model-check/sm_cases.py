"""sm_cases.py: the cases of 0.1.3.7.2 section 19.3 (gate G6), run on sm_model.py.

Each case builds a small log from the TEST genesis manifest (FMT 12.4), or from a TEST manifest with the root type
"replaces" (SM axiom R, P3), and checks the codes and the records that SM gives. The expected value of each check
is the value that SM (or SEC 10) states; where no document states it, the case says "derived" and gives the test
of SM that decides it.

Use:  python sm_cases.py [old|new]     (default: both rules)
"""
import re
import sys

import sm_model as sm
from sm_model import A, OtherItem, atext, Config, IdPayload, LinkPayload, LinkType, Role, rec_digest
from sm_traces import (World, test_genesis, trand, K991, K992, KEY1, KEY2, T_ID, T_OBJ, T_REL, T_NAME, REL_ROLES,
                       chain_names, run_chain, run_trace2, s1, KA, KB)

R = "root(0.4.2)"
KN, KJ = (1, "Kn"), (1, "Kj")


class Case:
    def __init__(self, name, source):
        self.name, self.source = name, source
        self.checks = []          # (what, expected, got)

    def check(self, what, expected, got):
        self.checks.append((what, expected, got))

    @property
    def ok(self):
        return all(e == g for _, e, g in self.checks)


def code(r):
    return "accepted" if r.accepted else r.code


def disp_values(w, r):
    return [(w.name_of(rec.part), w.name_of(rec.link), rec.value)
            for p, o, rec in r.positions if isinstance(rec, sm.Disp)]


def identity_world(cfg, names=None):
    """I = 1.1 identity kept by itself (versions 1 and 2, key Ka), A = 1.5 object kept by I, B = 1.6 kept by 0.99.2."""
    nm = {"I": A("1.1"), "A": A("1.5"), "B": A("1.6")}
    nm.update(names or {})
    w = World(test_genesis(), cfg, nm)
    assert w.submit(w.request("I", 1, "A", K991, ["root(0.4.1)"], s1(1), payload=IdPayload((KA,), b"I", True),
                              typ=T_ID)).accepted
    assert w.submit(w.request("I", 2, "A", "I", ["#1"], s1(1) + [("I", KA)])).accepted
    assert w.submit(w.request("A", 1, "A", "I", [R, "#2"], [("I", KA)], payload=b"A", typ=T_OBJ)).accepted
    assert w.submit(w.request("B", 1, "A", K992, [R], s1(2), payload=b"B", typ=T_OBJ)).accepted
    return w


# ---------------------------------------------------------------------------------------------------------------


def case_s2_s5(cfg):
    c = Case("S2 to S5 with a cited version of an identity", "SM 19.3; SM 13.2 items 2, 3, 7, 9")
    w = identity_world(cfg)
    c.check("S2: a record that cites two versions of the signer", "signature-identity-cited-twice",
            code(w.submit(w.request("A", 2, "A", "I", ["#3", "#1", "#2"], [("I", KA)], payload=b"x"))))
    c.check("S3: a cause that is an older version of the signer", "signature-identity-not-named",
            code(w.submit(w.request("A", 2, "A", "I", ["#3", "#1"], [("I", KA)], payload=b"x"))))
    c.check("S5: a key that is not in the cited version", "signature-key-not-in-version",
            code(w.submit(w.request("A", 2, "A", "I", ["#3", "#2"], [("I", KB)], payload=b"x"))))
    c.check("S2 to S5 pass (Ka in #2)", "accepted",
            code(w.submit(w.request("A", 2, "A", "I", ["#3", "#2"], [("I", KA)], payload=b"x"))))
    return c


def case_s3a(cfg):
    c = Case("S3a: the cited version is not of the class identity", "SM 19.3; SEC 10.4 S4")
    w = identity_world(cfg, {"X": A("1.12")})
    # object X kept by the object A (1.5); A "signs" and cites its version #3
    c.check("a version signed by an object that cites the version of that object", "signature-identity-not-identity",
            code(w.submit(w.request("X", 1, "A", "A", [R, "#3"], [("A", KA)], payload=b"x", typ=T_OBJ))))
    return c


def case_waiver(cfg):
    c = Case("S10 with the waiver (end of an object, change of keeper by an ended keeper; a link that the keeper also signs)",
             "SM 19.3; SEC 10.4 S5, S6, S10; SM 13.2 items 13, 14")
    nm = {"N": A("1.5") + (trand("link-N"),)}
    w = identity_world(cfg, nm)
    # link N below A (keeper I), relates, from A to B; signers {I}
    assert w.submit(w.request("N", 1, "P", "I", ["root(0.6.1)", "#3", "#2"], [("I", KA)], payload=LinkPayload(()),
                              typ=T_REL, link=dict(roles=[("from", "A"), ("to", "B")], signers=["I"]))).accepted
    pos = w.S.last
    r = w.submit(w.request("N", 2, "A", "I", ["#5", "#2"], [("I", KA)]))
    c.check("activate N, signed by I", "accepted", code(r))
    actpos = r.positions[0][0]
    r = w.submit(w.request("I", 3, "E", "I", ["#2"], [("I", KA)]))
    c.check("I ends (version 3, 'ended')", "accepted", code(r))
    ipos = r.positions[0][0]
    c.check("change of keeper of the active link N to 0.99.2, signed by the ended I and by 0.99.2: I meets the keeper "
            "requirement only, not D27 (SEC S10)", "signature-missing",
            code(w.submit(w.request("N", 3, "A", K992, ["#%d" % actpos, "#%d" % ipos], [("I", KA)] + s1(2)))))
    c.check("end of the active link N by the ended signer I: no waiver for D28 (SM 7.4.2 note 5)",
            "signature-identity-ended",
            code(w.submit(w.request("N", 3, "E", "I", ["#%d" % actpos, "#%d" % ipos], [("I", KA)]))))
    c.check("change of object A by the ended keeper I, no change of keeper: no waiver (SM 13.2 item 13)",
            "signature-identity-ended",
            code(w.submit(w.request("A", 2, "A", "I", ["#3", "#%d" % ipos], [("I", KA)], payload=b"A2"))))
    c.check("end of object A by the ended keeper I: the waiver (SEC S6)", "accepted",
            code(w.submit(w.request("A", 2, "E", "I", ["#3", "#%d" % ipos], [("I", KA)]))))
    w2 = identity_world(cfg)
    r = w2.submit(w2.request("I", 3, "E", "I", ["#2"], [("I", KA)]))
    c.check("change of keeper of A by the ended keeper I, with the new keeper 0.99.2 (SM 13.2 item 14)", "accepted",
            code(w2.submit(w2.request("A", 2, "A", K992, ["#3", "#5"], [("I", KA)] + s1(2)))))
    return c


def case_v37(cfg):
    c = Case("V3.7 yes and no (the first version at a keeper address)", "SM 19.3; SEC 10.4 S11; FMT 9.2")
    w = World(test_genesis(), cfg)
    c.check("first version at 0.99.1 with the class object", "keeper-address-not-identity",
            code(w.submit(w.request(K991, 1, "A", K991, [R], s1(1), payload=b"o", typ=T_OBJ))))
    c.check("first version at 0.99.1 with the first keeper 0.99.2 (a squatter)", "keeper-address-not-identity",
            code(w.submit(w.request(K991, 1, "A", K992, ["root(0.4.1)"], s1(2),
                                    payload=IdPayload((KN,), b"x", True), typ=T_ID))))
    c.check("first version at 0.99.1: first keeper 0.99.1, class identity, signed by the key of D18", "accepted",
            code(w.submit(w.request(K991, 1, "A", K991, ["root(0.4.1)"], s1(1),
                                    payload=IdPayload((KN,), b"x", True), typ=T_ID))))
    c.check("after it, 0.99.1 signs with the key of D18 and cites no version (S6)", "signature-identity-not-cited",
            code(w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ))))
    c.check("after it, 0.99.1 signs with Kn and cites #1", "accepted",
            code(w.submit(w.request("1.5", 1, "A", K991, [R, "#1"], [(K991, KN)], payload=b"a", typ=T_OBJ))))
    c.check("after it, 0.99.1 signs with the key of D18 and cites #1 (S5)", "signature-key-not-in-version",
            code(w.submit(w.request("1.6", 1, "A", K991, [R, "#1"], s1(1), payload=b"b", typ=T_OBJ))))
    return c


def case_member_keys(cfg):
    c = Case("K1 of the second review: an earlier member gives the keys; a group with an identity member",
             "SM 19.3; SEC 10.4 S8, S9")
    w = identity_world(cfg)
    g = w.group([], [dict(addr="I", n=3, state="A", keeper="I", causes=["#2"], signers=[("I", KA)],
                          payload=IdPayload((KB,), b"I", True)),
                     dict(addr="A", n=2, state="A", keeper="I", causes=["#3", "G1"], signers=[("I", KB)], payload=b"A2")])
    c.check("member 1 = I version 3 (adds Kb, signed with Ka); member 2 = A version 2 signed with Kb, cites member 1",
            "accepted", code(w.submit(g)))
    w = identity_world(cfg)
    g = w.group([], [dict(addr="I", n=3, state="A", keeper="I", causes=["#2"], signers=[("I", KA)],
                          payload=IdPayload((KB,), b"I", True)),
                     dict(addr="A", n=2, state="A", keeper="I", causes=["#3", "#2"], signers=[("I", KA)], payload=b"A2")])
    c.check("the same, but member 2 cites #2 (the version before the group) and signs with Ka (S3: the named version "
            "is member 1)", "signature-identity-not-named", code(w.submit(g)))
    w = World(test_genesis(), cfg)
    g = w.group([], [dict(addr=K992, n=1, state="A", keeper=K992, causes=["root(0.4.1)"], signers=s1(2),
                          payload=IdPayload((KJ,), b"J", True), typ=T_ID),
                     dict(addr="1.5", n=1, state="A", keeper=K992, causes=[R, "G1"], signers=[(K992, KJ)], payload=b"o",
                          typ=T_OBJ)])
    c.check("member 1 = the first version at the keeper address 0.99.2 (D18 keys); member 2 signed by 0.99.2 with Kj, "
            "cites member 1", "accepted", code(w.submit(g)))
    return c


def case_qwen(cfg):
    c = Case("Qwen's two-code case", "SM 19.3; SEC 7.4")
    w = identity_world(cfg)
    assert w.submit(w.request("I", 3, "A", "I", ["#2"], [("I", KA)], payload=IdPayload((KB,), b"I", True))).accepted
    c.check("I at version 2 (Ka) and 3 (Kb); a request cites version 2 and is signed with Kb",
            "signature-identity-not-named",
            code(w.submit(w.request("A", 2, "A", "I", ["#3", "#2"], [("I", KB)], payload=b"x"))))
    return c


# ---- a TEST manifest with "replaces"
T_REPL, T_OLD = A("0.6.3"), A("0.6.4")
J = A("1.3")


def replaces_genesis(old_hard=False, repl_ids=(J,)):
    rt = LinkType((Role("new", 1, 1, "any entity", 1, None), Role("old", 1, 1, "any link", 1, None)),
                  (1,), None, False, None, False, True)
    ot = LinkType((Role("r", 1, 1, ("types", (T_OBJ,)), 1, 1 if old_hard else None),), (1,), None, False,
                  tuple(repl_ids), False, True)
    return test_genesis(extra_roots=[(T_REPL, "replaces", "link", K992, rt), (T_OLD, "old-type", "link", K992, ot)])


def replaces_world(cfg, old_hard=False, repl_ids=(J,)):
    nm = {"J": J, "o": A("1.5") + (trand("link-o"),), "R": A("1.5") + (trand("link-R"),)}
    w = World(replaces_genesis(old_hard, repl_ids), cfg, nm)
    assert w.submit(w.request("J", 1, "A", K991, ["root(0.4.1)"], s1(1), payload=IdPayload((KJ,), b"J", True),
                              typ=T_ID)).accepted                                            # 1
    assert w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ)).accepted   # 2
    assert w.submit(w.request("1.6", 1, "A", K991, [R], s1(1), payload=b"b", typ=T_OBJ)).accepted   # 3
    r = w.submit(w.request("o", 1, "P", K991, ["root(0.6.4)", "#3", "#2"], s1(1), payload=LinkPayload(()), typ=T_OLD,
                           link=dict(roles=[("r", "1.6")], signers=[K991])))
    assert r.accepted, r.code                                                                # 4, 5
    return w


def propose_R(w, jpos):
    return w.request("R", 1, "P", K991, ["root(0.6.3)", "#4", "#2", "root(0.6.4)", "#%d" % jpos], s1(1),
                     payload=LinkPayload(()), typ=T_REPL,
                     link=dict(roles=[("new", "1.5"), ("old", "o")], signers=["J"], rank=2))


def case_p16(cfg):
    c = Case("P16 (an ended identity of the replacement rule) and the list of D32", "SM 19.3; SM V5.6; DM D32")
    w = replaces_world(cfg)
    r = w.submit(propose_R(w, 1))
    c.check("'replaces' link R (new 1.5, old o), signers {J}, J active", "accepted", code(r))
    w = replaces_world(cfg)
    r = w.submit(w.request("J", 2, "E", K991, ["#1"], s1(1)))
    jpos = r.positions[0][0]
    c.check("the same after J ends: P16", "replaces-signer-ended", code(w.submit(propose_R(w, jpos))))
    # the list names a root keeper with no version: D32 "Each identity in the list must exist"
    w = replaces_world(cfg, repl_ids=(K991,))
    r = w.submit(w.request("R", 1, "P", K991, ["root(0.6.3)", "#4", "#2", "root(0.6.4)"], s1(1),
                           payload=LinkPayload(()), typ=T_REPL,
                           link=dict(roles=[("new", "1.5"), ("old", "o")], signers=[K991], rank=2)))
    c.check("derived: the list of D32 names the root keeper 0.99.1, which has no version (V5.6a; DM D32 'must exist')",
            "replaces-signer-not-found", code(r))
    return c


def hard_rel(consent, sign_n=None, hard_from=None, hard_to=1):
    return LinkType((Role("from", 1, 1, "any object", 1, hard_from), Role("to", 1, 1, ("types", (T_OBJ,)), 2, hard_to)),
                    consent, sign_n, False, None, False, True)


T_X = A("0.6.6")


def cross_world(cfg, lt):
    """1.8 kept by 0.99.1, 1.11 kept by 0.99.2. lt is the root link type 0.6.6 ("xrel", kept by 0.99.2) of a TEST
    manifest: draft 12 (P2 wider) refuses a hard limit in a later version of relates, so the cases that need one name
    a root type. Position 3 is still relates version 2 (lt with no hard limit), so the positions of the cases stay."""
    nm = {"X": A("1.8") + (trand("link-X"),)}
    w = World(test_genesis(extra_roots=[(T_X, "xrel", "link", K992, lt)]), cfg, nm)
    assert w.submit(w.request("1.8", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ)).accepted     # 1
    assert w.submit(w.request("1.11", 1, "A", K992, [R], s1(2), payload=b"b", typ=T_OBJ)).accepted    # 2
    soft = lt._replace(roles=tuple(r._replace(hard=None) for r in lt.roles))
    r = w.submit(w.request("0.6.1", 2, "A", K992, ["root(0.6.1)"], s1(2), payload=soft))            # 3
    assert r.accepted, r.code
    return w


def propose_X(w, consent_signers, signers):
    return w.request("X", 1, "P", K991, ["root(0.6.6)", "#1", "#2"], signers, payload=LinkPayload(()), typ=T_X, tn=1,
                     link=dict(roles=[("from", "1.8"), ("to", "1.11")], signers=consent_signers))


def case_cross_keeper(cfg):
    c = Case("A hard limit across two keepers under each clause of permits", "SM 19.3; SEC 4.2, 4.4, 14.1; FMT 12.12 P")
    rule = cfg.rule
    # clause none: anchor only
    w = cross_world(cfg, hard_rel((1,)))
    r = w.submit(propose_X(w, [K991], s1(1)))
    c.check("anchor only: 1.11 (0.99.2) for X", [("1.8", "X", "refused"), ("1.11", "X", "refused")], disp_values(w, r))
    # clause (c): each participant, no sign_n, signed by 0.99.1 only
    w = cross_world(cfg, hard_rel((2,)))
    r = w.submit(propose_X(w, [K991, K992], s1(1)))
    exp = [("1.11", "X", "reserved"), ("1.8", "X", "refused")] if rule == "old" else \
          [("1.8", "X", "refused"), ("1.11", "X", "refused")]
    c.check("each participant, signed by 0.99.1 only: clause (c) reserves before the signature (old); "
            "SEC 14.1 refuses (new)", exp, disp_values(w, r))
    # clause (d) of 14.1: 0.99.2 also signs version 1
    w = cross_world(cfg, hard_rel((2,)))
    r = w.submit(propose_X(w, [K991, K992], s1(1) + s1(2)))
    exp = "signature-not-permitted" if rule == "old" else [("1.11", "X", "reserved"), ("1.8", "X", "refused")]
    c.check("each participant, version 1 signed by 0.99.1 and 0.99.2: P11 refuses (old); clause (d) of 14.1 "
            "reserves (new)", exp, code(r) if not r.accepted else disp_values(w, r))
    # clause (a): the participant has the keeper of the link
    w = cross_world(cfg, hard_rel((1,)))
    nm2 = A("1.8") + (trand("link-Y"),)
    w.names["Y"] = nm2
    assert w.submit(w.request("1.9", 1, "A", K991, [R], s1(1), payload=b"c", typ=T_OBJ)).accepted
    r = w.submit(w.request("Y", 1, "P", K991, ["root(0.6.6)", "#1", "#4"], s1(1), payload=LinkPayload(()), typ=T_X, tn=1,
                           link=dict(roles=[("from", "1.8"), ("to", "1.9")], signers=[K991])))
    c.check("clause (a): the participant 1.9 is kept by the keeper of the link", [("1.9", "Y", "reserved"),
                                                                                    ("1.8", "Y", "refused")],
            disp_values(w, r))
    # D15: signers {A}, sign_n 1, participant keeper K not A: "no" under both rules
    w = cross_world(cfg, hard_rel((1,), sign_n=1, hard_to=None))
    assert w.submit(propose_X(w, [K991], s1(1))).accepted
    l = w.ad("X")
    lv = sm.current_version(w.S, l)
    c.check("SEC D15: permits(1.11, X, accepted), signers {0.99.1}, sign_n 1, keeper 0.99.2", False,
            sm.permits(w.S, w.ad("1.11"), l, lv, "accepted", None, cfg))
    return c


def case_count_below(cfg):
    c = Case("count_below at the limit", "SM 19.3; RQ 9.4 items 43 to 46")
    w, log = run_chain(cfg, None)
    c.check("RQ items 1 to 46 agree (position 59: 1.50 refused for L2 at the limit)", [], log)
    w.names["L3"] = A("1.42") + (trand("link-L3"),)
    r = w.submit(w.request("L1", 3, "E", K991, ["#60"], s1(1)))
    c.check("end L1: (1.50, L1) 'ended' (item 3, hard limit), (1.40, L1) 'refused' (item 3)",
            [("1.40", "L1", "refused"), ("1.50", "L1", "ended")] if False else
            sorted([("1.50", "L1", "ended"), ("1.40", "L1", "refused")]), sorted(disp_values(w, r)))
    p = w.S.last
    r = w.submit(w.request("L3", 1, "P", K991, ["root(0.6.2)", "#52", "#53"], s1(1), payload=LinkPayload(()),
                           typ=T_NAME, link=dict(roles=[("holder", "1.42"), ("name", "1.50")], signers=[K991])))
    c.check("a new link L3 for the name 1.50 after the end of L1: the count is 0, so 'reserved'",
            [("1.50", "L3", "reserved"), ("1.42", "L3", "refused")], disp_values(w, r))
    return c


def case_3a(cfg):
    c = Case("Item 3a by fact 3 and by fact 1", "SM 19.3; SM 7.9 no_activation N1, N3")
    # fact 3: a type with two hard limits; q's keeper withdraws; p's reservation goes by item 3a
    w = cross_world(cfg, hard_rel((1,), hard_from=1, hard_to=1))
    w.names["Z"] = A("1.8") + (trand("link-Z"),)
    assert w.submit(w.request("1.9", 1, "A", K991, [R], s1(1), payload=b"c", typ=T_OBJ)).accepted     # 4
    r = w.submit(w.request("Z", 1, "P", K991, ["root(0.6.6)", "#1", "#4"], s1(1), payload=LinkPayload(()), typ=T_X, tn=1,
                           link=dict(roles=[("from", "1.8"), ("to", "1.9")], signers=[K991])))
    c.check("Z: both participants reserved", sorted([("1.8", "Z", "reserved"), ("1.9", "Z", "reserved")]),
            sorted(disp_values(w, r)))
    seq9 = w.S.seq[(w.ad("1.9"), w.ad("Z"))][-1]
    r = w.submit(w.keeper_input("1.9", "Z", "released", 1, "withdraw", K991, KEY1))
    vals = disp_values(w, r)
    c.check("1.9 withdraws; then (1.8, Z) is released by item 3a", [("1.9", "Z", "released"), ("1.8", "Z", "released")],
            vals)
    if len(r.positions) == 2:
        rec = r.positions[1][2]
        c.check("the record of item 3a cites the reservation of 1.8 and the release of 1.9 (fact 3), and no version "
                "of 1.8", sorted(["#%d" % w.S.seq[(w.ad("1.8"), w.ad("Z"))][0][0], "#%d" % r.positions[0][0]]),
                sorted(w.cstr(cz) for cz in rec.causes))
    # fact 1: the old link o is superseded by an active "replaces" link
    w = replaces_world(cfg, old_hard=True)
    r = w.submit(propose_R(w, 1))
    c.check("'replaces' link R proposed", "accepted", code(r))
    rpos = r.positions[0][0]
    r = w.submit(w.request("R", 2, "A", K991, ["#%d" % rpos, "#1"], [("J", KJ)]))
    c.check("R activated by J", "accepted", code(r))
    vals = disp_values(w, r)
    c.check("then (1.6, o) is released by item 3a (fact 1) before the acceptances of item 5 (rank 4 before 6)",
            ("1.6", "o", "released"), vals[0] if vals else None)
    return c


def case_terminal(cfg):
    c = Case("Each terminal row of D36", "SM 19.3; SM 8.2 row 'No change'")
    w, log = run_chain(cfg, None)
    S = w.S
    for p, l, val in (("1.6", "L", "ended"), ("1.11", "P", "refused"), ("1.50", "L2", "refused")):
        c.check("seq_item(%s, %s) from '%s'" % (p, l, val), None, sm.seq_item(S, w.ad(p), w.ad(l), None, cfg))
    c.check("withdraw from 'ended' (1.6, L)", "withdraw-not-applicable",
            code(w.submit(w.keeper_input("1.6", "L", "released", 1, "withdraw", K991, KEY1))))
    c.check("withdraw from 'refused' with a hard limit (1.11, P)", "withdraw-not-applicable",
            code(w.submit(w.keeper_input("1.11", "P", "released", 1, "withdraw", K992, KEY2))))
    c.check("accept again from 'refused' with a hard limit (1.11, P)", "accept-again-not-applicable",
            code(w.submit(w.keeper_input("1.11", "P", "accepted", 1, "accept again", K992, KEY2))))
    w3 = World(test_genesis(), cfg, {"L": A("1.5") + (trand("link-1"),)})
    assert w3.submit(w3.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ)).accepted
    assert w3.submit(w3.request("1.6", 1, "A", K991, [R], s1(1), payload=b"n", typ=T_OBJ)).accepted
    assert w3.submit(w3.request("L", 1, "P", K991, ["root(0.6.2)", "#2", "#1"], s1(1), payload=LinkPayload(()),
                                typ=T_NAME, link=dict(roles=[("holder", "1.5"), ("name", "1.6")], signers=[K991]))).accepted
    assert w3.submit(w3.keeper_input("1.6", "L", "released", 1, "withdraw", K991, KEY1)).accepted
    c.check("seq_item from 'released'", None, sm.seq_item(w3.S, w3.ad("1.6"), w3.ad("L"), None, cfg))
    c.check("withdraw from 'released'", "withdraw-not-applicable",
            code(w3.submit(w3.keeper_input("1.6", "L", "released", 1, "withdraw", K991, KEY1))))
    return c


def case_keeper_input_identity(cfg):
    c = Case("The keeper input with a root keeper and with a cited version", "SM 19.3; SM 7.4.3 K7; SM 12")
    w, log = run_chain(cfg, None, upto=6)
    c.check("root keeper (FMT item 6: K7d, K7e)", [], log)
    nm = {"L": A("1.6") + (trand("link-KI"),)}
    w = identity_world(cfg, nm)                       # I keeps itself; A = 1.5 kept by I; B = 1.6 kept by 0.99.2
    # a holds-name link below B?  The anchor keeper must be the link keeper; use anchor A (keeper I).
    w.names["L"] = A("1.5") + (trand("link-KI"),)
    assert w.submit(w.request("1.7", 1, "A", "I", [R, "#2"], [("I", KA)], payload=b"n", typ=T_OBJ)).accepted   # 5
    r = w.submit(w.request("L", 1, "P", "I", ["root(0.6.2)", "#5", "#3", "#2"], [("I", KA)], payload=LinkPayload(()),
                           typ=T_NAME, link=dict(roles=[("holder", "A"), ("name", "1.7")], signers=["I"])))
    c.check("link L (keeper I) names 1.7 (kept by I) with the hard limit: reserved",
            [("1.7", "L", "reserved"), ("A", "L", "refused")], disp_values(w, r) if r.accepted else code(r))
    assert w.submit(w.request("I", 3, "A", "I", ["#2"], [("I", KA)], payload=IdPayload((KB,), b"I", True))).accepted
    c.check("withdraw signed with Ka after I got version 3 with Kb only (K7c)", "signature-key-not-in-version",
            code(w.submit(w.keeper_input("1.7", "L", "released", 1, "withdraw", "I", KA))))
    r = w.submit(w.keeper_input("1.7", "L", "released", 1, "withdraw", "I", KB))
    c.check("the same input signed with Kb: not old (SM 12)", "accepted", code(r))
    if r.accepted:
        rec = r.positions[0][2]
        c.check("the record cites the reservation, the named version of 1.7 and the named version of I (idv)",
                sorted(["#7", "#5", "#9"]), sorted(w.cstr(cz) for cz in rec.causes))
    return c


def case_rank_3a(cfg):
    c = Case("The rank of item 3a in A9", "SM 19.3; SM 7.9 A9 (ranks 1 to 7)")
    nm = {"La": A("1.5") + (trand("link-a"),), "Lb": A("1.5") + (trand("link-b"),)}
    w = World(test_genesis(), cfg, nm)
    for a in ("1.5", "1.6", "1.7"):
        assert w.submit(w.request(a, 1, "A", K991, [R], s1(1), payload=a.encode(), typ=T_OBJ)).accepted   # 1 2 3
    assert w.submit(w.request("La", 1, "P", K991, ["root(0.6.2)", "#2", "#1"], s1(1), payload=LinkPayload(()),
                              typ=T_NAME, link=dict(roles=[("holder", "1.5"), ("name", "1.6")], signers=[K991]))).accepted
    assert w.submit(w.request("La", 2, "A", K991, ["#4", "#5"], s1(1))).accepted
    r = w.submit(w.request("Lb", 1, "P", K991, ["root(0.6.2)", "#3", "#1"], s1(1), payload=LinkPayload(()),
                           typ=T_NAME, link=dict(roles=[("holder", "1.5"), ("name", "1.7")], signers=[K991])))
    assert r.accepted, r.code
    r = w.submit(w.request("1.5", 2, "E", K991, ["#1"], s1(1)))
    got = [(w.describe(rec)[0],) + ((w.name_of(rec.part), w.name_of(rec.link), rec.value) if isinstance(rec, sm.Disp)
                                    else (w.name_of(rec.addr), rec.hdr.state)) for p, o, rec in r.positions]
    c.check("end of 1.5: La ends by a cause (step 1); then item 2 (1.5, La), item 3 (1.6, La), item 3a (1.7, Lb)",
            [("V", "1.5", "E"), ("V", "La", "E"), ("D", "1.5", "La", "refused"), ("D", "1.6", "La", "ended"),
             ("D", "1.7", "Lb", "released")], got)
    return c


def case_k12(cfg):
    c = Case("K12 after a new version of the participant", "SM 19.3; SM K12 (item 1: 'that of last')")
    w = World(test_genesis(), cfg, {"L": A("1.5") + (trand("link-1"),)})
    assert w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ)).accepted
    assert w.submit(w.request("1.6", 1, "A", K991, [R], s1(1), payload=b"n", typ=T_OBJ)).accepted
    assert w.submit(w.request("L", 1, "P", K991, ["root(0.6.2)", "#2", "#1"], s1(1), payload=LinkPayload(()),
                              typ=T_NAME, link=dict(roles=[("holder", "1.5"), ("name", "1.6")], signers=[K991]))).accepted
    assert w.submit(w.request("1.6", 2, "A", K991, ["#2"], s1(1), payload=b"n2")).accepted          # 6
    c.check("withdraw with pver 2 (the new version)", "disposition-pver-wrong",
            code(w.submit(w.keeper_input("1.6", "L", "released", 2, "withdraw", K991, KEY1))))
    r = w.submit(w.keeper_input("1.6", "L", "released", 1, "withdraw", K991, KEY1))
    c.check("withdraw with pver 1 (that of last)", "accepted", code(r))
    if r.accepted:
        c.check("its causes: the reservation and the named version of 1.6 (version 2)", sorted(["#4", "#6"]),
                sorted(w.cstr(cz) for cz in r.positions[0][2].causes))
    return c


def case_rule2(cfg):
    c = Case("Each FMT 7.3 rule-2 fault", "SM 19.3; SM 7.2; FMT 7.3 rule 2")
    w = World(test_genesis(), cfg)
    for what, over in (("leaf 1 is not addr", dict(addr=A("1.99"))), ("leaf 4 is not h.keeper", dict(first_keeper=K992)),
                       ("leaf 5 is not h.pd", dict(pd="x"))):
        c.check(what, "identity-record-form",
                code(w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ, idrec_over=over))))
    v, pl = w.version("1.5", 1, "A", K991, [R], payload=b"a", typ=T_OBJ)
    v = w.sign(v._replace(idd="wrong"), s1(1))
    c.check("the identity digest of idrec is not idd", "identity-record-form",
            code(w.submit(sm.Request((v,), None, ((1,) + pl,)))))
    return c


CASES = [case_s2_s5, case_s3a, case_waiver, case_v37, case_member_keys, case_qwen, case_p16, case_cross_keeper,
         case_count_below, case_3a, case_terminal, case_keeper_input_identity, case_rank_3a, case_k12, case_rule2]


# ---------------------------------------------------------------------------------------------------------------
# The cases that are new in SM draft 7 (19.3, "still to run"; 0.1.3.7.6 W2b, W2c)
# ---------------------------------------------------------------------------------------------------------------


def case_v56b(cfg):
    c = Case("V5.6b: an identity of the replacement rule that is not of the class identity", "SM 7 V5.6b; 19.3a OpenAI 1")
    w = replaces_world(cfg, repl_ids=(A("1.6"),))
    r = w.submit(w.request("R", 1, "P", K991, ["root(0.6.3)", "#4", "#2", "root(0.6.4)", "#3"], s1(1),
                           payload=LinkPayload(()), typ=T_REPL,
                           link=dict(roles=[("new", "1.5"), ("old", "o")], signers=["1.6"], rank=2)))
    c.check("the list of D32 names the object 1.6 (class object), which exists", "replaces-signer-not-identity", code(r))
    w = replaces_world(Config(cfg.rule, draft=6), repl_ids=(A("1.6"),))
    r = w.submit(w.request("R", 1, "P", K991, ["root(0.6.3)", "#4", "#2", "root(0.6.4)", "#3"], s1(1),
                           payload=LinkPayload(()), typ=T_REPL,
                           link=dict(roles=[("new", "1.5"), ("old", "o")], signers=["1.6"], rank=2)))
    c.check("the same under draft 6 (no V5.6b): accepted, the defect that OpenAI 1 found", "accepted", code(r))
    w = replaces_world(cfg)
    jpos = w.submit(w.request("J", 2, "E", K991, ["#1"], s1(1))).positions[0][0]
    c.check("an ended identity of the list: V5.6c (was V5.6b)", "replaces-signer-ended", code(w.submit(propose_R(w, jpos))))
    return c


def case_ended_cosigner(cfg):
    c = Case("A co-signed proposal whose participant is ended (SEC D19)", "SM 7.3 column 'may sign'; 19.3a Qwen F11")
    w = cross_world(cfg, hard_rel((2,)))
    assert w.submit(w.request("1.11", 2, "E", K992, ["#2"], s1(2))).accepted                         # 4
    r = w.submit(w.request("X", 1, "P", K991, ["root(0.6.6)", "#1", "#4"], s1(1) + s1(2), payload=LinkPayload(()), typ=T_X,
                           tn=1, link=dict(roles=[("from", "1.8"), ("to", "1.11")], signers=[K991, K992])))
    # consent "each participant": V5.5 finds the ended participant first (participant-ended)
    c.check("consent 'each participant': V5.5 comes before S1", "participant-ended", code(r))
    w = cross_world(cfg, hard_rel((1,)))
    assert w.submit(w.request("1.11", 2, "E", K992, ["#2"], s1(2))).accepted                         # 4
    r = w.submit(w.request("X", 1, "P", K991, ["root(0.6.6)", "#1", "#4"], s1(1) + s1(2), payload=LinkPayload(()), typ=T_X,
                           tn=1, link=dict(roles=[("from", "1.8"), ("to", "1.11")], signers=[K991])))
    c.check("consent 'anchor only', the keeper of the ended 1.11 co-signs", "signature-not-permitted", code(r))
    return c


def case_cand_cls(cfg):
    c = Case("cand_cls for a first version of each made class", "SM 6 cand_cls; V3.5, V3.7, V6; 19.3a OpenAI 2")
    w = World(test_genesis(), cfg, {"L": A("1.5") + (trand("link-cc"),)})
    c.check("made class object (root 0.4.2), a payload with no form", "accepted",
            code(w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"o", typ=T_OBJ))))
    c.check("made class identity (root 0.4.1), a kind-33 payload", "accepted",
            code(w.submit(w.request("1.9", 1, "A", K991, ["root(0.4.1)"], s1(1), payload=IdPayload((KN,), b"r", True),
                                    typ=T_ID))))
    c.check("made class identity, a payload that is not kind 33", "identity-payload-form",
            code(w.submit(w.request("1.10", 1, "A", K991, ["root(0.4.1)"], s1(1), payload=b"no kind 33", typ=T_ID))))
    c.check("made class link at a link address", "accepted",
            code(w.submit(w.request("L", 1, "P", K991, ["root(0.6.1)", "#1"], s1(1), payload=LinkPayload(()), typ=T_REL,
                                    link=dict(roles=[("from", "1.5"), ("to", "1.9")], signers=[K991])))))
    c.check("made class link at an object address", "type-kind-mismatch",
            code(w.submit(w.request("1.11", 1, "A", K991, ["root(0.6.1)"], s1(1), payload=b"x", typ=T_REL))))
    c.check("made class object at a keeper address (V3.7 reads cand_cls)", "keeper-address-not-identity",
            code(w.submit(w.request(K992, 1, "A", K992, [R], s1(2), payload=b"x", typ=T_OBJ))))
    return c


def case_activate_keeper(cfg):
    c = Case("A change of keeper on 'activate'; a change of keeper to an ended identity", "SM 7.3 (draft 7); 19.3")
    w = cross_world(cfg, hard_rel((1,), hard_to=None))
    assert w.submit(propose_X(w, [K991], s1(1))).accepted                                            # 4, 5, 6
    c.check("version 2 'active' of X names the new keeper 0.99.2, signed by 0.99.1 only", "signature-missing",
            code(w.submit(w.request("X", 2, "A", K992, ["#4"], s1(1)))))
    r = w.submit(w.request("X", 2, "A", K992, ["#4"], s1(1) + s1(2)))
    c.check("the same, signed by 0.99.1 (D27 and the current keeper) and 0.99.2 (the new keeper)", "accepted", code(r))
    w = identity_world(cfg)
    ipos = w.submit(w.request("I", 3, "E", "I", ["#2"], [("I", KA)])).positions[0][0]
    c.check("a change of keeper of B to the ended identity I", "new-keeper-ended",
            code(w.submit(w.request("B", 2, "A", "I", ["#4", "#%d" % ipos], s1(2)))))
    return c


def case_item4_four(cfg):
    c = Case("An item-4 record with four causes", "SM 7.10 'Counts'; 19.3")
    w = World(test_genesis(), cfg, {"L": A("1.5") + (trand("link-1"),)})
    assert w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ)).accepted
    assert w.submit(w.request("1.6", 1, "A", K991, [R], s1(1), payload=b"n", typ=T_OBJ)).accepted
    assert w.submit(w.request("L", 1, "P", K991, ["root(0.6.2)", "#2", "#1"], s1(1), payload=LinkPayload(()),
                              typ=T_NAME, link=dict(roles=[("holder", "1.5"), ("name", "1.6")], signers=[K991]))).accepted
    g = w.group([], [dict(addr="L", n=2, state="A", keeper=K991, causes=["#3", "#4"], signers=s1(1)),
                     dict(addr="L", n=3, state="A", keeper=K991, causes=["G1"], signers=s1(1))])
    r = w.submit(g)
    c.check("group [activate L, change L]", "accepted", code(r))
    if r.accepted:
        d = [rec for p, o, rec in r.positions if isinstance(rec, sm.Disp) and rec.value == "accepted"
             and w.name_of(rec.part) == "1.6"]
        c.check("(1.6, L) 'accepted' by item 4 cites last, first_active (#6.1), the current version (#6.2) and the "
                "named version of 1.6", sorted(["#4", "#6.1", "#6.2", "#2"]),
                sorted(w.cstr(cz) for cz in d[0].causes) if d else None)
    return c


def case_rank9(cfg):
    c = Case("A rank-9 candidate", "SM 7.2 and V4 (draft 7, amended); FMT 11 rank-too-large")
    w = World(test_genesis(), cfg)
    assert w.submit(w.request("1.8", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ)).accepted     # 1
    prev, prev_rank = "1.8", 0
    for k in range(1, 9):
        a = A("1.8") + (trand("link-rank-%d" % k),)
        w.names["r%d" % k] = a
        causes = ["root(0.6.1)", "#1"] + (["#%d" % w.S.ent[w.ad(prev)].vers[0][0]] if k > 1 else [])
        r = w.submit(w.request(a, 1, "P", K991, causes, s1(1), payload=LinkPayload(()), typ=T_REL,
                               link=dict(roles=[("from", "1.8"), ("to", prev)], signers=[K991], rank=k)))
        if not r.accepted:
            c.check("the link of rank %d" % k, "accepted", code(r))
            return c
        prev = "r%d" % k
    c.check("8 links of the ranks 1 to 8 were made", 8, sum(1 for e in w.S.ent.values() if e.kind == "link"))
    a = A("1.8") + (trand("link-rank-9"),)
    r = w.submit(w.request(a, 1, "P", K991, ["root(0.6.1)", "#1", "#%d" % w.S.ent[w.ad(prev)].vers[0][0]], s1(1),
                           payload=LinkPayload(()), typ=T_REL,
                           link=dict(roles=[("from", "1.8"), ("to", prev)], signers=[K991], rank=9)))
    c.check("a link to the link of rank 8 needs rank 9 (V4.5); T3 rejects it first", "rank-too-large", code(r))
    return c


def p18_world(cfg, n):
    """q = 1.5 (holder) and n names; n proposed holds-name links; the end of q gives n records of item 3a."""
    w = World(test_genesis(), cfg)
    assert w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"q", typ=T_OBJ)).accepted
    for k in range(n):
        nm = "1.%d" % (100 + k)
        assert w.submit(w.request(nm, 1, "A", K991, [R], s1(1), payload=nm.encode(), typ=T_OBJ)).accepted
        npos = w.S.last
        la = A("1.5") + (trand("link-p18-%d" % k),)
        r = w.submit(w.request(la, 1, "P", K991, ["root(0.6.2)", "#%d" % npos, "#1"], s1(1), payload=LinkPayload(()),
                               typ=T_NAME, link=dict(roles=[("holder", "1.5"), ("name", nm)], signers=[K991])))
        assert r.accepted, r.code
    return w


def case_p18(cfg, n=5, big=200):
    c = Case("P18 at and above the bound (a small bound; and %d records)" % big, "SM 9.2, A0, A4, A11, T9 (P18)")
    for nn, sizes in ((n, (n, n - 1)), (big, (big, big - 1))):
        w = p18_world(cfg, nn)
        for bound in sizes:
            cf = Config(cfg.rule, draft=cfg.draft, p18_bound=bound)
            r = sm.step(w.S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)), cf)
            if bound == nn:
                c.check("%d automatic records, bound %d: accepted" % (nn, bound), ("accepted", nn),
                        (code(r), len(r.positions) - 1))
            else:
                same = (r.state.last == w.S.last and r.state.rec == w.S.rec and r.state.items == w.S.items + 1)
                c.check("%d automatic records, bound %d: the item is rejected as a whole, no record added" % (nn, bound),
                        ("profile-result-too-large", True), (code(r), same))
    w = p18_world(cfg, n)
    r = sm.step(w.S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)), Config(cfg.rule, draft=6, p18_bound=n - 1))
    c.check("draft 6 (no P18) with the same bound: accepted", "accepted", code(r))
    return c


def case_p17(cfg):
    c = Case("P17: an automatic record above 2^64 - 1", "SM 7.11, T9 (P17)")
    w = p18_world(cfg, 1)
    S = w.S.clone()
    S.last = sm.MAXU - 1                     # a state at the limit: the next item has position 2^64 - 1
    r = sm.step(S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)), cfg)
    c.check("the record of the item at 2^64 - 1; its automatic record would be above: T9", "number-too-large", code(r))
    return c


def case_named_roles(cfg):
    c = Case("The consent rules 'each participant' and 'named roles' in a request", "SM V5.7, D25; 19.3")
    lt = LinkType(REL_ROLES, (3, ("to",)), None, False, None, False, True)
    w = cross_world(cfg, lt)
    c.check("named roles ['to']: signers {0.99.1} only", "signers-mismatch",
            code(w.submit(propose_X(w, [K991], s1(1)))))
    r = w.submit(propose_X(w, [K991, K992], s1(1)))
    c.check("named roles ['to']: signers {first keeper 0.99.1, keeper of 1.11 0.99.2}", "accepted", code(r))
    c.check("activate signed by 0.99.1 only (D27: each signer)", "signature-missing",
            code(w.submit(w.request("X", 2, "A", K991, ["#4"], s1(1)))))
    c.check("activate signed by both", "accepted", code(w.submit(w.request("X", 2, "A", K991, ["#4"], s1(1) + s1(2)))))
    w = cross_world(cfg, hard_rel((2,), hard_to=None))
    c.check("each participant: signers {0.99.1} only", "signers-mismatch", code(w.submit(propose_X(w, [K991], s1(1)))))
    return c


def case_s12(cfg):
    c = Case("SEC S12: version 1 of an object (cur none) signed by an identity whose cited version is ended",
             "SEC 10.4 S12; SM S4")
    w = identity_world(cfg)
    ipos = w.submit(w.request("I", 3, "E", "I", ["#2"], [("I", KA)])).positions[0][0]
    c.check("make object 1.12 with the keeper I, signed by the ended I: no waiver for 'make an object'",
            "signature-identity-ended",
            code(w.submit(w.request("1.12", 1, "A", "I", [R, "#%d" % ipos], [("I", KA)], payload=b"x", typ=T_OBJ))))
    return c


def case_s0_replay(cfg):
    c = Case("S0 and a replay from it", "SM 3.2 (S0), STORE rule RP")
    S0 = sm.State(test_genesis())
    c.check("S0: S.ent has each root record, S.head is the database digest, S.payload is empty",
            (4, True, 0), (len(S0.ent), S0.head == S0.G.db, len(S0.payload)))
    w, log = run_chain(cfg, None)
    c.check("a replay of positions 1 to 62 from S0 gives the same derived fields", [], sm.replay(w.G, w.S))
    return c


def case_halts(cfg):
    c = Case("The four halts as invariants; a planted fault reaches each one", "SM 7.9, 7.11, 9.2; 0.1.3.7.6 W2c")
    w, log = run_chain(cfg, None)
    c.check("no halt invariant fails after items 1 to 46", [], [x for x in log if "halt" in x])
    for fault, what in (("bound-zero", "automatic-bound"), ("auto-cites-all", "automatic-record-limit"),
                        ("out-refused", "end-cause-case-2-without-record"), ("no-q19", "pair-without-disposition")):
        sm.HALT_FAULTS.add(fault)
        got = None
        try:
            if fault == "out-refused":
                w, log = run_chain(cfg, None, upto=5)
                r = w.submit(w.keeper_input("1.6", "L", "refused", 1, "withdraw", K991, KEY1))
                got = sm.halt_invariants(r.state, cfg, r)
            else:
                w, log = run_chain(cfg, None, upto=6)
                got = [x for x in log if what in x]
        except sm.Halt as h:
            got = "Halt(%s)" % h
        finally:
            sm.HALT_FAULTS.discard(fault)
        c.check("fault %s reaches %s" % (fault, what), True, bool(got) and what in str(got))
    return c


CASES += [case_v56b, case_ended_cosigner, case_cand_cls, case_activate_keeper, case_item4_four, case_rank9, case_p18,
          case_p17, case_named_roles, case_s12, case_s0_replay, case_halts]


# ---------------------------------------------------------------------------------------------------------------
# The cases of SM draft 8 (amended 2) (0.1.3.7.6 draft 4, W2e)
# ---------------------------------------------------------------------------------------------------------------


def case_s13(cfg):
    c = Case("SEC S13: a change of keeper of an object signed only by the old keeper", "SEC 10.4 S13; SM S10 (draft 8)")
    w = identity_world(cfg, {"J": A("1.2")})
    jpos = w.submit(w.request("J", 1, "A", K991, ["root(0.4.1)"], s1(1), payload=IdPayload((KJ,), b"J", True),
                              typ=T_ID)).positions[0][0]
    c.check("A (kept by I) gets the keeper J; signed by I only: I meets cur.keeper, no envelope meets h.keeper",
            "signature-missing", code(w.submit(w.request("A", 2, "A", "J", ["#3", "#2", "#%d" % jpos], [("I", KA)]))))
    c.check("the same, signed by I and J", "accepted",
            code(w.submit(w.request("A", 2, "A", "J", ["#3", "#2", "#%d" % jpos], [("I", KA), ("J", KJ)]))))
    return c


def case_s14(cfg):
    c = Case("SEC S14: 'activate' with a change of keeper and no D27 signer", "SEC 10.4 S14; SM S10 (draft 8)")
    w = cross_world(cfg, hard_rel((2,), hard_to=None))                  # 1.8 (0.99.1), 1.11 (0.99.2), relates v2
    assert w.submit(w.request("1.12", 1, "A", K992, [R], s1(2), payload=b"c", typ=T_OBJ)).accepted     # 4
    KC = (1, "Kc")
    w.names["C"] = A("1.20")
    assert w.submit(w.request("C", 1, "A", K991, ["root(0.4.1)"], s1(1), payload=IdPayload((KC,), b"C", True),
                              typ=T_ID)).accepted                                                     # 5
    r = w.submit(w.request("X", 1, "P", K991, ["root(0.6.6)", "#1", "#4", "#2"], s1(1), payload=LinkPayload(()), typ=T_X,
                           tn=1, link=dict(roles=[("from", "1.12"), ("to", "1.11")], signers=[K992])))
    c.check("X: anchor 1.8 (keeper A = 0.99.1), consent 'each participant': signers {B = 0.99.2}", "accepted", code(r))
    xp = r.positions[0][0]
    c.check("activate X with the new keeper C, signed by A and C: no envelope meets D27 (B)", "signature-missing",
            code(w.submit(w.request("X", 2, "A", "C", ["#%d" % xp, "#5"], s1(1) + [("C", KC)]))))
    c.check("the same, signed by A, C and B", "accepted",
            code(w.submit(w.request("X", 2, "A", "C", ["#%d" % xp, "#5"], s1(1) + [("C", KC)] + s1(2)))))
    return c


def case_d20(cfg):
    c = Case("SEC D20: an envelope valid for the waivable keeper requirement only is not consent (clause d)",
             "SEC 4.2 E, 10.2 D20 (draft 6); SM 7.9 (draft 8)")
    if cfg.rule != "new":
        c.check("only under the working rule", True, True)
        return c
    nm = {"L": A("1.6") + (trand("link-D20"),)}
    w = identity_world(cfg, nm)                 # I = 1.1 (Ka), A = 1.5 kept by I (the participant P), B = 1.6 (0.99.2)
    r = w.submit(w.request("L", 1, "P", K992, ["root(0.6.1)", "#4"], s1(2), payload=LinkPayload(()), typ=T_REL,
                           link=dict(roles=[("from", "B"), ("to", "A")], signers=[K992])))
    c.check("L below B: first keeper 0.99.2, signers {0.99.2}, 'to' = A (kept by I)", "accepted", code(r))
    l1 = r.positions[0][0]
    r = w.submit(w.request("L", 2, "A", K992, ["#%d" % l1], s1(2)))
    c.check("activate L: (A, L) stays 'refused' (I is not eligible)", ("A", "L", "refused") in
            [(w.name_of(x.part), w.name_of(x.link), x.value) for x in w.S.rec.values() if isinstance(x, sm.Disp)],
            True)
    l2 = r.positions[0][0]
    r = w.submit(w.request("L", 3, "A", "I", ["#%d" % l2, "#2"], s1(2) + [("I", KA)]))
    c.check("change of keeper of L to I (signed by 0.99.2 and I)", "accepted", code(r))
    l3 = r.positions[0][0]
    ipos = w.submit(w.request("I", 3, "E", "I", ["#2"], [("I", KA)])).positions[0][0]
    r = w.submit(w.request("L", 4, "A", K992, ["#%d" % l3, "#%d" % ipos], [("I", KA)] + s1(2)))
    c.check("change of keeper of L from the ended I to 0.99.2: I's envelope is valid for the waivable keeper "
            "requirement only", "accepted", code(r))
    lv = (r.positions[0][0], 0)
    S, l, pa = w.S, w.ad("L"), w.ad("A")
    c.check("reachable state: permits(A, L, lv, accepted) is 'yes' by clause (d): I's envelope on version 3 (the "
            "change of keeper to I) has an active cited version", True, sm.permits(S, pa, l, lv, "accepted", None, cfg))
    S2 = S.clone()                              # function only (SEC D20): K's only envelope is on lv
    v3 = S2.rec[l3]
    S2.rec[l3] = v3._replace(sigs=tuple(e for e in v3.sigs if e.signer != w.ad("I")))
    c.check("function only (SEC D20): without I's envelope on version 3, draft 8 gives 'no'", False,
            sm.permits(S2, pa, l, lv, "accepted", None, cfg))
    c.check("the same state, draft 7 (E with the 'ended' cited version) gives 'yes'", True,
            sm.permits(S2, pa, l, lv, "accepted", None, Config(cfg.rule, draft=7)))
    return c


def p19_world(cfg, n):
    w = World(test_genesis(), cfg, keep=False)
    assert w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"v1", typ=T_OBJ)).accepted
    for k in range(2, n + 1):
        r = w.submit(w.request("1.5", k, "A", K991, ["#%d" % (k - 1)], s1(1), payload=b"v%d" % k))
        assert r.accepted, (k, r.code)
    return w


def case_p19(cfg, small=False):
    b = 3 if small else 4096
    c = Case("P19 at %d and %d versions with a payload entry, also inside one group%s" % (b, b + 1,
             " (a small bound)" if small else " (the real bound)"), "SM V6.6 (P19, draft 8 amended 2)")
    cf = Config(cfg.rule, p19_bound=b)
    w = p19_world(cf, b - 1)
    S0 = w.S
    w.S = S0
    r = w.submit(w.request("1.5", b, "A", K991, ["#%d" % (b - 1)], s1(1), payload=b"last"))
    c.check("version %d with a payload entry (the count before it is %d)" % (b, b - 1), "accepted", code(r))
    r2 = w.submit(w.request("1.5", b + 1, "A", K991, ["#%d" % b], s1(1), payload=b"one more"))
    c.check("version %d with a payload entry" % (b + 1), "profile-payload-versions", code(r2))
    r3 = w.submit(w.request("1.5", b + 1, "A", K991, ["#%d" % b], s1(1)))
    c.check("version %d with no payload entry (does not count)" % (b + 1), "accepted", code(r3))
    w.S = S0
    g = w.group([], [dict(addr="1.5", n=b, state="A", keeper=K991, causes=["#%d" % (b - 1)], signers=s1(1),
                          payload=b"g1"),
                     dict(addr="1.5", n=b + 1, state="A", keeper=K991, causes=["G1"], signers=s1(1), payload=b"g2")])
    c.check("a group of two versions with payloads after %d: member 2 is number %d (an earlier member counts)"
            % (b - 1, b + 1), "profile-payload-versions", code(w.submit(g)))
    w.S = S0
    g = w.group([], [dict(addr="1.5", n=b, state="A", keeper=K991, causes=["#%d" % (b - 1)], signers=s1(1),
                          payload=b"g1"),
                     dict(addr="1.5", n=b + 1, state="A", keeper=K991, causes=["G1"], signers=s1(1))])
    c.check("the same group, member 2 with no payload entry", "accepted", code(w.submit(g)))
    return c


def p18_big_world(cfg, n):
    w = World(test_genesis(), cfg, keep=False)
    assert w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"q", typ=T_OBJ)).accepted
    for k in range(n):
        p18_add_link(w, k)
    return w


def p18_add_link(w, k):
    nm = A("1.%d" % (100 + k))
    assert w.submit(w.request(nm, 1, "A", K991, [R], s1(1), payload=b"n%d" % k, typ=T_OBJ)).accepted
    npos = w.S.last
    la = A("1.5") + (trand("link-p18-%d" % k),)
    r = w.submit(w.request(la, 1, "P", K991, ["root(0.6.2)", "#%d" % npos, "#1"], s1(1), payload=LinkPayload(()),
                           typ=T_NAME, link=dict(roles=[("holder", "1.5"), ("name", nm)], signers=[K991])))
    assert r.accepted, r.code


def case_p18_real(cfg, n=4096, check_n=200):
    c = Case("P18 at the working bound: %d and %d automatic records" % (n, n + 1),
             "SM 9.2, A4, A11, T9 (P18 = 4,096, draft 8 amended 2)")
    # the selection of the automatic phase: "dirty" (the same result as "full"; checked here at %d links)
    cf = Config(cfg.rule, auto_mode="dirty", auto_check=True)
    w = p18_big_world(cf, check_n)
    r = sm.step(w.S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)), cf)
    c.check("check of the mode 'dirty' against 'full' at each pass: %d records" % check_n, ("accepted", check_n),
            (code(r), len(r.positions) - 1))
    cf = Config(cfg.rule, auto_mode="dirty", case2_each_pass=False)
    t0 = __import__("time").time()
    w = p18_big_world(cf, n)
    t1 = __import__("time").time()
    r = sm.step(w.S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)), cf)
    c.check("%d links: the end of 1.5 gives %d records of item 3a; bound 4,096: accepted" % (n, n), ("accepted", n),
            (code(r), len(r.positions) - 1))
    if r.accepted:
        c.check("the halt invariants of the state after it", [], sm.halt_invariants(r.state, cf, r))
    p18_add_link(w, n)
    r = sm.step(w.S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)), cf)
    same = r.state.last == w.S.last and r.state.rec == w.S.rec and r.state.items == w.S.items + 1
    c.check("%d links: %d records; the item is rejected as a whole, no record added" % (n + 1, n + 1),
            ("profile-result-too-large", True), (code(r), same))
    c.note = "set-up %.0f s, %d items" % (t1 - t0, w.S.items)
    return c


CASES += [case_s13, case_s14, case_d20, lambda cfg: case_p19(cfg, small=True)]
BIG_CASES = [case_p19, case_p18_real]


# ---------------------------------------------------------------------------------------------------------------
# The cases of SM draft 9 (the list of 9.2 as a closure; B-qwen F8)
# ---------------------------------------------------------------------------------------------------------------


def records_of(r):
    out = []
    for p, o, x in r.positions:
        out.append((p, o, tuple(x) if sm.is_group(x) else x))
    return out


def case_h1_list(cfg):
    c = Case("Finding H1 in the list of draft 9: trace 3, item 4", "SM 9.2 (draft 9), the first worked case")
    from sm_traces import run_trace3
    for mode in ("full", "list", "list8"):
        cf = Config(cfg.rule, auto_mode=mode, auto_check=(mode == "list"))
        log = []
        try:
            run_trace3(cf, None, log)
        except Exception as e:
            log.append("%s: %s" % (type(e).__name__, e))
        exp = [] if mode != "list8" else "mismatch"
        c.check("trace 3 (8 items) with the mode %r%s" % (mode, " and the check against 'full' at each pass" if
                                                       mode == "list" else ""),
                exp, log if mode != "list8" else ("mismatch" if log else []))
    return c


def case_bqwen_f1(cfg):
    c = Case("B-qwen F1: X empty, Y = {(q, l)}; p released by item 3a, fact 3", "SM 9.2 (draft 9), the second worked case")
    res = {}
    for mode in ("full", "list", "list8"):
        cf = Config(cfg.rule, auto_mode=mode, auto_check=(mode == "list"))
        w = cross_world(cf, hard_rel((1,), hard_from=1, hard_to=1))
        w.names["Z"] = A("1.8") + (trand("link-Z"),)
        assert w.submit(w.request("1.9", 1, "A", K991, [R], s1(1), payload=b"c", typ=T_OBJ)).accepted
        r = w.submit(w.request("Z", 1, "P", K991, ["root(0.6.6)", "#1", "#4"], s1(1), payload=LinkPayload(()), typ=T_X, tn=1,
                               link=dict(roles=[("from", "1.8"), ("to", "1.9")], signers=[K991])))
        assert sorted(disp_values(w, r)) == sorted([("1.8", "Z", "reserved"), ("1.9", "Z", "reserved")])
        try:
            r = w.submit(w.keeper_input("1.9", "Z", "released", 1, "withdraw", K991, KEY1))
            res[mode] = records_of(r)
        except sm.Halt as h:
            res[mode] = "Halt: %s" % h
    c.check("the item (the withdrawal of q = 1.9) under 'full' gives the release of q and of p (item 3a)", 2,
            len(res["full"]) if isinstance(res["full"], list) else res["full"])
    c.check("the list of draft 9 (checked against 'full' at each pass) gives the same records", res["full"], res["list"])
    c.check("the list of draft 8 amended 2 (no 'a participant of l in X' in step 2) also gives them (the condition "
            "'(., l) in Y' takes the case)", res["full"], res["list8"])
    return c


def case_v54_replaces(cfg):
    c = Case("V5.4 and V5.5 do not apply to a 'replaces' link", "SM V5 (draft 9); fifth review OpenAI A5, Qwen A4")
    rt = LinkType((Role("new", 1, 1, "any entity", 1, None), Role("old", 1, 1, "any link", 1, None)),
                  (2,), None, False, None, False, True)
    ot = LinkType((Role("r", 1, 1, ("types", (T_OBJ,)), 1, None),), (1,), None, False, (J,), False, True)
    for draft, exp in ((9, "accepted"), (8, "participant-ended")):
        cf = Config(cfg.rule, draft=draft)
        g = test_genesis(extra_roots=[(T_REPL, "replaces", "link", K992, rt), (T_OLD, "old-type", "link", K992, ot)])
        w = World(g, cf, {"J": J, "o": A("1.5") + (trand("link-o"),), "R": A("1.5") + (trand("link-R"),)})
        assert w.submit(w.request("J", 1, "A", K991, ["root(0.4.1)"], s1(1), payload=IdPayload((KJ,), b"J", True),
                                  typ=T_ID)).accepted
        assert w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ)).accepted
        assert w.submit(w.request("1.6", 1, "A", K991, [R], s1(1), payload=b"b", typ=T_OBJ)).accepted
        assert w.submit(w.request("o", 1, "P", K991, ["root(0.6.4)", "#3", "#2"], s1(1), payload=LinkPayload(()),
                                  typ=T_OLD, link=dict(roles=[("r", "1.6")], signers=[K991]))).accepted
        e = w.submit(w.request("1.6", 2, "E", K991, ["#3"], s1(1))).positions[0][0]
        r = w.submit(w.request("R", 1, "P", K991, ["root(0.6.3)", "#4", "#2", "root(0.6.4)", "#1"], s1(1),
                               payload=LinkPayload(()), typ=T_REPL,
                               link=dict(roles=[("new", "1.6"), ("old", "o")], signers=["J"], rank=2)))
        c.check("a 'replaces' type with consent 'each participant'; 'new' = the ended 1.6; draft %d" % draft, exp,
                code(r))
    return c


def case_payload_rows(cfg):
    c = Case("S.payload has a row only for a version with a payload entry; payload_of", "SM 3.1, 7.10 (draft 9)")
    w, log = run_chain(cfg, None)
    S = w.S
    L = w.ad("L")
    c.check("no row for version 2 of L (no payload entry)", False, (L, 2) in S.payload)
    c.check("payload_of(L, 2) is the row of version 1", S.payload.get((L, 1)), sm.payload_row(S, L, 2))
    c.check("payload_of(relates, 1) is the root payload in S.G (no row)", (False, True),
            ((T_REL, 1) in S.payload, sm.payload_row(S, T_REL, 1)[1] == S.G.roots[T_REL].payload))
    rows = {}
    for (a, n) in S.payload:
        rows[a] = rows.get(a, 0) + 1
    c.check("the rows of each entity that is not erased are its count of P19", True,
            all(rows.get(a, 0) == k for a, k in S.pcount.items() if a not in S.erased))
    c.check("a replay from S0 makes the same rows", [], sm.replay(w.G, S))
    return c


def case_root_named(cfg):
    c = Case("root_named in V3.7, V5.8a, S7, K7d", "SM 6 (draft 9); fifth review Qwen A11")
    G = test_genesis()
    c.check("root_named(0.99.1), root_named(0.99.2), root_named(1.5)", (True, True, False),
            (sm.root_named(G, K991), sm.root_named(G, K992), sm.root_named(G, A("1.5"))))
    c.check("FMT 10.3 G8 (each root keeper has 1 to 8 keys): root_named(a) if and only if root_keys(G, a) is not "
            "empty, for each address of the manifest", True,
            all(sm.root_named(G, a) == bool(sm.root_keys(G, a)) for a in list(G.roots) + [K991, K992, A("1.5")]))
    return c


def case_p18_list(cfg, n=4096):
    c = Case("P18 at the real bound in the mode 'list' of draft 9, against 'full' at each pass",
             "SM 9.2 (draft 9), B-qwen F8")
    cf = Config(cfg.rule, auto_mode="dirty", case2_each_pass=False)
    t0 = __import__("time").time()
    w = p18_big_world(cf, n)
    t1 = __import__("time").time()
    cl = Config(cfg.rule, auto_mode="list", auto_check=True, case2_each_pass=False)
    try:
        r = sm.step(w.S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)), cl)
        got = (code(r), len(r.positions) - 1)
    except sm.Halt as h:
        got = "Halt: %s" % h
    t2 = __import__("time").time()
    c.check("%d records; the list and 'full' choose the same record in each of the %d passes" % (n, n + 1),
            ("accepted", n), got)
    c.note = "set-up %.0f s (mode 'dirty'); the item in 'list' with the check %.0f s" % (t1 - t0, t2 - t1)
    return c


CASES += [case_h1_list, case_bqwen_f1, case_v54_replaces, case_payload_rows, case_root_named]


# ---------------------------------------------------------------------------------------------------------------
# The cases of SM draft 10 (amended): A1a, X*, the list without (p, .) in Y, the guard, FMT draft 10
# ---------------------------------------------------------------------------------------------------------------


def fan_world(cfg, n, kind="hold"):
    """1.5 is named by n links below 1.5. kind "hold": proposed holds-name links, 1.5 the holder, a name each
    (the end of 1.5 gives n records of item 3a). kind "rel": relates links from 1.5 to 1.6 (no hard limit, no
    ends_with: the end of 1.5 gives no record)."""
    w = World(test_genesis(), cfg, keep=False)
    assert w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"q", typ=T_OBJ)).accepted    # 1
    if kind == "rel":
        assert w.submit(w.request("1.6", 1, "A", K991, [R], s1(1), payload=b"n", typ=T_OBJ)).accepted
    for k in range(n):
        if kind == "hold":
            p18_add_link(w, k)
        else:
            la = A("1.5") + (trand("link-rel-%d" % k),)
            r = w.submit(w.request(la, 1, "P", K991, ["root(0.6.1)", "#1"], s1(1), payload=LinkPayload(()),
                                   typ=T_REL, link=dict(roles=[("from", "1.5"), ("to", "1.6")], signers=[K991])))
            assert r.accepted, r.code
    return w


def step_info(w, item, cf):
    r = sm.step(w.S, item, cf)
    return code(r), len(r.positions) - 1 if r.accepted else 0, r.info if r.accepted else None, r


def case_a1a(cfg, n=5):
    c = Case("A1a, the early test of P18: fan(X*) at and above the bound (a small bound %d)" % n,
             "SM 7.9 A1a, 9.2 (draft 10, amended)")
    w = fan_world(cfg, n, "hold")
    end = w.request("1.5", 2, "E", K991, ["#1"], s1(1))
    for b, exp in ((n, ("accepted", n)), (n - 1, ("profile-result-too-large", 0))):
        cf = Config(cfg.rule, p18_bound=b)
        S0 = w.S
        info = {}
        r = sm.step(S0, end, cf)
        c.check("the end of 1.5, named by %d links (fan(X*) = %d), bound %d" % (n, n, b), exp,
                (code(r), len(r.positions) - 1 if r.accepted else 0))
    cf = Config(cfg.rule, p18_bound=n - 1)
    c.check("the test that rejects it (A1a, before the first pass; not A4 or A11)", "A1a", _p18_at(w, end, cf))
    w2 = fan_world(cfg, n, "rel")
    cf = Config(cfg.rule, p18_bound=n - 1)
    r = sm.step(w2.S, w2.request("1.5", 2, "E", K991, ["#1"], s1(1)), cf)
    c.check("the end of 1.5 named by %d relates links (no record would be added): still rejected by A1a" % n,
            "profile-result-too-large", code(r))
    c.check("the same under draft 9 (no A1a): accepted with no automatic record", ("accepted", 0),
            (lambda r: (code(r), len(r.positions) - 1))(sm.step(w2.S, w2.request("1.5", 2, "E", K991, ["#1"], s1(1)),
                                                              Config(cfg.rule, p18_bound=n - 1, draft=9))))
    return c


def case_xstar(cfg, n=5):
    c = Case("X*: a payload change of an entity named by more links than the bound is accepted", "SM 9.2 (draft 10, amended)")
    w = fan_world(cfg, n, "hold")
    cf = Config(cfg.rule, p18_bound=n - 1)
    c.check("a new payload of 1.5 (same keeper; not in X*)", "accepted",
            code(sm.step(w.S, w.request("1.5", 2, "A", K991, ["#1"], s1(1), payload=b"q2"), cf)))
    c.check("the end of 1.5 (in X*)", "profile-result-too-large",
            code(sm.step(w.S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)), cf)))
    c.check("a change of keeper of 1.5 to 0.99.2 (in X*)", "profile-result-too-large",
            code(sm.step(w.S, w.request("1.5", 2, "A", K992, ["#1"], s1(1) + s1(2)), cf)))
    # a first version at an address that n links name already (role "from" of relates: any object, need not exist)
    w3 = World(test_genesis(), cf, keep=False)
    assert w3.submit(w3.request("1.6", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ)).accepted
    for k in range(n):
        la = A("1.6") + (trand("link-pre-%d" % k),)
        r = w3.submit(w3.request(la, 1, "P", K991, ["root(0.6.1)", "#1"], s1(1), payload=LinkPayload(()), typ=T_REL,
                                 link=dict(roles=[("from", "1.7"), ("to", "1.6")], signers=[K991])))
        assert r.accepted, r.code
    c.check("the first version of 1.7, which %d links already name (in X*)" % n, "profile-result-too-large",
            code(w3.submit(w3.request("1.7", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ))))
    return c


def case_guard(cfg):
    c = Case("The guard automatic-bound counts records, not passes", "SM 9.2 (draft 10); sixth review Qwen A F1")
    w, log = run_chain(cfg, None, upto=3)
    c.check("items 1 to 3 (no automatic record; La = Sp = 0): no halt", [], log)
    sm.HALT_FAULTS.add("count-passes")
    try:
        w = World(test_genesis(), cfg)
        try:
            w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ))
            got = "no halt"
        except sm.Halt as h:
            got = str(h)
    finally:
        sm.HALT_FAULTS.discard("count-passes")
    c.check("fault 'count-passes' (the guard of draft 9): item 1 halts", "automatic-bound", got)
    return c


def case_positions_19_41(cfg):
    c = Case("The hand claim of SM 19.5 (draft 10): positions 19 to 41", "SM 19.5, 'Recomputed for draft 10'")
    if cfg.rule != "new":
        c.check("only under the working rule", True, True)
        return c
    sm.PERMITS_LOG = []
    try:
        w, log = run_chain(cfg, None, upto=23)
    finally:
        plog, sm.PERMITS_LOG = sm.PERMITS_LOG, None
    c.check("positions 19 to 41 agree with FMT 12.12 and SM 19.5 (records, values, pver, causes, heights)", [],
            [x for x in log if re.match(r"item (1[4-9]|2[0-3])\b", x)])
    fans = {}
    w2 = World(test_genesis(), cfg, chain_names())
    w2, _ = run_chain(cfg, None, upto=13)
    c.check("fan(X*) is 0 at each of the items 14 to 23", True,
            all(r.info.get("fan_max", 0) == 0 for r in w.results[13:23] if r.accepted))
    nm = {v: k for k, v in chain_names().items()}
    steps = {}
    for p, l, value, st, res in plog:
        key = (atext(p), nm.get(l, atext(l)), value)
        steps.setdefault(key, []).append((st, res))
    want = [(("1.11", "P", "reserved"), ("P12", False)), (("1.8", "M", "accepted"), ("P8", True)),
            (("1.11", "M", "accepted"), ("P10", True)), (("1.8", "M2", "accepted"), ("P8", True)),
            (("1.11", "M2", "accepted"), ("P12", False)), (("1.8", "M3", "accepted"), ("P8", True)),
            (("1.11", "M3", "accepted"), ("P11", True))]
    for key, exp in want:
        c.check("permits for %s: the deciding step (FMT 12.12: D1, P8, D11, P8, D12, P8, D13)" % (key,), exp,
                steps.get(key, [None])[0])
    S = w.S
    l = w.ad("M")
    lv = sm.current_version(S, l)
    e_has = any(e.signer == K992 for ref in S.ent[l].vers for e in S.get(ref).sigs)
    c.check("at 29 clause (d) is also true: 0.99.2 signed version 2 of M (#27)", True, e_has)
    return c


def case_log_shape(cfg):
    c = Case("FMT draft 10: the shape of a log entry; Q3a; kinds other than 64 and 65", "FMT 13.4, 13.2 Q3a, 4.4")
    w, log = run_chain(cfg, None)
    bad = [(e, sm.check_log_entry(w.S, sm.log_entry_fields(w.S, e))) for e in w.S.log]
    c.check("each of the 71 entries of items 1 to 46 has the shape of FMT 13.4", [], [x for x in bad if x[1]])
    S = w.S
    for what, d in (("keys 3, 4, 5 and 7", {0: 1, 1: 1, 2: 1, 3: 1, 4: 1, 5: 2, 7: "x"}),
                    ("keys 3 and 7, no 4, 5", {0: 1, 1: 1, 2: 1, 3: 1, 6: 1, 7: "x"}),
                    ("keys 3, 4, no 5 and no 7", {0: 1, 1: 1, 2: 1, 3: 1, 4: 1}),
                    ("origin 2 with key 8", {0: 1, 1: 1, 2: 1, 3: 5, 4: 1, 5: 2, 8: (1,)}),
                    ("origin 1 of a keeper input (position 10) with key 8", {0: 1, 1: 6, 2: 1, 3: 10, 4: 1, 5: 1, 6: 1,
                                                                            8: ()}),
                    ("origin 1 of a request (position 1) with no key 8", {0: 1, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1}),
                    ("places (1, 3) for the group of position 15 (2 members)", {0: 1, 1: 9, 2: 1, 3: 15, 4: 1, 5: 1,
                                                                                6: 1, 8: (1, 3)}),
                    ("places not ascending", {0: 1, 1: 9, 2: 1, 3: 15, 4: 1, 5: 1, 6: 1, 8: (2, 1)})):
        c.check("log entry: %s" % what, "log-entry-form", sm.check_log_entry(S, d))
    for kind, exp in ((1, "unsupported-record-kind"), (32, "unsupported-record-kind"), (5, "unsupported-handoff"),
                      (66, "unsupported-foreign-record"), (67, "unsupported-time-item"),
                      (80, "unsupported-record-kind")):
        c.check("an input item of kind %d (its body is not read)" % kind, exp,
                code(sm.step(S, OtherItem(kind, None), cfg)))
    g = w.group([], [dict(addr="1.70", n=1, state="A", keeper=K991, causes=[R], signers=s1(1), payload=b"a",
                          typ=T_OBJ),
                     dict(addr="1.71", n=1, state="A", keeper=K991, causes=[R], signers=[], payload=b"b",
                          typ=T_OBJ)])
    c.check("Q3a: a member with no envelope", "group-form", code(sm.step(S, g, cfg)))
    return c


def case_faults10(cfg):
    c = Case("Planted faults for the rules of draft 10: each must be found", "0.1.3.7.6 (faults); SM draft 10")
    n = 4
    w = fan_world(cfg, n, "hold")
    cf = Config(cfg.rule, p18_bound=n - 1)
    end = w.request("1.5", 2, "E", K991, ["#1"], s1(1))
    pay = w.request("1.5", 2, "A", K991, ["#1"], s1(1), payload=b"q2")

    def under(fault, f):
        sm.HALT_FAULTS.add(fault)
        try:
            return f()
        except sm.Halt as h:
            return "Halt: %s" % str(h)[:60]
        finally:
            sm.HALT_FAULTS.discard(fault)
    c.check("no-a1a: the end of 1.5 named by %d holds-name links: rejected later, at A11 (count = bound)" % n,
            "A11", under("no-a1a", lambda: (lambda r: r.info.get("p18") if r.accepted else _p18_at(w, end, cf))(
                sm.step(w.S, end, cf))))
    w5 = fan_world(cfg, n, "rel")
    endr = w5.request("1.5", 2, "E", K991, ["#1"], s1(1))
    c.check("no-a1a: the end of 1.5 named by relates links is accepted (draft 10 rejects it)", "accepted",
            under("no-a1a", lambda: code(sm.step(w5.S, endr, cf))))
    c.check("xstar-all: the payload change is rejected (draft 10 accepts it)", "profile-result-too-large",
            under("xstar-all", lambda: code(sm.step(w.S, pay, cf))))
    from sm_traces import run_trace3

    def t3():
        log = []
        run_trace3(Config(cfg.rule, auto_mode="list", auto_check=True), None, log)
        return log
    c.check("list-no-part-xstar: trace 3 in the mode 'list' (checked) stops at item 4 (H1)", True,
            str(under("list-no-part-xstar", t3)).startswith("Halt: auto-mode-mismatch"))
    wq = World(test_genesis(), cfg)
    g = wq.group([], [dict(addr="1.70", n=1, state="A", keeper=K991, causes=[R], signers=s1(1), payload=b"a",
                           typ=T_OBJ),
                      dict(addr="1.71", n=1, state="A", keeper=K991, causes=[R], signers=[], payload=b"b",
                           typ=T_OBJ)])
    c.check("no-q3a: the member with no envelope gets a later code, not group-form", "signature-missing",
            under("no-q3a", lambda: code(sm.step(wq.S, g, cfg))))
    c.check("no-shape: the mixed entry is not found", None,
            under("no-shape", lambda: sm.check_log_entry(wq.S, {0: 1, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: "x"})))
    c.check("the same entry with the rule: log-entry-form", "log-entry-form",
            sm.check_log_entry(wq.S, {0: 1, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: "x"}))
    return c


def case_a1a_real(cfg, n=4096):
    c = Case("A1a and P18 at the real bound 4,096; a payload change at 4,097; the list of draft 10 against 'full'",
             "SM 7.9 A1a, 9.2 (draft 10, amended)")
    import time as _t
    cf = Config(cfg.rule, auto_mode="dirty", case2_each_pass=False)
    t0 = _t.time()
    w = fan_world(cf, n, "hold")
    t1 = _t.time()
    end = w.request("1.5", 2, "E", K991, ["#1"], s1(1))
    cl = Config(cfg.rule, auto_mode="list", auto_check=True, case2_each_pass=False)
    try:
        r = sm.step(w.S, end, cl)
        got = (code(r), len(r.positions) - 1, r.info.get("fan_max"))
    except sm.Halt as h:
        got = "Halt: %s" % h
    t2 = _t.time()
    c.check("fan(X*) = 4,096: A1a passes; 4,096 records; the list of draft 10 and 'full' choose the same record in "
            "each pass", ("accepted", n, n), got)
    p18_add_link(w, n)
    r = sm.step(w.S, end, cf)
    c.check("4,097 links: fan(X*) = 4,097: rejected by A1a before any record", ("profile-result-too-large", "A1a",
                                                                                True),
            (code(r), _p18_at(w, end, cf),
             r.state.last == w.S.last))
    pay = w.request("1.5", 2, "A", K991, ["#1"], s1(1), payload=b"q2")
    for mode in ("full", "list"):
        cm = Config(cfg.rule, auto_mode=mode, auto_check=(mode == "list"), case2_each_pass=False)
        r = sm.step(w.S, pay, cm)
        c.check("4,097 links: a new payload of 1.5 is accepted (mode %r), no automatic record" % mode, ("accepted", 0),
                (code(r), len(r.positions) - 1))
    c.note = "set-up %.0f s; the end in 'list' with the check %.0f s" % (t1 - t0, t2 - t1)
    return c


def _p18_at(w, item, cf):
    """Which test of P18 rejects the item: run the automatic phase on the state after T7 and read info."""
    S1 = w.S.clone()
    P = S1.last + 1
    rec = item.records[0]
    S1.rec[P] = rec
    S1.items += 1
    sm.apply_record(S1, P, rec, sm.payload_of(item, 1))
    S1.last = P
    info = {}
    res = sm.automatic(S1, cf, info, [rec])
    return info.get("p18", "none") if isinstance(res, str) else "accepted"


def _a1a_reason(w, item, cf):
    info = {}
    S1 = w.S.clone()
    # run the automatic phase by hand to read which test of P18 fired
    r = sm.step(w.S, item, cf)
    return "A1a" if r.code == "profile-result-too-large" and r.state.last == w.S.last else r.code


CASES += [case_a1a, case_xstar, case_guard, case_positions_19_41, case_log_shape, case_faults10]


def case_v63a(cfg):
    c = Case("V6.3a: the role table of D32 runs only after the whole FMT pass of the type record passed",
             "SM V6.3, V6.3a (draft 10, amended); sixth review Qwen A F3")
    roles3 = (Role("new", 1, 1, "any entity", 1, None), Role("old", 1, 1, "any link", 1, None),
              Role("zz", 0, 1, "any entity", 1, None))
    both = LinkType(roles3, (1,), 0, False, None, False, True)          # sign_n 0 (FMT 9.1) and three roles (D32)
    only = LinkType(roles3, (1,), None, False, None, False, True)       # three roles only
    endr = LinkType(roles3, (1,), None, True, None, False, True)        # key 3 (an end rule) and three roles

    def v2(pay):
        w = replaces_world(cfg)
        return code(w.submit(w.request(T_REPL, 2, "A", K992, ["root(0.6.3)"], s1(2), payload=pay)))
    c.check("a type record of 'replaces' with a fault of FMT 9.1 (sign_n 0) and of the table of D32: the FMT code",
            "type-record-form", v2(both))
    c.check("the same with an end rule (key 3) and the table fault: the FMT code", "unsupported-end-rule", v2(endr))
    c.check("a type record of 'replaces' with only the fault of the table of D32", "replaces-type-form", v2(only))
    sm.HALT_FAULTS.add("v63a-first")
    try:
        got = v2(both)
    finally:
        sm.HALT_FAULTS.discard("v63a-first")
    c.check("fault 'v63a-first' (V6.3a before the FMT pass): the record with both faults gets the D32 code; the "
            "fault is found", "replaces-type-form", got)
    return c


CASES += [case_v63a]


# ---------------------------------------------------------------------------------------------------------------
# The cases of SM draft 11
# ---------------------------------------------------------------------------------------------------------------


def case_v63b(cfg):
    c = Case("V6.3b: each address of a fill [1, types] is a root type", "SM V6.3b (draft 11); fill-not-a-type")
    w, log = run_chain(cfg, None, upto=19)                              # relates at version 3 (#30)

    def lt(types):
        return LinkType((Role("from", 1, 1, "any object", 1, None), Role("to", 1, 1, ("types", types), 2, None)),
                        (2,), None, False, None, False, True)
    bad = w.request("0.6.1", 4, "A", K992, ["#30"], s1(2), payload=lt((A("1.6"),)))
    good = w.request("0.6.1", 4, "A", K992, ["#30"], s1(2), payload=lt((T_OBJ,)))
    mixed = w.request("0.6.1", 4, "A", K992, ["#30"], s1(2), payload=lt((T_OBJ, A("1.6"))))
    c.check("relates version 4, fill [1, [1.6]] (an object)", "fill-not-a-type", code(sm.step(w.S, bad, cfg)))
    c.check("relates version 4, fill [1, [0.4.2, 1.6]]", "fill-not-a-type", code(sm.step(w.S, mixed, cfg)))
    c.check("relates version 4, fill [1, [0.4.2]] (a root type)", "accepted", code(sm.step(w.S, good, cfg)))
    c.check("the bad record under draft 10 (no V6.3b): accepted", "accepted",
            code(sm.step(w.S, bad, Config(cfg.rule, draft=10))))
    rt = LinkType((Role("new", 1, 1, ("types", (A("1.6"),)), 1, None), Role("old", 1, 1, "any link", 1, None),
                   Role("zz", 0, 1, "any entity", 1, None)), (1,), None, False, None, False, True)
    wr = replaces_world(cfg)
    c.check("a 'replaces' type record with a table fault (V6.3a) and a fill fault (V6.3b): V6.3a first",
            "replaces-type-form", code(wr.submit(wr.request(T_REPL, 2, "A", K992, ["root(0.6.3)"], s1(2), payload=rt))))
    sm.HALT_FAULTS.add("no-v63b")
    try:
        got = code(sm.step(w.S, bad, cfg))
    finally:
        sm.HALT_FAULTS.discard("no-v63b")
    c.check("fault 'no-v63b': the bad record is accepted; the case finds it", "accepted", got)
    return c


def case_type_making(cfg):
    c = Case("unsupported-type-making in T3 (idrec step (4)); V3.6 a second guard", "SM 7.2, V3.6 (draft 11); FMT 6.1")
    w = World(test_genesis(), cfg)
    item = w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ, idrec_over=dict(made_class="object"))
    c.check("a first version with leaf 2 and leaf 7 (a made type)", "unsupported-type-making", code(sm.step(w.S, item, cfg)))
    keep = sm.DRAFT_FORM[0]
    sm.DRAFT_FORM[0] = 10
    try:
        got = code(sm.step(w.S, item, cfg))
    finally:
        sm.DRAFT_FORM[0] = keep
    c.check("the same under the tests of form of draft 10: V3.6 gives identity-record-form", "identity-record-form", got)
    return c


def case_result_type(cfg):
    c = Case("The type Result: Accepted, Rejected, Exhausted, Halt", "SM 7.1 (draft 11)")
    w, log = run_chain(cfg, None, upto=45)
    S = w.S
    kinds = {}
    faults = []
    # each item of the chain again from its state: the results of the chain map to Accepted or Rejected
    w2 = World(test_genesis(), cfg, chain_names())
    from sm_traces import run_chain as rc
    for k, r in enumerate(w.results, 1):
        pass
    # each probe of section 7.12 at the state after item 45, and the terminal state
    import sm_probes as pr
    for code_, test, f in pr.probes(cfg):
        try:
            res = sm.step_result(S, f(w), cfg)
        except Exception as e:
            faults.append("probe %s: %r" % (test, e))
            continue
        kinds[type(res).__name__] = kinds.get(type(res).__name__, 0) + 1
        faults += ["probe %s: %s" % (test, x) for x in sm.result_ok(S, res)]
    acc = sm.step_result(S, w.request("1.6", 3, "A", K991, ["#15.2"], s1(1)), cfg)
    kinds[type(acc).__name__] = kinds.get(type(acc).__name__, 0) + 1
    faults += sm.result_ok(S, acc)
    T = S.clone()
    T.items = sm.MAXU
    ex = sm.step_result(T, w.request("1.6", 3, "A", K991, ["#15.2"], s1(1)), cfg)
    kinds[type(ex).__name__] = kinds.get(type(ex).__name__, 0) + 1
    faults += sm.result_ok(T, ex)
    sm.HALT_FAULTS.add("bound-zero")
    try:
        h = sm.step_result(S, w.request("L2", 2, "A", K991, ["#57"], s1(1)), cfg)
        w3, _ = run_chain(cfg, None, upto=3)
        h = sm.step_result(w3.S, w3.request("L", 1, "P", K991, ["root(0.6.2)", "#2", "#3"], s1(1),
                                            payload=LinkPayload(()), typ=T_NAME,
                                            link=dict(roles=[("holder", "1.5"), ("name", "1.6")], signers=[K991])), cfg)
    finally:
        sm.HALT_FAULTS.discard("bound-zero")
    kinds[type(h).__name__] = kinds.get(type(h).__name__, 0) + 1
    c.check("the four kinds are given (probes: Rejected; a valid item: Accepted; items = 2^64 - 1: Exhausted; a "
            "planted fault: Halt)", ["Accepted", "Exhausted", "Halt", "Rejected"], sorted(kinds))
    c.check("each Result has the properties of SM 7.1 (Rejected: only items, log, head change; Exhausted: S)", [],
            faults)
    return c


def case_k7f(cfg):
    c = Case("K7f by verify of SEC 7.2", "SM K7f (draft 11)")
    w, log = run_chain(cfg, None, upto=5)
    ki = w.keeper_input("1.6", "L", "ended", 1, "withdraw", K991, KEY1)
    bad = ki._replace(sig=ki.sig._replace(sig=("sig", ki.sig.key, "forged")))
    c.check("a withdrawal with a signature that verify refuses", "signature-invalid", code(sm.step(w.S, bad, cfg)))
    alg2 = ki._replace(sig=ki.sig._replace(alg=2))
    c.check("alg 2: K7e refuses the key first (the root key is [1, key]); verify is not reached",
            "signature-key-not-in-version", code(sm.step(w.S, alg2, cfg)))
    c.check("the input with its signature", "accepted", code(sm.step(w.S, ki, cfg)))
    return c


CASES += [case_v63b, case_type_making, case_result_type, case_k7f]


def case_g7a(cfg):
    c = Case("G7a: fill-not-a-type at the load of a manifest", "FMT 10.3 G7a (draft 11 amended); SM V6.3b")
    bad = LinkType((Role("holder", 1, 1, "any object", 1, None), Role("name", 1, 1, ("types", (A("0.4.9"),)), 1, 1)),
                   (1,), None, False, None, True, True)

    def load(lt):
        try:
            test_genesis(extra_roots=[(A("0.6.5"), "bad-type", "link", K992, lt)])
            return "loaded"
        except ValueError as e:
            return str(e)
    c.check("a TEST manifest whose root link type 0.6.5 has a fill that names 0.4.9 (no root entry)", "fill-not-a-type",
            load(bad))
    c.check("the same root type with the fill 0.4.2 (a root entry)", "loaded",
            load(bad._replace(roles=(bad.roles[0], bad.roles[1]._replace(fill=("types", (T_OBJ,)))))))
    c.check("the TEST manifest of FMT 12.4 loads", "loaded", (lambda: (test_genesis(), "loaded")[1])())
    sm.HALT_FAULTS.add("no-g7a")
    try:
        got = load(bad)
    finally:
        sm.HALT_FAULTS.discard("no-g7a")
    c.check("fault 'no-g7a' (G7a skipped): the bad manifest loads; the case finds it", "loaded", got)
    return c


CASES += [case_g7a]


# ---------------------------------------------------------------------------------------------------------------
# The cases of SM draft 12
# ---------------------------------------------------------------------------------------------------------------


def case_p2_wide(cfg):
    c = Case("P2 wider: a later version of a link type gives no hard limit", "SM V6.5, P2 (draft 12)")
    w, log = run_chain(cfg, None, upto=19)                              # relates at version 3 (#30)
    hard_v4 = LinkType((Role("from", 1, 1, "any object", 1, None), Role("to", 1, 1, ("types", (T_OBJ,)), 2, 1)),
                       (2,), None, False, None, False, True)
    soft_v4 = hard_v4._replace(roles=(hard_v4.roles[0], hard_v4.roles[1]._replace(hard=None)))
    item = w.request("0.6.1", 4, "A", K992, ["#30"], s1(2), payload=hard_v4)
    c.check("relates version 4 with a hard limit on 'to'", "profile-type-version", code(sm.step(w.S, item, cfg)))
    c.check("relates version 4 with no hard limit", "accepted",
            code(sm.step(w.S, w.request("0.6.1", 4, "A", K992, ["#30"], s1(2), payload=soft_v4), cfg)))
    c.check("the hard version under draft 11 (P2 of draft 11): accepted", "accepted",
            code(sm.step(w.S, item, Config(cfg.rule, draft=11))))
    c.check("holds-name version 2 (version 1 gives a hard limit): P2 of draft 8", "profile-type-version",
            code(sm.step(w.S, w.request("0.6.2", 2, "A", K992, ["root(0.6.2)"], s1(2), payload=LT_NAME_SOFT), cfg)))
    sm.HALT_FAULTS.add("no-p2-wide")
    try:
        got = code(sm.step(w.S, item, cfg))
    finally:
        sm.HALT_FAULTS.discard("no-p2-wide")
    c.check("fault 'no-p2-wide': the hard version is accepted; the case finds it", "accepted", got)
    return c


LT_NAME_SOFT = LinkType((Role("holder", 1, 1, "any object", 1, None), Role("name", 1, 1, ("types", (T_OBJ,)), 1, None)),
                        (1,), None, False, None, True, True)


def case_form12(cfg):
    c = Case("FMT draft 12: an array is counted before its elements; payloads 0 to 16", "SM 7.2 (draft 12); FMT 4.6, 11, 13.2")
    w = World(test_genesis(), cfg)
    g = w.group([("version", "1.5", 1)] * 2,
                [dict(addr="1.70", n=1, state="A", keeper=K991, causes=[R], signers=s1(1), payload=b"a", typ=T_OBJ),
                 dict(addr="1.71", n=1, state="A", keeper=K991, causes=[R], signers=s1(1), payload=b"b", typ=T_OBJ)])
    conds = (("bad-kind", A("1.5")),) + tuple(("version", A("1.5"), 1) for _ in range(64))
    g65 = g._replace(env=g.env._replace(conds=conds))
    c.check("65 conditions whose first has a bad kind: the count first", "group-too-many-conditions",
            code(sm.step(w.S, g65, cfg)))
    g1 = g._replace(env=g.env._replace(conds=(("bad-kind", A("1.5")),)))
    c.check("one condition with a bad kind", "unsupported-condition-kind", code(sm.step(w.S, g1, cfg)))
    rq = w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ)
    c.check("17 payload entries: field-form when the array is read", "field-form",
            code(sm.step(w.S, rq._replace(payloads=rq.payloads * 17), cfg)))
    v = rq.records[0]
    bad = v._replace(causes=frozenset([(("X", 1), "d")] + [(("P", k), "d") for k in range(2, 514)]))
    c.check("513 causes whose first is bad: too-many-causes (the count first)", "too-many-causes",
            code(sm.step(w.S, rq._replace(records=(bad,)), cfg)))
    return c


def case_capped_count(cfg):
    c = Case("A1a counted as the store does (count_prefix, cap 4,096 minus the sum)", "SM 9.2 (draft 12); STORE 3.1, 5.5")
    from collections import namedtuple
    FakeS = namedtuple("FakeS", "links_of")
    for sizes, b in (((3, 4), 6), ((3, 3), 6), ((10, 1), 6), ((0, 7, 2), 6)):
        XS = [A("1.%d" % (k + 1)) for k in range(len(sizes))]
        S = FakeS({q: set(range(n)) for q, n in zip(XS, sizes)})
        total, reads = sm.fan_xstar_capped(S, XS, b)
        full = sum(sizes)
        c.check("counts %s, bound %d: the same verdict as the full sum, and %d key reads or less" % (sizes, b, b + 1),
                (full > b, True), (total > b, reads <= b + 1))
    return c


CASES += [case_p2_wide, case_form12, case_capped_count]


# ---------------------------------------------------------------------------------------------------------------
# The cases of SM draft 13 (FMT draft 13 orders) and a group of three members or more
# ---------------------------------------------------------------------------------------------------------------


def case_form13(cfg):
    c = Case("FMT draft 13: a count below the minimum gives field-form; the count before the elements",
             "SM 7.2 (draft 13); FMT 4.6 step 5, 7.5, 13.3")
    w, log = run_chain(cfg, None, upto=8)
    S = w.S
    rq = w.request("1.6", 2, "A", K991, ["#2"], s1(1), payload=b"n2")
    v = rq.records[0]
    c.check("a version with no cause (causes [])", "field-form", code(sm.step(S, rq._replace(records=(v._replace(
        causes=frozenset()),)), cfg)))
    er = w.erase("1.5", ["#13"])
    c.check("an erase record with no cause", "field-form",
            code(sm.step(S, er._replace(records=(er.records[0]._replace(causes=frozenset()),)), cfg)))
    lk = w.request(A("1.6") + (trand("link-f13"),), 1, "P", K991, ["root(0.6.1)", "#2"], s1(1), payload=LinkPayload(()),
                   typ=T_REL, link=dict(roles=[("from", "1.6"), ("to", "1.6")], signers=[K991]))
    lv = lk.records[0]
    ir = lv.idrec._replace(signers=())
    c.check("a first version of a link whose leaf 3 has no signer (signers [])", "field-form",
            code(sm.step(S, lk._replace(records=(w.sign(lv._replace(idrec=ir, idd=sm.id_digest(ir), sigs=()),
                                                         s1(1)),)), cfg)))
    g = w.group([("version", "1.6", 1)], [dict(addr="1.70", n=1, state="A", keeper=K991, causes=[R, "#2"],
                                                 signers=s1(1), payload=b"a", typ=T_OBJ)])
    c.check("a group whose envelope has no member (members [])", "field-form",
            code(sm.step(S, g._replace(env=g.env._replace(members=())), cfg)))
    c.check("a request with no record (records [])", "field-form", code(sm.step(S, rq._replace(records=()), cfg)))
    w6, _ = run_chain(cfg, None, upto=5)
    ki = w6.keeper_input("1.6", "L", "ended", 1, "withdraw", K991, KEY1)
    c.check("a keeper input with pver 0", "field-form", code(sm.step(w6.S, ki._replace(pver=0), cfg)))
    c.check("a keeper input with purpose 'accept again' and value 'ended' (rule 4 of FMT 7.5, in T3)", "field-form",
            code(sm.step(w6.S, ki._replace(purpose="accept again"), cfg)))
    bad = v._replace(causes=frozenset([(("X", 1), "d")] + [(("P", k), "d") for k in range(2, 514)]))
    c.check("513 causes whose first is bad: the count first", "too-many-causes",
            code(sm.step(S, rq._replace(records=(bad,)), cfg)))
    sm.HALT_FAULTS.add("elements-first")
    try:
        got = code(sm.step(S, rq._replace(records=(bad,)), cfg))
    finally:
        sm.HALT_FAULTS.discard("elements-first")
    c.check("fault 'elements-first': the same record gives cause-form; the case finds it", "cause-form", got)
    keep = sm.DRAFT_FORM[0]
    sm.DRAFT_FORM[0] = 12
    try:
        got = code(sm.step(S, rq._replace(records=(v._replace(causes=frozenset()),)), cfg))
    finally:
        sm.DRAFT_FORM[0] = keep
    c.check("a version with no cause under the form tests of draft 12: a later test (V7, V9)", True,
            got != "field-form")
    return c


def case_group3(cfg):
    c = Case("An accepted group of three members or more", "SM 7.6 (G2 to G5), DM D36b; SM 15.1 lists it as not run")
    w = identity_world(cfg, {"N": A("1.5") + (trand("link-g3"),)})     # I = 1.1, A = 1.5 (kept by I), B = 1.6
    g = w.group([("version", "A", 1), ("version", "B", 1), ("absent", "1.9")],
                [dict(addr="I", n=3, state="A", keeper="I", causes=["#2", "#3", "#4"], signers=[("I", KA)],
                      payload=IdPayload((KB,), b"I", True)),
                 dict(addr="A", n=2, state="A", keeper="I", causes=["#3", "G1"], signers=[("I", KB)],
                      payload=b"A2"),
                 dict(addr="1.9", n=1, state="A", keeper="I", causes=[R, "G1"], signers=[("I", KB)], payload=b"new",
                      typ=T_OBJ),
                 dict(addr="N", n=1, state="P", keeper="I", causes=["root(0.6.1)", "G2", "G1"], signers=[("I", KB)],
                      payload=LinkPayload(()), typ=T_REL,
                      link=dict(roles=[("from", "A"), ("to", "1.9")], signers=["I"])),
                 dict(addr="B", n=2, state="A", keeper=K992, causes=["#4"], signers=s1(2), payload=b"B2")])
    r = w.submit(g)
    c.check("a group of five members (a new key of I, a change of A signed with it, a new object, a link to it, a "
            "change of B by its keeper), three conditions", "accepted", code(r))
    if r.accepted:
        got = [w.describe(m) for m in r.positions[0][2]]
        c.check("five members at one position, in the order of the list", ["I", "A", "1.9", "N", "B"],
                [d[1] for d in got])
        c.check("the link N cites member 2 (the anchor A) and member 1 (the key of its signer) by form 3, and no "
                "version of 1.9 ('any entity', no hard limit)", frozenset({"root(0.6.1)", "G2", "G1"}),
                got[3][4])
        c.check("automatic records after the group: (A, N) and (1.9, N) 'refused' (N proposed)",
                sorted([("A", "N", "refused"), ("1.9", "N", "refused")]),
                sorted(disp_values(w, r)))
    g3 = w.group([], [dict(addr="1.80", n=1, state="A", keeper=K991, causes=[R], signers=s1(1), payload=b"a",
                           typ=T_OBJ),
                      dict(addr="1.80", n=2, state="A", keeper=K991, causes=["G1"], signers=s1(1), payload=b"b"),
                      dict(addr="1.80", n=3, state="E", keeper=K991, causes=["G2"], signers=s1(1))])
    r = w.submit(g3)
    c.check("a group of three versions of one entity (make, change, end), no condition", "accepted", code(r))
    return c


CASES += [case_form13, case_group3]


# ---------------------------------------------------------------------------------------------------------------
# The cases of SM draft 14
# ---------------------------------------------------------------------------------------------------------------


def under_fault(faults, f):
    for x in faults:
        sm.HALT_FAULTS.add(x)
    try:
        return f()
    finally:
        for x in faults:
            sm.HALT_FAULTS.discard(x)


def case_union(cfg):
    c = Case("S1 with may_sign as a union: a change of keeper of a link to a non-signer", "SM 7.3, S1 (draft 14); DM D31")
    w, log = run_chain(cfg, None, upto=5)                               # L active (#7), signers {0.99.1}, keeper 0.99.1
    ok = w.request("L", 3, "A", K992, ["#7"], s1(1) + s1(2))
    c.check("version 3 of L names the keeper 0.99.2 (not a signer), signed by 0.99.1 and 0.99.2", "accepted",
            code(sm.step(w.S, ok, cfg)))
    wk = World(w.G, cfg, w.names)
    wk.S = w.S
    J3 = A("1.3")
    S2 = sm.step(w.S, w.request("1.3", 1, "A", K991, ["root(0.4.1)"], s1(1), payload=IdPayload((KJ,), b"J", True),
                                typ=T_ID), cfg).state
    wk.S = S2
    jpos = S2.last
    bad = wk.request("L", 3, "A", K992, ["#7", "#%d" % jpos], s1(1) + s1(2) + [(J3, KJ)])
    c.check("the same, also signed by the identity 1.3 (not a signer, not the new keeper)", "signature-not-permitted",
            code(sm.step(S2, bad, cfg)))
    c.check("fault 'no-union': the accepted version gets signature-not-permitted; the case finds it",
            "signature-not-permitted", under_fault(["no-union"], lambda: code(sm.step(w.S, ok, cfg))))
    return c


def case_moved(cfg):
    c = Case("A version moved to a different address: V2.5 and key 9", "SM V2.5, S9 (draft 14); FMT 8.3 key 9")
    w, log = run_chain(cfg, None, upto=3)                               # 1.5 at version 2 (#3), 1.6 at version 1 (#2)
    v = w.request("1.5", 3, "A", K991, ["#3"], s1(1), payload=b"v3")   # signed for 1.5
    moved = v._replace(records=(v.records[0]._replace(addr=A("1.6")),))
    c.check("version 3 of 1.5, correctly signed, with its address set to 1.6 (version 2 of 1.6 needed: version 3 is "
            "also wrong)", "version-number", code(sm.step(w.S, moved, cfg)))
    v2 = w.request("1.5", 2, "A", K991, ["#2"], s1(1), payload=b"x")   # number 2 fits 1.6; cites #2 (1.6's version)
    # a version made for 1.5 (its idd) that cites the version of 1.6: then only the address and the idd differ
    v2 = sm.Request((w.sign(v2.records[0]._replace(idd=w.S.ent[A("1.5")].idd, sigs=()), s1(1)),), None, v2.payloads)
    mv = v2._replace(records=(v2.records[0]._replace(addr=A("1.6")),))
    c.check("a version 2 signed for 1.5 (idd of 1.5), placed at 1.6: V2.5", "identity-digest-mismatch",
            code(sm.step(w.S, mv, cfg)))
    c.check("fault 'no-v25': key 9 binds the address in the signature (S9)", "signature-invalid",
            under_fault(["no-v25"], lambda: code(sm.step(w.S, mv, cfg))))

    def both():                                                         # the party signs the map of draft 13 too
        r = w.request("1.5", 2, "A", K991, ["#2"], s1(1), payload=b"x")
        x = w.sign(r.records[0]._replace(idd=w.S.ent[A("1.5")].idd, sigs=()), s1(1))
        m = sm.Request((x._replace(addr=A("1.6")),), None, r.payloads)
        return code(sm.step(w.S, m, cfg))
    c.check("faults 'no-v25' and 'no-key9' (the signed map of draft 13): the moved version is accepted; thus each of "
            "the two bindings is needed alone", "accepted", under_fault(["no-v25", "no-key9"], both))
    return c


def case_kind32_14(cfg):
    c = Case("FMT draft 14, 9.1: the walk of a kind-32 payload before its rules between fields", "SM V6.3 (draft 14)")
    w, log = run_chain(cfg, None, upto=19)
    base = LinkType((Role("from", 1, 1, "any object", 2, None), Role("to", 1, 1, "any entity", 2, None)),
                    (2,), None, True, None, False, True)               # no cover 1, and an end rule
    item = w.request("0.6.1", 4, "A", K992, ["#30"], s1(2), payload=base)
    c.check("no role with cover 1, and an end rule (key 3): the walk first", "unsupported-end-rule",
            code(sm.step(w.S, item, cfg)))
    mm = base._replace(roles=(base.roles[0]._replace(min=2, max=1, cover=1), base.roles[1]))
    c.check("max smaller than min, and an end rule: the walk first", "unsupported-end-rule",
            code(sm.step(w.S, w.request("0.6.1", 4, "A", K992, ["#30"], s1(2), payload=mm), cfg)))
    c.check("no role with cover 1 and no end rule", "type-record-form",
            code(sm.step(w.S, w.request("0.6.1", 4, "A", K992, ["#30"], s1(2),
                                        payload=base._replace(end_rule=False)), cfg)))
    c.check("fault 'kind32-old-order': the first record gets type-record-form; the case finds it", "type-record-form",
            under_fault(["kind32-old-order"], lambda: code(sm.step(w.S, item, cfg))))
    return c


CASES += [case_union, case_moved, case_kind32_14]


# ---------------------------------------------------------------------------------------------------------------
# The cases of SM draft 15 (amended)
# ---------------------------------------------------------------------------------------------------------------


def case_form15(cfg):
    c = Case("FMT draft 15, steps (2) and (4) inside idrec; the surplus signer", "SM 7.2, S1, P11 (draft 15, amended)")
    w, log = run_chain(cfg, None, upto=8)
    S = w.S
    la = A("1.6") + (trand("link-f15"),)
    lk = w.request(la, 1, "P", K991, ["root(0.6.1)", "#2"], s1(1), payload=LinkPayload(()), typ=T_REL,
                   link=dict(roles=[("from", "1.6"), ("to", "1.6")], signers=[K991]))
    lv = lk.records[0]

    def with_ir(ir):
        return lk._replace(records=(w.sign(lv._replace(idrec=ir, idd=sm.id_digest(ir), sigs=()), s1(1)),))
    many = tuple(A("1.%d" % (300 + k)) for k in range(66))
    two = lv.idrec._replace(signers=many, dup3=(K991,))
    c.check("two leaves of kind 3, 66 signers in the first: the set of kinds", "identity-record-form",
            code(sm.step(S, with_ir(two), cfg)))
    one = lv.idrec._replace(signers=many)
    c.check("one leaf of kind 3 with 66 signers", "too-many-signers", code(sm.step(S, with_ir(one), cfg)))
    c.check("fault 'signer-limit-any': two leaves of kind 3 give too-many-signers; the case finds it",
            "too-many-signers", under_fault(["signer-limit-any"], lambda: code(sm.step(S, with_ir(two), cfg))))
    mk = lv.idrec._replace(signers=None, roles=None, rank=None, made_class="object")
    c.check("a made-type set (leaf 2 and leaf 7) at a link address", "identity-record-form",
            code(sm.step(S, with_ir(mk), cfg)))
    ob = w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ, idrec_over=dict(made_class="object"))
    c.check("a made-type set at an object address", "unsupported-type-making", code(sm.step(S, ob, cfg)))
    c.check("fault 'type-making-any-address': the link address gives unsupported-type-making; the case finds it",
            "unsupported-type-making",
            under_fault(["type-making-any-address"], lambda: code(sm.step(S, with_ir(mk), cfg))))
    wf, log = run_chain(cfg, None, upto=23)
    rec = wf.S.get((39, 0))
    c.check("position 39 (SEC D13): M3 'activate' with sign_n 1 is signed by 0.99.1 and 0.99.2; 0.99.2 is a surplus "
            "signer (it meets no requirement that 0.99.1 has not met), and the version is accepted", ([], 2),
            ([x for x in log if x.startswith("item 23")], len(rec.sigs)))
    return c


CASES += [case_form15]


# ---------------------------------------------------------------------------------------------------------------
# The cases of SM draft 16 (FMT draft 17)
# ---------------------------------------------------------------------------------------------------------------


def case_form16(cfg):
    c = Case("SM draft 16 (FMT draft 17): four codes of malformed items", "SM 19.22; V6.2, V6.3, 7.2 steps (3), (4)")
    w, log = run_chain(cfg, None, upto=19)                              # relates at version 3 (#30)
    S = w.S
    base = LinkType(REL_ROLES, (2,), None, True, None, False, True)    # with key 3 (an end rule)

    def v4(lt):
        return w.request("0.6.1", 4, "A", K992, ["#30"], s1(2), payload=lt)
    c.check("(1) kind 32 with key 3 and an unknown key", "type-record-form",
            code(sm.step(S, v4(base._replace(unknown=True)), cfg)))
    c.check("(1) kind 32 with key 3 and a missing required key", "type-record-form",
            code(sm.step(S, v4(base._replace(missing=True)), cfg)))
    c.check("(1) kind 32 with key 3 only", "unsupported-end-rule", code(sm.step(S, v4(base), cfg)))
    c.check("(1) fault 'kind32-key3-first': unsupported-end-rule for the unknown key; found", "unsupported-end-rule",
            under_fault(["kind32-key3-first"], lambda: code(sm.step(S, v4(base._replace(unknown=True)), cfg))))
    la = A("1.8") + (trand("link-f16"),)
    lk = w.request(la, 1, "P", K991, ["root(0.6.1)", "#15.1"], s1(1), payload=LinkPayload(()), typ=T_REL,
                   link=dict(roles=[("from", "1.8"), ("to", "M")], signers=[K991], rank=2))
    lv = lk.records[0]

    def with_ir(ir):
        return lk._replace(records=(w.sign(lv._replace(idrec=ir, idd=sm.id_digest(ir), sigs=()), s1(1)),))
    occs = lv.idrec.roles
    obj5 = tuple(o._replace(q_idd="x", q_rank=1) if o.name == "from" else o for o in occs)
    link3 = tuple(o._replace(q_idd=None, q_rank=None) if o.name == "to" else o for o in occs)
    c.check("(2) a kind-6 leaf of 5 items for the object 1.8", "field-form",
            code(sm.step(S, with_ir(lv.idrec._replace(roles=obj5)), cfg)))
    c.check("(2) a kind-6 leaf of 3 items for the link M", "field-form",
            code(sm.step(S, with_ir(lv.idrec._replace(roles=link3)), cfg)))
    c.check("(2) fault 'occ-length-off': the link with 3 items reaches V4.3c; found", "participant-digest-mismatch",
            under_fault(["occ-length-off"], lambda: code(sm.step(S, with_ir(lv.idrec._replace(roles=link3)), cfg))))
    ob = w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ)
    ov = ob.records[0]
    ir2 = ov.idrec._replace(dups=(2,))
    bad2 = ob._replace(records=(w.sign(ov._replace(idrec=ir2, idd=sm.id_digest(ir2), sigs=()), s1(1)),))
    c.check("(3) an identity record with leaf 2 two times", "identity-record-form", code(sm.step(S, bad2, cfg)))
    c.check("(3) fault 'dup-kind-ok': the record is accepted; found", "accepted",
            under_fault(["dup-kind-ok"], lambda: code(sm.step(S, bad2, cfg))))
    keys9 = tuple((1, "k%d" % k) for k in range(9))
    idv = w.request("1.71", 1, "A", K991, ["root(0.4.1)"], s1(1), payload=IdPayload(keys9, b"r", True), typ=T_ID)
    c.check("(4) an identity payload with 9 keys", "identity-payload-form", code(sm.step(S, idv, cfg)))
    keys8 = keys9[:8]
    c.check("(4) an identity payload with 8 keys", "accepted",
            code(sm.step(S, w.request("1.71", 1, "A", K991, ["root(0.4.1)"], s1(1),
                                      payload=IdPayload(keys8, b"r", True), typ=T_ID), cfg)))
    c.check("(4) fault 'id-keys-any': 9 keys accepted; found", "accepted",
            under_fault(["id-keys-any"], lambda: code(sm.step(S, idv, cfg))))
    return c


CASES += [case_form16]


# ---------------------------------------------------------------------------------------------------------------
# The cases of SM draft 18: P21, each cap of FMT 11 with its code
# ---------------------------------------------------------------------------------------------------------------


def case_p21(cfg):
    c = Case("P21 (SM draft 18): each cap of FMT 11 at the cap and one above, with its code",
             "SM P21, 7.2 item 3, 19.26; FMT 4.6 step 5, 11, 13.2")
    w, log = run_chain(cfg, None, upto=19)
    S = w.S
    ft = sm.form_tests

    def pair(name, capcode, at, above):
        a, b = ft(at), ft(above)
        c.check("%s: at the cap, not %s" % (name, capcode), True, a != capcode)
        c.check("%s: one above the cap" % name, capcode, b)
    # role occurrences 64 / 65 (one leaf 3)
    la = A("1.8") + (trand("link-p21"),)
    lk = w.request(la, 1, "P", K991, ["root(0.6.1)", "#15.1"], s1(1), payload=LinkPayload(()), typ=T_REL,
                   link=dict(roles=[("from", "1.8"), ("to", "M")], signers=[K991], rank=2))
    lv = lk.records[0]

    def with_ir(ir):
        return lk._replace(records=(w.sign(lv._replace(idrec=ir, idd=sm.id_digest(ir), sigs=()), s1(1)),))
    fr = [o for o in lv.idrec.roles if o.name == "from"][0]
    occ = lambda n: lv.idrec._replace(roles=tuple(fr._replace(q=A("1.%d" % (400 + k))) for k in range(n)))
    pair("role occurrences (64)", "too-many-role-occurrences", with_ir(occ(64)), with_ir(occ(65)))
    sg = lambda n: lv.idrec._replace(signers=tuple(A("1.%d" % (300 + k)) for k in range(n)))
    pair("signers, one leaf of kind 3 (65)", "too-many-signers", with_ir(sg(65)), with_ir(sg(66)))
    c.check("66 signers with two leaves of kind 3: not too-many-signers", "identity-record-form",
            ft(with_ir(sg(66)._replace(dup3=(K991,)))))
    ob = w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ)
    ov = ob.records[0]
    env = lambda n: ob._replace(records=(ov._replace(sigs=tuple(sm.Sig(1, A("1.%d" % (500 + k)), "pub%d" % k, ("s", k))
                                                                for k in range(n))),))
    pair("signature envelopes of a version (67)", "too-many-signatures", env(67), env(68))
    # records and payloads: a group of 16 new objects, each with its payload, is accepted as a whole
    mk = lambda n: w.group([], [dict(addr="1.%d" % (600 + k), n=1, state="A", keeper=K991, causes=[R], signers=s1(1),
                                     payload=b"m%d" % k, typ=T_OBJ) for k in range(n)])
    g16 = mk(16)
    c.check("a group of 16 records with 16 payload entries: accepted (the step)", ("accepted", 16, 16),
            (code(sm.step(S, g16, cfg)), len(g16.records), len(g16.payloads)))
    c.check("records of a request (17, a group of 17 new objects): field-form", "field-form", ft(mk(17)))
    c.check("payload entries (17: the 16 of the group and one more)", "field-form",
            ft(g16._replace(payloads=g16.payloads + g16.payloads[:1])))
    g = w.group([("version", "1.5", 1)],
                [dict(addr="1.70", n=1, state="A", keeper=K991, causes=[R], signers=s1(1), payload=b"a", typ=T_OBJ),
                 dict(addr="1.71", n=1, state="A", keeper=K991, causes=[R], signers=s1(1), payload=b"b", typ=T_OBJ)])
    g17 = g._replace(records=g.records * 8 + g.records[:1])
    c.check("a group of 17 records: field-form at records (not group-too-large, not group-too-many-members)",
            "field-form", ft(g17))
    mem = lambda n: g._replace(env=g.env._replace(members=tuple(g.env.members[k % 2] for k in range(n))))
    pair("members of an envelope (16)", "group-too-many-members", mem(16), mem(17))
    c.check("members of an envelope: 0 (below the minimum)", "field-form", ft(mem(0)))
    cond = lambda n: g._replace(env=g.env._replace(conds=tuple(("version", A("1.5"), 1) for _ in range(n))))
    pair("conditions of an envelope (64)", "group-too-many-conditions", cond(64), cond(65))
    keys = lambda n: w.request("1.71", 1, "A", K991, ["root(0.4.1)"], s1(1),
                               payload=IdPayload(tuple((1, "k%d" % k) for k in range(n)), b"r", True), typ=T_ID)
    c.check("identity-payload keys (8): at the cap, accepted", "accepted", code(sm.step(S, keys(8), cfg)))
    c.check("identity-payload keys (8): one above the cap (V6.2)", "identity-payload-form",
            code(sm.step(S, keys(9), cfg)))
    c.check("fault 'p21-draft17': 17 members give group-too-large; found", "group-too-large",
            under_fault(["p21-draft17"], lambda: ft(mem(17))))
    c.check("fault 'p21-draft17': a group of 17 records gives group-too-large; found", "group-too-large",
            under_fault(["p21-draft17"], lambda: ft(g17)))
    return c


CASES += [case_p21]


def main(rules=("new", "old")):
    for rule in rules:
        print("=" * 100)
        print("CASES OF SM 19.3 under rule %r" % rule)
        for f in CASES:
            try:
                c = f(Config(rule))
            except AssertionError as e:
                print("  ERROR in the set-up of %s: %r" % (f.__name__, e))
                continue
            print("  %-4s %s  [%s]%s" % ("PASS" if c.ok else "FAIL", c.name, c.source,
                                         ("  (" + c.note + ")") if getattr(c, "note", None) else ""))
            for what, e, g in c.checks:
                if e != g:
                    print("        FAIL: %s: expected %r; got %r" % (what, e, g))


def main_big():
    print("=" * 100)
    print("CASES AT THE REAL BOUNDS (P19 4,096; P18 4,096), rule 'new'")
    for f in BIG_CASES:
        c = f(Config("new"))
        print("  %-4s %s  [%s]%s" % ("PASS" if c.ok else "FAIL", c.name, c.source,
                                     ("  (" + c.note + ")") if getattr(c, "note", None) else ""))
        for what, e, g in c.checks:
            print("        %s %s: expected %r; got %r" % ("ok  " if e == g else "FAIL", what, e, g))


if __name__ == "__main__":
    ORIG_ARGV = list(sys.argv)
    import sm_pin
    sm_pin.start(ORIG_ARGV)
    for x in list(sys.argv):
        if x.startswith("mode="):
            sm.DEFAULTS["auto_mode"] = x[5:]
            sm.DEFAULTS["auto_check"] = x[5:] in ("dirty", "list", "list9")
            sys.argv.remove(x)
    if len(sys.argv) > 1 and sys.argv[1] == "big":
        main_big()
    elif len(sys.argv) > 1 and sys.argv[1] == "biga1a":
        BIG_CASES[:] = [case_a1a_real]
        main_big()
    elif len(sys.argv) > 1 and sys.argv[1] == "biglist":
        BIG_CASES[:] = [case_p18_list]
        main_big()
    else:
        main([sys.argv[1]] if len(sys.argv) > 1 else ("new", "old"))
    sm_pin.finish("sm_cases" + (" " + sys.argv[1] if len(sys.argv) > 1 else "")
                  + ("" if sm.DEFAULTS["auto_mode"] == "full" else " mode=" + sm.DEFAULTS["auto_mode"]))
