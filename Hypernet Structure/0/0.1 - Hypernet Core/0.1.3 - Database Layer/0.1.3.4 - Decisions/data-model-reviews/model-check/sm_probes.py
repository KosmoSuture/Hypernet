"""sm_probes.py: one request with one wrong field for each code of 0.1.3.7.2 section 7.12 (0.1.3.7.6 W2, item 3).

The base state is the TEST chain after item 23 (FMT 12.10, 12.12; 41 positions). Each probe changes one field of a
request that is otherwise valid, runs step(), and compares the code with the code of the first test that fails.
The state goes back to the base after each probe. At the end the program lists each code of SM 7.12 and where it
was reached (traces, cases, probes), and each code that no run reached, with the reason.

Use:  python sm_probes.py
"""
import sm_model as sm
from sm_model import A, H, Hdr, IdRec, Occ, Ver, Erase, GroupEnv, Request, KeeperInput, OtherItem, IdPayload, \
    LinkPayload, Role, LinkType, K1, Config, rec_digest, payload_digest, id_digest, group_digest, MAXU
import sm_traces as tr
import sm_cases as cs
from sm_traces import K991, K992, KEY1, KEY2, T_ID, T_OBJ, T_REL, T_NAME, s1, trand

R = "root(0.4.2)"

SM_CODES = ["not-home-range", "profile-address-below-link", "address-used", "entity-not-found", "version-number",
            "entity-ended", "identity-digest-mismatch", "state-change-not-permitted", "keeper-change-not-permitted",
            "type-reference-missing", "keeper-address-not-identity", "type-not-found", "type-digest-mismatch",
            "not-a-type", "type-kind-mismatch", "role-not-in-type", "role-count", "participant-not-found",
            "participant-type", "participant-digest-mismatch", "participant-rank-mismatch", "rank-not-larger",
            "rank-no-room", "profile-rank-not-smallest", "replaces-role-map", "replaces-no-rule", "anchor-not-found",
            "anchor-ended", "first-keeper-mismatch", "replaces-signer-not-found", "replaces-signer-ended",
            "signers-mismatch", "payload-missing", "profile-type-version", "replaces-type-form", "new-keeper-not-found",
            "new-keeper-ended", "cause-not-held", "reservation-missing", "signature-not-permitted",
            "signature-identity-cited-twice", "signature-identity-not-named", "signature-identity-ended",
            "signature-identity-not-identity", "signature-key-not-in-version", "signature-identity-not-cited",
            "signature-identity-unknown", "signature-invalid", "signature-missing", "causes-not-exact",
            "activate-not-in-force", "condition-address", "condition-false", "group-activate-not-in-force",
            "group-anchor-ended", "sequence-not-found", "disposition-prev-stale", "participant-ended",
            "withdraw-not-applicable", "accept-again-not-applicable", "policy-refuses", "disposition-value-wrong",
            "disposition-pver-wrong", "entity-not-ended", "erase-repeated",
            # codes of FMT that have a test of state in SM
            "identity-payload-form", "type-record-form", "unsupported-end-rule", "payload-digest", "cause-form",
            "number-too-large", "height-wrong", "identity-record-form",
            # new in draft 7 (and FMT draft 7 tests that SM 7.2 restates)
            "replaces-signer-not-identity", "profile-result-too-large", "rank-too-large", "too-many-role-occurrences",
            # new in draft 8 (amended 2)
            "profile-payload-versions",
            # new in draft 11
            "fill-not-a-type", "unsupported-type-making"]
UNREACHABLE = {"not-home-range": "axiom H (SM 1.5): home_range(a) = S.range for each address",
               "condition-address (G2b)": "axiom H"}


def base_world(cfg):
    w, log = tr.run_chain(cfg, None, upto=23)
    assert not log, log
    return w


def raw_version(w, addr, n, state, keeper, causes, signers, idd=None, idrec=None, pd="pd-x", height=None,
                payloads=()):
    cz, h = w.causes(causes) if causes else (frozenset(), 1)
    v = Ver(w.ad(addr), idd if idd is not None else "idd-x", Hdr(n, state, w.ad(keeper), K1, pd, 1), cz,
            height if height is not None else h, (), idrec, None, None)
    v = w.sign(v, signers)
    return Request((v,), None, tuple(payloads))


def probes(cfg):
    """Returns a list of (expected code, test of SM, builder(w) -> item)."""
    P = []

    def add(code, test, f):
        P.append((code, test, f))

    L, M = "L", "M"
    add("profile-address-below-link", "V1.2",
        lambda w: w.request(w.ad(L) + (3,), 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ))
    add("entity-not-found", "V2.2", lambda w: raw_version(w, "1.77", 2, "A", K991, ["#2"], s1(1)))
    add("entity-ended", "V2.4", lambda w: w.request("1.5", 4, "A", K991, ["#13"], s1(1)))
    add("identity-digest-mismatch", "V2.5",
        lambda w: raw_version(w, "1.6", 3, "A", K991, ["#15.2"], s1(1), idd="wrong",
                              pd=w.S.get((15, 2)).hdr.pd))
    add("state-change-not-permitted", "V2.6",
        lambda w: w.request("1.6", 3, "P", K991, ["#15.2"], s1(1)))
    add("keeper-change-not-permitted", "V2.7",
        lambda w: w.request("1.6", 3, "E", K992, ["#15.2"], s1(1)))
    add("type-reference-missing", "V3.1",
        lambda w: w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ,
                            idrec_over=dict(tref=None, made_class="object")))
    add("type-not-found", "V3.2",
        lambda w: w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ,
                            idrec_over=dict(tref=(T_OBJ, 5, "x"))))
    add("type-digest-mismatch", "V3.3",
        lambda w: w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ,
                            idrec_over=dict(tref=(T_OBJ, 1, "bad"))))
    add("not-a-type", "V3.4",
        lambda w: w.request("1.70", 1, "A", K991, ["#15.2"], s1(1), payload=b"x", typ=T_OBJ,
                            idrec_over=dict(tref=(A("1.6"), 2, rec_digest(w.S.get((15, 2)))))))
    add("type-kind-mismatch", "V3.5",
        lambda w: w.request("1.70", 1, "A", K991, ["root(0.6.2)"], s1(1), payload=b"x", typ=T_NAME))
    add("unsupported-type-making", "T3 (FMT draft 11, idrec step (4): leaf 2 and leaf 7; V3.6 is a second guard)",
        lambda w: w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ,
                            idrec_over=dict(made_class="object")))

    def link(w, roles, typ=T_NAME, tn=1, signers=None, rank=1, causes=None, keeper=K991, addr=None, sig=None,
             anchor="1.8", label="probe"):
        a = addr or (A(anchor) + (trand("link-" + label),))
        return w.request(a, 1, "P", keeper, causes or ["root(0.6.2)", "#15.1", "#19"], sig or s1(1),
                         payload=LinkPayload(()), typ=typ, tn=tn,
                         link=dict(roles=roles, signers=signers or [keeper], rank=rank))

    add("role-not-in-type", "V4.1", lambda w: link(w, [("holder", "1.8"), ("name", "1.11"), ("foo", "1.8")]))
    add("role-count", "V4.2", lambda w: link(w, [("holder", "1.8")]))
    add("participant-not-found", "V4.3a", lambda w: link(w, [("holder", "1.8"), ("name", "1.77")]))
    add("participant-type", "V4.3b", lambda w: link(w, [("holder", "1.8"), ("name", "1.9")]))

    def rel_to_M(w, over=None, rank=2):
        a = A("1.8") + (trand("link-probe-rel"),)
        v, pl = w.version(a, 1, "P", K991, ["root(0.6.1)", "#15.1", "#24"], payload=LinkPayload(()), typ=T_REL,
                          link=dict(roles=[("from", "1.8"), ("to", "M")], signers=[K991], rank=rank))
        if over:
            occs = tuple(o._replace(**over) if o.name == "to" else o for o in v.idrec.roles)
            ir = v.idrec._replace(roles=occs)
            v = v._replace(idrec=ir, idd=id_digest(ir))
        v = w.sign(v, s1(1))
        return Request((v,), None, ((1,) + pl,))
    add("participant-digest-mismatch", "V4.3c", lambda w: rel_to_M(w, dict(q_idd="bad")))
    add("participant-rank-mismatch", "V4.3d", lambda w: rel_to_M(w, dict(q_rank=5)))
    add("rank-not-larger", "V4.3e", lambda w: rel_to_M(w, rank=1))
    add("profile-rank-not-smallest", "V4.5", lambda w: link(w, [("holder", "1.8"), ("name", "1.11")], rank=2))
    add("anchor-not-found", "V5.1",
        lambda w: link(w, [("from", "1.8"), ("to", "1.11")], typ=T_REL, anchor="1.77",
                       causes=["root(0.6.1)"]))
    add("anchor-ended", "V5.2",
        lambda w: link(w, [("from", "1.8"), ("to", "1.11")], typ=T_REL, anchor="1.5", causes=["root(0.6.1)", "#13"]))
    add("first-keeper-mismatch", "V5.3",
        lambda w: link(w, [("from", "1.8"), ("to", "1.11")], typ=T_REL, keeper=K992, sig=s1(2),
                       causes=["root(0.6.1)", "#15.1"]))
    add("participant-ended", "V5.5",
        lambda w: link(w, [("from", "1.8"), ("to", "1.9")], typ=T_REL, tn=3, signers=[K991],
                       causes=["#30", "#15.1", "#17"]))
    add("signers-mismatch", "V5.7", lambda w: link(w, [("holder", "1.8"), ("name", "1.11")], signers=[K992]))
    add("new-keeper-not-found", "V5.8a", lambda w: w.request("1.6", 3, "A", "1.77", ["#15.2"], s1(1)))
    add("new-keeper-ended", "V5.8b", lambda w: w.request("1.6", 3, "A", "1.9", ["#15.2", "#17"], s1(1)))
    add("payload-missing", "V6.1",
        lambda w: (lambda rq: rq._replace(payloads=()))(w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x",
                                                                  typ=T_OBJ)))
    add("identity-payload-form", "V6.2",
        lambda w: w.request("1.70", 1, "A", K991, ["root(0.4.1)"], s1(1), payload=b"not kind 33", typ=T_ID))
    add("type-record-form", "V6.3",
        lambda w: w.request("0.6.1", 4, "A", K992, ["#30"], s1(2),
                            payload=LinkType(tr.REL_ROLES, (2,), None, False, None, False, False)))
    add("unsupported-end-rule", "V6.3",
        lambda w: w.request("0.6.1", 4, "A", K992, ["#30"], s1(2),
                            payload=LinkType(tr.REL_ROLES, (2,), None, True, None, False, True)))
    add("payload-digest", "V6.4",
        lambda w: (lambda rq: rq._replace(payloads=((1, "other salt", b"x"),)))(
            w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ)))
    add("profile-type-version", "V6.5",
        lambda w: w.request("0.6.2", 2, "A", K992, ["root(0.6.2)"], s1(2), payload=tr.LT_NAME))
    add("cause-not-held", "V7.1b",
        lambda w: (lambda rq: rq._replace(records=(w.sign(rq.records[0]._replace(
            causes=rq.records[0].causes | {(("P", 99), "x")}), s1(1)),)))(
            w.request("1.6", 3, "A", K991, ["#15.2"], s1(1))))
    add("cause-form", "V7.1a (form 1 for a member of a group)",
        lambda w: (lambda rq: rq._replace(records=(w.sign(rq.records[0]._replace(
            causes=frozenset([(("P", 15), rec_digest(w.S.get((15, 2))))])), s1(1)),)))(
            w.request("1.6", 3, "A", K991, ["#15.2"], s1(1))))
    add("signature-identity-unknown", "S7",
        lambda w: w.request("1.70", 1, "A", "1.77", [R], [("1.77", (1, "kz"))], payload=b"x", typ=T_OBJ))
    add("signature-invalid", "S9",
        lambda w: (lambda rq: rq._replace(records=(rq.records[0]._replace(
            sigs=tuple(e._replace(sig=("sig", e.key, "forged")) for e in rq.records[0].sigs)),)))(
            w.request("1.6", 3, "A", K991, ["#15.2"], s1(1))))
    add("causes-not-exact", "V9.1", lambda w: w.request("1.6", 3, "A", K991, ["#15.2", "#19"], s1(1)))
    add("height-wrong", "V9.2", lambda w: w.request("1.6", 3, "A", K991, ["#15.2"], s1(1), height=5))
    add("condition-address", "G2a",
        lambda w: w.group([("absent", A("1.77") + (trand("x"),))],
                          [dict(addr="1.70", n=1, state="A", keeper=K991, causes=[R], signers=s1(1), payload=b"x",
                                typ=T_OBJ)]))
    add("sequence-not-found", "K2",
        lambda w: (lambda ki: w.party.sign_input(ki, K991, KEY1))(
            KeeperInput(A("1.11"), w.ad("L"), w.S.ent[w.ad("L")].idd, "released", 1, "withdraw", None, "x")))
    add("participant-ended", "K5", lambda w: w.keeper_input("1.5", "L", "released", 2, "withdraw", K991, KEY1))
    add("entity-not-ended", "E4", lambda w: w.erase("1.6", ["#15.2"]))
    add("erase-repeated", "E5", lambda w: w.erase("1.5", ["#13"]))
    add("too-many-causes", "T3 (FMT 11)",
        lambda w: (lambda rq: rq._replace(records=(rq.records[0]._replace(
            causes=frozenset((("P", k), "x") for k in range(1, 514))),)))(
            w.request("1.6", 3, "A", K991, ["#15.2"], s1(1))))
    add("unsupported-time-item", "T3", lambda w: OtherItem(67, None))
    add("signature-repeated", "T3 (FMT 7.3 rule 5)",
        lambda w: (lambda rq: rq._replace(records=(rq.records[0]._replace(sigs=rq.records[0].sigs * 2),)))(
            w.request("1.6", 3, "A", K991, ["#15.2"], s1(1))))
    def selfref(w):
        rq = link(w, [("holder", "1.8"), ("name", "1.11")])
        v = rq.records[0]
        occs = tuple(o._replace(q=v.addr, q_idd="x", q_rank=1) if o.name == "name" else o   # SM 16: 5 items (link)
                     for o in v.idrec.roles)
        ir = v.idrec._replace(roles=occs)
        v = w.sign(v._replace(idrec=ir, idd=id_digest(ir), sigs=()), s1(1))
        return rq._replace(records=(v,))
    add("participant-self", "T3 (FMT 7.3 rule 3)", selfref)
    add("identity-record-form", "T3 (FMT draft 10: leaf 7 outside 1 to 4)",
        lambda w: w.request("1.70", 1, "A", K991, [R], s1(1), payload=b"x", typ=T_OBJ,
                            idrec_over=dict(tref=None, made_class="no such class")))
    add("fill-not-a-type", "V6.3b (draft 11: a fill names the object 1.6)",
        lambda w: w.request("0.6.1", 4, "A", K992, ["#30"], s1(2),
                            payload=LinkType((Role("from", 1, 1, "any object", 1, None),
                                              Role("to", 1, 1, ("types", (A("1.6"),)), 2, None)),
                                             (2,), None, False, None, False, True)))
    add("group-form", "T3 (FMT 13.2 Q3a, draft 10: a member with no envelope)",
        lambda w: w.group([], [dict(addr="1.70", n=1, state="A", keeper=K991, causes=[R], signers=s1(1), payload=b"a",
                                    typ=T_OBJ),
                               dict(addr="1.71", n=1, state="A", keeper=K991, causes=[R], signers=[], payload=b"b",
                                    typ=T_OBJ)]))
    add("unsupported-record-kind", "T3 (FMT 4.4, draft 10: an input item of kind 1, its body not read)",
        lambda w: OtherItem(1, None))
    add("unsupported-handoff", "T3 (FMT 4.4: kind 5)", lambda w: OtherItem(5, None))

    def with_causes(w, causes):
        rq = w.request("1.6", 3, "A", K991, ["#15.2"], s1(1))
        return rq._replace(records=(rq.records[0]._replace(causes=frozenset(causes)),))
    add("cause-form", "T3 (FMT 7.2 draft 7: first item not 0 to 3)",
        lambda w: with_causes(w, [(("X", 3), "d")]))
    add("field-form", "T3 (FMT 7.2 draft 7: the length of the form)",
        lambda w: with_causes(w, [(("P", 3, 9), "d")]))
    add("cause-form", "T3 (FMT 7.2 draft 7: a field out of its interval)",
        lambda w: with_causes(w, [(("M", 15, 17), "d")]))
    add("field-form", "T3 (FMT 4.6 step 5: a state not in its list)",
        lambda w: (lambda rq: rq._replace(records=(rq.records[0]._replace(
            hdr=rq.records[0].hdr._replace(state="X")),)))(w.request("1.6", 3, "A", K991, ["#15.2"], s1(1))))
    add("rank-too-large", "T3 (FMT 6.1, 11: rank of leaf 3 above 8)",
        lambda w: link(w, [("holder", "1.8"), ("name", "1.11")], rank=9))
    add("rank-too-large", "T3 (FMT 6.1, 11: rank in a kind-6 leaf above 8)",
        lambda w: rel_to_M(w, dict(q_rank=9)))
    add("field-form", "T3 (FMT 6.1: rank 0)",
        lambda w: link(w, [("holder", "1.8"), ("name", "1.11")], rank=0))
    add("too-many-role-occurrences", "T3 (FMT draft 7: more than 64 kind-6 leaves, before the signers)",
        lambda w: link(w, [("from", "1.8")] + [("to", "1.%d" % (200 + k)) for k in range(64)], typ=T_REL,
                       signers=[K991] * 1, causes=["root(0.6.1)", "#15.1"]))
    add("signature-not-permitted", "S1 (draft 7: the keeper of an ended participant co-signs 'propose a link')",
        lambda w: link(w, [("from", "1.8"), ("to", "1.9")], typ=T_REL, sig=s1(1) + [(A("1.9"), (1, "pub3"))],
                       causes=["root(0.6.1)", "#15.1"]))
    return P


def state_probes(cfg):
    """Probes that need a special state: the limits of 2^64 - 1 (SM 7.11), policy-refuses (table policy),
    disposition-value-wrong, replaces-*. Returns a list of (expected, test, code got)."""
    out = []
    w = base_world(cfg)
    S = w.S.clone()
    S.last = MAXU
    out.append(("number-too-large", "T4a", sm.step(S, OtherItem(1, None) if False else
                                                     w.request("1.6", 3, "A", K991, ["#15.2"], s1(1)), cfg).code))
    S = w.S.clone()
    S.items = MAXU
    r = sm.step(S, w.request("1.6", 3, "A", K991, ["#15.2"], s1(1)), cfg)
    out.append(("exhausted", "T1", "exhausted" if r.exhausted else r.code))
    S = w.S.clone()
    m2 = S.rec[15][1]
    S.rec[15] = (S.rec[15][0], m2._replace(hdr=m2.hdr._replace(n=MAXU)))
    item = w.request("1.6", 3, "A", K991, ["#15.2"], s1(1))
    out.append(("number-too-large", "V2.3", sm.step(S, item, cfg).code))
    S = w.S.clone()
    S.rec[19] = S.rec[19]._replace(height=MAXU)
    w2 = tr.World(w.G, cfg, w.names)
    w2.S = S
    out.append(("number-too-large", "V9.2", sm.step(S, w2.request("1.11", 2, "A", K992, ["#19"], s1(2), height=MAXU),
                                                     cfg).code))
    S = w.S.clone()
    S.rec[13] = S.rec[13]._replace(height=MAXU)
    S.erased.discard(A("1.5"))
    w2.S = S
    out.append(("number-too-large", "E8", sm.step(S, w2.erase("1.5", ["#13"]), cfg).code))
    # SM draft 17: the heights of K12a and A4 (chain item 6), and of A11 (the end of a holder, p18_world)
    def height_probe(rec_pos, build):
        w6, _ = tr.run_chain(cfg, None, upto=5)
        S6 = w6.S.clone()
        S6.rec[rec_pos] = S6.rec[rec_pos]._replace(height=MAXU)
        w6.S = S6
        return sm.step(S6, build(w6), cfg)
    k6 = lambda w6: w6.keeper_input("1.6", "L", "ended", 1, "withdraw", K991, KEY1)
    out.append(("number-too-large", "K12a (item 6; the last disposition #8 at 2^64 - 1)", height_probe(8, k6).code))

    def k12a_release(fault):                 # after item 4: a withdraw that releases 1.6; no automatic record
        w4, _ = tr.run_chain(cfg, None, upto=4)
        S4 = w4.S.clone()
        S4.rec[5] = S4.rec[5]._replace(height=MAXU)
        w4.S = S4
        if fault:
            sm.HALT_FAULTS.add("no-k12a")
        try:
            r = sm.step(S4, w4.keeper_input("1.6", "L", "released", 1, "withdraw", K991, KEY1), cfg)
        finally:
            sm.HALT_FAULTS.discard("no-k12a")
        return ("accepted, height %d" % r.state.rec[r.positions[0][0]].height) if r.accepted else r.code
    out.append(("number-too-large", "K12a (a release after item 4; the last disposition #5 at 2^64 - 1)",
                k12a_release(False)))
    out.append(("accepted, height %d" % (MAXU + 1),
                "K12a, fault 'no-k12a': the same input is accepted at height 2^64 (the fault is found)",
                k12a_release(True)))
    out.append(("number-too-large", "A4 (the current version #7 of L at 2^64 - 1)", height_probe(7, k6).code))
    w11 = cs.p18_world(cfg, 1)
    S11 = w11.S.clone()
    S11.rec[4] = S11.rec[4]._replace(height=MAXU)
    w11.S = S11
    out.append(("number-too-large", "A11 (the last disposition #4 at 2^64 - 1)",
                sm.step(S11, w11.request("1.5", 2, "E", K991, ["#1"], s1(1)), cfg).code))
    # disposition-value-wrong; policy-refuses (table policy only)
    w, log = tr.run_chain(cfg, None, upto=4)
    out.append(("disposition-value-wrong", "K11",
                w.submit(w.keeper_input("1.6", "L", "refused", 1, "withdraw", K991, KEY1)).code))
    tcfg = Config("table", {(A("1.5"), 3): False})
    w, log = tr.run_chain(tcfg, None, upto=5)
    assert w.submit(w.keeper_input("1.5", "L", "refused", 2, "withdraw", K991, KEY1)).accepted
    assert w.submit(w.request("1.5", 3, "A", K991, ["#3"], s1(1))).accepted
    out.append(("policy-refuses", "K10 (a table policy; SEC P6 gives 'yes')",
                w.submit(w.keeper_input("1.5", "L", "accepted", 3, "accept again", K991, KEY1)).code))
    # replaces-*: a TEST manifest with "replaces"
    w = cs.replaces_world(cfg)
    rel = A("1.5") + (trand("link-rel"),)
    w.names["rel"] = rel
    assert w.submit(w.request("rel", 1, "P", K991, ["root(0.6.1)", "#2"], s1(1), payload=LinkPayload(()), typ=T_REL,
                              link=dict(roles=[("from", "1.5"), ("to", "1.6")], signers=[K991]))).accepted
    out.append(("replaces-no-rule", "V4.7",
                w.submit(w.request("R", 1, "P", K991, ["root(0.6.3)", "#6", "#2", "root(0.6.1)"], s1(1),
                                   payload=LinkPayload(()), typ=cs.T_REPL,
                                   link=dict(roles=[("new", "1.5"), ("old", "rel")], signers=[K991], rank=2))).code))
    rlt = LinkType((Role("new", 1, 1, "any entity", 1, None), Role("old", 1, 1, "any link", 1, None),
                    Role("zz", 0, 1, "any entity", 1, None)), (1,), None, False, None, False, True)
    out.append(("replaces-type-form", "V6.3",
                w.submit(w.request(cs.T_REPL, 2, "A", K992, ["root(0.6.3)"], s1(2), payload=rlt)).code))
    otl = LinkType((Role("r", 1, 1, ("types", (T_OBJ,)), 1, None),), (1,), None, False, (cs.J,), False, True)
    g = tr.test_genesis(extra_roots=[(cs.T_REPL, "replaces", "link", K992,
                                      LinkType((Role("new", 1, 1, "any entity", 1, None),
                                                Role("old", 1, 1, "any entity", 1, None)), (1,), None, False, None,
                                               False, True)),
                                     (cs.T_OLD, "old-type", "link", K992, otl)])
    w = tr.World(g, cfg, {"R": A("1.5") + (trand("link-R"),), "o8": A("1.5") + (trand("link-o8"),)})
    assert w.submit(w.request("1.5", 1, "A", K991, [R], s1(1), payload=b"a", typ=T_OBJ)).accepted
    assert w.submit(w.request("1.6", 1, "A", K991, [R], s1(1), payload=b"b", typ=T_OBJ)).accepted
    out.append(("replaces-role-map", "V4.6 (reachable only if the fill of 'old' permits an object)",
                w.submit(w.request("R", 1, "P", K991, ["root(0.6.3)", "#1", "#2"], s1(1), payload=LinkPayload(()),
                                   typ=cs.T_REPL, link=dict(roles=[("new", "1.5"), ("old", "1.6")], signers=[K991],
                                                            rank=1))).code))
    out.append(("rank-no-room", "V4.4",
                w.submit(w.request("o8", 1, "P", K991, ["root(0.6.4)", "#2", "#1"], s1(1), payload=LinkPayload(()),
                                   typ=cs.T_OLD, link=dict(roles=[("r", "1.6")], signers=[K991], rank=8))).code))
    # V5.6b
    w = cs.replaces_world(cfg, repl_ids=(A("1.6"),))
    out.append(("replaces-signer-not-identity", "V5.6b",
                w.submit(w.request("R", 1, "P", K991, ["root(0.6.3)", "#4", "#2", "root(0.6.4)", "#3"], s1(1),
                                   payload=LinkPayload(()), typ=cs.T_REPL,
                                   link=dict(roles=[("new", "1.5"), ("old", "o")], signers=["1.6"], rank=2))).code))
    # P19 with a small bound 2: version 3 with a payload entry; and inside one group
    cf = Config(cfg.rule, p19_bound=2)
    w = cs.p19_world(cf, 2)
    out.append(("profile-payload-versions", "V6.6 (P19, bound 2, version 3)",
                w.submit(w.request("1.5", 3, "A", K991, ["#2"], s1(1), payload=b"v3")).code))
    w = cs.p19_world(cf, 1)
    g = w.group([], [dict(addr="1.5", n=2, state="A", keeper=K991, causes=["#1"], signers=s1(1), payload=b"a"),
                     dict(addr="1.5", n=3, state="A", keeper=K991, causes=["G1"], signers=s1(1), payload=b"b")])
    out.append(("profile-payload-versions", "V6.6 (P19, bound 2, member 2 of a group)", w.submit(g).code))
    # P18 first, also when the next record would be above 2^64 - 1 (SM 7.11, draft 8)
    w = cs.p18_world(cfg, 2)
    S = w.S.clone()
    S.last = sm.MAXU - 2                     # the item at 2^64 - 2, the first automatic record at 2^64 - 1
    out.append(("profile-result-too-large", "A4/A11: P18 (bound 1) before P17 (the second record above 2^64 - 1)",
                sm.step(S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)), Config(cfg.rule, p18_bound=1)).code))
    # A1a (draft 10): fan(X*) = 3 above the bound 2
    w = cs.fan_world(cfg, 3, "rel")
    out.append(("profile-result-too-large", "A1a (P18, the early test; bound 2, fan(X*) 3, no record would come)",
                sm.step(w.S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)), Config(cfg.rule, p18_bound=2)).code))
    # P18 with a small bound: 3 automatic records, bound 2
    w = cs.p18_world(cfg, 3)
    out.append(("profile-result-too-large", "A4/A11, T9 (P18, bound 2, 3 records)",
                sm.step(w.S, w.request("1.5", 2, "E", K991, ["#1"], s1(1)),
                        Config(cfg.rule, p18_bound=2)).code))
    return out


def main():
    sm.CODES_SEEN.clear()
    import io
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):            # the traces and the cases, for the coverage
        tr.main_traces(["new", "old"])
        cs.main(("new", "old"))
    from_traces_cases = dict(sm.CODES_SEEN)
    sm.CODES_SEEN.clear()
    cfg = Config("new")
    w = base_world(cfg)
    base = w.S
    fails = 0
    print("=" * 100)
    print("PROBES: one wrong field for each test (base state: FMT chain after item 23)")
    for code, test, f in probes(cfg):
        w.S = base
        try:
            item = f(w)
            r = sm.step(base, item, cfg)
            got = "accepted" if r.accepted else r.code
        except Exception as e:
            got = "PROGRAM ERROR %r" % e
        ok = got == code
        fails += 0 if ok else 1
        print("  %-4s %-30s %-34s %s" % ("PASS" if ok else "FAIL", test, code, "" if ok else "got " + got))
    for code, test, got in state_probes(cfg):
        ok = got == code
        fails += 0 if ok else 1
        print("  %-4s %-30s %-34s %s" % ("PASS" if ok else "FAIL", test, code, "" if ok else "got %s" % got))
    probes_seen = dict(sm.CODES_SEEN)
    print("  %d probes failed" % fails)
    print("=" * 100)
    print("COVERAGE OF THE CODES OF SM 7.12 (traces and cases / probes)")
    missing = []
    for c in SM_CODES:
        a, b = from_traces_cases.get(c, 0), probes_seen.get(c, 0)
        if not a and not b:
            missing.append(c)
        print("  %-36s traces+cases %4d   probes %4d" % (c, a, b))
    for c in missing:
        print("  NOT REACHED: %s (%s)" % (c, UNREACHABLE.get(c, "no run reached it")))


if __name__ == "__main__":
    import sm_pin
    sm_pin.start()
    main()
    sm_pin.finish("sm_probes")
