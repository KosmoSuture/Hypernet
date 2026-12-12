"""sm_harness.py: the conformance harness between sm_model.py (0.1.3.7.2 draft 6) and dm_model8.py (DM draft 33).

For one scenario of dm_model8.py in its one-range form, the harness explores the states of dm_model8.py in
breadth-first order (so the first trace found for a disagreement is a shortest one). In each state it holds the
state of sm_model.py that the same items give. In each state it makes candidate items and runs both programs:

  - each request and keeper input that dm_model8.py tries in that state (its function requests(), each set of keys
    that a party holds; the home range keeps a record only if its test of D30 and D18b gives yes);
  - each group of the scenario, also with false conditions and with a failed test 3 or 4 (a copy of build_group()
    without its early returns);
  - mutations of each valid request (a cause dropped, a cause added, the height + 1, the number + 1, a wrong key,
    a signature removed, a signature added; for an input of a keeper: pver + 1, a wrong value);
  - each valid request of the state before (a stale or repeated request).

The verdict of dm_model8.py for a candidate is: the candidate is one of the valid requests of that state (the
function all_requests()). The verdict of sm_model.py is the result of step(). The harness compares:
  (a) accept or reject; (b) for an accepted item, each record that it adds and each automatic record (kind,
  entity, version, state, keeper, value, pver, purpose, causes, height), in order; (c) the invariant R26 after
  each item, in both programs.

The policy of dm_model8.py is a table (participant, number of the named version) -> yes/no; sm_model.py uses the
same table here (Config.rule = "table"). The link types of a scenario become kind-32 records: each role min 1 max 1;
fill "any object" (or "any entity" for a link participant) where the scenario permits an absent participant, else
the list of the types of the participants; consent "anchor only"; the hard limits and ends_with of the scenario;
a type with a replacement rule names the root keeper of the scenario in repl (dm_model8.py uses the first keeper of
the "replaces" link as its one signer).

Use:  python sm_harness.py list
      python sm_harness.py <scenario> [max_states] [max_seconds] [rule=old|new]
      python sm_harness.py fault <fault> <scenario>     (a fault in sm_model.py: the harness must find it)
Run ONE scenario in one process, one at a time.
"""
import sys
import time
from collections import deque

import dm_model8 as dm
import sm_model as sm
from sm_model import (Config, Hdr, IdRec, Occ, Ver, Erase, GroupEnv, Request, KeeperInput, IdPayload, LinkPayload,
                      Role, LinkType, Sig, K1, abytes, atext, rec_digest, payload_digest, id_digest, group_digest)

ONE_RANGE = ["g-transfer", "g-absent", "g-link", "g-two", "g-anchor", "g-ends", "sig-group"]
ADAPTED = ["hard", "hard3", "hard-ends", "hard-policy", "soft", "hard-two", "hard-pair", "det", "sig-key", "sig-end",
           "sig-end3", "sig-keeper", "repl", "repl-ends", "repl-p", "repl-po", "g-repl", "repl-rank", "cls1"]
NOT_RUN = {"handoff": "a move (P5)", "handoff2": "a move (P5)", "g-move": "a move (P5)", "g-cond": "a move (P5)",
           "sig-self": "a move (P5)", "repl2": "two types 'replaces' (axiom R: one address)",
           "repl3": "three ranges; its one-range form is 'repl'", "cls": "type-making root type (P13); see 'cls1'"}


# ---------------------------------------------------------------------------------------------------------------
# The one-range form of a scenario
# ---------------------------------------------------------------------------------------------------------------


REPL_FAMILY = ("repl", "repl-ends", "repl-p", "repl-po", "g-repl", "repl-rank")


def one_range(name):
    global D32_FIX
    raw = name.endswith("-raw")
    D32_FIX = not raw
    name = name[:-4] if raw else name
    base = "cls" if name == "cls1" else name
    c = dm.scenario(base)
    c.ranges = ("P",)
    c.roots = {k: 0 for k in c.roots}
    c.objects = {k: 0 for k in c.objects}
    gs = []
    seen = set()
    for r in sorted(c.groups):
        for g in c.groups[r]:
            if g[0] not in seen:
                seen.add(g[0])
                gs.append(g)
    c.groups = {0: gs} if gs else {}
    c.stale = False
    c.sig_stale = False
    c.freeze = False
    if name in REPL_FAMILY and not raw:
        # DM D32: "Each identity in the list must exist." dm_model8.py uses the first keeper of the "replaces" link,
        # the root keeper K, which has no version (its limit 2 of section 11.9). Here the anchor of R is kept by an
        # identity w that the scenario makes first (its address is a keeper of a root record: V3.7, D18).
        anc = c.links["r"]["anchor"]
        c.root_keepers = dict(c.root_keepers)
        c.root_keepers[anc] = "w"
        c.genesis = dict(c.genesis)
        c.genesis["w"] = ("kw",)
        c.objects["w"] = 0
        c.idents = dict(c.idents)
        c.idents["w"] = (("kw",),)
        c.first_keeper = dict(c.first_keeper)
        c.first_keeper["w"] = "w"
        c.obj_types = dict(c.obj_types)
        c.obj_types["w"] = ("IT",)
        c.roots["IT"] = 0
        c.root_class = dict(c.root_class)
        c.root_class["IT"] = "identity"
        c.no_end = tuple(c.no_end) + ("w",)
        c.about += "; the anchor of R is kept by an identity w that exists (D32)"
    if name == "cls1":
        # without the type-making root type (P13): the identity i can name IT (made class identity) or T; the
        # squatter j; object g (class object) with a key in its header; e can get the keeper g or i
        c.roots = {"T": 0, "TI": 0, "TJ": 0, "IT": 0}
        c.root_class = {"IT": "identity"}
        c.tm = None
        c.tm_classes = {}
        c.root_changes = {}
        c.made_types = ()
        c.objects = {"i": 0, "g": 0, "e": 0}
        c.idents = {"i": (("k1",),), "g": (("kg",),)}
        c.obj_types = {"i": ("IT", "T"), "g": ("T",), "e": ("T",)}
        c.first_keeper = {"i": "i"}
        c.types = {}
        c.links = {}
        c.no_end = ("i", "g", "e")
        c.about = "cls without made types: i names IT or T; squatter j; object g with a key; e gets keeper g or i"
    return c


# ---------------------------------------------------------------------------------------------------------------
# The address map and the genesis manifest of sm_model.py
# ---------------------------------------------------------------------------------------------------------------


class Map:
    def __init__(self, cfg):
        names = set(dm.ROOTS) | set(dm.OBJS) | set(dm.GENKEYS) | set(dm.KEYSETS) | set(cfg.keeper_targets)
        names |= set(x[8][0] for x in dm.ROOTREC)
        names |= set(cfg.first_keeper.values())
        names.add(cfg.root_keeper)
        for s in cfg.squat.values():
            names |= set(s)
        names = sorted(n for n in names if n not in dm.LINKS)
        self.ad = {}
        for i, n in enumerate(names):
            self.ad[n] = (1, i + 1)
        for j, l in enumerate(dm.LINKNAMES):
            self.ad[l] = self.ad[dm.LINKS[l]["anchor"]] + (bytes(15) + bytes([j + 1]),)
        self.name = {v: k for k, v in self.ad.items()}
        # the order of names (dm_model8.py) against the address order (sm_model.py)
        self.order_faults = []
        parts = sorted(set(p for l in dm.LINKNAMES for p in dm.PARTS[l]))
        for group in (parts, list(dm.LINKNAMES), sorted(set(dm.LINKS[l]["type"] for l in dm.LINKNAMES))):
            for a in group:                       # the sets that the steps of D36a and D29 order by address
                for b in group:
                    if a < b and (abytes(self.ad[a]) < abytes(self.ad[b])) != (a < b):
                        self.order_faults.append((a, b))

    def __call__(self, n):
        return self.ad[n]


def type_of(cfg, p):
    if p in dm.ROOTSET:
        return p
    if p in dm.LINKS:
        return dm.LINKS[p]["type"]
    return cfg.obj_types.get(p, ("T",))[0]


def build_genesis(cfg, M):
    roots = []
    for n in dm.ROOTS:
        mc = dm.ROOTCLASS[n]
        keeper = M(cfg.root_keepers.get(n, cfg.root_keeper))
        if mc == "link":
            t = dm.TYPES[n]
            roles = {}
            for l in dm.LINKNAMES:
                if dm.LINKS[l]["type"] != n:
                    continue
                for role, p in dm.LINKS[l]["roles"]:
                    roles.setdefault(role, []).append(p)
            rs = []
            for role in sorted(roles):
                ps = roles[role]
                hard = t["hard"].get(role)
                if t["absent_ok"] and hard is None:
                    fill = "any entity" if any(p in dm.LINKS for p in ps) else "any object"
                else:
                    fill = ("types", tuple(sorted(set(M(type_of(cfg, p)) for p in ps), key=abytes)))
                rs.append(Role(role, 1, 1, fill, 1, hard))
            repl = None
            if t["repl"]:
                # the list of D32: the first keeper of each "replaces" link whose old link has this type (dm_model8.py
                # uses that one signer)
                ks = set()
                for l in dm.LINKNAMES:
                    if dm.TYPES[dm.LINKS[l]["type"]]["replaces"]:
                        old = dict(dm.LINKS[l]["roles"])["old"]
                        if dm.LINKS[old]["type"] == n:
                            anc = dm.LINKS[l]["anchor"]
                            ks.add(M(cfg.root_keepers.get(anc, cfg.root_keeper)) if anc in dm.ROOTSET
                                   else M(cfg.first_keeper.get(anc, cfg.root_keeper)))
                repl = tuple(sorted(ks, key=abytes)) or (M(cfg.root_keeper),)
            payload = LinkType(tuple(rs), (1,), None, False, repl, t["ends"], True)
            name = "replaces" if t["replaces"] else n
        else:
            payload = ("root payload", n)
            name = n
        roots.append((M(n), name, mc, keeper, payload))
    keepers = {M(i): {(1, k) for k in ks} for i, ks in dm.GENKEYS.items()}
    return sm.Genesis(roots, keepers)


# ---------------------------------------------------------------------------------------------------------------
# Translation of the records of dm_model8.py into items of sm_model.py
# ---------------------------------------------------------------------------------------------------------------


class Untranslatable(Exception):
    pass


def entries_of(pid):
    return dm.P_LOG[pid]


def is_grp_entry(entry):
    return entry[0][7] is not None


def dm_form(c, entries, own_pos):
    r, pos, i = c
    if r < 0:
        return ("R", MAP(dm.ROOTS[pos]))         # a root record has the name (-1, index, 0)
    if pos == own_pos:
        return ("G", i + 1)
    if pos > len(entries):
        raise Untranslatable("cause after the log")
    return ("M", pos, i + 1) if is_grp_entry(entries[pos - 1]) else ("P", pos)


def sm_cause(S, form, members):
    if form[0] == "R":
        return (form, S.G.roots[form[1]].digest)
    if form[0] == "G":
        if form[1] > len(members):
            raise Untranslatable("a cause names a later member")
        return (form, rec_digest(members[form[1] - 1]))
    ref = (form[1], 0) if form[0] == "P" else (form[1], form[2])
    try:
        return (form, rec_digest(S.get(ref)))
    except (KeyError, IndexError):
        raise Untranslatable("cause not in the log of sm_model")


def keys_t(ks):
    return tuple((1, k) for k in (ks or ()))


def ent_class(S, a, n, how, members):
    if a in S.G.roots:
        return "object"
    if n == 1:
        t = how.split(":")[1] if how.startswith("make") else None
        if how.startswith("propose"):
            return "link"
        return S.G.roots[MAP(t)].made_class if MAP(t) in S.G.roots else None
    for m in members:
        if m.addr == a and m.idrec is not None:
            return sm.made_class(S, m.idrec.tref[0])
    return sm.cls(S, a)


def prev_of(S, a, n, members):
    """(pd, keys) of version n - 1 of a: an earlier member, or the state."""
    for m, pl in reversed(members):
        if m.addr == a:
            keys = pl[1].keys if pl and isinstance(pl[1], IdPayload) else None
            return m.hdr.pd, keys, m
    ref = sm.current_version(S, a)
    if ref is None:
        raise Untranslatable("no version before")
    k = S.keys.get((a, n - 1))
    return S.get(ref).hdr.pd, (k[0] if k else None), None


def tr_version(S, rec, entries, own_pos, members, place=None, gd=None, presign=False):
    """members: list of (Ver, payload) of the earlier members (sm_model form)."""
    ent, n, st, how = rec[1], rec[2], rec[3], rec[4]
    x = rec[8]
    a = MAP(ent)
    keeper = MAP(x[0])
    mvers = [m for m, _ in members]
    cl = ent_class(S, a, n, how, mvers)
    salt = sm.H("salt", ent, n, x[1])
    pl = None
    if n == 1:
        if cl == "identity":
            pl = (salt, IdPayload(keys_t(x[1]), b"rest", True))
        elif sm.is_link_addr(a):
            pl = (salt, LinkPayload(()))
        else:
            pl = (salt, ("content", ent))
        pd = payload_digest(*pl) if cl == "identity" else sm.H("hn/db/payload/v1", pl[0], pl[1])
    else:
        ppd, pkeys, _ = prev_of(S, a, n, members)
        if cl == "identity" and tuple(pkeys or ()) != keys_t(x[1]):
            pl = (salt, IdPayload(keys_t(x[1]), b"rest", True))
            pd = payload_digest(*pl)
        else:
            pd = ppd
    hdr = Hdr(n, st, keeper, K1, pd, 1)
    if n == 1:
        if how.startswith("make"):
            t, tn = how.split(":")[1], int(how.split(":")[2])
            ta = MAP(t)
            ref = sm.version_n(S, ta, tn)
            tref = (ta, tn, rec_digest(S.get(ref)))
            ir = IdRec(a, tref, None, keeper, pd, None, None, None)
        else:
            L = dm.LINKS[ent]
            ta = MAP(L["type"])
            tref = (ta, 1, S.G.roots[ta].digest)
            occs = []
            for role, p in L["roles"]:
                q = MAP(p)
                if sm.is_link_addr(q):
                    if q not in S.ent:
                        raise Untranslatable("participant link not held")
                    occs.append(Occ(role, 0, q, S.ent[q].idd, S.ent[q].rank))
                else:
                    occs.append(Occ(role, 0, q, None, None))
            ir = IdRec(a, tref, (keeper,), keeper, pd, tuple(occs), None, dm.rank_of(rec))
        idd = id_digest(ir)
    else:
        ir = None
        same = [m for m in mvers if m.addr == a]
        if same:
            idd = same[-1].idd
        elif a in S.ent:
            idd = S.ent[a].idd
        else:
            raise Untranslatable("entity not held")
    if presign:
        return Ver(a, idd, hdr, frozenset(), 0, (), ir, None, None), pl
    causes = frozenset(sm_cause(S, dm_form(c, entries, own_pos), mvers) for c in rec[5])
    v = Ver(a, idd, hdr, causes, rec[6], (), ir, gd, place)
    sigs = []
    for s in x[2]:
        e = Sig(1, MAP(s[0]), s[1], None)
        sigs.append(Sig(1, MAP(s[0]), s[1], sm.sign(s[1], sm.ver_message(S.G.db, e, v))))
    v = v._replace(sigs=tuple(sorted(sigs, key=lambda e: (abytes(e.signer), str(e.key)))))
    return v, pl


def tr_item(S, val, entries):
    """val: one record (9-tuple) or a group entry (tuple of records) of dm_model8.py. Returns an item."""
    own = len(entries) + 1
    if isinstance(val[0], str):
        k = val[0]
        if k == "V":
            v, pl = tr_version(S, val, entries, own, [])
            return Request((v,), None, ((1,) + pl,) if pl else ())
        if k == "X":
            a = MAP(val[1])
            causes = frozenset(sm_cause(S, dm_form(c, entries, own), []) for c in val[5])
            return Request((Erase(a, S.ent[a].idd, causes, val[6]),), None, ())
        if k == "D":
            p, l = MAP(val[1]), MAP(val[2])
            sq = S.seq.get((p, l))
            if not sq or l not in S.ent:
                raise Untranslatable("no sequence")
            prev = rec_digest(S.get(sq[-1]))
            i5 = None if val[4][0] == "none" else val[4][0]
            purpose = {"W": "withdraw", "AA": "accept again"}[val[4][1]]
            ki = KeeperInput(p, l, S.ent[l].idd, val[3], i5, purpose, None, prev)
            sg = val[8][2]
            if not sg:
                raise Untranslatable("input without signature")
            s = sg[0]
            e = Sig(1, MAP(s[0]), s[1], None)
            return ki._replace(sig=Sig(1, MAP(s[0]), s[1], sm.sign(s[1], sm.disp_message(S.G.db, e, ki))))
        raise Untranslatable("kind " + k)
    # a group
    conds = val[0][7][3]
    sconds = tuple((c[0], MAP(c[1])) + tuple(c[2:]) for c in conds)
    pre = []
    for m in val:
        v, pl = tr_version(S, m, entries, own, pre, presign=True)
        pre.append((v, pl))
    env = GroupEnv(1, sconds, tuple((v.idd, v.hdr) for v, _ in pre))
    gd = group_digest(env)
    built = []
    for k, m in enumerate(val, 1):
        v, pl = tr_version(S, m, entries, own, built, place=k, gd=gd)
        built.append((v, pl))
    return Request(tuple(v for v, _ in built), env, tuple((k,) + pl for k, (v, pl) in enumerate(built, 1) if pl))


def cmp_dm(rec, entries, own_pos):
    """The comparable form of a record of dm_model8.py (entries: the log that holds its causes)."""
    forms = frozenset(dm_form(c, entries, own_pos) for c in rec[5])
    if rec[0] == "V":
        return ("V", MAP(rec[1]), rec[2], rec[3], MAP(rec[8][0]), forms, rec[6])
    if rec[0] == "D":
        i5 = None if rec[4][0] == "none" else rec[4][0]
        return ("D", MAP(rec[1]), MAP(rec[2]), rec[3], i5, {"W": "withdraw", "AA": "accept again", None: None}[rec[4][1]],
                forms, rec[6])
    if rec[0] == "X":
        return ("X", MAP(rec[1]), forms, rec[6])
    return ("?",)


def cmp_sm(rec):
    forms = frozenset(c[0] for c in rec.causes)
    if isinstance(rec, Ver):
        return ("V", rec.addr, rec.hdr.n, rec.hdr.state, rec.hdr.keeper, forms, rec.height)
    if isinstance(rec, sm.Disp):
        return ("D", rec.part, rec.link, rec.value, rec.pver, rec.purpose, forms, rec.height)
    return ("X", rec.addr, forms, rec.height)


def show(c):
    """A printable form of a comparable record."""
    def f(x):
        if isinstance(x, tuple) and x and isinstance(x[0], int) and all(isinstance(y, (int, bytes)) for y in x):
            return MAP.name.get(x, atext(x))
        if isinstance(x, frozenset):
            return "{" + ",".join(sorted(fc(y) for y in x)) + "}"
        return str(x)

    def fc(form):
        if form[0] == "R":
            return "root:" + MAP.name.get(form[1], "?")
        if form[0] == "P":
            return "#%d" % form[1]
        if form[0] == "M":
            return "#%d.%d" % (form[1], form[2])
        return "G%d" % form[1]
    return "(" + ", ".join(f(x) for x in c) + ")"


# ---------------------------------------------------------------------------------------------------------------
# Candidates
# ---------------------------------------------------------------------------------------------------------------

CAPTURE = None
_orig_accept = dm.accept


def _accept(V, r, rid, rec):
    res = _orig_accept(V, r, rid, rec)
    if CAPTURE is not None:
        CAPTURE.append((rec, res))
    return res


dm.accept = _accept
_orig_build_group = dm.build_group


def _build_group(V, r, g):
    """No capture inside a group: a member is made in the test state of the group, not in the state."""
    global CAPTURE
    keep, CAPTURE = CAPTURE, None
    try:
        return _orig_build_group(V, r, g)
    finally:
        CAPTURE = keep


dm.build_group = _build_group

# Fault B of section 13.6, fixed in the harness (not in dm_model8.py): DM D32 "Each identity in the list must exist".
# dm_model8.py uses the first keeper of the "replaces" link as the one identity of the list; the harness adds the
# test that this identity has a version that the range holds. The forms "...-raw" run without it.
D32_FIX = True
_orig_fvo = dm.first_version_ok


def _first_version_ok(V, rec, rule):
    res = _orig_fvo(V, rec, rule)
    if res is None and D32_FIX and rec[0] == "V" and rec[2] == 1 and rec[1] in dm.LINKS             and dm.TYPES[dm.LINKS[rec[1]]["type"]]["replaces"] and not V.vers.get(rec[8][0]):
        return "D32 an identity of the list of the 'replaces' link has no version (added by sm_harness.py)"
    return res


dm.first_version_ok = _first_version_ok


def dm_key(val):
    if isinstance(val[0], str):
        x = val[8]
        return val[:7] + ((val[7][3] if val[7] else None),) + (x[0], x[1], tuple((s[0], s[1]) for s in x[2]))
    return tuple(dm_key(m) for m in val)


def group_candidates(V, g):
    """A copy of dm.build_group() without the early returns of the tests 1, 3, 4 and of the address checks: each
    complete group whose members pass test 2. The verdict of dm_model8.py is the membership of all_requests()."""
    name, conds, labels = g
    r = 0
    extra = []
    for c in conds:
        if c[0] == "version":
            nv = dm.named(V, r, c[1])
            if nv is not None:
                extra.append(nv[0])
    base = V.key[r]
    pos = len(dm.P_LOG[base]) + 1
    out = []

    def stepg(i, entry, Vp):
        if i == len(labels):
            out.append(entry)
            return
        for lab, rec in dm.requests(Vp, r, base, entry, True):
            if lab.split(" [")[0] != labels[i]:
                continue
            if i == 0 and extra:
                causes = tuple(sorted(set(rec[5]) | set(extra)))
                if causes != rec[5]:
                    rec = dm.mkrec(Vp, rec[:5] + (causes, rec[8]))
                    if not _orig_accept(Vp, r, (r, pos, 0), rec):
                        continue
            rec = rec[:7] + ((name, len(labels), i, conds),) + rec[8:]
            e2 = entry + (rec,)
            stepg(i + 1, e2, dm.with_entry(V, r, base, e2))

    stepg(0, (), V)
    return out


def verdict_group(V, g2, entry):
    """The verdict of dm_model8.py for a group of a changed definition g2 (its own build_group())."""
    keys = set(dm_key(e) for _, e in dm.build_group(V, 0, g2))
    return dm_key(entry) in keys


def verdict_sigs(V, rec):
    """The verdict of dm_model8.py for a valid record whose signatures changed: its test of D30 and D18b."""
    rid = (0, len(dm.P_LOG[V.key[0]]) + 1, 0)
    return bool(_orig_accept(V, 0, rid, dm.seal(V, rid, rec)))


def mutations(V, val, label, gdefs):
    """Variants of a valid request of dm_model8.py (dm form). Yields (label, value, verdict of dm_model8.py)."""
    if not isinstance(val[0], str):
        m0 = val[0]
        name, n, _, conds = m0[7]
        labels = gdefs[name][2]
        if len(val) > 1 and conds:
            nc = conds[1:]
            mv = tuple(m[:7] + ((m[7][0], m[7][1], m[7][2], nc),) + m[8:] for m in val)
            yield label + " [mutation: first condition removed]", mv, verdict_group(V, (name, nc, labels), mv)
        yield label + " [mutation: member 1 height + 1]", (m0[:6] + (m0[6] + 1,) + m0[7:],) + val[1:], False
        if len(val) == 2:
            mv = tuple(m[:7] + ((m[7][0], m[7][1], 1 - m[7][2], m[7][3]),) + m[8:] for m in (val[1], val[0]))
            yield label + " [mutation: members in the other order]", mv,                 verdict_group(V, (name, conds, tuple(reversed(labels))), mv)
        return
    rec = val
    k = rec[0]
    x = rec[8]
    if k == "D":
        i5 = rec[4][0]
        if isinstance(i5, int):
            yield label + " [mutation: pver + 1]", rec[:4] + ((i5 + 1,) + rec[4][1:],) + rec[5:], False
        other = {"released": "refused", "refused": "released", "ended": "released", "accepted": "refused"}[rec[3]]
        yield label + " [mutation: value %s]" % other, rec[:3] + (other,) + rec[4:], False
        if x[2]:
            s = x[2][0]
            m = rec[:8] + ((x[0], x[1], ((s[0], "kX", None),), x[3]),)
            yield label + " [mutation: wrong key]", m, verdict_sigs(V, m)
        return
    cs = rec[5]
    if cs:
        yield label + " [mutation: cause %s removed]" % dm.rid_str(cs[-1]), rec[:5] + (cs[:-1],) + rec[6:], False
    held = [(0, j + 1, 0) for j, e in enumerate(dm.P_LOG[V.key[0]]) if len(e) == 1 and e[0][7] is None]
    held += [dm.ROOTID[n] for n in dm.ROOTS]
    extra = [h for h in reversed(held) if h not in cs]
    if extra:
        yield label + " [mutation: cause %s added]" % dm.rid_str(extra[0]),             rec[:5] + (tuple(sorted(cs + (extra[0],))),) + rec[6:], False
    yield label + " [mutation: height + 1]", rec[:6] + (rec[6] + 1,) + rec[7:], False
    if k == "V":
        yield label + " [mutation: number + 1]", rec[:2] + (rec[2] + 1,) + rec[3:], False
        if x[2]:
            s = x[2][0]
            m = rec[:8] + ((x[0], x[1], ((s[0], "kX", None),) + x[2][1:], x[3]),)
            yield label + " [mutation: wrong key]", m, verdict_sigs(V, m)
            m = rec[:8] + ((x[0], x[1], x[2][1:], x[3]),)
            yield label + " [mutation: signature removed]", m, verdict_sigs(V, m)
        rk = dm.CFG.root_keeper
        if all(s[0] != rk for s in x[2]) and x[2]:
            m = rec[:8] + ((x[0], x[1], x[2] + ((rk, dm.GENKEYS.get(rk, ("k",))[0], None),), x[3]),)
            yield label + " [mutation: signature of %s added]" % rk, m, verdict_sigs(V, m)


# ---------------------------------------------------------------------------------------------------------------
# The exploration
# ---------------------------------------------------------------------------------------------------------------


def r26_dm(state):
    V = dm.view(state[0])
    bad = []
    for l in dm.LINKNAMES:
        if l in V.vers:
            for p in dm.PARTS[l]:
                if not V.seq(p, l):
                    bad.append("%s %s" % (p, l))
    return bad


RULE = "table"


def run(name, max_states=None, max_seconds=900):
    global MAP, CAPTURE
    cfg = one_range(name)
    dm.setup(cfg)
    MAP = Map(cfg)
    G = build_genesis(cfg, MAP)
    table = {(MAP(p), n): v for (p, n), v in cfg.policy.items()}
    scfg = Config(RULE, table)
    S0 = sm.State(G)
    start = ((0,), ((0,),), None)
    t0 = time.time()
    index = {hash(start): 0}
    parent = [(-1, "")]
    todo = deque([(0, start, S0, {})])
    nstates = 1
    stats = dict(candidates=0, agree_accept=0, agree_reject=0, untranslatable=0, edges=0, mutations=0, replays=0,
                 group_candidates=0, dm_attempts=0, halt_checks=0)
    found = {}
    reduced = False
    sm.CODES_SEEN.clear()

    def trace(i):
        out = []
        while parent[i][0] >= 0:
            out.append(parent[i][1])
            i = parent[i][0]
        return list(reversed(out))

    def disagree(cls_, i, label, detail):
        if cls_ not in found:
            found[cls_] = (len(trace(i)) + 1, trace(i) + [label], detail)
        else:
            found[cls_] = found[cls_][:2] + (found[cls_][2],) if False else found[cls_]
        counts[cls_] = counts.get(cls_, 0) + 1

    counts = {}
    why = {}
    while todo:
        i, s, S, prev_items = todo.popleft()
        V = dm.view_r(s, 0)
        entries = entries_of(s[0][0])
        CAPTURE = []
        dm.REQC.clear()
        valid = dict(dm.all_requests(V, 0))
        attempts = CAPTURE
        CAPTURE = None
        stats["dm_attempts"] += len(attempts)
        valid_keys = {}
        for lab, val in valid.items():
            valid_keys[dm_key(val)] = lab
        gdefs = {g[0]: g for g in cfg.groups.get(0, ())}
        cands = []            # (label, dm value or None, sm item or None, origin, verdict of dm_model8)
        seen_keys = set()
        for lab, val in sorted(valid.items()):
            cands.append((lab, val, None, "valid", True))
            seen_keys.add(dm_key(val))
        for rec, res in attempts:
            kk = dm_key(rec)
            if kk not in seen_keys:
                seen_keys.add(kk)
                cands.append(("attempt " + dm.rec_str(rec), rec, None, "attempt", False))
        for g in cfg.groups.get(0, ()):
            for entry in group_candidates(V, g):
                kk = dm_key(entry)
                if kk not in seen_keys:
                    seen_keys.add(kk)
                    cands.append(("group %s (a candidate that dm_model8 does not keep)" % g[0], entry, None, "group",
                                  False))
                    stats["group_candidates"] += 1
        for lab, val in sorted(valid.items()):
            for mlab, mval, mok in mutations(V, val, lab, gdefs):
                kk = dm_key(mval)
                if kk not in seen_keys:
                    seen_keys.add(kk)
                    cands.append((mlab, mval, None, "mutation", mok or kk in valid_keys))
                    stats["mutations"] += 1
        # translate the valid requests first (for the verdict on the replays)
        translated = {}
        valid_items = set()
        for lab, val, _, origin, _ok in cands:
            try:
                it = tr_item(S, val, entries)
            except Untranslatable as e:
                it = None
                why[str(e)] = why.get(str(e), 0) + 1
            except Exception as e:
                it = None
                disagree("HARNESS translation error %s" % type(e).__name__, i, lab, repr(e))
            translated[lab] = it
            if origin == "valid" and it is not None:
                valid_items.add(it)
        for lab, it in prev_items.items():
            if it not in valid_items:
                cands.append(("replay of '%s' (made in the state before)" % lab, None, it, "replay", False))
                stats["replays"] += 1
        new_items = {}
        for lab, val, it0, origin, dm_ok in cands:
            it = it0 if origin == "replay" else translated.get(lab)
            if it is None:
                stats["untranslatable"] += 1
                continue
            stats["candidates"] += 1
            try:
                r = sm.step(S, it, scfg)
            except sm.Halt as e:
                disagree("SM HALT %s" % e, i, lab, "")
                continue
            if r.accepted != dm_ok:
                if r.accepted:
                    cls_ = "SM ACCEPTS, DM REJECTS (%s)" % (origin if origin != "mutation" else lab.split("[mutation: ")[1].split(" ")[0])
                    det = "sm adds: " + "; ".join("%d %s" % (p, show(cmp_sm(x)) if not sm.is_group(x) else
                                                            "group[" + "; ".join(show(cmp_sm(m)) for m in x) + "]")
                                                 for p, o, x in r.positions)
                else:
                    cls_ = "SM REJECTS, DM ACCEPTS: %s" % r.code
                    if r.code == "signature-not-permitted" and "added]" in lab:
                        cls_ += " (profile rule P11: the DM is silent on a signature that no requirement uses)"
                    det = "dm accepts it; sm gives %s" % r.code
                disagree(cls_, i, lab, det)
                continue
            if not r.accepted:
                stats["agree_reject"] += 1
                continue
            if origin != "valid":
                stats["agree_accept"] += 1
                continue
            # an edge: the next state of dm_model8.py
            stats["edges"] += 1
            bad = sm.halt_invariants(r.state, scfg, r)                      # W2c: at each reached state of sm_model
            stats["halt_checks"] += 1
            if bad:
                disagree("HALT INVARIANT FAILS IN SM: " + bad[0].split(" ")[0], i, lab, "; ".join(bad))
            grp = not isinstance(val[0], str)
            st2 = dm.append(s, 0, None, val) if grp else dm.append(s, 0, val)
            st2 = dm.closure(st2, 0)
            e2 = entries_of(st2[0][0])
            dmrecs = []
            for j in range(len(entries), len(e2)):
                en = e2[j]
                if is_grp_entry(en):
                    dmrecs.append(tuple(cmp_dm(m, e2, j + 1) for m in en))
                else:
                    dmrecs.append(cmp_dm(en[0], e2, j + 1))
            smrecs = [tuple(cmp_sm(m) for m in x) if sm.is_group(x) else cmp_sm(x) for p, o, x in r.positions]
            if dmrecs != smrecs:
                d = []
                for k in range(max(len(dmrecs), len(smrecs))):
                    a = dmrecs[k] if k < len(dmrecs) else None
                    b = smrecs[k] if k < len(smrecs) else None
                    if a != b:
                        sa = (show(a) if a and not isinstance(a[0], tuple) else str([show(x) for x in a]) if a else "none")
                        sb = (show(b) if b and not isinstance(b[0], tuple) else str([show(x) for x in b]) if b else "none")
                        d.append("position %d: dm %s / sm %s" % (len(entries) + 1 + k, sa, sb))
                disagree("RECORDS DIFFER", i, lab, " | ".join(d))
                continue
            stats["agree_accept"] += 1
            bad = sm.invariant_R26(r.state, scfg)
            if bad:
                disagree("R26 FAILS IN SM", i, lab, "; ".join(bad))

            bad = r26_dm(st2)
            if bad:
                disagree("R26 FAILS IN DM", i, lab, "; ".join(bad))
            h = hash(st2)
            if h not in index:
                index[h] = nstates
                parent.append((i, lab))
                todo.append((nstates, st2, r.state, None))
                nstates += 1
        # the valid items of this state are the replays of each next state
        for k in range(len(todo)):
            j, st2_, S2_, pi = todo[k]
            if pi is None and parent[j][0] == i:
                todo[k] = (j, st2_, S2_, {lab: translated[lab] for lab in valid if translated.get(lab) is not None})
        if (max_states and nstates > max_states) or (time.time() - t0 > max_seconds):
            reduced = True
            break
    dt = time.time() - t0
    print("=" * 100)
    print("CONFORMANCE %s (one-range form): %s" % (name, cfg.about))
    if RULE != "table":
        print("  POLICY of sm_model.py: SEC 4.2, rule %r (not the table of dm_model8.py)" % RULE)
    if MAP.order_faults:
        print("  NOTE: the order of names and the address order differ for %d pairs: %s" % (len(MAP.order_faults),
                                                                                           MAP.order_faults[:5]))
    print("  states %d%s; %.0f seconds" % (nstates, " (REDUCED: the search stopped at the bound; it is NOT complete)"
                                           if reduced else "", dt))
    print("  candidates run in both programs %d: both accept %d (of which edges %d), both reject %d; not translated %d"
          % (stats["candidates"], stats["agree_accept"], stats["edges"], stats["agree_reject"], stats["untranslatable"]))
    print("  sources: attempts of dm_model8 %d; group candidates %d; mutations %d; replays %d"
          % (stats["dm_attempts"], stats["group_candidates"], stats["mutations"], stats["replays"]))
    if why:
        print("  not translated (no item of sm_model has this form): " + "; ".join("%s %d" % kv for kv in sorted(why.items())))
    print("  automatic phase: mode %r%s" % (scfg.auto_mode, ", each choice compared with 'full' at each pass "
                                                       "(a difference is a Halt 'auto-mode-mismatch')"
                                                       if scfg.auto_check else ""))
    print("  halt invariants (W2c) checked at %d reached states, and in each pass of each automatic phase; "
          "SM halts raised: %d" % (stats["halt_checks"], sum(v for k, v in counts.items() if k.startswith("SM HALT"))))
    if RULE == "new":
        print("  calls of permits in which E of SEC draft 6 (no 'ended' cited version) and E of draft 5 give two "
              "results: %d" % len(sm.E_DIFF))
    print("  codes of sm_model in this run: " + ", ".join("%s %d" % (c, n) for c, n in sorted(sm.CODES_SEEN.items())))
    if not found:
        print("  RESULT: the two programs agree on each candidate in these bounds")
    for c in sorted(found, key=lambda c: found[c][0]):
        ln, steps, det = found[c]
        print("  DISAGREEMENT (%d cases): %s" % (counts[c], c))
        print("    shortest trace (%d items):" % ln)
        for n, x in enumerate(steps, 1):
            print("      %2d. %s" % (n, x))
        print("    detail: %s" % det)
    return found


FAULTS = {
    "no-v9": "V9.1 accepts each set of causes",
    "rank-swap": "A9: item 4 after item 6",
    "no-count": "count_below is always true",
    "no-waiver": "S4: no waiver",
    "no-3a": "Q14: no item 3a",
    "halt-bound-zero": "the bound La + 3 x Sp is 0 (must reach automatic-bound)",
    "halt-auto-cites-all": "an automatic record cites each held record (must reach automatic-record-limit)",
    "halt-out-refused": "an accepted record with a hard limit leaves as 'refused' (must reach end_cause case 2)",
    "halt-no-q19": "no item 6 (must reach pair-without-disposition)",
    "halt-count-passes": "the guard counts passes, not records (the guard of draft 9; must reach automatic-bound)",
}


def put_fault(f):
    if f == "no-v9":
        sm.required = lambda T, v, ctx, fm, conds, P: frozenset(v.causes)
    elif f == "rank-swap":
        sm.ITEM_RANK[4], sm.ITEM_RANK[6] = 7, 5
    elif f == "no-count":
        sm.count_below = lambda S, p, l: True
    elif f == "no-waiver":
        orig = sm.row_requirements
        sm.row_requirements = lambda T, v, ctx, cfg: (lambda r: ([(k, w, False) for k, w, _ in r[0]], r[1]))(orig(T, v, ctx, cfg))
    elif f == "no-3a":
        sm.no_activation = lambda S, p, l: None
    elif f.startswith("halt-"):
        sm.HALT_FAULTS.add(f[5:])


FAULT_NAME = None

if __name__ == "__main__":
    ORIG_ARGV = list(sys.argv)
    if len(sys.argv) > 2 and sys.argv[1] == "fault":
        FAULT_NAME = sys.argv[2]
        put_fault(sys.argv[2])
        print("FAULT IN sm_model.py: %s (%s)" % (sys.argv[2], FAULTS[sys.argv[2]]))
        sys.argv = [sys.argv[0]] + sys.argv[3:]
    if len(sys.argv) < 2 or sys.argv[1] == "list":
        print("one-range scenarios: " + ", ".join(ONE_RANGE))
        print("adapted to one range: " + ", ".join(ADAPTED))
        for k, v in NOT_RUN.items():
            print("not run: %s (%s)" % (k, v))
        sys.exit(0)
    for a in list(sys.argv):
        if a.startswith("rule="):
            RULE = a[5:]
            sys.argv.remove(a)
        elif a.startswith("mode="):
            sm.DEFAULTS["auto_mode"] = a[5:]
            sm.DEFAULTS["auto_check"] = a[5:] in ("dirty", "list", "list9")
            sys.argv.remove(a)
    ms = int(sys.argv[2]) if len(sys.argv) > 2 else None
    sec = float(sys.argv[3]) if len(sys.argv) > 3 else 900
    import sm_pin
    sm_pin.start(ORIG_ARGV)
    tag = "sm_harness " + sys.argv[1] + ("" if RULE == "table" else " rule=" + RULE)
    if sm.DEFAULTS["auto_mode"] != "full":
        tag += " mode=" + sm.DEFAULTS["auto_mode"]
    if FAULT_NAME:
        tag += " fault=" + FAULT_NAME
    run(sys.argv[1], ms, sec)
    sm_pin.finish(tag)
