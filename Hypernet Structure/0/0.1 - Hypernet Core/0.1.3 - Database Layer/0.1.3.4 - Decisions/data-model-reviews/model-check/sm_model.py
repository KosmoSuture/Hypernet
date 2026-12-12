"""sm_model.py: a conformance model of 0.1.3.7.2 "The Range State Machine", draft 18.

Draft 18 changes in this program (SM 19.26, P21; no result of the step changes in SM): the count of members of a
group envelope above 16 gives group-too-many-members (the model gave field-form before; below 1 is still
field-form, FMT 4.6 step 5). Fault "p21-draft17": the reading of draft 17, group-too-large for 17 records of a
group and for 17 members. group-too-large (Q2, the encoded size) is not in the model (no bytes).

The text of draft 17 follows.

Draft 17 changes in this program (SM 19.23, OpenAI 1 of the fourteenth review): K12a. A keeper input whose record
of K13 would have a cause at height 2^64 - 1 gives number-too-large, after K12 and before K13 (fault "no-k12a":
the record is made with the height 2^64). Before draft 17 the model gave the string "number-too-large" from
build_disp to K13 as if it were a record. The other four height sites (V9.2, E8, A4, A11) had the test already.

The text of draft 16 follows.

Draft 16 changes in this program (FMT draft 17; four codes of malformed items, SM 19.22): (1) a kind-32 payload
with an unknown or a missing required key: steps 4(a) and 4(b) first, type-record-form, also with key 3
(LinkType.unknown, LinkType.missing; fault "kind32-key3-first"); (2) a kind-6 leaf whose length does not fit its
participant (3 items for an object address, 5 for a link address): field-form at step (3) inside idrec (fault
"occ-length-off"); (3) a listed leaf kind two times: identity-record-form at step (4) (IdRec.dup3 for kind 3,
IdRec.dups for the other kinds; fault "dup-kind-ok"); (4) an identity payload with 9 keys or more:
identity-payload-form (the model did this; fault "id-keys-any"). The decision state D of STORE is not in the model
(SM: D holds the same values as S).

The text of draft 15 (amended) follows.

Draft 15 (amended) changes in this program (FMT draft 15, 6.1, steps (2) and (4) inside idrec): the limit of 65
signers (too-many-signers) applies only when the identity record has exactly one leaf of kind 3; two leaves of kind
3 give identity-record-form at the set of kinds (IdRec.dup3 is a second leaf 3; fault "signer-limit-any"); a
made-type set (leaf 2 and leaf 7) gives unsupported-type-making only at an object address; at a link address it is
not the set of a link and gives identity-record-form (fault "type-making-any-address"). S1 and P11: an envelope of
a signer in may_sign that meets no requirement (a surplus signer, D13, position 39) is valid; the model accepted it
since draft 6. Not in the model (no bytes): depth 17 on entry, the errors of an address field (B1 to B3).

The text of draft 14 follows.

Draft 14 changes in this program: S1 tests may_sign as a union (the column of the row and, for a change of keeper,
cur.keeper and h.keeper; the model did this since draft 6; fault "no-union" removes the second part for a link);
key 9 = addr in the signed map of a version (ver_message; fault "no-key9"); V2.5 named as the binding of idd to addr
(fault "no-v25"); FMT draft 14, 9.1: in a kind-32 payload the walk in key order comes first (key 3 gives
unsupported-end-rule at its place), then the rules between fields (max not smaller than min, one cover 1, the names
of consent), each type-record-form (fault "kind32-old-order"). Not in the model (no bytes): the order inside one
payload entry (items, place, salt, payload, payload-too-large) and the shape of a leaf (step 0 inside idrec).

The text of draft 13 follows.

Draft 13 changes in this program (no rule of the step changed; the tests of form quote FMT draft 13): a count below
the minimum of an array gives field-form (causes of a version or an erase record, the signers of leaf 3, members,
records), before the elements of the array; the pver of a keeper input is 1 or larger (FMT 7.5, 13.3); fault
"elements-first" (the elements of an array before its count). S9 and K7f call verify() of SEC 7.2; the model's
verify() hashes the tagged message, the abstract form of H_d(tag, M). Not in the model (no bytes): the set order and
"no element two times" of an array (causes are a frozenset), Q2 as a sum of encoded lengths, depth 17 inside a
payload, record-too-large.

The text of draft 12 follows.

Draft 12 changes in this program (Config.draft = 12, the default): P2 wider (V6.5: a later version of a link type
gives no hard limit; fault "no-p2-wide"); the orders of FMT draft 12 for the fields of this model (an array is
counted before its elements: more than 64 conditions give group-too-many-conditions before the kind of a
condition; payloads 0 to 16, else field-form, when the array is read); A1a counts as the store does, with
count_prefix and the cap 4,096 minus the sum so far (fan_xstar_capped(); the verdict is compared with the full sum).

The text of draft 11 follows.

Draft 11 changes in this program (Config.draft = 11, the default): V6.3b (each address of a fill [1, types] of a
link type record is a root type of S.G, else fill-not-a-type; after V6.3a); the type Result (Accepted, Rejected,
Exhausted, Halt: step_result()); G7a at the load of a manifest (FMT draft 11 amended, 10.3; fault "no-g7a"); K7f by verify() of SEC 7.2 (the model did this); unsupported-type-making in T3 at
step (4) of the order inside idrec (a leaf of kind 2 and a leaf of kind 7), so V3.6 is a second guard; leaf 7
outside 1 to 4 gives identity-record-form; P18 as two conditions (A1a; A4 and A11: the model had both). Fault
"no-v63b".

The text of draft 10 follows.

Draft 10 changes in this program (Config.draft = 10, the default): the early test A1a of P18 (fan(X*) above
Config.p18_bound before each pass gives profile-result-too-large; X* = the entities that in this item get a first
version, a version "ended" or a change of keeper); the list of SM 9.2 with X* for "p" and for "a participant of l"
and without "(p, .) in Y" (auto_mode "list"; "list9" keeps the list of draft 9, "list8" that of draft 8 amended 2);
automatic-bound counted by records (the model did this since draft 8); FMT draft 10: Q3a (each member of a group has
one envelope or more, else group-form), the shape of a log entry (check_log_entry), input kinds other than 64 and 65
rejected by their number. Faults for the new rules: HALT_FAULTS "no-a1a", "xstar-all", "list-no-part-xstar",
"count-passes", "no-q3a", "no-shape".

The text of draft 9 follows.

Draft 9 changes in this program (Config.draft = 9, the default): the list of SM 9.2 as a closure over the inputs of
end_cause and seq_item (auto_mode "list", recomputed from X and Y before each pass; "list8" keeps the list of draft
8 amended 2 for finding H1); V5.4 and V5.5 do not apply to a "replaces" link; S.payload has a row only for a
version that brought a payload entry, and payload_of() gives the row of the largest m <= n; root_named() in V3.7,
V5.8a, S7 and K7d; S9 is verify() of SEC 7.2.

The text of draft 8 follows.

Draft 8 changes in this program (Config.draft = 8, the default): P18 first at A4 and A11 (also before P17); the
working bound of P18 is 4,096; V2.6 "Entity" from the address mark; V4.2 tests max only when it is present; S10
with an eligible signer for each requirement (the model did this already, see README 15); E of clause (d) of permits
takes no envelope whose cited version is "ended" (SEC draft 6); on a change of keeper the keeper requirement of the
row is replaced by one waivable requirement (the model did this already); holds_erased(); P19 (V6.6,
profile-payload-versions, Config.p19_bound = 4,096); "exhausted" is P20. Config.auto_mode: "full" (the literal
A1 to A12), "dirty" (the same result: only the links and pairs whose inputs changed are examined again; checked
against "full" by Config.auto_check), or "list" (the list of SM 9.2 / STORE 5.5 as written; see README 15).

The text of draft 7 follows.

Draft 7 changes in this program (Config.draft = 7, the default; Config.draft = 6 gives the behaviour of draft 6 only
where a comparison needs it): V5.6b replaces-signer-not-identity (the ended signer is V5.6c); cand_cls (V3.5, V3.7,
V6); the initial state S0 (S.ent from the root records, S.head = the database digest); the column "may sign" of
"propose a link" without an ended participant; P18 (more than Config.p18_bound automatic records in one item:
profile-result-too-large, the item is rejected as a whole); the order of the tests of form of FMT draft 7 for the
fields of this model (causes, identity record counts and ranks, lists of values); P17 as a code (T9), not a halt;
the four halts as invariants (halt_invariants()). SEC is draft 5: permits clause (c) only for "accepted" and clause
(d) reads E(S, l, lv) (rule "new"; rule "old" is SEC draft 3).

The text of draft 6 follows.

This program is a tool for proof and test. It is NOT the database. It has no storage, no network and no real
cryptography. It is a literal transcription of the step function of 0.1.3.7.2 section 7 ("SM"), test by test, in
the order of SM, with the code of SM 7.12 for the first test that fails. The policy and key functions come from
0.1.3.7.4 ("SEC"), draft 4. The test data come from 0.1.3.7.1 ("FMT") section 12 and 0.1.3.7.5 ("RQ") section 9.

Abstractions (each one is a limit):
  - No bytes. A record is a Python named tuple with the fields of FMT. A digest is a SHA-256 of a canonical repr.
  - A signature is ("sig", key, digest of the signed map of FMT 8.3). verify() compares. No Ed25519.
  - A payload is an abstract value: IdPayload (kind 33), LinkType (kind 32), LinkPayload (a map of properties),
    or any other hashable value (bytes with no form).
  - The tests of form (T3, FMT 4.6) are only the tests that an abstract record can show (section 7.2 of SM lists
    more: the encoding, the lengths, the byte limits). OtherItem(kind, code) stands for an item whose bytes
    fail a test that this model can not show: the step gives that code at T3.
  - Addresses are tuples of components: an int is a number component, 16 bytes are a link component. The
    address order is the bytewise order of the binary form of FMT 3.3 (abytes()).

Choices where SM is silent or has two readings are marked "CHOICE" with the sentence; the README section 13 lists
them as findings.

Switch (coordinator, 2026-12-08): Config.rule = "old" (SEC draft 3 / early draft 4: clause (c) for reservations
and acceptances; P11 of SM: only the keeper of the anchor signs a proposal; clause (d) reads the first version
"active") or "new" (SEC proposal 14.1: clause (c) only for "accepted"; the keeper of each existing participant may
also sign version 1; clause (d) reads each envelope of each version of the link up to the cited version).
Config.rule = "table" uses a table policy (for the conformance with dm_model8.py, whose policy is a table).
"""
import hashlib
from collections import namedtuple

MAXU = 2 ** 64 - 1
K1 = (1, ())              # policy form 1, body {}: the bytes 82 01 a0 (FMT 7.4)

# ---------------------------------------------------------------------------------------------------------------
# Canonical digest
# ---------------------------------------------------------------------------------------------------------------


def canon(x):
    if isinstance(x, (frozenset, set)):
        return ("{set}",) + tuple(sorted((canon(e) for e in x), key=repr))
    if isinstance(x, dict):
        return ("{map}",) + tuple(sorted(((canon(k), canon(v)) for k, v in x.items()), key=repr))
    if isinstance(x, tuple) and hasattr(x, "_fields"):
        return (type(x).__name__,) + tuple(canon(e) for e in x)
    if isinstance(x, (tuple, list)):
        return tuple(canon(e) for e in x)
    return x


def H(*parts):
    return hashlib.sha256(repr(canon(parts)).encode()).hexdigest()[:32]


# ---------------------------------------------------------------------------------------------------------------
# Addresses (FMT 3)
# ---------------------------------------------------------------------------------------------------------------


def A(text):
    comps = []
    for s in text.split("."):
        if s.startswith("~"):
            comps.append(bytes.fromhex(s[1:]))
        else:
            comps.append(int(s))
    return tuple(comps)


def abytes(a):
    out = b""
    for c in a:
        if isinstance(c, bytes):
            out += b"\x7e" + c
        elif c == 0:
            out += b"\x10"
        else:
            k = (c.bit_length() + 7) // 8
            out += bytes([0x10 + k]) + c.to_bytes(k, "big")
    return out


def atext(a):
    if a is None:
        return "none"
    return ".".join("~" + c.hex()[:8] if isinstance(c, bytes) else str(c) for c in a)


def is_link_addr(a):
    return isinstance(a[-1], bytes)


def anchor_of(a):
    return a[:-1]


def aorder(addrs):
    return sorted(addrs, key=abytes)


# ---------------------------------------------------------------------------------------------------------------
# Records, items, payloads (abstract forms of FMT 7, 9, 13)
# ---------------------------------------------------------------------------------------------------------------

Hdr = namedtuple("Hdr", "n state keeper policy pd pform")                    # FMT 7.4; state "P" "A" "E"
IdRec = namedtuple("IdRec", "addr tref signers first_keeper pd roles made_class rank dup3 dups",
                   defaults=(None, ()))                                            # FMT 6.1 leaves 1..7; dup3: a 2nd leaf 3
Occ = namedtuple("Occ", "name ordinal q q_idd q_rank")                         # a role occurrence (leaf 6)
Ver = namedtuple("Ver", "addr idd hdr causes height sigs idrec gd place")       # kind 1
Disp = namedtuple("Disp", "part link link_idd value causes height pver purpose sig prev")   # kind 2
Erase = namedtuple("Erase", "addr idd causes height")                           # kind 3
Sig = namedtuple("Sig", "alg signer key sig")                                   # FMT 8.2
GroupEnv = namedtuple("GroupEnv", "gkind conds members")                        # kind 4
Request = namedtuple("Request", "records env payloads")                         # kind 64
KeeperInput = namedtuple("KeeperInput", "part link link_idd value pver purpose sig prev")   # kind 65
OtherItem = namedtuple("OtherItem", "kind code")                                # 66, 67, 5, 6, ... or a byte fault
OtherRecord = namedtuple("OtherRecord", "kind")                                 # a record of a kind not 1 or 3
IdPayload = namedtuple("IdPayload", "keys rest valid")                          # kind 33; keys: tuple of (alg, key)
LinkPayload = namedtuple("LinkPayload", "props")                                # a map of properties (Q6)
Role = namedtuple("Role", "name min max fill cover hard")                       # FMT 9.1; fill ("types", (...)) | "any object" | "any link" | "any entity"
LinkType = namedtuple("LinkType", "roles consent sign_n end_rule repl ends_with valid unknown missing",
                      defaults=(False, False))   # kind 32; consent (1,) (2,) (3, names); unknown/missing: a key

VALUES = ("reserved", "accepted", "refused", "released", "ended")
ITEM_RANK = {1: 1, 2: 2, 3: 3, "3a": 4, 4: 5, 5: 6, 6: 7}                     # SM 7.9, the rank of an item


class Halt(Exception):
    pass


DEFAULTS = {"auto_mode": "full", "auto_check": False}
DRAFT_FORM = [13]        # the draft of the tests of form (T3 reads no Config); a runner sets it for a comparison


class Config:
    def __init__(self, rule="new", table=None, draft=12, p18_bound=4096, p19_bound=4096, auto_mode=None,
                 auto_check=None, case2_each_pass=True):
        auto_mode = DEFAULTS["auto_mode"] if auto_mode is None else auto_mode
        auto_check = DEFAULTS["auto_check"] if auto_check is None else auto_check
        self.p19_bound = p19_bound    # P19 (draft 8 amended 2): 4,096 versions with a payload entry
        self.auto_mode = auto_mode    # "full", "dirty" or "list"
        self.auto_check = auto_check  # in "dirty" or "list" mode, compare each choice with "full" (Halt if not)
        self.case2_each_pass = case2_each_pass
        self.rule = rule              # "old", "new" or "table"
        self.table = table or {}      # (participant address, version number) -> False where the table policy refuses
        self.draft = draft            # 7, or 6 for the comparison with the behaviour of draft 6
        self.p18_bound = p18_bound    # P18: 65,536 (SM 9.2); a small value for the test of the bound


def rec_digest(rec):
    return H("rec", rec)


def payload_digest(salt, payload):                       # FMT 7.9, 7.10 (abstract)
    if isinstance(payload, IdPayload):
        dk = H("hn/db/id-keys/v1", payload.keys)
        dr = H("hn/db/payload/v1", salt, payload.rest)
        return H("hn/db/id-payload/v1", dk, dr)
    return H("hn/db/payload/v1", salt, payload)


def id_digest(idrec):
    return H("hn/db/id-root/v1", idrec)


def sign(key, msg):
    return ("sig", key, H(msg))


def verify(alg, key, msg, sig):                          # SEC 7.2 (abstract HN-ED25519-STRICT-1)
    return alg == 1 and sig == ("sig", key, H(msg))


def ver_message(db, e, v):                               # FMT 8.3, tag hn/db/sig-version/v1
    if "no-key9" in HALT_FAULTS:                         # FAULT: the signed map of draft 13 (no addr)
        return ("hn/db/sig-version/v1", db, e.alg, e.signer, e.key, v.idd, v.hdr, H(v.causes), v.height, v.gd)
    return ("hn/db/sig-version/v1", db, e.alg, e.signer, e.key, v.idd, v.hdr, H(v.causes), v.height, v.gd,
            v.addr)                                      # key 9 = addr (FMT draft 14, 8.3)


def disp_message(db, e, d):                              # FMT 8.3, tag hn/db/sig-disposition/v1
    return ("hn/db/sig-disposition/v1", db, e.alg, e.signer, e.key, d.part, d.link, d.link_idd, d.value, d.pver,
            d.purpose, d.prev)


# ---------------------------------------------------------------------------------------------------------------
# The genesis manifest (FMT 10) -- S.G
# ---------------------------------------------------------------------------------------------------------------


def linktype_ok(lt, is_replaces):
    """SM V6.3 and V6.3a (draft 10, amended) on an abstract kind 32 (FMT 9.1, 9.3). Returns None or a code.
    V6.3: the whole FMT pass (FMT 4.6 steps 2 to 5); the first fault gives the code. V6.3a: after the whole FMT pass,
    and only if it passed, the role table of DM D32 for G.replaces_type. The fault "v63a-first" runs V6.3a first."""
    if "v63a-first" in HALT_FAULTS and is_replaces:
        c = v63a(lt)
        if c:
            return c
    c = fmt_linktype(lt)                                                # V6.3
    if c:
        return c
    if is_replaces:                                                     # V6.3a, only after the FMT pass passed
        return v63a(lt)
    return None


def v63a(lt):
    """V6.3a: the role table of DM D32 (FMT 9.3): exactly two roles, "new" then "old", each min 1 and max 1."""
    if not isinstance(lt, LinkType):
        return "replaces-type-form"
    names = [r.name for r in lt.roles]
    if names != ["new", "old"] or any(r.min != 1 or r.max != 1 for r in lt.roles):
        return "replaces-type-form"
    return None


def fmt_linktype(lt):
    """FMT 9.1 (draft 14) on an abstract kind 32: (1) the walk in key order (key 0 roles, each role to full depth;
    key 1 consent, its discriminant and the length of that form; key 2 sign_n; key 3 the end rule:
    unsupported-end-rule; key 4 repl; key 5 ends_with); (2) the rules between fields: (a) max not smaller than min,
    (b) one role with cover 1, (c) each name of consent [3, names] is a role name. Each fault but key 3 gives
    type-record-form. The fault "kind32-old-order" gives the order of draft 13 of this model (the rules before key 3)."""
    if not isinstance(lt, LinkType) or not lt.valid:
        return "type-record-form"
    if "kind32-key3-first" in HALT_FAULTS and lt.end_rule:
        return "unsupported-end-rule"                                   # FAULT: key 3 before steps 4(a), 4(b)
    if getattr(lt, "unknown", False) or getattr(lt, "missing", False):
        return "type-record-form"                                       # FMT 17: steps 4(a), 4(b) first
    names = [r.name for r in lt.roles]
    old = "kind32-old-order" in HALT_FAULTS
    if not (1 <= len(lt.roles) <= 16) or len(set(names)) != len(names) or names != sorted(names):
        return "type-record-form"                                       # key 0: count, set order
    for r in lt.roles:                                                  # key 0: each role, its fields
        if not (0 <= r.min <= 64) or (r.max is not None and not (1 <= r.max <= 64)):
            return "type-record-form"
        if old and r.max is not None and r.max < r.min:
            return "type-record-form"
        if r.cover not in (1, 2):
            return "type-record-form"
        if r.hard is not None and r.hard < 1:
            return "type-record-form"
    if old and not any(r.cover == 1 for r in lt.roles):
        return "type-record-form"
    c = lt.consent                                                      # key 1: discriminant and length
    if c[0] not in (1, 2, 3) or (c[0] == 3 and len(c[1]) < 1):
        return "type-record-form"
    if old and c[0] == 3 and any(n not in names for n in c[1]):
        return "type-record-form"
    if lt.sign_n is not None and lt.sign_n < 1:                         # key 2
        return "type-record-form"
    if lt.end_rule:                                                     # key 3, at its place
        return "unsupported-end-rule"
    if lt.repl is not None and not (1 <= len(lt.repl) <= 64):           # key 4
        return "type-record-form"
    for r in lt.roles:                                                  # rules between fields: (a)
        if r.max is not None and r.max < r.min:
            return "type-record-form"
    if not any(r.cover == 1 for r in lt.roles):                         # (b)
        return "type-record-form"
    if c[0] == 3 and any(n not in names for n in c[1]):                 # (c)
        return "type-record-form"
    return None


class RootEntry:
    def __init__(self, addr, name, made_class, keeper, payload):
        self.addr, self.name, self.made_class, self.keeper, self.payload = addr, name, made_class, keeper, payload
        self.salt = H("salt", addr)
        pd = payload_digest(self.salt, payload)
        idrec = IdRec(addr, None, None, keeper, pd, None, made_class, None)
        self.rec = Ver(addr, id_digest(idrec), Hdr(1, "A", keeper, K1, pd, 1), frozenset(), 0, (), idrec, None, None)
        self.digest = rec_digest(self.rec)


class Genesis:
    def __init__(self, roots, keepers):
        """roots: list of (address, name, made class, keeper, payload); keepers: address -> set of (alg, key)."""
        self.roots = {}
        for addr, name, mc, keeper, payload in roots:
            self.roots[addr] = RootEntry(addr, name, mc, keeper, payload)
        self.keepers = {a: frozenset(k) for a, k in keepers.items()}
        names = [r.name for r in self.roots.values()]
        if any(r.made_class == "type-making" for r in self.roots.values()):
            raise ValueError("unsupported-type-making")                     # FMT 10.3 G3
        if len(set(names)) != len(names):
            raise ValueError("genesis-form")                                # G4
        self.replaces_type = None
        for r in self.roots.values():
            if r.name == "replaces":
                if r.made_class != "link":
                    raise ValueError("genesis-form")                        # G4
                self.replaces_type = r.addr
        for r in self.roots.values():
            if r.made_class == "link":
                c = linktype_ok(r.payload, r.addr == self.replaces_type)    # G7
                if c:
                    raise ValueError(c)
        if "no-g7a" not in HALT_FAULTS:                                 # G7a (FMT draft 11 amended, 10.3)
            for r in sorted(self.roots.values(), key=lambda r: abytes(r.addr)):
                if r.made_class == "link":
                    for role in r.payload.roles:
                        if isinstance(role.fill, tuple) and role.fill[0] == "types":
                            for t in sorted(role.fill[1], key=abytes):
                                if t not in self.roots:
                                    raise ValueError("fill-not-a-type")
        need = set(r.keeper for r in self.roots.values())
        if need != set(self.keepers):
            raise ValueError("genesis-form")                                # G8
        self.db = H("hn/db/database/v1", [(r.rec, r.salt, r.payload, r.name) for r in self.roots.values()],
                    sorted(self.keepers.items(), key=lambda x: abytes(x[0])))
        self.range = self.db[2:18]                                          # FMT 10.7 (abstract)


# ---------------------------------------------------------------------------------------------------------------
# The state (SM section 3)
# ---------------------------------------------------------------------------------------------------------------


class Ent:
    __slots__ = ("idd", "idrec", "kind", "tref", "vers", "anchor", "rank", "signers", "roles", "parts")

    def copy(self):
        e = Ent()
        for k in Ent.__slots__:
            setattr(e, k, getattr(self, k))
        e.vers = list(self.vers)
        return e


class State:
    """SM 3.1. A ref to a held record is ("R", address) for a root record, or (position, place); place 0 for a
    record that is not a member."""

    def __init__(self, G):
        self.G = G
        self.range = G.range
        self.items = 0
        self.log = []                      # entries: ("pos", item, position, origin) | ("rej", item, code)
        self.last = 0
        self.rec = {}                      # position -> record, or tuple of members
        self.env = {}
        self.payload = {}                  # (address, n) -> (salt, payload)
        self.keys = {}                     # (address, n) -> (keys, Dr)
        self.ent = {}
        self.erased = set()
        self.seq = {}                      # (p, l) -> list of refs
        self.pairs = set()
        self.below = {}
        self.repl_of = {}
        self.pcount = {}                   # P19: address -> the number of its versions that came with a payload entry
        self.links_of = {}                 # an index: participant -> its links (derived from S.pairs)
        self.head = G.db                   # S0 (SM 3.2): the head before the first entry is the database digest
        for a, r in G.roots.items():       # S0 (SM 3.2): S.ent has one element for each root record
            e = Ent()
            e.idd, e.idrec, e.kind, e.tref = r.rec.idd, r.rec.idrec, "object", None
            e.vers = [("R", a)]
            e.anchor = e.rank = e.signers = e.roles = None
            e.parts = ()
            self.ent[a] = e
            # CHOICE (finding SM7-F1): S0 says S.payload is empty, but tr(T, l) of a link of a root link type reads
            # the payload of the root record. The model keeps the root payloads beside S.payload (the manifest
            # holds them: SM 3.1, S.G); tr() reads them from there.

    def clone(self):
        s = State.__new__(State)
        s.G, s.range, s.items, s.last, s.head = self.G, self.range, self.items, self.last, self.head
        s.log = list(self.log)
        s.rec = dict(self.rec)
        s.env = dict(self.env)
        s.payload = dict(self.payload)
        s.keys = dict(self.keys)
        s.ent = {a: e.copy() for a, e in self.ent.items()}
        s.erased = set(self.erased)
        s.seq = {k: list(v) for k, v in self.seq.items()}
        s.pairs = set(self.pairs)
        s.below = {k: set(v) for k, v in self.below.items()}
        s.repl_of = {k: set(v) for k, v in self.repl_of.items()}
        s.pcount = dict(self.pcount)
        s.links_of = {k: set(v) for k, v in self.links_of.items()}
        return s

    # ---- held records
    def get(self, ref):
        if ref[0] == "R":
            return self.G.roots[ref[1]].rec
        x = self.rec[ref[0]]
        return x if ref[1] == 0 else x[ref[1] - 1]


def is_group(x):
    """A position holds one record (a named tuple) or the tuple of the members of a group."""
    return isinstance(x, tuple) and not hasattr(x, "_fields")


def pos_of(ref):
    return 0 if ref[0] == "R" else ref[0]


def cause_form(T, ref, v_is_member, P):
    """The one form of FMT 7.2 for a held record, from a record at position P (SM V7.1a)."""
    if ref[0] == "R":
        return ("R", ref[1])
    if ref[1] == 0:
        return ("P", ref[0])
    if v_is_member and ref[0] == P:
        return ("G", ref[1])
    return ("M", ref[0], ref[1])


def mkcause(T, ref, v_is_member=False, P=None):
    return (cause_form(T, ref, v_is_member, P), rec_digest(T.get(ref)))


# ---------------------------------------------------------------------------------------------------------------
# The read side (SM section 6)
# ---------------------------------------------------------------------------------------------------------------


def current_version(T, a, c=None):
    """SM 6: of the versions of a that are root records or at or before c, the one with the largest number."""
    if c is None:
        c = T.last
    e = T.ent.get(a)
    if e is None:
        return None
    out = None
    for ref in e.vers:
        if pos_of(ref) <= c:
            out = ref
    return out


def exists(T, a, c=None):
    return current_version(T, a, c) is not None


def named_version(T, a):
    return current_version(T, a, T.last)


def vstate(T, ref):
    return T.get(ref).hdr.state


def ended(T, a, c=None):
    v = current_version(T, a, c)
    return v is not None and vstate(T, v) == "E"


def alive(T, p, c=None):
    return exists(T, p, c) and not ended(T, p, c)


def version_n(T, a, n):
    e = T.ent.get(a)
    if e is None:
        return None
    for ref in e.vers:
        if T.get(ref).hdr.n == n:
            return ref
    return None


def tr(T, l):
    """The link type record of link l: the payload of the version of the type that the type reference names."""
    taddr, tn, _ = T.ent[l].tref
    return type_payload(T, taddr, tn)


def type_payload(T, taddr, tn):
    """The payload of version tn of the type taddr (payload_of)."""
    pl = payload_row(T, taddr, tn)
    return pl[1] if pl else None


def payload_row(T, a, n):
    """payload_of(S, a, n) of SM 3.1 (draft 9; named payload_row here because payload_of(item, place) below gives
    the payload entry of an item): the row of the version with the largest number m <= n that brought a payload entry; for a
    root type with no such row, the payload of its root record in S.G."""
    for m in range(n, 0, -1):
        r = T.payload.get((a, m))
        if r is not None:
            return r
    if a in T.G.roots:
        r = T.G.roots[a]
        return (r.salt, r.payload)
    return None


def root_named(G, a):
    """SM 6 (draft 9): a root record of S.G names a as a keeper (DM D18)."""
    return any(r.keeper == a for r in G.roots.values())


def role_map(lt):
    return {r.name: r for r in lt.roles}


def hard(T, p, l):
    rm = role_map(tr(T, l))
    return any(o.q == p and rm.get(o.name) is not None and rm[o.name].hard is not None for o in T.ent[l].roles)


def seq_at(T, p, l, c=None):
    if c is None:
        c = T.last
    return [r for r in T.seq.get((p, l), ()) if pos_of(r) <= c]


def last_disp(T, p, l, c=None):
    s = seq_at(T, p, l, c)
    return s[-1] if s else None


def current_disposition(T, p, l, c=None):
    d = last_disp(T, p, l, c)
    return T.get(d).value if d is not None else "not known"


def first_active(T, l, c=None):
    if c is None:
        c = T.last
    for ref in T.ent[l].vers:
        if pos_of(ref) <= c and vstate(T, ref) == "A":
            return ref
    return None


def made_class(T, t):
    """SM 6, DM D18b: leaf 7 of the identity record of the type t."""
    e = T.ent.get(t)
    if e is None:
        return None
    return e.idrec.made_class


def cls(T, a):
    """SM 6: "object" if a is a root type; else made_class of the type that the type reference of a names."""
    if a in T.G.roots:
        return "object"
    e = T.ent.get(a)
    if e is None or e.tref is None:
        return None
    return made_class(T, e.tref[0])


def cand_cls(T, v):
    """SM 6 (draft 7): the class of the entity of the version v that a test examines. For version 1: the made class
    of the type version that leaf 2 names (V3.1 to V3.4 found it); else cls(T, a)."""
    if v.hdr.n == 1:
        if v.addr in T.G.roots:
            return "object"
        tref = v.idrec.tref
        return made_class(T, tref[0]) if tref is not None and tref[0] in T.ent else None
    return cls(T, v.addr)


def keys_of(T, w):                                                     # SEC 6.1
    a = T.get(w).addr
    if cls(T, a) != "identity":
        return frozenset()
    k = T.keys.get((a, T.get(w).hdr.n))
    return frozenset(k[0]) if k else frozenset()


def key_valid(T, e, w):                                                # SEC 6.2
    return cls(T, T.get(w).addr) == "identity" and (e.alg, e.key) in keys_of(T, w)


def root_keys(G, s):                                                   # SEC 6.3
    return G.keepers.get(s, frozenset())


def participants(T, l):
    return T.ent[l].parts


def effective_disposition(T, p, l, c):                                # DM D38
    d = current_disposition(T, p, l, c)
    if ended(T, p, c) and d == "reserved":
        return "released"
    if ended(T, p, c) and d == "accepted":
        return "ended" if hard(T, p, l) else "refused"
    return d


def superseded(T, l, c, depth=0):                                     # DM D32, the test with one cut
    if depth > 9:
        raise Halt("superseded-depth")
    for R in aorder(T.repl_of.get(l, ())):
        f = first_active(T, R, c)
        if f is not None and in_force(T, R, pos_of(f), depth + 1):
            return True
    return False


def in_force(T, l, c, depth=0):                                       # DM D39
    v = current_version(T, l, c)
    if v is None or vstate(T, v) != "A":
        return False
    for p in aorder(participants(T, l)):
        if hard(T, p, l) and item2_false(T, p, l, c):
            return False
    if superseded(T, l, c, depth):
        return False
    if tr(T, l).ends_with and any(ended(T, q, c) for q in participants(T, l)):
        return False
    return True


def item2_false(T, p, l, c):
    f = first_active(T, l, c)
    e = effective_disposition(T, p, l, c)
    if e == "accepted":
        return False
    if e == "reserved":
        ld = last_disp(T, p, l, c)
        if f is not None and any(cz[1] == rec_digest(T.get(ld)) and cz[0] == cause_form(T, ld, False, None)
                                 for cz in T.get(f).causes):
            return False
    return True


# ---------------------------------------------------------------------------------------------------------------
# SEC 4.2: permits, with the switch of the coordinator
# ---------------------------------------------------------------------------------------------------------------


E_DIFF = []          # calls of permits in which E of draft 8 and E of draft 7 give two results


def cited_ended(S, vref, s):
    """SEC draft 6: the cited version of the envelope of s on the version vref (the cause of vref that is a version of
    the entity at the address s) has the state 'ended'."""
    v = S.get(vref)
    for cz in v.causes:
        f = cz[0]
        if f[0] == "R":
            continue
        ref = (f[1], 0) if f[0] == "P" else ((f[1], f[2]) if f[0] == "M" else (pos_of(vref), f[1]))
        try:
            r = S.get(ref)
        except (KeyError, IndexError):
            continue
        if isinstance(r, Ver) and r.addr == s:
            return r.hdr.state == "E"
    return False


def holds_erased(S, a):
    """SM 3.1 (draft 8): S.erased[a] and a is not a type (DM D40: a range does not hold a version of a type as
    erased). No step reads it; a read of history does."""
    return a in S.erased and a not in S.G.roots


PERMITS_LOG = None    # a list: (p, l, value, the step of SEC 4.2 that decided, result), when a runner sets it


def permits(S, p, l, lv, value, purpose, cfg):
    r, stepname = _permits(S, p, l, lv, value, purpose, cfg)
    if PERMITS_LOG is not None:
        PERMITS_LOG.append((p, l, value, stepname, r))
    return r


def _permits(S, p, l, lv, value, purpose, cfg):
    if cfg.rule == "table":
        # the policy of dm_model8.py: a table (participant, number of the named version) -> yes / no
        if value not in ("reserved", "accepted"):
            return True, 'table'
        pv = named_version(S, p)
        if pv is None:
            return False, 'table'
        return cfg.table.get((p, S.get(pv).hdr.n), True), 'table'
    if value not in ("reserved", "accepted"):                          # P1
        return True, 'P1'
    if lv not in S.ent[l].vers:                                         # P2
        return False, 'P2'
    pv = named_version(S, p)                                            # P3
    if pv is None:
        return False, 'P3'
    if S.get(pv).hdr.policy != K1:                                      # P4
        return False, 'P4'
    if (value, purpose) not in (("reserved", None), ("accepted", None), ("accepted", "accept again")):   # P5
        return False, 'P5'
    if purpose == "accept again":                                       # P6
        return True, 'P6'
    k = S.get(pv).hdr.keeper                                            # P7
    if k == S.get(lv).hdr.keeper:                                       # P8 (a)
        return True, 'P8'
    if k == S.ent[l].idrec.first_keeper:                                # P9 (b)
        return True, 'P9'
    sg = S.ent[l].signers
    lt = tr(S, l)
    c_ok = k in sg and (lt.sign_n is None or lt.sign_n >= len(sg))     # (c), exact form of SEC 4.2
    if cfg.rule == "new" and value != "accepted":
        c_ok = False                                                    # SEC 14.1 (i): (c) only for "accepted"
    if c_ok:                                                            # P10 (c)
        return True, 'P10'
    if cfg.rule == "new":                                               # SEC 14.1 (ii): E(S, l, lv)
        found = found8 = False
        for ref in S.ent[l].vers:
            for e in S.get(ref).sigs:
                if e.signer == k:
                    found = True
                    if not cited_ended(S, ref, e.signer):               # SEC draft 6: not an "ended" cited version
                        found8 = True
            if ref == lv:
                break
        if found != found8:
            E_DIFF.append((p, l, lv, value))                            # the change of draft 8 decides this call
        r = found8 if cfg.draft >= 8 else found
        return r, ('P11' if r else 'P12')
    if False:
        return False, '-'
    f = first_active(S, l, pos_of(lv))                                  # P11 (d)
    if f is not None and any(e.signer == k for e in S.get(f).sigs):
        return True, 'P11'
    return False, 'P12'


# ---------------------------------------------------------------------------------------------------------------
# The tests of form (SM 7.2; the abstract part of FMT 4.6, 7.3, 7.4, 7.7, 11, 13)
# ---------------------------------------------------------------------------------------------------------------


def leafset_ok(ir):
    s = {1, 4, 5}
    if ir.tref is not None:
        s.add(2)
    if ir.signers is not None:
        s.add(3)
    if getattr(ir, "dup3", None) is not None:
        return False                                                    # two leaves of kind 3: not a set of 6.1
    if getattr(ir, "dups", ()) and "dup-kind-ok" not in HALT_FAULTS:
        return False                                                    # FMT 17: each listed kind one time
    if ir.roles:
        s.add(6)
    if ir.made_class is not None:
        s.add(7)
    return s in ({1, 4, 5, 7}, {1, 2, 4, 5}, {1, 2, 4, 5, 7}, {1, 2, 3, 4, 5, 6})


def cause_value_ok(cz):
    """FMT 7.2 (draft 7): the first item 0 to 3 (cause-form), the length (field-form), each field (a wrong type:
    field-form; out of its interval: cause-form)."""
    form = cz[0] if isinstance(cz, tuple) and cz else None
    if not isinstance(form, tuple) or not form or form[0] not in ("R", "P", "M", "G"):
        return "cause-form"
    n = {"R": 2, "P": 2, "M": 3, "G": 2}[form[0]]
    if len(form) != n or len(cz) != 2:
        return "field-form"
    if form[0] == "R" and not isinstance(form[1], tuple):
        return "field-form"
    if form[0] in ("P", "M") and (not isinstance(form[1], int) or form[1] < 1):
        return "field-form" if not isinstance(form[1], int) else "cause-form"
    if form[0] == "M" and not (isinstance(form[2], int) and 1 <= form[2] <= 16):
        return "cause-form"
    if form[0] == "G" and not (isinstance(form[1], int) and 1 <= form[1] <= 16):
        return "cause-form"
    return None


def form_version(v):
    """FMT 4.6 steps 4 and 5 (draft 7) on an abstract version record: each value in ascending key order (0 addr,
    1 idd, 2 hdr, 3 causes, 4 height, 5 sigs, 6 idrec, 7 gd, 8 place), then the rules 1 to 5 of FMT 7.3."""
    h = v.hdr
    if not isinstance(h, Hdr) or not (1 <= h.n <= MAXU):                # key 2: hdr (7.4), key order 0 to 5
        return "field-form"
    if h.state not in ("P", "A", "E"):
        return "field-form"                                             # a list of values (4.6 step 5)
    if not (isinstance(h.policy, tuple) and len(h.policy) == 2):
        return "field-form"
    if h.policy[0] != 1:
        return "unsupported-policy-form"
    if h.policy[1] != ():
        return "policy-body-form"
    if h.pform != 1:
        return "unsupported-payload-form"
    if "elements-first" in HALT_FAULTS:                                 # FAULT: the elements before the count
        for cz in sorted(v.causes, key=repr):
            c = cause_value_ok(cz)
            if c:
                return c
    if len(v.causes) > 512:                                             # key 3: a count above a limit (FMT 11)
        return "too-many-causes"
    if len(v.causes) < 1 and DRAFT_FORM[0] >= 13:                       # FMT 13: a count below the minimum
        return "field-form"
    for cz in sorted(v.causes, key=repr):
        c = cause_value_ok(cz)
        if c:
            return c
    if not (0 <= v.height <= MAXU):                                     # key 4
        return "field-form"
    if len(v.sigs) > 67:                                                # key 5
        return "too-many-signatures"
    ir = v.idrec
    if ir is not None:                                                  # key 6 (6.1, FMT draft 7 order)
        if ir.roles is not None and len(ir.roles) > 64:
            return "too-many-role-occurrences"
        one3 = getattr(ir, "dup3", None) is None
        if ir.signers is not None and len(ir.signers) > 65 and (one3 or "signer-limit-any" in HALT_FAULTS):
            return "too-many-signers"                                   # FMT 15: only for exactly one leaf 3
        if ir.signers is not None and len(ir.signers) < 1 and DRAFT_FORM[0] >= 13:
            return "field-form"                                         # FMT 13: the signers [] of leaf 3
        if ir.rank is not None:                                         # leaf 3 with its fields
            if ir.rank == 0:
                return "field-form"
            if ir.rank > 8:
                return "rank-too-large"
        for o in ir.roles or ():                                        # each kind-6 leaf with its fields
            if "occ-length-off" not in HALT_FAULTS:                     # FMT 17: 3 items (object) or 5 (link)
                five = o.q_idd is not None or o.q_rank is not None
                if five != is_link_addr(o.q) or (five and (o.q_idd is None or o.q_rank is None)):
                    return "field-form"
            if o.q_rank is not None:
                if o.q_rank == 0:
                    return "field-form"
                if o.q_rank > 8:
                    return "rank-too-large"
        if ir.made_class is not None and ir.made_class not in ("object", "link", "identity", "type-making"):
            return "identity-record-form"                               # leaf 7 outside 1 to 4 (FMT draft 10)
        if not leafset_ok(ir):                                          # then the set of the kinds of leaves
            return "identity-record-form"
        if ir.tref is not None and ir.made_class is not None and DRAFT_FORM[0] >= 11:
            if is_link_addr(v.addr) and "type-making-any-address" not in HALT_FAULTS:
                return "identity-record-form"                           # FMT 15: not the set of a link (rule 2)
            return "unsupported-type-making"                            # step (4) inside idrec (FMT draft 11; P13)
    if v.place is not None and not (1 <= v.place <= 16):               # key 8
        return "field-form"
    if h.n == 1 and v.idrec is None:                                    # FMT 7.3 rule 1
        return "missing-field"
    if h.n > 1 and v.idrec is not None:
        return "field-form"
    if v.idrec is not None:                                             # rule 2: the binding to the identity record
        linkset = ir.roles is not None and len(ir.roles) > 0
        if ir.addr != v.addr or ir.first_keeper != h.keeper or ir.pd != h.pd or id_digest(ir) != v.idd \
                or (is_link_addr(v.addr) != linkset and ir.made_class is None and ir.tref is not None):
            return "identity-record-form"
        if ir.roles and any(o.q == v.addr for o in ir.roles):           # rule 3
            return "participant-self"
    if (v.gd is None) != (v.place is None):                             # rule 4
        return "group-form"
    signers = [e.signer for e in v.sigs]
    if len(set(signers)) != len(signers):                               # rule 5
        return "signature-repeated"
    return None


def form_tests(item):
    """SM 7.2: the tests of form of FMT, in the order of FMT, for an abstract item. Returns a code or None."""
    if isinstance(item, OtherItem):
        if item.code:
            return item.code                                            # a byte fault that this model can not show
        k = item.kind
        if k == 66:
            return "unsupported-foreign-record"
        if k == 67:
            return "unsupported-time-item"
        if k in (5, 6):
            return "unsupported-handoff"
        return "unsupported-record-kind"
    if isinstance(item, KeeperInput):                                   # FMT 13.3
        if not is_link_addr(item.link):
            return "field-form"
        if item.purpose not in ("withdraw", "accept again") or item.sig is None or item.prev is None \
                or item.pver is None:
            return "field-form"
        if not (isinstance(item.pver, int) and item.pver >= 1):         # FMT 7.5: pver is 1 or larger
            return "field-form"
        if item.value not in VALUES or item.purpose not in ("withdraw", "accept again"):
            return "field-form"                                         # a list of values (FMT 4.6 step 5)
        if item.purpose == "withdraw" and item.value not in ("released", "ended", "refused"):
            return "field-form"
        if item.purpose == "accept again" and item.value != "accepted":
            return "field-form"
        return None
    if not isinstance(item, Request):
        return "unsupported-record-kind"
    if not (1 <= len(item.records) <= 16):
        if "p21-draft17" in HALT_FAULTS and item.env is not None and len(item.records) > 16:
            return "group-too-large"                                    # FAULT: P21 of draft 17
        return "field-form"                                             # P21 (draft 18): FMT 4.6 step 5, 13.2
    for r in item.records:                                              # the gate before the inner step 3
        if isinstance(r, OtherRecord):
            return "unsupported-handoff" if r.kind in (5, 6) else "unsupported-record-kind"
        if isinstance(r, Ver):
            c = form_version(r)
            if c:
                return c
        elif isinstance(r, Erase):
            if len(r.causes) > 512:
                return "too-many-causes"
            if len(r.causes) < 1 and DRAFT_FORM[0] >= 13:
                return "field-form"
            for cz in sorted(r.causes, key=repr):
                c = cause_value_ok(cz)
                if c:
                    return c
        else:
            return "unsupported-record-kind"
    if item.env is not None:
        e = item.env
        if not isinstance(e, GroupEnv):
            return "field-form"
        if e.gkind != 1:
            return "unsupported-group-kind"
        if len(e.conds) > 64 and DRAFT_FORM[0] >= 12:                   # FMT 12: the array is counted first
            return "group-too-many-conditions"
        for c in e.conds:
            if c[0] not in ("version", "absent"):
                return "unsupported-condition-kind"
        if len(e.members) > 16:                                         # P21 (draft 18), FMT 11
            return "group-too-large" if "p21-draft17" in HALT_FAULTS else "group-too-many-members"
        if len(e.members) < 1:
            return "field-form"                                         # below the minimum: FMT 4.6 step 5
    if not (0 <= len(item.payloads) <= 16) and DRAFT_FORM[0] >= 12:     # FMT 12, 13.2: when the array is read
        return "field-form"
    # Q1
    if item.env is None:
        if len(item.records) != 1:
            return "group-form"
    else:
        if any(not isinstance(r, Ver) for r in item.records) or len(item.records) != len(item.env.members):
            return "group-form"
    # Q3
    if item.env is not None:
        gd = H("hn/db/group/v1", item.env)
        for k, r in enumerate(item.records, 1):
            if r.gd != gd or r.place != k or item.env.members[k - 1] != (r.idd, r.hdr):
                return "group-form"
        if len(item.records) == 1 and not item.env.conds:
            return "group-form"
    else:
        r = item.records[0]
        if isinstance(r, Ver) and (r.gd is not None or r.place is not None):
            return "group-form"
    # Q3a (FMT draft 10): with env, each member has one envelope or more
    if item.env is not None and "no-q3a" not in HALT_FAULTS:
        if any(not r.sigs for r in item.records):
            return "group-form"
    # Q4, Q4a
    places = [p[0] for p in item.payloads]
    for pl in places:
        if not (1 <= pl <= len(item.records)) or not isinstance(item.records[pl - 1], Ver):
            return "field-form"
    if any(places[i] >= places[i + 1] for i in range(len(places) - 1)):
        return "field-form"
    # Q6
    for place, salt, payload in item.payloads:
        if is_link_addr(item.records[place - 1].addr) and not isinstance(payload, LinkPayload):
            return "link-payload-form"
    return None


def group_digest(env):
    return H("hn/db/group/v1", env)


# ---------------------------------------------------------------------------------------------------------------
# apply (SM 7.10, the table "apply")
# ---------------------------------------------------------------------------------------------------------------


def apply_version(S, P, v, pl, place=0):
    a, n = v.addr, v.hdr.n
    ref = (P, place)
    if n == 1:
        e = Ent()
        e.idd, e.idrec, e.tref = v.idd, v.idrec, v.idrec.tref
        e.vers = []
        if is_link_addr(a):
            e.kind = "link"
            e.anchor = anchor_of(a)
            e.rank = v.idrec.rank
            e.signers = frozenset(v.idrec.signers)
            e.roles = tuple(sorted(v.idrec.roles, key=lambda o: (o.name, o.ordinal)))
            ps = []
            for o in e.roles:
                if o.q not in ps:
                    ps.append(o.q)
            e.parts = tuple(ps)
        else:
            e.kind = "object"
            e.anchor = e.rank = e.signers = e.roles = None
            e.parts = ()
        S.ent[a] = e
        if e.kind == "link":
            S.below.setdefault(e.anchor, set()).add(a)
            for q in e.parts:
                S.pairs.add((q, a))
                S.links_of.setdefault(q, set()).add(a)
            if S.G.replaces_type is not None and e.tref[0] == S.G.replaces_type:
                old = [o.q for o in e.roles if o.name == "old"][0]
                S.repl_of.setdefault(old, set()).add(a)
    S.ent[a].vers.append(ref)
    if pl is not None:                                                  # draft 9: a row only for a payload entry
        S.payload[(a, n)] = pl
        S.pcount[a] = S.pcount.get(a, 0) + 1                            # P19: a version with a payload entry
    if cls(S, a) == "identity":
        if pl is not None and isinstance(pl[1], IdPayload):
            S.keys[(a, n)] = (pl[1].keys, H("hn/db/payload/v1", pl[0], pl[1].rest))
        elif (a, n - 1) in S.keys:
            S.keys[(a, n)] = S.keys[(a, n - 1)]


def apply_record(S, P, rec, pl=None, place=0):
    if isinstance(rec, Ver):
        apply_version(S, P, rec, pl, place)
    elif isinstance(rec, Disp):
        S.seq.setdefault((rec.part, rec.link), []).append((P, place))
    elif isinstance(rec, Erase):
        S.erased.add(rec.addr)
        if rec.addr not in S.G.roots:                                  # DM D40 case 1; a type keeps its payloads
            for n in range(1, S.get(current_version(S, rec.addr)).hdr.n + 1):
                S.payload.pop((rec.addr, n), None)


# ---------------------------------------------------------------------------------------------------------------
# 7.3: the tests of one version
# ---------------------------------------------------------------------------------------------------------------

ROWS = {(None, "P", "link"): "propose", (None, "A", "object"): "make", ("P", "A", "link"): "activate",
        ("P", "E", "link"): "cancel", ("A", "A", "link"): "change", ("A", "A", "object"): "change",
        ("A", "E", "link"): "end", ("A", "E", "object"): "end"}


class Ctx:
    """What test_version found, for the later tests and for required()."""
    pass


def signers_of(T, v, lt, tref):
    """SM table after V5: signers(T, v, TR) (DM D25)."""
    G = T.G
    if tref[0] == G.replaces_type:
        old = [o.q for o in v.idrec.roles if o.name == "old"][0]
        olt = tr(T, old)
        return frozenset(olt.repl or ())
    c = lt.consent
    if c[0] == 1:
        return frozenset([v.hdr.keeper])
    out = set()
    for o in v.idrec.roles:
        if c[0] == 2 or o.name in c[1]:
            nv = named_version(T, o.q)
            if nv is not None:
                out.add(T.get(nv).hdr.keeper)
    if c[0] == 3:
        out.add(v.hdr.keeper)
    return frozenset(out)


def signer_participants(v, lt, replaces=False):
    """The participants that give a signer (DM D25, D26): consent [2] each; [3, names] the listed roles. For a
    "replaces" link, none (draft 9: D25 and D26 do not apply, DM D32)."""
    c = lt.consent
    if c[0] == 1 or replaces:
        return []
    out = []
    for o in sorted(v.idrec.roles, key=lambda o: (o.name, o.ordinal)):
        if (c[0] == 2 or o.name in c[1]) and o.q not in out:
            out.append(o.q)
    return out


def must_exist(lt, o, q):
    """V4.3a: q must exist unless q is an object address, the fill is "any object" or "any entity", and the
    role has no hard limit."""
    r = role_map(lt)[o.name]
    return not ((not is_link_addr(q)) and r.fill in ("any object", "any entity") and r.hard is None)


def test_version(T, v, pl, first_member, conds, single, cfg, P):
    """SM 7.3. Returns a code, or a Ctx with the row."""
    G = T.G
    a, h = v.addr, v.hdr
    cur = named_version(T, a) if a in T.ent else None
    curv = T.get(cur) if cur is not None else None
    ctx = Ctx()
    ctx.cur = cur
    ctx.draft9 = cfg.draft >= 9
    member = v.place is not None
    # V1
    if False:                                                           # V1.1: home_range(a) = S.range (axiom H)
        return "not-home-range"
    if any(isinstance(c, bytes) for c in a[:-1]):                      # V1.2
        return "profile-address-below-link"
    # V2
    if h.n == 1:
        if cur is not None or (is_link_addr(a) and a in T.below.get(anchor_of(a), ())):
            return "address-used"
    if h.n > 1 and cur is None:
        return "entity-not-found"
    # CHOICE (finding SM-F3): "h.n = cur.n + 1; if cur.n = 2^64 - 1, the code is number-too-large". With the
    # 64-bit fields of FMT, n = 2^64 can not be written, so the test always fails at that limit. This model has no
    # bytes; it makes the test fail when cur.n = 2^64 - 1 (the same for V9.2 and E8).
    if h.n > 1 and (curv.hdr.n == MAXU or h.n != curv.hdr.n + 1):
        return "number-too-large" if curv.hdr.n == MAXU else "version-number"
    if h.n > 1 and curv.hdr.state == "E":
        return "entity-ended"
    if h.n > 1 and v.idd != T.ent[a].idd and "no-v25" not in HALT_FAULTS:   # V2.5: idd bound to addr
        return "identity-digest-mismatch"
    kind = "link" if is_link_addr(a) else "object"
    row = ROWS.get((curv.hdr.state if curv else None, h.state, kind))
    if row is None:
        return "state-change-not-permitted"
    kc = h.n > 1 and h.keeper != curv.hdr.keeper
    if kc and h.state != "A":
        return "keeper-change-not-permitted"
    ctx.row, ctx.kc = row, kc
    # V3 (first version only)
    lt = None
    if h.n == 1:
        ir = v.idrec
        if ir.tref is None:
            return "type-reference-missing"
        taddr, tn, tdg = ir.tref
        tref_ref = version_n(T, taddr, tn)
        if tref_ref is None:
            return "type-not-found"
        if rec_digest(T.get(tref_ref)) != tdg:
            return "type-digest-mismatch"
        if taddr not in G.roots:
            return "not-a-type"
        mc = cand_cls(T, v)                                             # V3.5 (draft 7: cand_cls)
        if is_link_addr(a) != (mc == "link"):
            return "type-kind-mismatch"
        if ir.made_class is not None:
            return "identity-record-form"
        if root_named(G, a):                                            # V3.7 (draft 9: root_named)
            if not (h.keeper == a and cand_cls(T, v) == "identity"):     # V3.7 (draft 7: cand_cls)
                return "keeper-address-not-identity"
        ctx.tref_ref = tref_ref
        ctx.mc = mc
    # V4 (first version of a link only)
    if h.n == 1 and kind == "link":
        lt = type_payload(T, taddr, tn)
        rm = role_map(lt)
        occs = sorted(ir.roles, key=lambda o: (o.name, o.ordinal))
        for o in occs:
            if o.name not in rm:
                return "role-not-in-type"
        for r in lt.roles:
            n = sum(1 for o in occs if o.name == r.name)
            if not (r.min <= n and (r.max is None or n <= r.max)):       # draft 8: an absent max is "no limit"
                return "role-count"
        prank = 0
        for o in occs:
            q = o.q
            r = rm[o.name]
            if must_exist(lt, o, q) and not exists(T, q):
                return "participant-not-found"
            f = r.fill
            if f == "any object":
                ok = not is_link_addr(q)
            elif f == "any link":
                ok = is_link_addr(q)
            elif f == "any entity":
                ok = True
            else:
                types = f[1]
                if q in G.roots:
                    ok = q in types
                else:
                    ok = q in T.ent and T.ent[q].tref is not None and T.ent[q].tref[0] in types
                # CHOICE (finding SM-F1): "the type address of q is in the list, or q is a root type and q is in the
                # list". For a root type q, its "type address" does not exist (a root record has no type
                # reference); only the second clause applies.
            if not ok:
                return "participant-type"
            if is_link_addr(q):
                if q not in T.ent:
                    return "participant-not-found"
                if o.q_idd != T.ent[q].idd:
                    return "participant-digest-mismatch"
                if o.q_rank != T.ent[q].rank:
                    return "participant-rank-mismatch"
                if not ir.rank > T.ent[q].rank:
                    return "rank-not-larger"
                prank = max(prank, T.ent[q].rank)
        if lt.repl is not None and not ir.rank < 8:
            return "rank-no-room"
        if ir.rank != prank + 1:
            return "profile-rank-not-smallest"
        if taddr == G.replaces_type:
            names = [o.name for o in occs]
            olds = [o.q for o in occs if o.name == "old"]
            if names.count("new") != 1 or names.count("old") != 1 or len(names) != 2 or not is_link_addr(olds[0]):
                return "replaces-role-map"
            if tr(T, olds[0]).repl is None:
                return "replaces-no-rule"
        ctx.lt = lt
    # V5
    if h.n == 1 and kind == "link":
        an = anchor_of(a)
        if not exists(T, an):
            return "anchor-not-found"
        anv = named_version(T, an)
        if T.get(anv).hdr.state == "E":
            return "anchor-ended"
        if h.keeper != T.get(anv).hdr.keeper:
            return "first-keeper-mismatch"
        sps = signer_participants(v, lt, cfg.draft >= 9 and taddr == G.replaces_type)
        for q in sps:
            if not exists(T, q):
                return "participant-not-found"
        for q in sps:
            if T.get(named_version(T, q)).hdr.state == "E":
                return "participant-ended"
        ctx.repl_ids = []
        if taddr == G.replaces_type:
            old = [o.q for o in ir.roles if o.name == "old"][0]
            ids = aorder(tr(T, old).repl)
            for s in ids:
                nv = named_version(T, s)
                if nv is None:                                          # V5.6a
                    return "replaces-signer-not-found"
                if cfg.draft >= 7 and cls(T, s) != "identity":         # V5.6b (draft 7)
                    return "replaces-signer-not-identity"
                if T.get(nv).hdr.state == "E":                          # V5.6c (V5.6b of draft 6)
                    return "replaces-signer-ended"
            ctx.repl_ids = ids
        if frozenset(ir.signers) != signers_of(T, v, lt, ir.tref):
            return "signers-mismatch"
    if kc:
        if named_version(T, h.keeper) is None and not root_named(G, h.keeper):     # V5.8a (draft 9)
            return "new-keeper-not-found"
        nk = named_version(T, h.keeper)
        if nk is not None and T.get(nk).hdr.state == "E":
            return "new-keeper-ended"
    # V6
    ecls = cand_cls(T, v)                                               # V6 (draft 7: cand_cls)
    is_link_type = a in G.roots and made_class(T, a) == "link"
    if pl is None:
        if not (h.n > 1 and h.pd == curv.hdr.pd):
            return "payload-missing"
    if pl is not None and ecls == "identity":
        if not (isinstance(pl[1], IdPayload) and pl[1].valid
                and (len(pl[1].keys) <= 8 or "id-keys-any" in HALT_FAULTS)):
            return "identity-payload-form"
    if pl is not None and is_link_type:
        c = linktype_ok(pl[1], a == G.replaces_type)
        if c:
            return c
        if cfg.draft >= 11 and "no-v63b" not in HALT_FAULTS:           # V6.3b (draft 11), after V6.3a
            for r in pl[1].roles:                                       # role order (the name order of FMT 9.1)
                if isinstance(r.fill, tuple) and r.fill[0] == "types":
                    for t in aorder(r.fill[1]):
                        if t not in G.roots:
                            return "fill-not-a-type"
    if pl is not None:
        want = payload_digest(pl[0], pl[1]) if ecls == "identity" else H("hn/db/payload/v1", pl[0], pl[1])
        if h.pd != want:
            return "payload-digest"
    if is_link_type and h.n > 1:
        for ref in T.ent[a].vers:
            pv = type_payload(T, a, T.get(ref).hdr.n)
            if isinstance(pv, LinkType) and any(r.hard is not None for r in pv.roles):
                return "profile-type-version"
        if (pl is not None and cfg.draft >= 12 and "no-p2-wide" not in HALT_FAULTS and isinstance(pl[1], LinkType)
                and any(r.hard is not None for r in pl[1].roles)):
            return "profile-type-version"                               # V6.5, P2 wider (draft 12)
    if pl is not None and cfg.draft >= 8 and T.pcount.get(a, 0) > cfg.p19_bound - 1:
        return "profile-payload-versions"                               # V6.6 (P19; earlier members are in T)
    # V7
    held = []
    for cz in sorted(v.causes, key=cause_sort_key):
        ref, code = resolve_cause(T, cz, v, P)
        if code:
            return code
        held.append(ref)
    ctx.held = held
    if row == "activate":
        for p in aorder(participants(T, a)):
            if hard(T, p, a) and not any(T.get(d).value == "reserved" for d in T.seq.get((p, a), ())):
                return "reservation-missing"
    # V8: section 7.4
    code = test_signatures(T, v, ctx, cfg, P)
    if code:
        return code
    # V9
    req = required(T, v, ctx, first_member, conds, P)
    if frozenset(v.causes) != req:
        return "causes-not-exact"
    mh = max(T.get(r).height for r in held) if held else 0
    if mh == MAXU or v.height != mh + 1:
        return "number-too-large" if mh == MAXU else "height-wrong"
    # V10
    if single and row == "activate":
        T1 = T.clone()
        apply_version(T1, P, v, pl)
        T1.rec[P] = v
        T1.last = P
        if not in_force(T1, a, P):
            return "activate-not-in-force"
    return ctx


FORM_ORDER = {"R": 0, "G": 1, "P": 2, "M": 3}                          # FMT 12.6: form 0, form 3, form 1, form 2


def cause_sort_key(cz):
    ref = cz[0]
    tail = tuple(abytes(x) if isinstance(x, tuple) else x for x in ref[1:])
    return (FORM_ORDER.get(ref[0], 9), tail, cz[1])


def resolve_cause(T, cz, v, P):
    """V7.1 a and b for one cause of the version v (also E6 for an erase record: v.place is None).
    Returns (ref, None) or (None, code)."""
    form, dg = cz
    member = getattr(v, "place", None) is not None
    named = None
    if form[0] == "R":
        if form[1] in T.G.roots:
            named = ("R", form[1])
    elif form[0] == "P":
        pos = form[1]
        if pos in T.rec and pos <= T.last:
            x = T.rec[pos]
            named = (pos, 0) if not is_group(x) else "WRONG"
            # CHOICE (finding SM-F2): a form-1 cause that names a position of a group names no one record; the
            # step gives cause-form ("the cause has the one form of FMT 7.2 for the record that it names").
    elif form[0] == "M":
        pos, place = form[1], form[2]
        if pos in T.rec and pos <= T.last:
            x = T.rec[pos]
            if not is_group(x):
                named = "WRONG"
            elif 1 <= place <= len(x):
                named = (pos, place)
    elif form[0] == "G":
        if not member:
            named = "WRONG"                                             # form 3 is only for a member
        elif form[1] < v.place and P in T.rec and is_group(T.rec[P]) and form[1] <= len(T.rec[P]):
            named = (P, form[1])
    if named == "WRONG":
        return None, "cause-form"
    if named is not None and cause_form(T, named, member, P) != form:
        return None, "cause-form"                                       # V7.1a
    if named is None or rec_digest(T.get(named)) != dg:
        return None, "cause-not-held"                                   # V7.1b
    return named, None


# ---------------------------------------------------------------------------------------------------------------
# The requirements of a signature (SM 7.3, the table "The requirements of a signature")
# ---------------------------------------------------------------------------------------------------------------


def row_requirements(T, v, ctx, cfg):
    """Returns (list of requirements, the set "may sign"). A requirement is (kind, who, waivable):
    kind "id" (one identity), "N" (who = (n, signers)), "one" (who = signers)."""
    h = v.hdr
    row = ctx.row
    curv = T.get(ctx.cur) if ctx.cur is not None else None
    reqs, may = [], set()
    if row == "make":
        reqs.append(("id", h.keeper, False))
        may.add(h.keeper)
    elif row == "propose":
        reqs.append(("id", h.keeper, False))
        may.add(h.keeper)
        if cfg.rule == "new":
            # SEC 14.1 (ii): the keeper of the named version of each participant that exists may also sign
            for o in v.idrec.roles:
                nv = named_version(T, o.q)
                if nv is not None and (cfg.draft < 7 or T.get(nv).hdr.state != "E"):   # draft 7: not "ended"
                    may.add(T.get(nv).hdr.keeper)
    else:
        a = v.addr
        sg = T.ent[a].signers if is_link_addr(a) else None
        if row == "activate" or (row == "change" and is_link_addr(a)):
            lt = tr(T, a)
            n = len(sg) if (lt.sign_n is None or lt.sign_n > len(sg)) else lt.sign_n
            reqs.append(("N", (n, sg), False))
            may |= set(sg)
        elif row == "cancel":
            reqs.append(("id", curv.hdr.keeper, True))
            may.add(curv.hdr.keeper)
        elif row == "change":
            # CHOICE (SM 18, choice 10): the keeper requirement on "change, object" with a change of keeper is one
            # requirement, waivable.
            reqs.append(("id", curv.hdr.keeper, ctx.kc))
            may.add(curv.hdr.keeper)
        elif row == "end" and not is_link_addr(a):
            reqs.append(("id", curv.hdr.keeper, True))
            may.add(curv.hdr.keeper)
        elif row == "end":
            reqs.append(("one", sg, False))
            may |= set(sg)
        if ctx.kc and is_link_addr(a):
            reqs.append(("id", curv.hdr.keeper, True))
            if "no-union" not in HALT_FAULTS:
                may.add(curv.hdr.keeper)                                # may_sign: the union (draft 14, S1)
        if ctx.kc:
            reqs.append(("id", h.keeper, False))
            if not ("no-union" in HALT_FAULTS and is_link_addr(a)):
                may.add(h.keeper)
    return reqs, may


def test_signatures(T, v, ctx, cfg, P):
    """SM 7.4.2: S1 to S9 for each envelope in item order, then S10."""
    G = T.G
    reqs, may = row_requirements(T, v, ctx, cfg)
    curv = T.get(ctx.cur) if ctx.cur is not None else None
    has_waiv = any(w for _, _, w in reqs)
    status = {}
    ctx.sig_ids = []
    for e in sorted(v.sigs, key=lambda e: (abytes(e.signer), str(e.key))):
        s = e.signer
        if s not in may:                                                # S1
            return "signature-not-permitted"
        W = [r for r in ctx.held if isinstance(T.get(r), Ver) and T.get(r).addr == s]
        if len(W) > 1:                                                  # S2
            return "signature-identity-cited-twice"
        if W:
            w = W[0]
            if w != named_version(T, s):                                # S3
                return "signature-identity-not-named"
            if cls(T, s) != "identity":                                 # S3a
                return "signature-identity-not-identity"
            if T.get(w).hdr.state == "E" and not (curv is not None and s == curv.hdr.keeper and has_waiv):   # S4
                return "signature-identity-ended"
            if not key_valid(T, e, w):                                  # S5
                return "signature-key-not-in-version"
            st = "waivable-only" if T.get(w).hdr.state == "E" else "valid"
        else:
            if named_version(T, s) is not None:                         # S6
                return "signature-identity-not-cited"
            if not root_named(G, s):                                    # S7 (draft 9: root_named)
                return "signature-identity-unknown"
            if (e.alg, e.key) not in root_keys(G, s):                   # S8
                return "signature-key-not-in-version"
            st = "valid"
        if not verify(e.alg, e.key, ver_message(G.db, e, v), e.sig):    # S9
            return "signature-invalid"
        status[s] = st
        ctx.sig_ids.append(s)
    for kind, who, waiv in reqs:                                        # S10
        if kind == "id":
            st = status.get(who)
            ok = st == "valid" or (st == "waivable-only" and waiv)
        elif kind == "N":
            n, sg = who
            ok = sum(1 for s in sg if status.get(s) == "valid") >= n
        else:
            ok = any(status.get(s) == "valid" for s in who)
        if not ok:
            return "signature-missing"
    return None


def required(T, v, ctx, first_member, conds, P):
    """SM V9.1: the table of DM D43. Returns the set of causes (form, digest)."""
    member = v.place is not None
    out = set()

    def add(ref):
        if ref is not None:
            out.add(mkcause(T, ref, member, P))

    h = v.hdr
    a = v.addr
    if h.n == 1:
        add(ctx.tref_ref)
        if is_link_addr(a):
            lt = ctx.lt
            for o in v.idrec.roles:
                q = o.q
                if is_link_addr(q):
                    add(T.ent[q].vers[0])                               # the first version of each participant link
            for q in signer_participants(v, lt, v.idrec.tref[0] == T.G.replaces_type and ctx.draft9):
                add(named_version(T, q))
            for o in v.idrec.roles:
                if must_exist(lt, o, o.q):
                    add(named_version(T, o.q))
            add(named_version(T, anchor_of(a)))
            if v.idrec.tref[0] == T.G.replaces_type:
                old = [o.q for o in v.idrec.roles if o.name == "old"][0]
                otn = T.ent[old].tref
                add(version_n(T, otn[0], otn[1]))
                for s in ctx.repl_ids:
                    add(named_version(T, s))
    else:
        add(ctx.cur)
        if ctx.row == "activate":
            for p in participants(T, a):
                if hard(T, p, a):
                    rs = [d for d in T.seq.get((p, a), ()) if T.get(d).value == "reserved"]
                    for d in rs:
                        add(d)
        if ctx.kc:
            add(named_version(T, h.keeper))
    for s in ctx.sig_ids:
        add(named_version(T, s))
    if first_member and conds:
        for c in conds:
            if c[0] == "version":
                add(named_version(T, c[1]))
    return frozenset(out)


# ---------------------------------------------------------------------------------------------------------------
# 7.5, 7.6, 7.7, 7.8: the four kinds of request
# ---------------------------------------------------------------------------------------------------------------


def payload_of(item, place):
    for p, salt, pay in item.payloads:
        if p == place:
            return (salt, pay)
    return None


def request_version(S, item, cfg, P):
    v = item.records[0]
    pl = payload_of(item, 1)
    r = test_version(S, v, pl, False, None, True, cfg, P)
    if isinstance(r, str):
        return r
    return [("single", v, pl)]


def request_group(S, item, cfg, P):
    env = item.env
    for c in env.conds:                                                 # G2, TEST 1
        a = c[1]
        if c[0] == "absent" and is_link_addr(a) and not exists(S, anchor_of(a)):
            return "condition-address"
        if False:                                                       # G2b, axiom H
            return "condition-address"
        if c[0] == "version":
            nv = named_version(S, a)
            if nv is None or S.get(nv).hdr.n != c[2]:
                return "condition-false"
        if c[0] == "absent":
            if (a in S.ent) or (is_link_addr(a) and a in S.below.get(anchor_of(a), ())):
                return "condition-false"
    T = S
    members = []
    for k, m in enumerate(item.records, 1):                             # G3, TEST 2
        pl = payload_of(item, k)
        r = test_version(T, m, pl, k == 1, env.conds, False, cfg, P)
        if isinstance(r, str):
            return r
        if T is S:
            T = S.clone()
            T.rec[P] = ()
            T.last = P
        T.rec[P] = T.rec[P] + (m,)
        apply_version(T, P, m, pl, k)
        members.append((m, pl, r))
    for m, pl, r in members:                                            # G4, TEST 3
        if r.row == "activate" and not in_force(T, m.addr, P):
            return "group-activate-not-in-force"
    for m, pl, r in members:                                            # G5, TEST 4
        if m.hdr.n == 1 and is_link_addr(m.addr) and ended(T, anchor_of(m.addr), P):
            return "group-anchor-ended"
    return [("group", env, [(m, pl) for m, pl, r in members])]


def request_erase(S, item, cfg, P):
    x = item.records[0]
    a = x.addr
    if False:                                                           # E1, axiom H
        return "not-home-range"
    if not exists(S, a):                                                # E2
        return "entity-not-found"
    if x.idd != S.ent[a].idd:                                           # E3
        return "identity-digest-mismatch"
    cur = current_version(S, a)
    if S.get(cur).hdr.state != "E":                                     # E4
        return "entity-not-ended"
    if a in S.erased:                                                   # E5
        return "erase-repeated"
    held = []
    for cz in sorted(x.causes, key=cause_sort_key):                     # E6
        ref, code = resolve_cause(S, cz, x, P)
        if code:
            return code
        held.append(ref)
    if frozenset(x.causes) != frozenset([mkcause(S, cur)]):            # E7
        return "causes-not-exact"
    hh = S.get(cur).height
    if hh == MAXU or x.height != hh + 1:                                # E8
        return "number-too-large" if hh == MAXU else "height-wrong"
    return [("single", x, None)]


def keeper_input(S, item, cfg, P):
    p, l = item.part, item.link
    if False:                                                           # K1, axiom H
        return "not-home-range"
    sq = S.seq.get((p, l), [])
    if not sq:                                                          # K2
        return "sequence-not-found"
    if item.link_idd != S.ent[l].idd:                                   # K3
        return "identity-digest-mismatch"
    last = sq[-1]
    if item.prev != rec_digest(S.get(last)):                            # K4
        return "disposition-prev-stale"
    if not exists(S, p) or S.get(named_version(S, p)).hdr.state == "E":   # K5
        return "participant-ended"
    if item.sig.signer != S.get(named_version(S, p)).hdr.keeper:       # K6
        return "signature-not-permitted"
    s = item.sig.signer                                                 # K7
    w = named_version(S, s)
    e = item.sig
    if w is not None:
        if cls(S, s) != "identity":
            return "signature-identity-not-identity"
        if S.get(w).hdr.state == "E":
            return "signature-identity-ended"
        if not key_valid(S, e, w):
            return "signature-key-not-in-version"
    else:
        if not root_named(S.G, s):                                      # K7d (draft 9: root_named)
            return "signature-identity-unknown"
        if (e.alg, e.key) not in root_keys(S.G, s):
            return "signature-key-not-in-version"
    if not verify(e.alg, e.key, disp_message(S.G.db, e, item), e.sig):
        return "signature-invalid"
    if item.purpose == "withdraw":                                      # K8
        x = seq_item(S, p, l, "withdraw", cfg)
        if x is None:
            return "withdraw-not-applicable"
    else:
        lastr = S.get(last)
        cv = current_version(S, l)
        if not (lastr.value == "refused" and lastr.purpose == "withdraw" and not hard(S, p, l)
                and S.get(cv).hdr.state == "A"):                         # K9
            return "accept-again-not-applicable"
        if not permits(S, p, l, cv, "accepted", "accept again", cfg):   # K10
            return "policy-refuses"
        x = seq_item(S, p, l, "accept again", cfg)
    if x is None or item.value != x[1]:                                 # K11
        return "disposition-value-wrong"
    want = S.get(last).pver if x[0] == 1 else S.get(named_version(S, p)).hdr.n
    if item.pver != want:                                               # K12
        return "disposition-pver-wrong"
    rec = build_disp(S, p, l, x[0], x[1], keeper=item, test_height=False)
    if rec.height - 1 == MAXU and "no-k12a" not in HALT_FAULTS:         # K12a: the largest height of the causes
        return "number-too-large"
    return [("single", rec, None)]                                      # K13


# ---------------------------------------------------------------------------------------------------------------
# 7.9 and 7.10: the automatic phase and the records that the range makes
# ---------------------------------------------------------------------------------------------------------------


def seq_item(S, p, l, inp, cfg):
    """SM 7.9, seq_item. Returns None or (item, value)."""
    d = current_disposition(S, p, l)                                    # Q1
    cv = current_version(S, l)
    ls = S.get(cv).hdr.state
    hd = hard(S, p, l)                                                  # Q2
    out = "ended" if hd and "out-refused" not in HALT_FAULTS else "refused"
    ld = last_disp(S, p, l)
    w = ld is not None and S.get(ld).purpose == "withdraw"
    if inp == "withdraw":                                               # Q3
        if alive(S, p) and d == "reserved":
            return (1, "released")
        if alive(S, p) and d == "accepted":
            return (1, out)
        return None
    if inp == "accept again":                                           # Q7
        if d == "refused" and w and not hd and ls == "A" and alive(S, p) \
                and permits(S, p, l, cv, "accepted", "accept again", cfg):
            return (5, "accepted")
        return None
    if ended(S, p) and d == "reserved":                                 # Q10
        return (2, "released")
    if ended(S, p) and d == "accepted":                                 # Q11
        return (2, out)
    if ls == "E" and d == "reserved":                                   # Q12
        return (3, "released")
    if ls == "E" and d == "accepted":                                   # Q13
        return (3, out)
    if ls == "P" and d == "reserved" and no_activation(S, p, l) is not None:   # Q14
        return ("3a", "released")
    if d == "reserved" and ls == "A" and alive(S, p):                   # Q15
        fa = first_active(S, l)
        if any(cz == mkcause(S, ld) for cz in S.get(fa).causes):
            return (4, "accepted")
    if d == "not known" and ls == "P" and alive(S, p) and hd \
            and permits(S, p, l, cv, "reserved", None, cfg) and count_below(S, p, l):   # Q16
        return (5, "reserved")
    if d == "not known" and ls == "A" and alive(S, p) and not hd \
            and permits(S, p, l, cv, "accepted", None, cfg):            # Q17
        return (5, "accepted")
    if d == "refused" and not hd and not w and ls == "A" and alive(S, p) \
            and permits(S, p, l, cv, "accepted", None, cfg):            # Q18
        return (5, "accepted")
    if d == "not known" and "no-q19" not in HALT_FAULTS:                # Q19
        return (6, "refused")
    return None                                                         # Q20


def count_below(S, p, l):                                               # DM D37
    lt = tr(S, l)
    rm = role_map(lt)
    taddr = S.ent[l].tref[0]
    for o in S.ent[l].roles:
        if o.q != p or rm[o.name].hard is None:
            continue
        rname = o.name
        n = 0
        for m, e in S.ent.items():
            if e.kind != "link" or e.tref[0] != taddr:
                continue
            ltm = tr(S, m)
            rmm = role_map(ltm)
            if rname not in rmm or rmm[rname].hard is None:
                continue
            if not any(oo.q == p and oo.name == rname for oo in e.roles):
                continue
            if current_disposition(S, p, m) in ("reserved", "accepted"):
                n += 1
        if not n < rm[rname].hard:
            return False
    return True


def no_activation(S, p, l):
    """SM 7.9 (DM D36a, the list "no activation"): the record of the first true fact, or None."""
    for R in aorder(S.repl_of.get(l, ())):                              # N1
        f = first_active(S, R)
        if f is not None and in_force(S, R, pos_of(f)):
            return f
    if tr(S, l).ends_with:                                              # N2
        for q in aorder(participants(S, l)):
            if ended(S, q):
                return current_version(S, q)
    for q in aorder(participants(S, l)):                                # N3
        if q == p or not hard(S, q, l):
            continue
        if ended(S, q):
            return current_version(S, q)
        e = last_disp(S, q, l)
        if e is not None and S.get(e).value in ("released", "refused"):
            return e
    return None


def end_cause(S, l):
    """SM 7.9, end_cause: C1 to C4. Returns a ref or None."""
    if tr(S, l).ends_with:                                              # C1
        for q in aorder(participants(S, l)):
            if ended(S, q):
                return current_version(S, q)
    for p in aorder(participants(S, l)):                                # C2
        if hard(S, p, l) and item2_false(S, p, l, S.last):
            if ended(S, p):
                return current_version(S, p)
            d = last_disp(S, p, l)
            if d is not None and S.get(d).value in ("released", "ended"):
                return d
            raise Halt("end-cause-case-2-without-record")
    for R in aorder(S.repl_of.get(l, ())):                              # C3
        f = first_active(S, R)
        if f is not None and in_force(S, R, pos_of(f)):
            return f
    return None                                                         # C4


HALT_FAULTS = set()      # planted faults for the check that the halt invariants can fail (W2c)


def finish_causes(S, refs):
    if "auto-cites-all" in HALT_FAULTS:                                 # FAULT: cite each held single record
        refs = list(refs) + [(p, 0) for p in S.rec if not is_group(S.rec[p])]
    cs = frozenset(mkcause(S, r) for r in refs if r is not None)
    h = 1 + max(S.get(r).height for r in refs if r is not None)
    if len(cs) > 512:
        raise Halt("automatic-record-limit")                           # SM 7.11
    return cs, h


def end_by_cause(S, l, c):
    cur = current_version(S, l)
    cv = S.get(cur)
    cs, h = finish_causes(S, [cur, c])
    hdr = Hdr(cv.hdr.n + 1, "E", cv.hdr.keeper, cv.hdr.policy, cv.hdr.pd, cv.hdr.pform)
    if hdr.n > MAXU or h > MAXU:
        return "number-too-large"
    return Ver(l, S.ent[l].idd, hdr, cs, h, (), None, None, None)


def build_disp(S, p, l, item, value, keeper=None, test_height=True):
    """SM 7.10, the disposition record."""
    last = last_disp(S, p, l)
    idv = named_version(S, keeper.sig.signer) if keeper is not None else None
    nvp = named_version(S, p)
    cv = current_version(S, l)
    refs = [last]
    if item == 1:
        pver = S.get(last).pver
        refs += [nvp, idv]
    elif item == 2:
        pver = S.get(last).pver
        refs += [current_version(S, p)]
    elif item == 3:
        pver = S.get(last).pver
        refs += [cv]
    elif item == "3a":
        pver = S.get(last).pver
        refs += [no_activation(S, p, l)]
    elif item == 4:
        pver = S.get(last).pver
        refs += [first_active(S, l), cv, nvp]
    elif item == 5:
        pver = S.get(nvp).hdr.n
        refs += [cv, nvp]
        if keeper is not None:
            refs += [idv]
    else:
        pver = S.get(nvp).hdr.n if nvp is not None else None
        refs += [cv, nvp if exists(S, p) else None]
    cs, h = finish_causes(S, refs)
    purpose = keeper.purpose if keeper is not None else None
    sig = keeper.sig if keeper is not None else None
    prev = rec_digest(S.get(last)) if last is not None else None
    if h > MAXU and test_height:
        return "number-too-large"                                       # P17
    return Disp(p, l, S.ent[l].idd, value, cs, h, pver, purpose, sig, prev)


def automatic(S, cfg, info=None, seed=()):
    """SM 7.9: returns a list of the records added (S changes), or a code (T9: P18 profile-result-too-large first,
    then P17 number-too-large). info (a dict) gets the count and the bound La + 3 x Sp of SM 9.1. seed: the records
    of the item (for the modes "dirty" and "list")."""
    added = []
    La = sum(1 for e in S.ent.values() if e.kind == "link" and vstate(S, current_version(S, a_of(S, e))) == "A")
    Sp = len(S.pairs)
    bound = 0 if "bound-zero" in HALT_FAULTS else La + 3 * Sp
    if info is not None:
        info["bound"] = bound
    sel = Selector(S, cfg, seed)
    count = 0                                                           # A0 (P18)
    passes = 0
    while True:                                                         # A1
        passes += 1
        if (passes if "count-passes" in HALT_FAULTS else count) > bound:
            raise Halt("automatic-bound")                               # SM 9.2 (draft 10: counted by records)
        if cfg.draft >= 10 and "no-a1a" not in HALT_FAULTS:             # A1a: the early test of P18
            fan = sel.fan_xstar()
            if info is not None:
                info["fan_max"] = max(info.get("fan_max", 0), fan)
            if fan > cfg.p18_bound:
                if info is not None:
                    info["p18"] = "A1a"
                return "profile-result-too-large"
        if cfg.case2_each_pass:
            check_case2(S)                                              # W2c: end_cause case 2 at each pass
        l, c = sel.step1()                                              # A2, A3 STEP 1
        if l is not None:                                               # A4
            if count == cfg.p18_bound and cfg.draft >= 7:
                if info is not None:
                    info["p18"] = "A4"
                return "profile-result-too-large"                       # P18, first (draft 8: before P17)
            rec = end_by_cause(S, l, c)
            if isinstance(rec, str):
                return rec
            code = add_at_next(S, rec)
            if code:
                return code
            count += 1
            added.append(rec)
            sel.touch(rec)
            continue
        best = sel.step2()                                              # A5 to A10 STEP 2
        if best is not None:                                            # A11
            if count == cfg.p18_bound and cfg.draft >= 7:
                if info is not None:
                    info["p18"] = "A11"
                return "profile-result-too-large"                       # P18, first
            rec = build_disp(S, best[2], best[3], best[1][0], best[1][1])
            if isinstance(rec, str):
                return rec
            code = add_at_next(S, rec)
            if code:
                return code
            count += 1
            added.append(rec)
            sel.touch(rec)
            continue
        if info is not None:
            info["count"] = count
        return added                                                    # A12 STEP 3


def full_step1(S):
    for l in aorder([a for a, e in S.ent.items() if e.kind == "link"]):   # A2: address order
        if vstate(S, current_version(S, l)) != "A":
            continue
        c = end_cause(S, l)                                             # A3
        if c is not None:
            return l, c
    return None, None


def pair_key(S, p, l, x):
    return (ITEM_RANK[x[0]], abytes(p), abytes(S.ent[l].tref[0]), abytes(l))   # A9


def full_step2(S, cfg):
    best = None
    for (p, l) in S.pairs:                                              # A6 (any order: the smallest key wins, SM 5)
        x = seq_item(S, p, l, None, cfg)                                # A7
        if x is not None:                                               # A8
            key = pair_key(S, p, l, x)
            if best is None or key < best[0]:                           # A10
                best = (key, x, p, l)
    return best


class Selector:
    """The choice of step 1 and step 2. "full": SM 7.9 literally. "dirty": only links and pairs whose inputs changed
    since they gave "none" are examined (the inputs of end_cause and seq_item, SM 9.2); the same result as "full"
    if the list of inputs is complete (Config.auto_check compares each choice). "list": the list of SM 9.2 (STORE
    5.5) as written: X (entities with a version in this item) and Y (sequences with a record in this item)."""

    def __init__(self, S, cfg, seed):
        self.S, self.cfg, self.mode = S, cfg, cfg.auto_mode
        if self.mode == "dirty":
            self.DL, self.DP, self.cand = set(), set(), {}
        self.X, self.Y, self.XS = set(), set(), set()                 # X, Y and X* of SM 9.2 (each mode: A1a)
        for rec in seed:
            self.touch(rec)

    def fan_xstar(self):
        """SM 9.2 (draft 10): fan(X*), the number of the pairs (p, l) of S.pairs with p in X*. Draft 12: the store
        counts with count_prefix and the cap 4,096 minus the sum so far; the model compares the two verdicts."""
        full = sum(len(self.S.links_of.get(p, ())) for p in self.XS)
        capped, reads = fan_xstar_capped(self.S, self.XS, self.cfg.p18_bound)
        if (capped > self.cfg.p18_bound) != (full > self.cfg.p18_bound):
            raise Halt("a1a-count-mismatch")
        if reads > self.cfg.p18_bound + 1:
            raise Halt("a1a-reads")
        return full

    def note(self, rec):
        S = self.S
        if isinstance(rec, Ver):
            self.X.add(rec.addr)
            prev = version_n(S, rec.addr, rec.hdr.n - 1) if rec.hdr.n > 1 else None
            kc = prev is not None and S.get(prev).hdr.keeper != rec.hdr.keeper
            if rec.hdr.n == 1 or rec.hdr.state == "E" or kc or "xstar-all" in HALT_FAULTS:
                self.XS.add(rec.addr)                                   # X*: made, ended or a new keeper
        elif isinstance(rec, Disp):
            self.Y.add((rec.part, rec.link))

    def olds_of(self, R):
        e = self.S.ent.get(R)
        if e is None or e.kind != "link" or self.S.G.replaces_type is None or e.tref[0] != self.S.G.replaces_type:
            return []
        return [o.q for o in e.roles if o.name == "old"]

    def list_links(self):
        """SM 9.2, step 1: each link l with l in X, a participant of l in X* (draft 10; X in draft 9), a sequence
        (., l) in Y, or l "old" of a "replaces" link in X. Recomputed from X, X* and Y before each pass."""
        S = self.S
        out = set()
        yl = set(y[1] for y in self.Y)
        part = self.XS if self.mode == "list" else self.X
        for l, e in S.ent.items():
            if e.kind == "link" and (l in self.X or any(q in part for q in e.parts) or l in yl):
                out.add(l)
        for R in self.X:
            out |= set(self.olds_of(R))
        return out

    def mark_link(self, l, seen=None):
        """l changed: l, its pairs, and each link that l supersedes (D32, up the chain of 'replaces')."""
        seen = seen if seen is not None else set()
        if l in seen:
            return
        seen.add(l)
        e = self.S.ent.get(l)
        if e is None or e.kind != "link":
            return
        self.DL.add(l)
        for q in e.parts:
            self.mark_pair((q, l))
        for old in self.olds_of(l):
            self.mark_link(old, seen)

    def mark_pair(self, pq):
        self.DP.add(pq)
        self.cand.pop(pq, None)

    def touch(self, rec):
        S = self.S
        self.note(rec)
        if self.mode != "dirty":
            return
        if isinstance(rec, Ver):
            a = rec.addr
            if a in S.ent and S.ent[a].kind == "link":
                self.mark_link(a)
            for l in S.links_of.get(a, ()):                             # a is a participant: ends, alive, permits,
                self.mark_link(l)                                       # facts 2 and 3 of item 3a, D39
        elif isinstance(rec, Disp):
            p, l = rec.part, rec.link
            self.mark_link(l)                                           # D39 item 2, case 2, fact 3, the pair itself
            for m in S.links_of.get(p, ()):                             # count_below reads (p, m)
                self.mark_pair((p, m))

    def step1(self):
        S = self.S
        if self.mode == "full":
            return full_step1(S)
        if self.mode == "dirty":
            for l in aorder(self.DL):
                if vstate(S, current_version(S, l)) != "A":
                    self.DL.discard(l)
                    continue
                c = end_cause(S, l)
                if c is not None:
                    res = (l, c)
                    break
                self.DL.discard(l)
            else:
                res = (None, None)
        elif self.mode in ("list", "list9"):                            # SM 9.2, draft 10 (draft 9), as written
            res = (None, None)
            for l in aorder(self.list_links()):
                if vstate(S, current_version(S, l)) != "A":
                    continue
                c = end_cause(S, l)
                if c is not None:
                    res = (l, c)
                    break
        else:                                                           # "list8": the list of draft 8 amended 2
            res = (None, None)
            pick = set()
            for l, e in S.ent.items():
                if e.kind != "link":
                    continue
                if l in self.X or any(q in self.X for q in e.parts) or any(y[1] == l for y in self.Y):
                    pick.add(l)
            for R in list(pick):
                pick |= set(self.olds_of(R))
            for l in aorder(pick):
                if vstate(S, current_version(S, l)) != "A":
                    continue
                c = end_cause(S, l)
                if c is not None:
                    res = (l, c)
                    break
        if self.cfg.auto_check and res != full_step1(S):
            raise Halt("auto-mode-mismatch step 1 (%s): %s / full %s" % (self.mode, res, full_step1(S)))
        return res

    def step2(self):
        S, cfg = self.S, self.cfg
        if self.mode == "full":
            return full_step2(S, cfg)
        if self.mode == "dirty":
            for (p, l) in list(self.DP):
                x = seq_item(S, p, l, None, cfg)
                if x is not None:
                    self.cand[(p, l)] = (pair_key(S, p, l, x), x, p, l)
            self.DP.clear()
            best = min(self.cand.values()) if self.cand else None
            if best is not None:
                del self.cand[(best[2], best[3])]
        else:
            best = None
            xs = self.X
            olds = set()
            for R in xs:
                olds |= set(self.olds_of(R))
            yp = set(y[0] for y in self.Y)
            yl = set(y[1] for y in self.Y)
            xst = self.XS
            for (p, l) in S.pairs:
                if self.mode == "list":                                 # SM 9.2, draft 10: each line of the table
                    ok = (p in xst or l in xs or l in yl or l in olds or
                          ("list-no-part-xstar" not in HALT_FAULTS and any(q in xst for q in S.ent[l].parts)))
                elif self.mode == "list9":                              # SM 9.2, draft 9
                    ok = (p in xs or l in xs or any(q in xs for q in S.ent[l].parts) or p in yp or l in yl
                          or l in olds)
                else:                                                   # "list8" (draft 8 amended 2 / H1)
                    ok = p in xs or l in xs or p in yp or l in yl or l in olds
                if not ok:
                    continue
                x = seq_item(S, p, l, None, cfg)
                if x is not None:
                    key = pair_key(S, p, l, x)
                    if best is None or key < best[0]:
                        best = (key, x, p, l)
        if cfg.auto_check:
            f = full_step2(S, cfg)
            if (best is None) != (f is None) or (best is not None and best[0] != f[0]):
                raise Halt("auto-mode-mismatch step 2 (%s): %s / full %s" % (
                    self.mode, best and best[2:], f and f[2:]))
        return best


def fan_xstar_capped(S, XS, bound):
    """SM 9.2 (draft 12), "How the store counts": for each q of X*, count_prefix(T17, AK(q), cap) with cap = bound
    minus the sum so far; count_prefix gives n if n <= cap, else cap + 1, and reads at most cap + 1 keys; stop when
    the sum is above bound. Returns (sum, key reads)."""
    total = reads = 0
    for q in aorder(XS):
        cap = bound - total
        n = len(S.links_of.get(q, ()))
        got = n if n <= cap else cap + 1
        reads += min(n, cap + 1)
        total += got
        if total > bound:
            break
    return total, reads


def check_case2(S):
    """W2c: the halt end-cause-case-2-without-record is unreachable: for each active link, each participant p with
    a hard limit for which item 2 of D39 is false is ended or has a last record 'released' or 'ended'."""
    for l in aorder([a for a, e in S.ent.items() if e.kind == "link"]):
        if vstate(S, current_version(S, l)) != "A":
            continue
        for p in aorder(participants(S, l)):
            if hard(S, p, l) and item2_false(S, p, l, S.last) and not ended(S, p):
                d = last_disp(S, p, l)
                if d is None or S.get(d).value not in ("released", "ended"):
                    raise Halt("end-cause-case-2-without-record")


def a_of(S, e):
    return e.idrec.addr


def add_at_next(S, rec):
    P = S.last + 1
    if P > MAXU:
        return "number-too-large"                                       # P17 (SM 7.11): a code, T9
    S.rec[P] = rec
    apply_record(S, P, rec)
    S.last = P
    S.log.append(("pos", S.items, P, 2))          # step() set S.items to the item number before automatic
    return None


def halt_invariants(S, cfg, result=None):
    """W2c: the four halts of SM as invariants of a reached state (and of the item that reached it).
    Returns a list of the halts that the state reaches."""
    bad = []
    for a, e in S.ent.items():                                          # pair-without-disposition (STORE rule PC)
        if e.kind == "link":
            for q in e.parts:
                if not S.seq.get((q, a)):
                    bad.append("pair-without-disposition %s %s" % (atext(q), atext(a)))
    try:
        check_case2(S)                                                  # end_cause case 2 without a record
    except Halt as h:
        bad.append(str(h))
    for ent in S.log:                                                   # automatic-record-limit
        if ent[0] == "pos" and ent[3] == 2:
            rec = S.rec[ent[2]]
            if len(rec.causes) > 4:                                     # SM 7.10: 4 causes or less (stricter than 512)
                bad.append("automatic-record-limit at position %d (%d causes)" % (ent[2], len(rec.causes)))
    if result is not None and result.info:                              # automatic-bound
        if result.info.get("count", 0) > result.info.get("bound", 0):
            bad.append("automatic-bound")
    return bad


# ---------------------------------------------------------------------------------------------------------------
# 7.1: the top level
# ---------------------------------------------------------------------------------------------------------------

CODES_SEEN = {}


class Result:
    def __init__(self, state, code=None, positions=None, records=None, exhausted=False, info=None):
        self.state = state
        self.info = info or {}
        self.code = code
        self.positions = positions or []       # list of (position, origin, record or tuple of members)
        self.exhausted = exhausted

    @property
    def accepted(self):
        return self.code is None and not self.exhausted


def entry_head(prev, entry):
    """FMT 13.4 (abstract): the digest of an entry chains to the entry before it."""
    return H("hn/db/log-entry/v1", prev, entry)


def reject(S, n, code):
    S2 = S.clone()
    S2.items = n
    S2.log.append(("rej", n, code))
    S2.head = entry_head(S2.head, S2.log[-1])
    CODES_SEEN[code] = CODES_SEEN.get(code, 0) + 1
    return Result(S2, code=code)


def step(S, item, cfg=None):
    """SM 7.1. Returns a Result. S does not change. A halt raises Halt."""
    cfg = cfg or Config()
    if S.items == MAXU:                                                 # T1
        return Result(S, exhausted=True)
    n = S.items + 1                                                     # T2
    r = form_tests(item)                                                # T3
    if r is not None:                                                   # T4
        return reject(S, n, r)
    if S.last == MAXU:                                                  # T4a
        return reject(S, n, "number-too-large")
    P = S.last + 1
    if isinstance(item, KeeperInput):                                   # T5
        r = keeper_input(S, item, cfg, P)
    elif item.env is not None:
        r = request_group(S, item, cfg, P)
    elif isinstance(item.records[0], Ver):
        r = request_version(S, item, cfg, P)
    elif isinstance(item.records[0], Erase):
        r = request_erase(S, item, cfg, P)
    else:
        raise Halt("dispatch")
    if isinstance(r, str):                                              # T6
        return reject(S, n, r)
    S1 = S.clone()                                                      # T7
    S1.items = n
    kind, a, b = r[0]
    places = None if isinstance(item, KeeperInput) else tuple(x[0] for x in item.payloads)
    if kind == "single":
        S1.rec[P] = a
        apply_record(S1, P, a, b)
        S1.last = P
        S1.log.append(("pos", n, P, 1, places))
        positions = [(P, 1, a)]
    else:
        S1.env[P] = a
        S1.rec[P] = tuple(m for m, pl in b)
        S1.last = P
        for k, (m, pl) in enumerate(b, 1):
            apply_version(S1, P, m, pl, k)
        S1.log.append(("pos", n, P, 1, places))
        positions = [(P, 1, S1.rec[P])]
    first = S1.last
    info = {}
    seed = [a] if kind == "single" else [m for m, pl in b]
    auto = automatic(S1, cfg, info, seed)                               # T8
    if isinstance(auto, str):                                           # T9: S, the state before the item
        return reject(S, n, auto)
    for k, rec in enumerate(auto):
        positions.append((first + 1 + k, 2, rec))
    for e in S1.log[len(S.log):]:
        S1.head = entry_head(S1.head, e)
    return Result(S1, positions=positions, info=info)                  # T10


# ---------------------------------------------------------------------------------------------------------------
# Helpers for a party that makes records (used by the runner and the harness)
# ---------------------------------------------------------------------------------------------------------------


class Party:
    """Builds signed records against a state. keys: identity address -> (alg, key) that the party holds."""

    def __init__(self, G):
        self.G = G

    def sign_version(self, v, signers):
        """signers: list of (identity address, key). Returns v with the envelopes."""
        out = []
        for s, key in signers:
            alg, key = key if isinstance(key, tuple) else (1, key)
            e = Sig(alg, s, key, None)
            e = Sig(alg, s, key, sign(key, ver_message(self.G.db, e, v)))
            out.append(e)
        return v._replace(sigs=tuple(sorted(out, key=lambda e: (abytes(e.signer), str(e.key)))))

    def sign_input(self, ki, signer, key):
        alg, key = key if isinstance(key, tuple) else (1, key)
        e = Sig(alg, signer, key, None)
        e = Sig(alg, signer, key, sign(key, disp_message(self.G.db, e, ki)))
        return ki._replace(sig=e)


def height_of(T, causes):
    hs = []
    for cz in causes:
        form = cz[0]
        if form[0] == "R":
            hs.append(0)
        elif form[0] == "P":
            hs.append(T.get((form[1], 0)).height)
        elif form[0] == "M":
            hs.append(T.get((form[1], form[2])).height)
    return hs


def invariant_R26(S, cfg):
    """0.1.3.7.6 R26: after automatic, seq_item and end_cause give none for each pair, and each pair of each
    committed link has a row (is in S.pairs and has a disposition record). Returns a list of faults."""
    bad = []
    for a, e in S.ent.items():
        if e.kind != "link":
            continue
        for q in e.parts:
            if (q, a) not in S.pairs:
                bad.append("pair not in S.pairs: %s %s" % (atext(q), atext(a)))
            if not S.seq.get((q, a)):
                bad.append("pair with no disposition row: %s %s" % (atext(q), atext(a)))
            if seq_item(S, q, a, None, cfg) is not None:
                bad.append("seq_item not none after automatic: %s %s" % (atext(q), atext(a)))
        if vstate(S, current_version(S, a)) == "A" and end_cause(S, a) is not None:
            bad.append("end_cause not none after automatic: %s" % atext(a))
    return bad


def replay(G, S_final):
    """SM 3.2: a replay starts from S0 and applies each committed record with apply, with no test (STORE rule RP).
    Returns the list of the derived fields that differ from the state that the steps made."""
    R = State(G)
    for P in sorted(S_final.rec):
        x = S_final.rec[P]
        if is_group(x):
            R.env[P] = S_final.env.get(P)
            R.rec[P] = x
            R.last = P
            for k, m in enumerate(x, 1):
                apply_version(R, P, m, S_final.payload.get((m.addr, m.hdr.n)) if False else
                              _replay_payload(S_final, m, R), k)
        else:
            R.rec[P] = x
            R.last = P
            apply_record(R, P, x, _replay_payload(S_final, x, R) if isinstance(x, Ver) else None)
    # SM 3.2: after an erase, S.keys of the erased identity can not be made again from a payload; the store keeps
    # them as a part of the state (0.1.3.7.3). The replay takes them from the store.
    for k, v in S_final.keys.items():
        if k[0] in S_final.erased:
            R.keys[k] = v
    diff = []
    for f in ("keys", "seq", "pairs", "below", "repl_of", "erased"):
        if getattr(R, f) != getattr(S_final, f):
            diff.append(f)
    if {a: (e.idd, e.vers, e.tref, e.parts) for a, e in R.ent.items()} != \
            {a: (e.idd, e.vers, e.tref, e.parts) for a, e in S_final.ent.items()}:
        diff.append("ent")
    if {k: v for k, v in R.payload.items() if k[0] not in R.erased} != \
            {k: v for k, v in S_final.payload.items() if k[0] not in S_final.erased}:
        diff.append("payload")
    return diff


def _replay_payload(S_final, v, R):
    """The payload entry that the position entry named: the payload of the version if it differs from the payload
    of the version before it (the store keeps the payload of each position entry, SM 4.3 rule 5)."""
    return S_final.payload.get((v.addr, v.hdr.n))          # draft 9: a row only for a payload entry


def log_entry_fields(S, e):
    """FMT 13.4 (abstract): the keys of a log entry of S.log. 0 range, 1 item, 3 pos, 4 leaf, 5 origin, 6 idg,
    7 code, 8 places."""
    if e[0] == "rej":
        return {0: S.range, 1: e[1], 2: "prev", 6: "idg", 7: e[2]}
    d = {0: S.range, 1: e[1], 2: "prev", 3: e[2], 4: "leaf", 5: e[3]}
    if e[3] == 1:
        d[6] = "idg"
        if len(e) > 4 and e[4] is not None:
            d[8] = e[4]
    return d


def check_log_entry(S, d):
    """FMT 13.4 (draft 10): the value of key 8, then the shape (keys 3, 4, 5 all present and 7 absent, or all
    absent and 7 present), key 6 by its column, key 8 absent for a rejection or origin 2, then the test between
    structures: for origin 1, key 8 present if and only if the record is not a disposition record; each place names
    a record of kind 1 at that position. Returns None or log-entry-form."""
    if 8 in d:
        pl = d[8]
        if not (isinstance(pl, tuple) and len(pl) <= 16 and all(1 <= x <= 16 for x in pl)
                and all(pl[i] < pl[i + 1] for i in range(len(pl) - 1))):
            return "log-entry-form"
    has = [k in d for k in (3, 4, 5)]
    shape_ok = (all(has) and 7 not in d) or (not any(has) and 7 in d)
    if not shape_ok and "no-shape" not in HALT_FAULTS:
        return "log-entry-form"
    if 7 in d:
        if 6 not in d or 8 in d:
            return "log-entry-form"
        return None
    if (d.get(5) == 1) != (6 in d):
        return "log-entry-form"
    if d.get(5) == 2 and 8 in d:
        return "log-entry-form"
    if d.get(5) == 1 and d.get(3) in S.rec:
        x = S.rec[d[3]]
        recs = x if is_group(x) else (x,)
        disp = len(recs) == 1 and isinstance(recs[0], Disp)
        if (8 in d) == disp:
            return "log-entry-form"
        for k in d.get(8, ()):
            if not (1 <= k <= len(recs) and isinstance(recs[k - 1], Ver)):
                return "log-entry-form"
    return None


# ---------------------------------------------------------------------------------------------------------------
# SM 7.1 (draft 11): the type Result
# ---------------------------------------------------------------------------------------------------------------

Accepted = namedtuple("Accepted", "state entries")
Rejected = namedtuple("Rejected", "state entry code")
Exhausted = namedtuple("Exhausted", "state")
HaltR = namedtuple("Halt", "reason")


def step_result(S, item, cfg=None):
    """step() as the type Result of SM 7.1 (draft 11)."""
    try:
        r = step(S, item, cfg)
    except Halt as h:
        return HaltR(str(h))
    if r.exhausted:
        return Exhausted(r.state)
    if r.code is not None:
        return Rejected(r.state, r.state.log[-1], r.code)
    return Accepted(r.state, tuple(r.state.log[len(S.log):]))


def result_ok(S, res):
    """The properties of SM 7.1 for one Result: Accepted has 1 entry or more, all position entries of one item;
    Rejected has one rejection entry with its code and a state whose items, log and head changed and nothing else;
    Exhausted has S, not changed. Returns a list of faults."""
    bad = []
    if isinstance(res, Accepted):
        if not res.entries or any(e[0] != "pos" for e in res.entries) or len(set(e[1] for e in res.entries)) != 1:
            bad.append("Accepted entries")
    elif isinstance(res, Rejected):
        T = res.state
        if res.entry[0] != "rej" or res.entry[2] != res.code or T.log[:-1] != S.log:
            bad.append("Rejected entry")
        if T.items != S.items + 1 or T.head == S.head or T.last != S.last or T.rec != S.rec:
            bad.append("Rejected state")
    elif isinstance(res, Exhausted):
        if res.state is not S:
            bad.append("Exhausted state")
    return bad
