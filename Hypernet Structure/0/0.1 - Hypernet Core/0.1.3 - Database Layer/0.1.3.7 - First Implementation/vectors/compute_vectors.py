#!/usr/bin/env python3
"""compute_vectors.py - test vectors for 0.1.3.7.1 Canonical Formats and Genesis, draft 17 (data model draft 37).

Changes for draft 5: the class of a type is leaf 7 of its identity record (DM D18b); no marks and no
profile table; the keeper of 1.6 is 0.99.1; items 14 to 23 (consent across two keepers, 0.1.3.7.4).
Changes for draft 3: no marks 2 and 3;
the database digest (tag hn/db/database/v1) over the genesis manifest; the identity of the
first range is derived from the database digest; each signed map binds alg, signer and key;
the bodies of kind 64 (request), kind 65 (input of a keeper) and kind 80 (log entry), with a
TEST log chain of 10 items; a small set of form validators with rejection vectors.
Changes for draft 4: the payload of an identity (kind 33) and its digest of two items; the
identity 1.9 is made, ended and erased (items 11 to 13, positions 16 to 18).

This is a CALCULATION TOOL. It is not database code. It uses the Python standard
library only. It computes the bytes that specification 0.1.3.7.1 defines and writes
them to `vectors-output.txt` (complete) and `vectors-section.txt` (the text of section 12).

Each key in this file is a TEST key from a fixed public seed. Do not use them.
Each "random" value is a TEST value from a fixed public seed, so that the output
is the same on each run.

Run:  python compute_vectors.py
"""
import hashlib
import hmac
import os
import random
import functools

# --------------------------------------------------------------------------
# 1. HN-CBOR-1: a small encoder and a strict decoder
# --------------------------------------------------------------------------

def _head(major, n):
    if n < 24:
        return bytes([(major << 5) | n])
    if n < 1 << 8:
        return bytes([(major << 5) | 24, n])
    if n < 1 << 16:
        return bytes([(major << 5) | 25]) + n.to_bytes(2, "big")
    if n < 1 << 32:
        return bytes([(major << 5) | 26]) + n.to_bytes(4, "big")
    if n < 1 << 64:
        return bytes([(major << 5) | 27]) + n.to_bytes(8, "big")
    raise ValueError("number-too-large")


def enc(x):
    """Encode a Python value as HN-CBOR-1."""
    if x is False:
        return b"\xf4"
    if x is True:
        return b"\xf5"
    if x is None:
        return b"\xf6"
    if isinstance(x, int):
        return _head(0, x) if x >= 0 else _head(1, -1 - x)
    if isinstance(x, (bytes, bytearray)):
        return _head(2, len(x)) + bytes(x)
    if isinstance(x, str):
        b = x.encode("utf-8")
        return _head(3, len(b)) + b
    if isinstance(x, (list, tuple)):
        return _head(4, len(x)) + b"".join(enc(i) for i in x)
    if isinstance(x, dict):
        items = sorted((enc(k), enc(v)) for k, v in x.items())
        keys = [k for k, _ in items]
        if len(set(keys)) != len(keys):
            raise ValueError("duplicate key")
        return _head(5, len(items)) + b"".join(k + v for k, v in items)
    raise TypeError(type(x))


class Reject(Exception):
    pass


def dec(data):
    """Strict HN-CBOR-1 decoder. Returns the value or raises Reject."""
    value, pos = _dec_item(data, 0, 1)
    if pos != len(data):
        raise Reject("bytes after the item")
    return value


def _dec_item(d, p, depth):
    if depth > 16:
        raise Reject("nesting")
    if p >= len(d):
        raise Reject("truncated")
    ib = d[p]
    major, info = ib >> 5, ib & 31
    p += 1
    if major == 7:
        if ib == 0xF4:
            return False, p
        if ib == 0xF5:
            return True, p
        if ib == 0xF6:
            return None, p
        raise Reject("forbidden simple value or floating point")
    if major == 6:
        raise Reject("tag")
    if info < 24:
        n = info
    elif info in (24, 25, 26, 27):
        size = 1 << (info - 24)
        if p + size > len(d):
            raise Reject("truncated")
        n = int.from_bytes(d[p:p + size], "big")
        p += size
        low = {24: 24, 25: 1 << 8, 26: 1 << 16, 27: 1 << 32}[info]
        if n < low:
            raise Reject("not the shortest form")
    else:
        raise Reject("indefinite length or reserved")
    if major == 0:
        return n, p
    if major == 1:
        return -1 - n, p
    if major in (2, 3):
        if p + n > len(d):
            raise Reject("truncated")
        raw = bytes(d[p:p + n])
        p += n
        if major == 2:
            return raw, p
        try:
            return raw.decode("utf-8", "strict"), p
        except UnicodeDecodeError:
            raise Reject("invalid UTF-8")
    if major == 4:
        out = []
        for _ in range(n):
            v, p = _dec_item(d, p, depth + 1)
            out.append(v)
        return out, p
    out = {}
    last = None
    for _ in range(n):
        k0 = p
        k, p = _dec_item(d, p, depth + 1)
        if isinstance(k, (list, dict, bool)) or k is None:
            raise Reject("key type")
        kb = bytes(d[k0:p])
        if last is not None and kb <= last:
            raise Reject("keys out of order or duplicate key")
        last = kb
        v, p = _dec_item(d, p, depth + 1)
        out[k] = v
    return out, p


# --------------------------------------------------------------------------
# 2. Digests: H_d(x) = T || SHA-256( L || d || x ),  T = 0x01
# --------------------------------------------------------------------------

def H(domain, x):
    d = domain.encode("ascii")
    assert 1 <= len(d) <= 255
    return b"\x01" + hashlib.sha256(bytes([len(d)]) + d + x).digest()


# --------------------------------------------------------------------------
# 3. Addresses
# --------------------------------------------------------------------------

MAX_COMPONENTS = 64
MAX_ADDRESS_BYTES = 255
HEXLOW = "0123456789abcdef"


def parse_addr(text):
    """Canonical text (with one optional tag `ha:`) -> list of components.
    A component is ('O', number) or ('L', 16 bytes)."""
    if len(text) > 2165:
        raise Reject("address-text-too-long")
    if text.startswith("ha:"):
        text = text[3:]
    parts = text.split(".")
    comps = []
    for s in parts:
        if s.startswith("~"):
            h = s[1:]
            if len(h) != 32 or any(c not in HEXLOW for c in h):
                raise Reject("address-not-canonical")
            comps.append(("L", bytes.fromhex(h)))
        else:
            if s == "" or any(c not in "0123456789" for c in s) or len(s) > 20:
                raise Reject("address-not-canonical")
            if len(s) > 1 and s[0] == "0":
                raise Reject("address-not-canonical")
            n = int(s)
            if n > (1 << 64) - 1:
                raise Reject("address-not-canonical")
            comps.append(("O", n))
    if comps[0][0] != "O":
        raise Reject("address-not-canonical")
    if len(comps) > MAX_COMPONENTS:                       # T3 after the grammar (T2)
        raise Reject("address-too-many-components")
    if len(enc_addr(comps)) > MAX_ADDRESS_BYTES:
        raise Reject("address-too-long")
    return comps


def enc_addr(comps):
    out = b""
    for kind, v in comps:
        if kind == "O":
            if v == 0:
                out += b"\x10"
            else:
                k = (v.bit_length() + 7) // 8
                out += bytes([0x10 + k]) + v.to_bytes(k, "big")
        else:
            out += b"\x7e" + v
    return out


def dec_addr(b):
    """Strict decoder of the binary form."""
    if len(b) == 0 or len(b) > MAX_ADDRESS_BYTES:
        raise Reject("address-too-long" if b else "address-not-canonical")
    comps = []
    p = 0
    while p < len(b):
        lead = b[p]
        p += 1
        if lead == 0x10:
            comps.append(("O", 0))
        elif 0x11 <= lead <= 0x18:
            k = lead - 0x10
            if p + k > len(b) or b[p] == 0:
                raise Reject("address-not-canonical")
            comps.append(("O", int.from_bytes(b[p:p + k], "big")))
            p += k
        elif lead == 0x7E:
            if p + 16 > len(b):
                raise Reject("address-not-canonical")
            comps.append(("L", bytes(b[p:p + 16])))
            p += 16
        else:
            raise Reject("address-not-canonical")
    if len(comps) > MAX_COMPONENTS:
        raise Reject("address-too-many-components")
    if comps[0][0] != "O":
        raise Reject("address-not-canonical")
    return comps


def text_addr(comps):
    return ".".join(str(v) if k == "O" else "~" + v.hex() for k, v in comps)


def cmp_component(a, b):
    """The order of components (proposal 3, G8)."""
    if a[0] != b[0]:
        return -1 if a[0] == "O" else 1
    return (a[1] > b[1]) - (a[1] < b[1])


def cmp_d2(a, b):
    """The order of addresses of data model D2, on lists of components."""
    for x, y in zip(a, b):
        c = cmp_component(x, y)
        if c:
            return c
    return (len(a) > len(b)) - (len(a) < len(b))


def is_prefix(a, b):
    return len(a) <= len(b) and b[:len(a)] == a


def A(text):
    return enc_addr(parse_addr(text))


# --------------------------------------------------------------------------
# 4. Ed25519 (RFC 8032, section 6, reference algorithm) and the strict rule set
# --------------------------------------------------------------------------

P = 2 ** 255 - 19
L_ORDER = 2 ** 252 + 27742317777372353535851937790883648493
D_CONST = -121665 * pow(121666, P - 2, P) % P
SQRT_M1 = pow(2, (P - 1) // 4, P)
IDENTITY = (0, 1, 1, 0)


def _inv(x):
    return pow(x, P - 2, P)


def _padd(p1, p2):
    a = (p1[1] - p1[0]) * (p2[1] - p2[0]) % P
    b = (p1[1] + p1[0]) * (p2[1] + p2[0]) % P
    c = 2 * p1[3] * p2[3] * D_CONST % P
    d = 2 * p1[2] * p2[2] % P
    e, f, g, h = b - a, d - c, d + c, b + a
    return (e * f % P, g * h % P, f * g % P, e * h % P)


def _pmul(s, pt):
    q = IDENTITY
    while s > 0:
        if s & 1:
            q = _padd(q, pt)
        pt = _padd(pt, pt)
        s >>= 1
    return q


def _peq(p1, p2):
    return ((p1[0] * p2[2] - p2[0] * p1[2]) % P == 0 and
            (p1[1] * p2[2] - p2[1] * p1[2]) % P == 0)


def _recover_x(y, sign):
    if y >= P:
        return None
    x2 = (y * y - 1) * _inv(D_CONST * y * y + 1) % P
    if x2 == 0:
        return None if sign else 0
    x = pow(x2, (P + 3) // 8, P)
    if (x * x - x2) % P != 0:
        x = x * SQRT_M1 % P
    if (x * x - x2) % P != 0:
        return None
    if (x & 1) != sign:
        x = P - x
    return x


_GY = 4 * _inv(5) % P
_GX = _recover_x(_GY, 0)
BASE = (_GX, _GY, 1, _GX * _GY % P)


def _compress(pt):
    zi = _inv(pt[2])
    x, y = pt[0] * zi % P, pt[1] * zi % P
    return (y | ((x & 1) << 255)).to_bytes(32, "little")


def _decompress(s):
    if len(s) != 32:
        return None
    y = int.from_bytes(s, "little")
    sign = y >> 255
    y &= (1 << 255) - 1
    x = _recover_x(y, sign)
    if x is None:
        return None
    return (x, y, 1, x * y % P)


def _expand(seed):
    h = hashlib.sha512(seed).digest()
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, h[32:]


def ed_public(seed):
    a, _ = _expand(seed)
    return _compress(_pmul(a, BASE))


def _hmod(b):
    return int.from_bytes(hashlib.sha512(b).digest(), "little") % L_ORDER


def ed_sign(seed, msg):
    a, prefix = _expand(seed)
    pub = _compress(_pmul(a, BASE))
    r = _hmod(prefix + msg)
    rs = _compress(_pmul(r, BASE))
    k = _hmod(rs + pub + msg)
    s = (r + k * a) % L_ORDER
    return rs + s.to_bytes(32, "little")


def _small_order(pt):
    return _peq(_pmul(8, pt), IDENTITY)


def ed_verify_strict(pub, msg, sig):
    """Rule set HN-ED25519-STRICT-1 of specification 0.1.3.7.1."""
    if len(pub) != 32 or len(sig) != 64:
        return False
    rs, ss = sig[:32], sig[32:]
    s = int.from_bytes(ss, "little")
    if s >= L_ORDER:                      # rule 1
        return False
    a_pt = _decompress(pub)               # rule 2 (canonical decoding)
    r_pt = _decompress(rs)
    if a_pt is None or r_pt is None:
        return False
    if _small_order(a_pt) or _small_order(r_pt):   # rule 3
        return False
    k = _hmod(rs + pub + msg)             # rule 4
    return _peq(_pmul(s, BASE), _padd(r_pt, _pmul(k, a_pt)))   # rule 5


def ed_verify_lax(pub, msg, sig):
    """A verifier WITHOUT rules 1 and 3. Used only to show why they exist."""
    rs, ss = sig[:32], sig[32:]
    s = int.from_bytes(ss, "little")
    a_pt, r_pt = _decompress(pub), _decompress(rs)
    if a_pt is None or r_pt is None:
        return False
    k = _hmod(rs + pub + msg)
    return _peq(_pmul(s, BASE), _padd(r_pt, _pmul(k, a_pt)))


# --------------------------------------------------------------------------
# 4a. ChaCha20-Poly1305 (RFC 8439), pure Python, for the continuation token (13.5)
# --------------------------------------------------------------------------
import struct
def _rotl(v, c): return ((v << c) & 0xffffffff) | (v >> (32 - c))
def _qr(s, a, b, c, d):
    s[a] = (s[a] + s[b]) & 0xffffffff; s[d] = _rotl(s[d] ^ s[a], 16)
    s[c] = (s[c] + s[d]) & 0xffffffff; s[b] = _rotl(s[b] ^ s[c], 12)
    s[a] = (s[a] + s[b]) & 0xffffffff; s[d] = _rotl(s[d] ^ s[a], 8)
    s[c] = (s[c] + s[d]) & 0xffffffff; s[b] = _rotl(s[b] ^ s[c], 7)
def chacha20_block(key, counter, nonce):
    st = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574] + list(struct.unpack("<8L", key)) + [counter] + list(struct.unpack("<3L", nonce))
    w = st[:]
    for _ in range(10):
        _qr(w, 0, 4, 8, 12); _qr(w, 1, 5, 9, 13); _qr(w, 2, 6, 10, 14); _qr(w, 3, 7, 11, 15)
        _qr(w, 0, 5, 10, 15); _qr(w, 1, 6, 11, 12); _qr(w, 2, 7, 8, 13); _qr(w, 3, 4, 9, 14)
    return struct.pack("<16L", *[(a + b) & 0xffffffff for a, b in zip(w, st)])
def chacha20_xor(key, counter, nonce, data):
    out = bytearray()
    for i in range(0, len(data), 64):
        ks = chacha20_block(key, counter + i // 64, nonce)
        out += bytes(x ^ y for x, y in zip(data[i:i + 64], ks))
    return bytes(out)
def poly1305(key, msg):
    r = int.from_bytes(key[:16], "little") & 0x0ffffffc0ffffffc0ffffffc0fffffff
    s = int.from_bytes(key[16:], "little"); p = (1 << 130) - 5; acc = 0
    for i in range(0, len(msg), 16):
        n = int.from_bytes(msg[i:i + 16] + b"\x01", "little")
        acc = (acc + n) * r % p
    return ((acc + s) & ((1 << 128) - 1)).to_bytes(16, "little")
def aead_encrypt(key, nonce, plaintext, aad):
    otk = chacha20_block(key, 0, nonce)[:32]
    ct = chacha20_xor(key, 1, nonce, plaintext)
    pad = lambda b: b + bytes((16 - len(b) % 16) % 16)
    mac = pad(aad) + pad(ct) + struct.pack("<QQ", len(aad), len(ct))
    return ct + poly1305(otk, mac)


def aead_open(key, nonce, sealed, aad):
    """ChaCha20-Poly1305 decryption (RFC 8439, 2.8): the tag is tested first; None if it is wrong."""
    ct, tag = sealed[:-16], sealed[-16:]
    otk = chacha20_block(key, 0, nonce)[:32]
    pad = lambda b: b + bytes((16 - len(b) % 16) % 16)
    mac = pad(aad) + pad(ct) + struct.pack("<QQ", len(aad), len(ct))
    if not hmac.compare_digest(poly1305(otk, mac), tag):
        return None
    return chacha20_xor(key, 1, nonce, ct)


# --------------------------------------------------------------------------
# 5. Output helpers. Two outputs:
#    FULL -> vectors-output.txt   (each vector, complete, as hex)
#    DOC  -> vectors-section.txt  (the text of section 12 of the specification)
# --------------------------------------------------------------------------

FULL = []
DOC = []


def doc(line=""):
    DOC.append(line)


def full(line=""):
    FULL.append(line)


def hexlines(b, width=96):
    h = b.hex()
    return [h[i:i + width] for i in range(0, len(h), width)] or [""]


def vec(name, b, digest=None):
    """Write one vector, complete, to the full file."""
    full(f"== {name} ({len(b)} bytes)")
    if digest is not None:
        full(f"   digest: {digest.hex()}")
    for ln in hexlines(b):
        full(ln)
    full()


def first32(b):
    return b[:32].hex()


def docblock(b):
    doc("```")
    for ln in hexlines(b):
        doc(ln)
    doc("```")
    doc()


def trand(label, n=32):
    """A TEST value in place of a random value."""
    return hashlib.sha256(b"hn/db/TEST-RANDOM/" + label.encode()).digest()[:n]


# --------------------------------------------------------------------------
# 6. Self-check of the tool
# --------------------------------------------------------------------------

def _lax_decompress(s):
    """A decoder that does NOT obey RFC 8032, 5.1.3: it reduces y modulo p and
    accepts x = 0 with the sign bit 1. Used only to show why rule 2 exists."""
    y = int.from_bytes(s, "little")
    sign = y >> 255
    y = (y & ((1 << 255) - 1)) % P
    x2 = (y * y - 1) * _inv(D_CONST * y * y + 1) % P
    if x2 == 0:
        return (0, y, 1, 0)
    x = _recover_x(y, sign)
    if x is None:
        return None
    return (x, y, 1, x * y % P)


def ed_verify_lax2(pub, msg, sig):
    """A test WITHOUT rules 1, 2 and 3. Used only to show why they exist."""
    rs, ss = sig[:32], sig[32:]
    s = int.from_bytes(ss, "little")
    a_pt, r_pt = _lax_decompress(pub), _lax_decompress(rs)
    if a_pt is None or r_pt is None:
        return False
    k = _hmod(rs + pub + msg)
    return _peq(_pmul(s, BASE), _padd(r_pt, _pmul(k, a_pt)))


def self_check():
    lines = []
    cases = [
        ("A2 00 01 01 42 11 01", True), ("A5 0A 00 18 64 00 20 00 61 7A 00 62 61 61 00", True),
        ("F6", True), ("18 05", False), ("1A 00 00 FF FF", False), ("58 01 AA", False),
        ("A2 01 00 00 00", False), ("A2 00 00 00 01", False), ("9F 01 FF", False),
        ("F9 3C 00", False), ("C1 00", False), ("F7", False), ("61 FF", False),
        ("A1 00", False), ("00 00", False),
    ]
    ok = 0
    for hx, want in cases:
        raw = bytes.fromhex(hx)
        try:
            v = dec(raw)
            got = True
            assert enc(v) == raw
        except Reject:
            got = False
        assert got == want, hx
        ok += 1
    lines.append(f"HN-CBOR-1, 0.1.3.3.1 section 3.1.1: {ok} of 15 vectors reproduced (3 accept, 12 reject)")
    assert H("hn/manifest/v1", b"").hex() == \
        "01a3a29b7f45c76042e1f397a75d24e25fa56fe2c5d77c85b979dfe5069646c32c"
    assert H("hn/manifest/v1", b"\xa0").hex() == \
        "01a02d7b3cbcd8ab4eeee7b1a87c502c63d192d0dbe821f41add9af2b3cb176b52"
    lines.append("H_d, 0.1.3.3.1 section 3.2.1: 2 of 2 fixtures reproduced")
    ex = [("1.1", "11011101"), ("1.10", "1101110a"), ("1.1.5.42", "110111011105112a"),
          ("1.1.0", "1101110110"), ("1.1.300", "1101110112012c")]
    for t, hx in ex:
        assert A(t).hex() == hx
    lines.append("Address bytes, 0.1.3.3.1 section 2.3: 5 of 5 number examples reproduced")
    rfc = [
        ("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60",
         "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a", "",
         "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
         "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b"),
        ("4ccd089b28ff96da9db6c346ec114e0f5b8a319f35aba624da8cf6ed4fb8a6fb",
         "3d4017c3e843895a92b70aa74d1b7ebc9c982ccf2ec4968cc0cd55f12af4660c", "72",
         "92a009a9f0d4cab8720e820b5f642540a2b27b5416503f8fb3762223ebdb69da"
         "085ac1e43e15996e458f3613d0f11d8c387b2eaeb4302aeeb00d291612bb0c00"),
        ("c5aa8df43f9f837bedb7442f31dcb7b166d38535076f094b85ce3a2e0b4458f7",
         "fc51cd8e6218a1a38da47ed00230f0580816ed13ba3303ac5deb911548908025", "af82",
         "6291d657deec24024827e69c3abe01a30ce548a284743a445e3680d7db5ac3ac"
         "18ff9b538d16f290ae67f760984dc6594a7c15e9716ed28dc027beceea1ec40a"),
    ]
    for sk, pk, msg, sg in rfc:
        sk, msg = bytes.fromhex(sk), bytes.fromhex(msg)
        assert ed_public(sk).hex() == pk
        assert ed_sign(sk, msg).hex() == sg
        assert ed_verify_strict(bytes.fromhex(pk), msg, bytes.fromhex(sg))
        assert not ed_verify_strict(bytes.fromhex(pk), msg + b"x", bytes.fromhex(sg))
    lines.append("Ed25519, RFC 8032 section 7.1: TEST 1, TEST 2 and TEST 3 reproduced "
                 "(public key, signature, accept; a changed message: reject)")
    k = bytes(range(32))
    assert chacha20_block(k, 1, bytes.fromhex("000000090000004a00000000"))[:16].hex() ==         "10f1e7e4d13b5915500fdd1fa32071c4"
    assert poly1305(bytes.fromhex("85d6be7857556d337f4452fe42d506a80103808afb0db2fd4abff6af4149f51b"),
                    b"Cryptographic Forum Research Group").hex() == "a8061dc1305136c6c22b8baf0c0127a9"
    out = aead_encrypt(bytes(range(0x80, 0xa0)), bytes.fromhex("070000004041424344454647"),
                       b"Ladies and Gentlemen of the class of '99: If I could offer you only one tip for the "
                       b"future, sunscreen would be it.", bytes.fromhex("50515253c0c1c2c3c4c5c6c7"))
    assert out[:16].hex() == "d31a8d34648e60db7b86afbc53ef7ec2" and out[-16:].hex() == "1ae10b594f09e26a7e902ecbd0600691"
    lines.append("ChaCha20-Poly1305, RFC 8439 sections 2.3.2, 2.5.2 and 2.8.2: block, Poly1305 tag and AEAD reproduced")
    n_addr, n_pairs = address_property_test()
    lines.append(f"Order of D2 (section 3.4): {n_addr} addresses sorted by D2 and sorted by bytes gave "
                 f"one sequence; {n_pairs} pairs agreed on \"before\" and on \"is a prefix\"")
    lines.append(f"Round trip: each of the {n_addr} addresses decoded to itself from bytes and from text")
    return lines


def address_property_test():
    """Bytewise order of the binary form == the order of D2; prefix-exact."""
    rng = random.Random(20261208)
    link_values = [bytes([i]) * 16 for i in (0, 1, 0x7E, 0xFF)] + \
                  [bytes(15) + b"\x01", b"\x01" + bytes(15)]
    numbers = [0, 1, 2, 10, 255, 256, 257, 65535, 65536, (1 << 32) - 1, 1 << 32,
               (1 << 56) - 1, 1 << 56, (1 << 64) - 1]
    addrs = set()
    while len(addrs) < 4000:
        n = rng.randint(1, 5)
        comps = [("O", rng.choice(numbers))]
        for _ in range(n - 1):
            if rng.random() < 0.35:
                comps.append(("L", rng.choice(link_values)))
            else:
                comps.append(("O", rng.choice(numbers)))
        addrs.add(tuple(comps))
    addrs = [list(a) for a in addrs]
    by_d2 = sorted(addrs, key=functools.cmp_to_key(cmp_d2))
    by_bytes = sorted(addrs, key=enc_addr)
    assert by_d2 == by_bytes
    pairs = 0
    for _ in range(200000):
        a, b = rng.choice(addrs), rng.choice(addrs)
        ea, eb = enc_addr(a), enc_addr(b)
        assert (cmp_d2(a, b) < 0) == (ea < eb)
        assert is_prefix(a, b) == eb.startswith(ea)
        pairs += 1
    for a in addrs:
        assert dec_addr(enc_addr(a)) == a
        assert parse_addr(text_addr(a)) == a
    return len(addrs), pairs


# --------------------------------------------------------------------------
# 7. The structures of the specification (draft 3, data model draft 29)
# --------------------------------------------------------------------------

FMT = 1
K_VERSION, K_DISP, K_ERASE, K_GROUP = 1, 2, 3, 4
K_GENESIS = 16
K_LINKTYPE = 32
K_REQUEST, K_KEEPER_INPUT, K_FOREIGN, K_TIME = 64, 65, 66, 67
K_LOG_ENTRY = 80
PROPOSED, ACTIVE, ENDED = 1, 2, 3
V_RESERVED, V_ACCEPTED, V_REFUSED, V_RELEASED, V_ENDED = 1, 2, 3, 4, 5
POLICY = [1, {}]          # policy form 1, "the keeper only"; its one body is the empty map (7.4)
ALG_ED25519 = 1
C_OBJECT, C_LINK, C_IDENTITY, C_TYPE_MAKING = 1, 2, 3, 4   # the class of a type (DM D18b; leaf 7)
KNOWN_KINDS = {K_VERSION, K_DISP, K_ERASE, K_GROUP, K_GENESIS, K_LINKTYPE, K_REQUEST,
               K_KEEPER_INPUT, K_LOG_ENTRY}


def top(kind, body):
    return [FMT, kind, body]


# --------------------------------------------------------------------------
# 7a. A few form validators (sections 4.4, 4.6, 7.4, 7.5, 9.1, 9.2, 10.1).
#     They are not a complete decoder. They show the new rules of draft 3.
# --------------------------------------------------------------------------

def _is_uint(x):
    return isinstance(x, int) and not isinstance(x, bool) and x >= 0


def check_top(b):
    """Stages 1 and 2 of section 4.6: decode, the start, fmt, kind."""
    v = dec(b)                                           # encoding-not-canonical / encoding-nesting
    if not (isinstance(v, list) and len(v) == 3 and _is_uint(v[0]) and _is_uint(v[1])):
        raise Reject("top-level-form")
    if v[0] != 1:
        raise Reject("unsupported-format")
    k = v[1]
    if k in (5, 6):
        raise Reject("unsupported-handoff")
    if k == K_FOREIGN:
        raise Reject("unsupported-foreign-record")
    if k == K_TIME:
        raise Reject("unsupported-time-item")
    if k not in KNOWN_KINDS:
        raise Reject("unsupported-record-kind")
    if not isinstance(v[2], dict):
        raise Reject("field-form")
    return v


def check_policy(p):
    if not (isinstance(p, list) and len(p) == 2 and _is_uint(p[0])):
        raise Reject("field-form")
    if p[0] != 1:
        raise Reject("unsupported-policy-form")
    if not (isinstance(p[1], dict) and len(p[1]) == 0):
        raise Reject("policy-body-form")


def check_root_class(rec):
    """Leaf 7 of a root record (DM D18b; sections 6.1, 10.3)."""
    leaves = rec[2].get(6, [])
    kinds = [l[0] for l in leaves]
    if kinds != [1, 4, 5, 7]:
        raise Reject("identity-record-form")
    cls = leaves[3][2]
    if not _is_uint(cls) or cls not in (C_OBJECT, C_LINK, C_IDENTITY, C_TYPE_MAKING):
        raise Reject("identity-record-form")
    if cls == C_TYPE_MAKING:
        raise Reject("unsupported-type-making")
    return cls


def check_replaces_roles(lt):
    """The table of DM D32, copied in section 9.3. lt is a decoded kind-32 structure."""
    roles = lt[2][0]
    if [r.get(0) for r in roles] != ["new", "old"]:
        raise Reject("replaces-type-form")
    for r in roles:
        if r.get(1) != 1 or r.get(2) != 1:
            raise Reject("replaces-type-form")


def check_idrec_rule2(rec):
    """Rule 2 of section 7.3, in its order: leaf 1, leaf 4, leaf 5, the identity digest."""
    b = rec[2]
    vals = {l[0]: l[2] for l in b[6] if l[0] != 6}
    if vals.get(1) != b[0] or vals.get(4) != b[2][2] or vals.get(5) != b[2][4]:
        raise Reject("identity-record-form")
    if identity_digest(b[6]) != b[1]:
        raise Reject("identity-record-form")


def check_input(b):
    """Dispatch of an input item (sections 4.4, 13.1): only kinds 64 and 65 are parsed."""
    v = dec(b)
    if not (isinstance(v, list) and len(v) == 3 and _is_uint(v[0]) and _is_uint(v[1])):
        raise Reject("top-level-form")
    if v[0] != 1:
        raise Reject("unsupported-format")
    k = v[1]
    if k in (5, 6):
        raise Reject("unsupported-handoff")
    if k == K_FOREIGN:
        raise Reject("unsupported-foreign-record")
    if k == K_TIME:
        raise Reject("unsupported-time-item")
    if k not in (K_REQUEST, K_KEEPER_INPUT):
        raise Reject("unsupported-record-kind")
    return check_top(b)


def check_entry_shape(body):
    """The first rule between the fields of a log entry (section 13.4)."""
    pos_keys = [k in body for k in (3, 4, 5)]
    if not ((all(pos_keys) and 7 not in body) or (not any(pos_keys) and 7 in body)):
        raise Reject("log-entry-form")


def check_member_sigs(rec):
    """Q3a of section 13.2."""
    if len(rec[2][5]) < 1:
        raise Reject("group-form")


def check_token(b):
    """K-F1 to K-F5 of section 13.5 (the test of form of a read-side token)."""
    if len(b) > 2048:
        raise Reject("token-too-large")
    v = dec(b)
    if not (isinstance(v, list) and len(v) == 3 and _is_uint(v[0]) and _is_uint(v[1])):
        raise Reject("top-level-form")
    if v[0] != 1:
        raise Reject("unsupported-format")
    if v[1] not in (96, 97):                            # K-F2: not a token; the body is not read
        raise Reject("unsupported-record-kind")
    if not isinstance(v[2], dict):
        raise Reject("field-form")
    body = v[2]
    keys = {96: {0}, 97: {0, 1}}[v[1]]
    if any(k not in keys for k in body):
        raise Reject("unknown-field")
    if any(k not in body for k in sorted(keys)):
        raise Reject("missing-field")
    if v[1] == 97:                                      # K-F3 for kind 97
        if not (isinstance(body[0], bytes) and len(body[0]) == 12):
            raise Reject("field-form")
        if not (isinstance(body[1], bytes) and len(body[1]) == 2000):
            raise Reject("field-form")
        return v
    c = body[0]                                         # K-F3 for kind 96
    if not (isinstance(c, list) and len(c) == 2 and c[0] == 1 and isinstance(c[1], list) and len(c[1]) == 1):
        raise Reject("field-form")
    pr = c[1][0]
    if not (isinstance(pr, list) and len(pr) == 2 and isinstance(pr[0], bytes) and len(pr[0]) == 16
            and _is_uint(pr[1])):
        raise Reject("field-form")
    return v


def check_idrec_profile(kinds):
    """Step (4) of the order inside idrec, with the rule of the first program (section 6.1)."""
    sets = [[1, 4, 5, 7], [1, 2, 4, 5], [1, 2, 4, 5, 7]]
    if not (kinds in sets or (kinds[:5] == [1, 2, 3, 4, 5] and 1 <= len(kinds) - 5 <= 64
                              and all(k == 6 for k in kinds[5:]))):
        raise Reject("identity-record-form")
    if 2 in kinds and 7 in kinds:
        raise Reject("unsupported-type-making")


def check_fill_roots(lt, root_addrs):
    """G7a of section 10.3: each address of a fill [1, types] names a root entry of the manifest."""
    for role in lt[2][0]:
        f = role[4]
        if f[0] == 1 and any(a not in root_addrs for a in f[1]):
            raise Reject("fill-not-a-type")


def check_request_records(records):
    """The order of 4.6 and 13.2 for `records`: the count, then for each element the gate, the size."""
    if not 1 <= len(records) <= 16:
        raise Reject("field-form")
    for r in records:
        if not (isinstance(r, list) and len(r) == 3 and r[0] == 1 and _is_uint(r[1])):
            raise Reject("top-level-form")
        if r[1] in (5, 6):
            raise Reject("unsupported-handoff")
        if r[1] not in (1, 3):
            raise Reject("unsupported-record-kind")
        if len(enc(r)) > 262144:
            raise Reject("record-too-large")


def check_conds_count(conds):
    """The count of `conds` before its elements (4.6, step 5)."""
    if len(conds) > 64:
        raise Reject("group-too-many-conditions")
    for c in conds:
        if not (isinstance(c, list) and c and c[0] in (1, 2)):
            raise Reject("unsupported-condition-kind")


def check_count(arr, lo, hi, too_many, below="field-form"):
    """(i) of 4.6, step 5: below the minimum, `below`; above the maximum, the error of section 11."""
    if len(arr) > hi:
        raise Reject(too_many)
    if len(arr) < lo:
        raise Reject(below)


def check_causes(causes):
    """(i) count, (ii) set order, (iii) each cause (4.6, step 5; 7.2)."""
    check_count(causes, 0, 512, "too-many-causes")
    encs = [enc(c) for c in causes]
    if encs != sorted(set(encs)):
        raise Reject("encoding-not-canonical")
    for c in causes:
        if not (isinstance(c, list) and c and c[0] in (0, 1, 2, 3)):
            raise Reject("cause-form")


ROLE_NAME_OK = lambda n: (isinstance(n, str) and 1 <= len(n) <= 63 and n[0] in "abcdefghijklmnopqrstuvwxyz"
                          and n[-1] in "abcdefghijklmnopqrstuvwxyz0123456789"
                          and all(ch in "abcdefghijklmnopqrstuvwxyz0123456789-" for ch in n))


def _addr_ok(b):
    try:
        dec_addr(b)
        return True
    except Reject:
        return False


def check_manifest_kind(item):
    """G2: after fmt 1, the kind is 16, else genesis-form, and the body is not read."""
    if not (isinstance(item, list) and len(item) == 3 and _is_uint(item[0]) and _is_uint(item[1])):
        raise Reject("top-level-form")
    if item[0] != 1:
        raise Reject("unsupported-format")
    if item[1] != K_GENESIS:
        raise Reject("genesis-form")
    if not isinstance(item[2], dict):
        raise Reject("field-form")


def check_manifest_entries(roots, keepers):
    """G2 (arrays, counts) and G2a (the numbered form of each entry) of section 10.3."""
    if not (isinstance(roots, list) and isinstance(keepers, list)):
        raise Reject("genesis-form")
    check_count(roots, 1, 64, "genesis-form", "genesis-form")
    check_count(keepers, 1, 64, "genesis-form", "genesis-form")
    for e in roots:
        if not (isinstance(e, list) and len(e) == 4):                                   # (1)
            raise Reject("genesis-form")
        r = e[0]                                                                         # (2)
        if not (isinstance(r, list) and len(r) == 3 and _is_uint(r[0]) and _is_uint(r[1])):
            raise Reject("genesis-form")
        if r[0] != 1:
            raise Reject("unsupported-format")
        if r[1] != 1:
            raise Reject("genesis-form")
        if not (isinstance(r[2], dict) and isinstance(r[2].get(0), bytes)):              # (3)
            raise Reject("genesis-form")
        if not _addr_ok(r[2][0]):                                                        # (4)
            raise Reject("genesis-form")
        if not (isinstance(e[1], bytes) and len(e[1]) == 32):                            # (5)
            raise Reject("genesis-form")
        if not (isinstance(e[2], bytes) and len(e[2]) <= 1048576):                       # (6)
            raise Reject("genesis-form")
        if not ROLE_NAME_OK(e[3]):                                                       # (7)
            raise Reject("genesis-form")
    for e in keepers:
        if not (isinstance(e, list) and len(e) == 2):                                   # (1)
            raise Reject("genesis-form")
        if not isinstance(e[0], bytes) or not _addr_ok(e[0]):                            # (2), (3)
            raise Reject("genesis-form")
        if not (isinstance(e[1], list) and 1 <= len(e[1]) <= 8):                         # (4)
            raise Reject("genesis-form")
        ke = [enc(k) for k in e[1]]                                                       # (5)
        if ke != sorted(set(ke)):
            raise Reject("encoding-not-canonical")
        if not all(isinstance(k, list) and len(k) == 2 and _is_uint(k[0]) and isinstance(k[1], bytes)
                   for k in e[1]):                                                        # (6)
            raise Reject("genesis-form")


def check_leaf6_value(val):
    """Step (3) of 6.1 for a leaf of kind 6: 3 items for an object address, 5 for a link address."""
    if not (isinstance(val, list) and val and len(val) >= 3 and isinstance(val[2], bytes)):
        raise Reject("field-form")
    is_link = _addr_ok(val[2]) and dec_addr(val[2])[-1][0] == "L"
    if len(val) != (5 if is_link else 3):
        raise Reject("field-form")


def check_cause(c):
    """Section 7.2 with 5.1: a wrong CBOR type is field-form; a wrong length or interval is cause-form."""
    if not (isinstance(c, list) and c and _is_uint(c[0]) and c[0] in (0, 1, 2, 3)):
        raise Reject("cause-form")
    if len(c) != {0: 2, 1: 4, 2: 5, 3: 3}[c[0]]:
        raise Reject("field-form")
    fields = {0: ["D"], 1: ["range", "pos", "D"], 2: ["range", "pos", "place", "D"], 3: ["place", "D"]}[c[0]]
    for name, val in zip(fields, c[1:]):
        if name in ("range", "D"):
            if not isinstance(val, bytes):
                raise Reject("field-form")
            if len(val) != (16 if name == "range" else 33):
                raise Reject("cause-form")
            if name == "D" and val[0] != 1:
                raise Reject("unsupported-digest-algorithm")
        else:
            if not _is_uint(val):
                raise Reject("field-form")
            if (name == "pos" and val < 1) or (name == "place" and not 1 <= val <= 16):
                raise Reject("cause-form")


def check_idrec_steps(leaves):
    """Steps (0) to (4) of the order inside idrec (6.1), with the rule for leaf 3."""
    check_leaf_shapes(leaves)
    if sum(1 for l in leaves if l[0] == 6) > 64:
        raise Reject("too-many-role-occurrences")
    l3 = [l for l in leaves if l[0] == 3]
    if len(l3) == 1 and isinstance(l3[0][2], list) and len(l3[0][2]) == 2 and isinstance(l3[0][2][1], list) \
            and len(l3[0][2][1]) > 65:
        raise Reject("too-many-signers")
    for l in leaves:
        if l[0] == 3 and not (isinstance(l[2], list) and len(l[2]) == 2 and _is_uint(l[2][0])
                              and isinstance(l[2][1], list)):
            raise Reject("field-form")
    check_idrec_profile([l[0] for l in leaves])


def check_signature(pub, msg, sig):
    """The result "no" of the rules of 8.1 is signature-invalid."""
    if not ed_verify_strict(pub, msg, sig):
        raise Reject("signature-invalid")


def check_padded_plaintext(M):
    """After the open of a continuation token (13.5): L is 1,982 or less and the pad is zero."""
    L = int.from_bytes(M[:2], "big")
    if L > 1982 or any(M[2 + L:]):
        raise Reject("field-form")


def check_payload_entry(e):
    """One payload entry of 13.2, in its order."""
    if not (isinstance(e, list) and len(e) == 3):
        raise Reject("field-form")
    if not (_is_uint(e[0]) and e[0] >= 1):
        raise Reject("field-form")
    if not (isinstance(e[1], bytes) and len(e[1]) == 32):
        raise Reject("field-form")
    if not isinstance(e[2], bytes):
        raise Reject("field-form")
    if len(e[2]) > 1048576:
        raise Reject("payload-too-large")


def check_leaf_shapes(leaves):
    """Step (0) of the order inside idrec (6.1)."""
    for l in leaves:
        if not (isinstance(l, list) and len(l) == 3 and _is_uint(l[0]) and isinstance(l[1], bytes)
                and len(l[1]) == 32):
            raise Reject("field-form")


def check_linktype_order(body):
    """Section 9.1: the walk in key order (key 3 at its place), then the rules between fields."""
    if any(k not in (0, 1, 2, 3, 4, 5) for k in body) or any(k not in body for k in (0, 1, 5)):
        raise Reject("type-record-form")                      # 4(a) and 4(b) first
    roles = body.get(0)
    if not isinstance(roles, list) or not 1 <= len(roles) <= 16:
        raise Reject("type-record-form")
    c = body.get(1)
    if not (isinstance(c, list) and c and c[0] in (1, 2, 3) and len(c) == (2 if c[0] == 3 else 1)):
        raise Reject("type-record-form")
    if 3 in body:
        raise Reject("unsupported-end-rule")
    for r in roles:
        if 2 in r and r[2] < r[1]:
            raise Reject("type-record-form")
    if not any(r.get(5) == 1 for r in roles):
        raise Reject("type-record-form")
    if c[0] == 3 and any(n not in [r[0] for r in roles] for n in c[1]):
        raise Reject("type-record-form")


def check_entry_places(body):
    """Key 8 of a log entry (section 13.4): the value (4.6, 4(c)), then the rule between fields (4(d))."""
    if 8 in body:
        pl = body[8]
        if not isinstance(pl, bytes) or len(pl) > 16 or any(not 1 <= x <= 16 for x in pl)                 or any(pl[i] >= pl[i + 1] for i in range(len(pl) - 1)):
            raise Reject("log-entry-form")
        if 7 in body or body.get(5) == 2:
            raise Reject("log-entry-form")


def role_key(name):
    return name.encode("utf-8")


def check_role_names(names):
    """A set of role names in role order, each name one time (sections 4.3, 9.1)."""
    raw = [role_key(n) for n in names]
    if raw != sorted(raw) or len(set(raw)) != len(raw):
        raise Reject("type-record-form")


def check_link_payload(b):
    """The map of properties of a link (section 4.2, last row)."""
    try:
        v = dec(b)
    except Reject:
        raise Reject("link-payload-form")

    def walk(x):
        if isinstance(x, dict):
            for k, y in x.items():
                if not isinstance(k, str) or not (1 <= len(k.encode("utf-8")) <= 255):
                    raise Reject("link-payload-form")
                walk(y)
        elif isinstance(x, list):
            for y in x:
                walk(y)
    if not isinstance(v, dict):
        raise Reject("link-payload-form")
    walk(v)
    return v


def check_disposition_body(body):
    """The rules between the fields of a disposition record (section 7.5)."""
    if 6 not in body and body[3] != V_REFUSED:          # rule 1
        raise Reject("field-form")
    if 7 in body:                                         # rule 2: a conditional R that is absent
        if not all(k in body for k in (6, 8, 9)):
            raise Reject("missing-field")
        if body[7] == 2 and body[3] != V_ACCEPTED:
            raise Reject("field-form")
        if body[7] == 1 and body[3] not in (V_REFUSED, V_RELEASED, V_ENDED):
            raise Reject("field-form")
    elif 8 in body:
        raise Reject("field-form")


def rec_digest(record):
    return H("hn/db/record/v1", enc(record))


def payload_digest(salt, payload):
    assert len(salt) == 32
    return H("hn/db/payload/v1", salt + payload)


K_ID_PAYLOAD = 33


def check_identity_payload(b):
    """The payload of an identity (kind 33, section 7.10). Each fault: identity-payload-form."""
    try:
        v = dec(b)
    except Reject:
        raise Reject("identity-payload-form")
    ok = (isinstance(v, list) and len(v) == 3 and v[0] == 1 and v[1] == K_ID_PAYLOAD
          and isinstance(v[2], dict) and set(v[2]) == {0, 1}
          and isinstance(v[2][0], list) and isinstance(v[2][1], bytes) and len(v[2][0]) <= 8)
    if not ok:
        raise Reject("identity-payload-form")
    keys = v[2][0]
    for k in keys:
        if not (isinstance(k, list) and len(k) == 2 and k[0] == 1 and isinstance(k[1], bytes)
                and len(k[1]) == 32):
            raise Reject("identity-payload-form")
        pt = _decompress(k[1])
        if pt is None or _small_order(pt):
            raise Reject("identity-payload-form")
    if [enc(k) for k in keys] != sorted(set(enc(k) for k in keys)):
        raise Reject("identity-payload-form")
    return keys, v[2][1]


def id_payload_digest(salt, payload):
    """pd of an identity = H_d(id-payload, keys digest || rest digest) (section 7.10)."""
    keys, rest = check_identity_payload(payload)
    dk = H("hn/db/id-keys/v1", enc(keys))
    dr = payload_digest(salt, rest)
    return H("hn/db/id-payload/v1", dk + dr), dk, dr


def leaf_digest(leaf):
    return H("hn/db/id-leaf/v1", enc(leaf))


def tree_top(digests, trace=None, lo=0):
    n = len(digests)
    if n == 1:
        return digests[0]
    k = 1
    while k * 2 < n:
        k *= 2
    left = tree_top(digests[:k], trace, lo)
    right = tree_top(digests[k:], trace, lo + k)
    node = H("hn/db/id-node/v1", left + right)
    if trace is not None:
        trace.append((lo, lo + n - 1, node))
    return node


def identity_digest(leaves, trace=None):
    ds = [leaf_digest(l) for l in leaves]
    return H("hn/db/id-root/v1", enc([len(ds), tree_top(ds, trace)]))


def sort_set(items):
    out = sorted(items, key=enc)
    encs = [enc(i) for i in out]
    assert len(set(encs)) == len(encs)
    return out


def cause_set_digest(causes):
    return H("hn/db/causes/v1", enc(sort_set(causes)))


def header(n, state, keeper, pd):
    return {0: n, 1: state, 2: keeper, 3: POLICY, 4: pd, 5: 1}


def version_record(addr, idd, hdr, causes, height, sigs, idrec=None, gd=None, place=None):
    body = {0: addr, 1: idd, 2: hdr, 3: sort_set(causes), 4: height, 5: sort_set(sigs)}
    if idrec is not None:
        body[6] = idrec
    if gd is not None:
        body[7] = gd
        body[8] = place
    return top(K_VERSION, body)


def main():
    check_lines = self_check()

    seed1 = hashlib.sha256(b"hn/db/TEST-KEY/1").digest()
    seed2 = hashlib.sha256(b"hn/db/TEST-KEY/2").digest()
    pub1, pub2 = ed_public(seed1), ed_public(seed2)
    K1, K2 = A("0.99.1"), A("0.99.2")

    full("vectors-output.txt - complete test vectors of 0.1.3.7.1, draft 17 (data model draft 37)")
    full("Made by compute_vectors.py. Each key and each \"random\" value is a TEST value.")
    full()
    full("SELF-CHECK")
    for ln in check_lines:
        full("  ok  " + ln)
    full()

    doc("### 12.1 Self-check of the tool")
    doc()
    doc("The tool printed this block before it made the vectors. Each line is a test that passed.")
    doc()
    doc("```")
    for ln in check_lines:
        doc("ok  " + ln)
    doc("```")
    doc()

    # ---------------- addresses ----------------
    doc("### 12.2 Addresses in the order of D2 (complete)")
    doc()
    lk = trand("link-1", 16)
    lk2 = trand("link-2", 16)
    lo_l, hi_l = min(lk, lk2), max(lk, lk2)
    texts = [
        "0", "0.4.1", "0.99.1", "1", "1.0", "1.1", "1.1.0", "1.1.300", "1.2", "1.5",
        "1.5.7", "1.5.~" + lo_l.hex(), "1.5.~" + hi_l.hex(),
        "1.5.~" + hi_l.hex() + ".3", "1.10", "1.255", "1.256", "1.65536",
        "1.18446744073709551615", "2",
    ]
    comps = [parse_addr(t) for t in texts]
    assert comps == sorted(comps, key=functools.cmp_to_key(cmp_d2)), "list is not in D2 order"
    encs = [enc_addr(c) for c in comps]
    assert encs == sorted(encs)
    doc("| No. | Canonical text | Binary form (hex) |")
    doc("|---|---|---|")
    full("ADDRESSES in the order of D2: text, binary form")
    for i, (t, e) in enumerate(zip(texts, encs), 1):
        doc(f"| {i} | `{t}` | `{e.hex()}` |")
        full(f"  {i:2d}  {t}  {e.hex()}")
    full()
    doc()
    doc("The list is in the order of D2, and the binary forms are in ascending bytewise order. The tool "
        "tests the two statements. The file has 19 texts and byte strings that a decoder rejects, each "
        "with its stable error.")
    doc()
    # order vectors asked by 0.1.3.7.2, draft 8: 23 and 24; a prefix pair of two lengths
    ov_texts = ["1.23", "1.23.24", "1.23.24.0", "1.24", "1.255", "1.256", "1.256.23"]
    ov = [parse_addr(t) for t in ov_texts]
    assert ov == sorted(ov, key=functools.cmp_to_key(cmp_d2))
    ov_enc = [enc_addr(c) for c in ov]
    assert ov_enc == sorted(ov_enc)
    assert ov_enc[1].startswith(ov_enc[0]) and ov_enc[2].startswith(ov_enc[1])
    assert ov_enc[6].startswith(ov_enc[5]) and not ov_enc[3].startswith(ov_enc[0])
    doc("**Order vectors added in draft 8** (asked by 0.1.3.7.2). In D2 order and in bytewise order. In an "
        "address, 23 and 24 are both one byte of value (`11 17`, `11 18`); in HN-CBOR-1 a uint 23 is one byte "
        "(`17`) and 24 is two bytes (`18 18`). Rows 1 to 3 and rows 6 to 7 are prefix pairs of two lengths: "
        "the shorter address is first, and its bytes are a prefix of the longer one.")
    doc()
    doc("| No. | Text | Binary form (hex) | Prefix of the next row |")
    doc("|---|---|---|---|")
    full("ORDER VECTORS (draft 8): text, binary form; in D2 order and in bytewise order")
    for i, (tx, e) in enumerate(zip(ov_texts, ov_enc), 1):
        pre = "yes" if i < len(ov_enc) and ov_enc[i].startswith(e) else "no"
        doc(f"| {i} | `{tx}` | `{e.hex()}` | {pre} |")
        full(f"  {i}  {tx}  {e.hex()}  prefix-of-next: {pre}")
    assert enc(23).hex() == "17" and enc(24).hex() == "1818" and enc(23) < enc(24)
    assert sort_set([24, 23]) == [23, 24]
    doc()
    doc("In item order (4.3), the uints 23 and 24 sort as `17` before `1818`, which is the order of the "
        "numbers: the first byte of a CBOR uint gives its length, so a shorter form is a smaller number. The "
        "role order compares two ordinals as numbers (23 before 24), not by these bytes.")
    full("  uint 23 = 17; uint 24 = 1818; item order: 17 before 1818 (the order of the numbers)")
    full()
    bad_text = ["1.01", "1..2", "1.", "~" + lk.hex() + ".1", "1.~" + lk.hex().upper(),
                "1.~" + lk.hex()[:31], "1.18446744073709551616", "HA:1.1", "1.docs",
                ".".join(["1"] * 65), "1." + ".".join(["~" + lk.hex()] * 15)]
    full("ADDRESSES that a decoder rejects")
    for t in bad_text:
        try:
            parse_addr(t)
            raise AssertionError("accepted: " + t)
        except Reject as e:
            shown = t if len(t) < 48 else t[:14] + " ... (" + str(len(t)) + " characters)"
            full(f"  text {t}  ->  {e}")
    bad_bytes = ["1100", "12002c", "19010000000000000000", "2061", "7e" + "00" * 15,
                 "7e" + "00" * 16, "0f", "11"]
    for hx in bad_bytes:
        try:
            dec_addr(bytes.fromhex(hx))
            raise AssertionError("accepted: " + hx)
        except Reject as e:
            full(f"  bytes {hx}  ->  {e}")
    long_ok = "18446744073709551615." + ".".join(["~" + lk.hex()] * 14)
    assert len(A(long_ok)) == 247
    full(f"  text 18446744073709551615 and 14 link components  ->  accepted, {len(A(long_ok))} bytes "
         "(the largest number of link components is 14)")
    full()
    doc()

    # ---------------- keys ----------------
    doc("### 12.3 TEST keys and TEST values")
    doc()
    doc("These are TEST keys. Each person can compute the secret seeds. Do not use them in a database.")
    doc()
    doc("| Keeper | Binary address | Secret seed = SHA-256 of the ASCII text | Public key (hex) |")
    doc("|---|---|---|---|")
    doc(f"| `0.99.1` | `{K1.hex()}` | `hn/db/TEST-KEY/1` | `{pub1.hex()}` |")
    doc(f"| `0.99.2` | `{K2.hex()}` | `hn/db/TEST-KEY/2` | `{pub2.hex()}` |")
    doc()
    doc("Each TEST value that takes the place of a random value is the first bytes of SHA-256 of the "
        "ASCII text `hn/db/TEST-RANDOM/` and a label (the tool gives each label).")
    doc()
    full("TEST KEYS")
    full(f"  0.99.1  seed {seed1.hex()}  public {pub1.hex()}")
    full(f"  0.99.2  seed {seed2.hex()}  public {pub2.hex()}")
    full()

    # ---------------- genesis ----------------
    T_ID, T_OBJ, LT_REL, LT_NAME = A("0.4.1"), A("0.4.2"), A("0.6.1"), A("0.6.2")
    lt_rel = top(K_LINKTYPE, {0: [
        {0: "from", 1: 1, 2: 1, 3: False, 4: [2], 5: 1},
        {0: "to", 1: 1, 2: 1, 3: False, 4: [4], 5: 2}], 1: [1], 5: False})
    lt_name = top(K_LINKTYPE, {0: [
        {0: "holder", 1: 1, 2: 1, 3: False, 4: [2], 5: 1},
        {0: "name", 1: 1, 2: 1, 3: False, 4: [1, [T_OBJ]], 5: 1, 6: 1}], 1: [1], 5: True})
    for lt in (lt_rel, lt_name):
        assert dec(enc(lt)) == lt
    for lt in (lt_rel, lt_name):
        check_role_names([r[0] for r in lt[2][0]])
    root_defs = [
        ("0.4.1", "identity", C_IDENTITY, b"identity type", K1),
        ("0.4.2", "object", C_OBJECT, b"object type", K1),
        ("0.6.1", "relates", C_LINK, enc(lt_rel), K2),
        ("0.6.2", "holds-name", C_LINK, enc(lt_name), K2),
    ]
    CLASS_NAME = {1: "object", 2: "link", 3: "identity", 4: "type-making"}
    roots, root_dig = [], {}
    ADDR_OF = {}            # identity digest -> address: the signed map of a version holds addr (8.3, key 9)
    doc("### 12.4 The TEST genesis manifest")
    doc()
    doc("| Root type | Name | Made class (leaf 7) | Payload (hex) | Root record: bytes; record digest |")
    doc("|---|---|---|---|---|")
    full("GENESIS MANIFEST (TEST)")
    full()
    root_idd = {}
    for t, name, cls, payload, keeper in root_defs:
        addr = A(t)
        salt = trand("salt/" + t)
        pd = payload_digest(salt, payload)
        leaves = [[1, trand(f"leaf/{t}/1"), addr],
                  [4, trand(f"leaf/{t}/4"), keeper],
                  [5, trand(f"leaf/{t}/5"), pd],
                  [7, trand(f"leaf/{t}/7"), cls]]
        idd = identity_digest(leaves)
        root_idd[t] = idd
        ADDR_OF[idd] = addr
        rec = version_record(addr, idd, header(1, ACTIVE, keeper, pd), [], 0, [], leaves)
        root_dig[t] = rec_digest(rec)
        assert check_root_class(rec) == cls
        roots.append([rec, salt, payload, name])
        vec(f"payload of root type {t} ({name}); salt {salt.hex()}", payload, pd)
        vec(f"root record of {t}", enc(rec), root_dig[t])
        doc(f"| `{t}` | `{name}` | {cls} ({CLASS_NAME[cls]}) | `{payload.hex()}` | {len(enc(rec))}; `{root_dig[t].hex()}` |")
    doc()
    for lt in (lt_rel, lt_name):
        check_fill_roots(lt, {A(t) for t, *_ in root_defs})

    keepers = [[K1, [[ALG_ED25519, pub1]]], [K2, [[ALG_ED25519, pub2]]]]
    check_manifest_entries(roots, keepers)
    genesis = top(K_GENESIS, {0: roots, 1: keepers})
    gbytes = enc(genesis)
    assert dec(gbytes) == genesis
    assert len(gbytes) <= 1048576
    GEN = H("hn/db/database/v1", gbytes)          # the database digest (section 10.4)
    RANGE = H("hn/db/range/v1", GEN)[1:17]         # the identity of the first range (section 10.7)
    vec("the complete TEST genesis manifest (digest = the database digest)", gbytes, GEN)
    full(f"  identity of the first range = bytes 2 to 17 of H_d(\"hn/db/range/v1\", database digest): "
         f"{RANGE.hex()}")
    full()
    doc("The payloads of `0.4.1` and `0.4.2` are the ASCII texts `identity type` and `object type`. The "
        "payloads of `0.6.1` and `0.6.2` are link type records (section 9.1). Each root record has the leaf "
        "of kind 7 (its made class) as its fourth leaf.")
    doc()
    doc(f"The complete TEST genesis manifest has {len(gbytes)} bytes. Its first 32 bytes are "
        f"`{first32(gbytes)}`. The complete bytes are in `vectors/vectors-output.txt`.")
    doc()
    doc(f"**The TEST database digest** (`H_d(\"hn/db/database/v1\", manifest)`): `{GEN.hex()}`")
    doc()
    doc(f"**The identity of the TEST first range** (section 10.7): `{RANGE.hex()}`")
    doc()

    def root_ref(t):
        return [0, root_dig[t]]

    def log_ref(pos, rec):
        return [1, RANGE, pos, rec_digest(rec)]

    sig_pre = {}

    def sign_version(seed, signer, idd, hdr, causes, height, group=None, label=None):
        pre = {0: GEN, 1: ALG_ED25519, 2: signer, 3: ed_public(seed),
               4: idd, 5: hdr, 6: cause_set_digest(causes), 7: height, 9: ADDR_OF[idd]}   # key 9: addr (8.3)
        if group is not None:
            pre[8] = group
        check_policy(hdr[3])
        pb = enc(pre)
        m = H("hn/db/sig-version/v1", pb)
        sg = ed_sign(seed, m)
        assert ed_verify_strict(ed_public(seed), m, sg)
        if label:
            sig_pre[label] = (pb, m, sg, ed_public(seed))
        return [ALG_ED25519, signer, ed_public(seed), sg]

    def make_object(text, type_text, keeper, payload, label):
        addr = A(text)
        salt = trand("salt/" + label)
        pd = payload_digest(salt, payload)
        leaves = [[1, trand(f"leaf/{label}/1"), addr],
                  [2, trand(f"leaf/{label}/2"), [A(type_text), 1, root_dig[type_text]]],
                  [4, trand(f"leaf/{label}/4"), keeper],
                  [5, trand(f"leaf/{label}/5"), pd]]
        idd = identity_digest(leaves)
        ADDR_OF[idd] = addr
        return addr, idd, header(1, ACTIVE, keeper, pd), leaves, salt, pd

    rows = []          # (position, description, record object)

    # position 1: object A = 1.5, version 1
    aA, iddA, hA1, leavesA, saltA1, pdA1 = make_object("1.5", "0.4.2", K1, b"account-a v1", "A")
    cA1 = [root_ref("0.4.2")]
    recA1 = version_record(aA, iddA, hA1, cA1, 1,
                           [sign_version(seed1, K1, iddA, hA1, cA1, 1, label="A1")], leavesA)
    rows.append((1, "Object `1.5`, version 1 (type `0.4.2`, keeper `0.99.1`)", recA1))

    # position 2: object N = 1.6, version 1
    aN, iddN, hN1, leavesN, saltN1, pdN1 = make_object("1.6", "0.4.2", K1, b"name: example", "N")
    cN1 = [root_ref("0.4.2")]
    recN1 = version_record(aN, iddN, hN1, cN1, 1, [sign_version(seed1, K1, iddN, hN1, cN1, 1)], leavesN)
    rows.append((2, "Object `1.6`, version 1 (keeper `0.99.1`)", recN1))

    # position 3: A version 2
    pdA2 = payload_digest(trand("salt/A2"), b"account-a v2")
    hA2 = header(2, ACTIVE, K1, pdA2)
    cA2 = [log_ref(1, recA1)]
    recA2 = version_record(aA, iddA, hA2, cA2, 2, [sign_version(seed1, K1, iddA, hA2, cA2, 2)])
    rows.append((3, "Object `1.5`, version 2, \"active\"", recA2))

    # position 4: link L version 1 (proposed), type 0.6.2
    aL = aA + b"\x7e" + lk
    textL = "1.5.~" + lk.hex()
    assert A(textL) == aL
    pL = enc({"since": 2026})
    saltL = trand("salt/L")
    pdL = payload_digest(saltL, pL)
    leavesL = [[1, trand("leaf/L/1"), aL],
               [2, trand("leaf/L/2"), [LT_NAME, 1, root_dig["0.6.2"]]],
               [3, trand("leaf/L/3"), [1, [K1]]],
               [4, trand("leaf/L/4"), K1],
               [5, trand("leaf/L/5"), pdL],
               [6, trand("leaf/L/6/holder/0"), ["holder", 0, aA]],
               [6, trand("leaf/L/6/name/0"), ["name", 0, aN]]]
    trace = []
    iddL = identity_digest(leavesL, trace)
    ADDR_OF[iddL] = aL
    hL1 = header(1, PROPOSED, K1, pdL)
    cL1 = [root_ref("0.6.2"), log_ref(2, recN1), log_ref(3, recA2)]
    recL1 = version_record(aL, iddL, hL1, cL1, 3, [sign_version(seed1, K1, iddL, hL1, cL1, 3)], leavesL)
    rows.append((4, "Link, version 1, \"proposed\": type `0.6.2`, rank 1, `holder` = `1.5`, "
                    "`name` = `1.6`", recL1))

    def disp(part, value, causes, height, pver=None, purpose=None, prev=None, sig=None, link=None):
        la, li = link if link else (aL, iddL)
        body = {0: part, 1: la, 2: li, 3: value, 4: sort_set(causes), 5: height}
        if pver is not None:
            body[6] = pver
        if purpose is not None:
            body[7] = purpose
        if sig is not None:
            body[8] = sig
        if prev is not None:
            body[9] = prev
        check_disposition_body(body)
        return top(K_DISP, body)

    # position 5: (N, L) reserved - D36a item 5
    recD5 = disp(aN, V_RESERVED, [log_ref(4, recL1), log_ref(2, recN1)], 4, pver=1)
    rows.append((5, "Disposition of `1.6`: \"reserved\" (D36a, item 5; automatic; "
                    "first of its sequence)", recD5))
    # position 6: (A, L) refused - D36a item 6
    recD6 = disp(aA, V_REFUSED, [log_ref(4, recL1), log_ref(3, recA2)], 4, pver=2)
    rows.append((6, "Disposition of `1.5`: \"refused\" (item 6; automatic)", recD6))
    # position 7: L version 2 (active)
    hL2 = header(2, ACTIVE, K1, pdL)
    cL2 = [log_ref(4, recL1), log_ref(5, recD5)]
    recL2 = version_record(aL, iddL, hL2, cL2, 5, [sign_version(seed1, K1, iddL, hL2, cL2, 5)])
    rows.append((7, "Link, version 2, \"active\"; it cites the \"reserved\" record", recL2))
    # position 8: (N, L) accepted - item 4
    recD8 = disp(aN, V_ACCEPTED, [log_ref(5, recD5), log_ref(7, recL2), log_ref(2, recN1)], 6,
                 pver=1, prev=rec_digest(recD5))
    rows.append((8, "Disposition of `1.6`: \"accepted\" (item 4; automatic)", recD8))
    # position 9: (A, L) accepted from refused - item 5
    recD9 = disp(aA, V_ACCEPTED, [log_ref(6, recD6), log_ref(7, recL2), log_ref(3, recA2)], 6,
                 pver=2, prev=rec_digest(recD6))
    rows.append((9, "Disposition of `1.5`: \"accepted\" (item 5; automatic)",
                 recD9))
    # position 10: withdrawal by the keeper of N: accepted -> ended (item 1)
    pre10 = {0: GEN, 1: ALG_ED25519, 2: K1, 3: pub1, 4: aN, 5: aL, 6: iddL, 7: V_ENDED, 8: 1, 9: 1,
             10: rec_digest(recD8)}
    pre10b = enc(pre10)
    m10 = H("hn/db/sig-disposition/v1", pre10b)
    sg10 = ed_sign(seed1, m10)
    assert ed_verify_strict(pub1, m10, sg10)
    recD10 = disp(aN, V_ENDED, [log_ref(8, recD8), log_ref(2, recN1)], 7, pver=1, purpose=1,
                  prev=rec_digest(recD8), sig=[ALG_ED25519, K1, pub1, sg10])
    rows.append((10, "Disposition of `1.6`: \"ended\", purpose \"withdraw\", signed by "
                     "`0.99.1` (item 1)", recD10))
    # position 11: L version 3, ended by a cause (D29, case 2)
    hL3 = header(3, ENDED, K1, pdL)
    recL3 = version_record(aL, iddL, hL3, [log_ref(7, recL2), log_ref(10, recD10)], 8, [])
    rows.append((11, "Link, version 3, \"ended\" by a cause (D29, case 2); no signature",
                 recL3))
    # position 12: (A, L) refused - item 3 (the link is ended)
    recD12 = disp(aA, V_REFUSED, [log_ref(9, recD9), log_ref(11, recL3)], 9, pver=2,
                  prev=rec_digest(recD9))
    rows.append((12, "Disposition of `1.5`: \"refused\" (item 3; automatic)", recD12))
    # position 13: A version 3 (ended); position 14: erase record
    hA3 = header(3, ENDED, K1, pdA2)
    cA3 = [log_ref(3, recA2)]
    recA3 = version_record(aA, iddA, hA3, cA3, 3, [sign_version(seed1, K1, iddA, hA3, cA3, 3)])
    rows.append((13, "Object `1.5`, version 3, \"ended\", signed", recA3))
    recE = top(K_ERASE, {0: aA, 1: iddA, 2: [log_ref(13, recA3)], 3: 4})
    rows.append((14, "Erase record of `1.5`", recE))

    # position 15: a group. Member 1: new object 1.8. Member 2: N version 2.
    aB, iddB, hB1, leavesB, saltB, pdB = make_object("1.8", "0.4.2", K1, b"account-b v1", "B")
    pdN2 = payload_digest(trand("salt/N2"), b"name: example 2")
    hN2 = header(2, ACTIVE, K1, pdN2)
    conds = [[1, aN, 1], [2, aB]]
    envelope = top(K_GROUP, {0: 1, 1: conds, 2: [[iddB, hB1], [iddN, hN2]]})
    envb = enc(envelope)
    G = H("hn/db/group/v1", envb)
    cB1 = [root_ref("0.4.2"), log_ref(2, recN1)]      # type version; the named version of condition 1
    cN2 = [log_ref(2, recN1)]
    m1 = version_record(aB, iddB, hB1, cB1, 2,
                        [sign_version(seed1, K1, iddB, hB1, cB1, 2, group=G, label="M1")],
                        leavesB, gd=G, place=1)
    m2 = version_record(aN, iddN, hN2, cN2, 2,
                        [sign_version(seed1, K1, iddN, hN2, cN2, 2, group=G)], gd=G, place=2)
    rows.append((15, "Group, member 1: object `1.8`, version 1. It cites also the named "
                     "version of condition 1", m1))
    rows.append((15, "Group, member 2: object `1.6`, version 2", m2))

    all_recs = [r for _, _, r in rows] + [envelope]
    for r in all_recs:
        assert dec(enc(r)) == r

    doc("### 12.5 One record of each kind: a TEST log of 15 positions")
    doc()
    doc("The author of draft 2 made this log by hand from DM D36a; 0.1.3.7.2 confirmed it by reading. The "
        "log follows policy form 1 of 0.1.3.7.4, draft 1: each participant has the keeper of the link "
        "(`0.99.1`), thus form 1 gives \"yes\" (its step P8). The complete bytes are in the file.")
    doc()
    doc("| Pos. | Record | Bytes | Record digest |")
    doc("|---|---|---|---|")
    full("RECORDS of the TEST log")
    full()
    for pos, desc, r in rows:
        b = enc(r)
        d = rec_digest(r)
        doc(f"| {pos} | {desc} | {len(b)} | `{d.hex()}` |")
        vec(f"position {pos}: " + desc.replace("`", "").replace("\"", "'"), b, d)
    doc()
    vec("position 15: the group envelope (its digest is the group digest G)", envb, G)
    doc(f"**The group of position 15.** The envelope has {len(envb)} bytes: kind 1, the conditions "
        "\"version: `1.6`, 1\" and \"absent: `1.8`\", and `[idd, hdr]` of the two members. Its first 32 "
        f"bytes are `{first32(envb)}`. The group digest G is `{G.hex()}`. Each member holds G in key 7 "
        "and its place in key 8.")
    doc()

    doc("**One small record, complete: the erase record of position 14.**")
    doc()
    eb = enc(recE)
    docblock(eb)
    idd_hex = iddA.hex()
    cause_hex = enc(log_ref(13, recA3)).hex()
    doc("| Bytes | Meaning |")
    doc("|---|---|")
    doc("| `83 01 03` | An array of 3 items: `fmt` 1, `kind` 3 |")
    doc("| `a4` | The body: a map of 4 keys |")
    doc(f"| `00 44 {aA.hex()}` | Key 0, `addr`: a byte string of 4 bytes, the address `1.5` |")
    doc(f"| `01 58 21 {idd_hex[:8]}...` | Key 1, `idd`: a byte string of 33 bytes |")
    doc(f"| `02 81 {cause_hex[:12]}...` | Key 2, `causes`: an array of 1 cause, of form 1: "
        "`84 01`, the range (`50` and 16 bytes), the position (`0d` = 13), the record digest of "
        "position 13 (`58 21` and 33 bytes) |")
    doc("| `03 04` | Key 3, `height`: 4 |")
    doc()
    assert eb.hex().startswith("830103a400" + "44" + aA.hex() + "015821" + idd_hex + "0281" + cause_hex + "0304")
    assert eb.hex() == "830103a400" + "44" + aA.hex() + "015821" + idd_hex + "0281" + cause_hex + "0304"

    # ---------------- cause references ----------------
    doc("### 12.6 The four forms of a cause, and one set of causes (complete)")
    doc()
    refs = [[3, 1, rec_digest(m1)], [2, RANGE, 15, 2, rec_digest(m2)], log_ref(3, recA2), root_ref("0.4.2")]
    names = ["Form 3: member 1 of the same group", "Form 2: member 2 of the group at position 15",
             "Form 1: the record at position 3", "Form 0: the root record of `0.4.2`"]
    doc("The bytes of each cause are in the file.")
    doc()
    full("CAUSES")
    for nme, r in zip(names, refs):
        full(f"  {nme.replace('`', '')}: {enc(r).hex()}")
    doc()
    ss = sort_set(refs)
    csd, cse = cause_set_digest(refs), cause_set_digest([])
    doc("In item order, a set of these four causes has the order: " +
        ", ".join("form " + str(r[0]) for r in ss) + f". Its digest is `{csd.hex()}`. The digest of the "
        f"empty set (bytes `80`) is `{cse.hex()}`. This set shows the order only. No valid record has "
        "these four causes together.")
    doc()
    full(f"  set of the four, in item order: {enc(ss).hex()}")
    full(f"  digest of that set: {csd.hex()}")
    full(f"  digest of the empty set: {cse.hex()}")
    full()

    # ---------------- identity tree ----------------
    doc("### 12.7 One identity tree, complete: the link of position 4")
    doc()
    doc("The bytes of each leaf are in the file.")
    doc()
    doc("| Leaf | Kind | Leaf digest |")
    doc("|---|---|---|")
    full("IDENTITY TREE of the link of position 4")
    lds = [leaf_digest(l) for l in leavesL]
    for i, (l, d) in enumerate(zip(leavesL, lds)):
        doc(f"| {i} | {l[0]} | `{d.hex()}` |")
        full(f"  leaf {i} kind {l[0]}: {enc(l).hex()}")
        full(f"         digest {d.hex()}")
    doc()
    doc("| Node (leaves that it covers) | Node digest |")
    doc("|---|---|")
    for lo, hi, node in trace:
        doc(f"| {lo} to {hi} | `{node.hex()}` |")
        full(f"  node {lo} to {hi}: {node.hex()}")
    doc()
    topn = trace[-1][2]
    doc(f"The top node covers leaves 0 to 6. The identity digest is `H_d(\"hn/db/id-root/v1\", "
        f"bytes of [7, top])` = `{iddL.hex()}`.")
    doc()
    full(f"  identity digest: {iddL.hex()}")
    full()
    n45 = [n for lo, hi, n in trace if (lo, hi) == (4, 5)][0]
    n03 = [n for lo, hi, n in trace if (lo, hi) == (0, 3)][0]
    assert H("hn/db/id-node/v1", n03 + H("hn/db/id-node/v1", n45 + lds[6])) == topn
    doc("A test by a holder of a part: a party holds leaf 6 (the role occurrence `name`), the number 7, "
        "the node digest of leaves 4 to 5 and the node digest of leaves 0 to 3. It computes the leaf "
        "digest, the node of leaves 4 to 6, the top node and the identity digest. The result is the "
        "identity digest above. The tool tests this.")
    doc()

    # ---------------- signatures ----------------
    doc("### 12.8 Signatures")
    doc()
    pb, m, sg, pk = sig_pre["A1"]
    doc("**One signature, complete: version 1 of `1.5` (position 1), signer `0.99.1`.** The bytes of "
        f"the map M of section 8.3 ({len(pb)} bytes):")
    doc()
    docblock(pb)
    doc("The map has: key 0, the TEST database digest; key 1, `alg` 1; key 2, the signer `0.99.1`; key 3, "
        "the public key of `0.99.1`; key 4, the identity digest of `1.5`; key 5, the header; key 6, the "
        "digest of the set of causes (one cause: the root record of `0.4.2`); key 7, the height 1; key 9, "
        "the address `1.5` (new in draft 14). The "
        "signer `0.99.1` has no version, and a root record names it as a keeper: thus the record cites no "
        "version of it (DM D30, the exception).")
    doc()
    doc(f"Message for Ed25519, `H_d(\"hn/db/sig-version/v1\", M)`: `{m.hex()}`")
    doc()
    doc(f"Signature: `{sg.hex()}`")
    doc()
    full("SIGNATURES")
    full()
    vec("signed map M of position 1 (version 1 of 1.5), signer 0.99.1", pb, m)
    full(f"   signature: {sg.hex()}")
    full()
    pbm, mm_, sgm, _ = sig_pre["M1"]
    vec("signed map M of member 1 of the group (version 1 of 1.8), signer 0.99.1, with key 8 = G", pbm, mm_)
    full(f"   signature: {sgm.hex()}")
    full()
    vec("signed map M of the withdrawal of position 10, signer 0.99.1", pre10b, m10)
    full(f"   signature: {sg10.hex()}")
    full()
    doc("| Other signed message | Bytes of M | Message (33 bytes) | Signature, first 32 bytes |")
    doc("|---|---|---|---|")
    doc(f"| Member 1 of the group (key 8 = G), signer `0.99.1` | {len(pbm)} | `{mm_.hex()}` | `{first32(sgm)}` |")
    doc(f"| The withdrawal of position 10 (tag `hn/db/sig-disposition/v1`), signer `0.99.1` | "
        f"{len(pre10b)} | `{m10.hex()}` | `{first32(sg10)}` |")
    doc()

    # accept / reject table
    a1, _ = _expand(seed1)
    ident = (1).to_bytes(32, "little")
    bad_msg = H("hn/db/sig-version/v1", enc({**dec(pb), 0: H("hn/db/database/v1", b"other")}))
    swap_msg = H("hn/db/sig-version/v1", enc({**dec(pb), 2: K2}))
    addr_msg = H("hn/db/sig-version/v1", enc({**dec(pb), 9: A("1.6")}))
    s_int = int.from_bytes(sg[32:], "little")
    sg_plus = sg[:32] + (s_int + L_ORDER).to_bytes(32, "little")
    sg_flip = bytes([sg[0] ^ 1]) + sg[1:]
    zero_sig = ident + bytes(32)
    k6 = _hmod(ident + pub1 + m)
    sg_r_small = ident + (k6 * a1 % L_ORDER).to_bytes(32, "little")
    noncanon_ident = (P + 1).to_bytes(32, "little")          # y = p + 1: the neutral point, not canonical
    neg_zero = ident[:31] + b"\x80"                          # y = 1, x = 0, sign bit 1
    k8 = _hmod(neg_zero + pub1 + m)
    sg_negzero = neg_zero + (k8 * a1 % L_ORDER).to_bytes(32, "little")
    order4 = bytes(32)                                       # y = 0: a point of order 4, canonical
    t2_pt = (0, P - 1, 1, 0)                                 # the point of order 2
    t2_enc = (P - 1).to_bytes(32, "little")
    assert _decompress(t2_enc) is not None and _small_order(_decompress(t2_enc))
    s_t2 = 1
    while True:
        r_enc = _compress(_padd(_pmul(s_t2, BASE), t2_pt))
        if _hmod(r_enc + t2_enc + m) % 2 == 1:
            break
        s_t2 += 1
    t2_sig = r_enc + s_t2.to_bytes(32, "little")
    assert _decompress(order4) is not None and _small_order(_decompress(order4))
    assert _decompress(noncanon_ident) is None and _decompress(neg_zero) is None
    cases = [
        ("1", "The signature above, with its message and its key", pub1, m, sg, True, True),
        ("2", "The same signature and key. The message has a different database digest (the digest of "
              "the bytes `other`)", pub1, bad_msg, sg, False, False),
        ("2a", "The same signature and key. The envelope names `0.99.2` as the signer: the map then has "
               "key 2 = `0.99.2`, and the message changes", pub1, swap_msg, sg, False, False),
        ("2b", "The same signature and key. The record has `addr` `1.6` in place of `1.5`: the map then has "
               "key 9 = `1.6`, and the message changes (draft 14)", pub1, addr_msg, sg, False, False),
        ("3", "The same message and key. Bit 0 of the first byte of the signature is changed",
         pub1, m, sg_flip, False, False),
        ("4", "The same signature and message. The key of `0.99.2`", pub2, m, sg, False, False),
        ("5", "Rule 1. The same message and key. S is replaced by S + L", pub1, m, sg_plus, False, True),
        ("6", "Rule 3, key. The key is `0100...00` (the neutral point). R is `0100...00`. S is 0",
         ident, m, zero_sig, False, True),
        ("7", "Rule 3, R. The key of `0.99.1`. R is `0100...00` (small order). S is k times the "
              "secret number of the key", pub1, m, sg_r_small, False, True),
        ("8", "Rule 2, key. The key is `eeff...ff7f` (y = p + 1: the neutral point in a form that is "
              "not canonical). R is `0100...00`. S is 0", noncanon_ident, m, zero_sig, False, True),
        ("9", "Rule 2, R. The key of `0.99.1`. R is the byte `01`, 30 bytes `00`, and the byte `80` "
              "(y = 1, thus x = 0, with the sign bit 1). S is k times the secret number of the key",
         pub1, m, sg_negzero, False, True),
        ("10", "Rule 3, R. The key of `0.99.1`. R is `0000...00` (y = 0: a point of order 4, in "
               "canonical form). S is 0", pub1, m, order4 + bytes(32), False, False),
        ("11", "Rule 3, key, with S not 0 (draft 15). The key is `ecff...ff7f` (y = p - 1: the point of order 2, "
               "canonical). R = s times B plus that point, canonical; S = s, with s the smallest value from 1 for "
               "which k is odd", t2_enc, m, t2_sig, False, True),
    ]
    doc("**Accept and reject.** Each row but rows 2, 2a and 2b uses the message above. The \"lax test\" has rules "
        "4 and 5 only, and a decoder that reduces y modulo p and ignores the sign bit when x is 0. It "
        "shows why rules 1 to 3 are necessary. The key and the signature of each row are in the file.")
    doc()
    doc("| Row | Case | HN-ED25519-STRICT-1 | Lax test |")
    doc("|---|---|---|---|")
    full("SIGNATURE TESTS: row, key, message, signature, strict result, lax result")
    for row, title, k, mm, s, want, want_lax in cases:
        got = ed_verify_strict(k, mm, s)
        lax = ed_verify_lax2(k, mm, s)
        assert got == want, title
        assert lax == want_lax, title
        doc(f"| {row} | {title} | {'accept' if got else 'reject'} | {'accept' if lax else 'reject'} |")
        full(f"  row {row}: {title.replace('`', '')}")
        full(f"    key       {k.hex()}")
        full(f"    message   {mm.hex()}")
        full(f"    signature {s.hex()}")
        full(f"    strict: {'accept' if got else 'reject'}; lax: {'accept' if lax else 'reject'}")
    full()
    doc()

    # ---------------- log leaf and address list ----------------
    doc("### 12.9 Log leaves and a list of link addresses")
    doc()
    l1b = enc([RANGE, 1, rec_digest(recA1)])
    leaf1 = H("hn/db/log-leaf/v1", l1b)
    l15b = enc([RANGE, 15, G, [rec_digest(m1), rec_digest(m2)]])
    leaf15 = H("hn/db/log-leaf/v1", l15b)
    doc(f"Log leaf of position 1 (one record): {len(l1b)} bytes, digest `{leaf1.hex()}`.")
    doc()
    doc(f"Log leaf of position 15 (a group): the bytes of `[range, 15, G, [D_1, D_2]]` have "
        f"{len(l15b)} bytes; digest `{leaf15.hex()}`.")
    doc()
    l2 = aA + b"\x7e" + lk2
    lst = sorted([aL, l2])
    lb = enc(lst)
    ald, ale = H("hn/db/addr-list/v1", lb), H("hn/db/addr-list/v1", enc([]))
    doc(f"List of two link addresses below `1.5` (the link of position 4 and a second TEST value, "
        f"label `link-2`), in address order: bytes `{lb.hex()}`, digest `{ald.hex()}`. The digest of "
        f"the empty list (bytes `80`) is `{ale.hex()}`.")
    doc()
    full("LOG LEAVES AND ADDRESS LIST")
    vec("log leaf of position 1", l1b, leaf1)
    vec("log leaf of position 15 (group)", l15b, leaf15)
    vec("list of two link addresses below 1.5", lb, ald)
    full(f"  digest of the empty list: {ale.hex()}")

    # ---------------- input items and the log ----------------
    # ---------------- an identity: its payload, its end and its erase (section 7.10) ----------------
    seed3 = hashlib.sha256(b"hn/db/TEST-KEY/3").digest()
    pub3 = ed_public(seed3)
    aI = A("1.9")
    idp = enc(top(K_ID_PAYLOAD, {0: [[ALG_ED25519, pub3]], 1: b"identity 1.9: profile text"}))
    saltI = trand("salt/I")
    pdI, dkI, drI = id_payload_digest(saltI, idp)
    leavesI = [[1, trand("leaf/I/1"), aI],
               [2, trand("leaf/I/2"), [T_ID, 1, root_dig["0.4.1"]]],
               [4, trand("leaf/I/4"), K1],
               [5, trand("leaf/I/5"), pdI]]
    iddI = identity_digest(leavesI)
    ADDR_OF[iddI] = aI
    hI1 = header(1, ACTIVE, K1, pdI)
    cI1 = [root_ref("0.4.1")]
    recI1 = version_record(aI, iddI, hI1, cI1, 1, [sign_version(seed1, K1, iddI, hI1, cI1, 1)], leavesI)
    hI2 = header(2, ENDED, K1, pdI)
    cI2 = [log_ref(16, recI1)]
    recI2 = version_record(aI, iddI, hI2, cI2, 2, [sign_version(seed1, K1, iddI, hI2, cI2, 2)])
    recIE = top(K_ERASE, {0: aI, 1: iddI, 2: [log_ref(17, recI2)], 3: 3})
    kept_keys = check_identity_payload(idp)[0]           # the store keeps these and drI after the erase
    assert H("hn/db/id-payload/v1", H("hn/db/id-keys/v1", enc(kept_keys)) + drI) == pdI

    # ---------------- consent across two keepers (0.1.3.7.4, form 1; items 14 to 23) ----------------
    seq = []                                                   # (item, position, description, record)
    aO, iddO, hO1, leavesO, saltO, pdO = make_object("1.11", "0.4.2", K2, b"object of 0.99.2", "O")
    cO1 = [root_ref("0.4.2")]
    recO1 = version_record(aO, iddO, hO1, cO1, 1, [sign_version(seed2, K2, iddO, hO1, cO1, 1)], leavesO)
    refB = [2, RANGE, 15, 1, rec_digest(m1)]                 # 1.8, version 1 = member 1 of position 15 (h 2)
    refO = log_ref(19, recO1)
    seq.append((14, 19, "Object `1.11`, version 1, keeper `0.99.2`", recO1))

    def make_link(label, tref, roles, signers, causes, height):
        la = aB + b"\x7e" + trand("link-" + label, 16)
        pay = enc({})
        salt = trand("salt/" + label)
        pd = payload_digest(salt, pay)
        leaves = ([[1, trand(f"leaf/{label}/1"), la], [2, trand(f"leaf/{label}/2"), tref],
                   [3, trand(f"leaf/{label}/3"), [1, signers]], [4, trand(f"leaf/{label}/4"), K1],
                   [5, trand(f"leaf/{label}/5"), pd]] +
                  [[6, trand(f"leaf/{label}/6/{n}"), [n, 0, q]] for n, q in roles])
        idd = identity_digest(leaves)
        ADDR_OF[idd] = la
        h = header(1, PROPOSED, K1, pd)
        rec = version_record(la, idd, h, causes, height, [sign_version(seed1, K1, idd, h, causes, height)],
                             leaves)
        return la, idd, pd, rec, salt, pay

    def activate(la, idd, pd, prev_pos, prev_rec, height, seeds):
        h = header(2, ACTIVE, K1, pd)
        c = [log_ref(prev_pos, prev_rec)]
        sigs = [sign_version(sd, sg, idd, h, c, height) for sd, sg in seeds]
        return version_record(la, idd, h, c, height, sigs)

    # item 15: a holds-name link P from 1.8 to 1.11 (two keepers); both participants get "refused"
    aP, iddP, pdP, recP1, saltP, pP = make_link("P", [LT_NAME, 1, root_dig["0.6.2"]],
                                                [("holder", aB), ("name", aO)], [K1],
                                                [root_ref("0.6.2"), refB, refO], 3)
    seq.append((15, 20, "Link P, version 1, \"proposed\": `holds-name`, `holder` = `1.8`, `name` = `1.11`", recP1))
    rP21 = disp(aB, V_REFUSED, [log_ref(20, recP1), refB], 4, pver=1, link=(aP, iddP))
    rP22 = disp(aO, V_REFUSED, [log_ref(20, recP1), refO], 4, pver=1, link=(aP, iddP))
    seq.append((15, 21, "Disposition of `1.8` for P: \"refused\" (item 6; the link is \"proposed\")", rP21))
    seq.append((15, 22, "Disposition of `1.11` for P: \"refused\" (item 6; form 1 gives \"no\": "
                        "0.1.3.7.4, vector D1)", rP22))

    # items 16 and 19: versions 2 and 3 of the link type relates (consent "each participant")
    def type_version(n, cons, sign_n, prev, height, label):
        body = {0: lt_rel[2][0], 1: cons, 5: False}
        if sign_n:
            body[2] = sign_n
        pay = enc(top(K_LINKTYPE, body))
        salt = trand("salt/" + label)
        pd = payload_digest(salt, pay)
        h = header(n, ACTIVE, K2, pd)
        rec = version_record(LT_REL, root_idd["0.6.1"], h, [prev], height,
                             [sign_version(seed2, K2, root_idd["0.6.1"], h, [prev], height)])
        return rec, salt, pay

    recR2, saltR2, pR2 = type_version(2, [2], None, root_ref("0.6.1"), 1, "R2")
    seq.append((16, 23, "Link type `relates`, version 2: consent \"each participant\", no `sign_n`", recR2))
    # item 17, 18: link M of relates v2; signers 0.99.1 and 0.99.2; activated by both
    aM, iddM, pdM, recM1, saltM, pM = make_link("M", [LT_REL, 2, rec_digest(recR2)], [("from", aB), ("to", aO)],
                                                [K1, K2], [log_ref(23, recR2), refB, refO], 3)
    seq.append((17, 24, "Link M, version 1, \"proposed\": `relates` version 2, `from` = `1.8`, `to` = `1.11`", recM1))
    rM25 = disp(aB, V_REFUSED, [log_ref(24, recM1), refB], 4, pver=1, link=(aM, iddM))
    rM26 = disp(aO, V_REFUSED, [log_ref(24, recM1), refO], 4, pver=1, link=(aM, iddM))
    seq.append((17, 25, "Disposition of `1.8` for M: \"refused\" (item 6)", rM25))
    seq.append((17, 26, "Disposition of `1.11` for M: \"refused\" (item 6)", rM26))
    recM2 = activate(aM, iddM, pdM, 24, recM1, 4, [(seed1, K1), (seed2, K2)])
    seq.append((18, 27, "Link M, version 2, \"active\", signed by `0.99.1` and `0.99.2`", recM2))
    rM28 = disp(aB, V_ACCEPTED, [log_ref(25, rM25), log_ref(27, recM2), refB], 5, pver=1,
                prev=rec_digest(rM25), link=(aM, iddM))
    rM29 = disp(aO, V_ACCEPTED, [log_ref(26, rM26), log_ref(27, recM2), refO], 5, pver=1,
                prev=rec_digest(rM26), link=(aM, iddM))
    seq.append((18, 28, "Disposition of `1.8` for M: \"accepted\" (item 5; form 1: P8)", rM28))
    seq.append((18, 29, "Disposition of `1.11` for M: \"accepted\" (item 5; 0.1.3.7.4, D11, clause c)", rM29))
    recR3, saltR3, pR3 = type_version(3, [2], 1, log_ref(23, recR2), 2, "R3")
    seq.append((19, 30, "Link type `relates`, version 3: consent \"each participant\", `sign_n` 1", recR3))
    # items 20, 21: link M2 of relates v3, activated by 0.99.1 only (D12)
    aM2, iddM2, pdM2, recM21, saltM2, pM2 = make_link("M2", [LT_REL, 3, rec_digest(recR3)],
                                                      [("from", aB), ("to", aO)], [K1, K2],
                                                      [log_ref(30, recR3), refB, refO], 3)
    seq.append((20, 31, "Link M2, version 1, \"proposed\": `relates` version 3", recM21))
    r32 = disp(aB, V_REFUSED, [log_ref(31, recM21), refB], 4, pver=1, link=(aM2, iddM2))
    r33 = disp(aO, V_REFUSED, [log_ref(31, recM21), refO], 4, pver=1, link=(aM2, iddM2))
    seq.append((20, 32, "Disposition of `1.8` for M2: \"refused\" (item 6)", r32))
    seq.append((20, 33, "Disposition of `1.11` for M2: \"refused\" (item 6)", r33))
    recM22 = activate(aM2, iddM2, pdM2, 31, recM21, 4, [(seed1, K1)])
    seq.append((21, 34, "Link M2, version 2, \"active\", signed by `0.99.1` only", recM22))
    r35 = disp(aB, V_ACCEPTED, [log_ref(32, r32), log_ref(34, recM22), refB], 5, pver=1,
               prev=rec_digest(r32), link=(aM2, iddM2))
    seq.append((21, 35, "Disposition of `1.8` for M2: \"accepted\" (item 5; form 1: P8). No record for `1.11`: "
                        "form 1 gives \"no\" (D12)", r35))
    # items 22, 23: link M3 of relates v3, activated by both (D13)
    aM3, iddM3, pdM3, recM31, saltM3, pM3 = make_link("M3", [LT_REL, 3, rec_digest(recR3)],
                                                      [("from", aB), ("to", aO)], [K1, K2],
                                                      [log_ref(30, recR3), refB, refO], 3)
    seq.append((22, 36, "Link M3, version 1, \"proposed\": `relates` version 3", recM31))
    r37 = disp(aB, V_REFUSED, [log_ref(36, recM31), refB], 4, pver=1, link=(aM3, iddM3))
    r38 = disp(aO, V_REFUSED, [log_ref(36, recM31), refO], 4, pver=1, link=(aM3, iddM3))
    seq.append((22, 37, "Disposition of `1.8` for M3: \"refused\" (item 6)", r37))
    seq.append((22, 38, "Disposition of `1.11` for M3: \"refused\" (item 6)", r38))
    recM32 = activate(aM3, iddM3, pdM3, 36, recM31, 4, [(seed1, K1), (seed2, K2)])
    seq.append((23, 39, "Link M3, version 2, \"active\", signed by `0.99.1` and `0.99.2`", recM32))
    r40 = disp(aB, V_ACCEPTED, [log_ref(37, r37), log_ref(39, recM32), refB], 5, pver=1,
               prev=rec_digest(r37), link=(aM3, iddM3))
    r41 = disp(aO, V_ACCEPTED, [log_ref(38, r38), log_ref(39, recM32), refO], 5, pver=1,
               prev=rec_digest(r38), link=(aM3, iddM3))
    seq.append((23, 40, "Disposition of `1.8` for M3: \"accepted\" (item 5; form 1: P8)", r40))
    seq.append((23, 41, "Disposition of `1.11` for M3: \"accepted\" (item 5; D13, clause d)", r41))
    for _, _, _, rr in seq:
        assert dec(enc(rr)) == rr

    def is_identity(rec):
        b = rec[2]
        return 6 in b and any(l[0] == 2 and l[2][0] == T_ID for l in b[6])

    def request(records, payloads, env=None):
        body = {0: records, 2: payloads}
        if env is not None:
            body[1] = env
        for place, salt, pay in payloads:       # the payload entry and the header agree (section 7.9, 7.10)
            r = records[place - 1]
            want = id_payload_digest(salt, pay)[0] if is_identity(r) else payload_digest(salt, pay)
            assert want == r[2][2][4]
        it = top(K_REQUEST, body)
        b = enc(it)
        assert check_top(b) == it
        return b

    keeper_input = top(K_KEEPER_INPUT, {k: v for k, v in recD10[2].items() if k not in (4, 5)})
    items = [
        (request([recA1], [[1, saltA1, b"account-a v1"]]), [(1, recA1)]),
        (request([recN1], [[1, saltN1, b"name: example"]]), [(2, recN1)]),
        (request([recA2], [[1, trand("salt/A2"), b"account-a v2"]]), [(3, recA2)]),
        (request([recL1], [[1, saltL, pL]]), [(4, recL1), (5, recD5), (6, recD6)]),
        (request([recL2], []), [(7, recL2), (8, recD8), (9, recD9)]),
        (enc(keeper_input), [(10, recD10), (11, recL3), (12, recD12)]),
        (request([recA3], []), [(13, recA3)]),
        (request([recE], []), [(14, recE)]),
        (request([m1, m2], [[1, saltB, b"account-b v1"], [2, trand("salt/N2"), b"name: example 2"]],
                 env=envelope), [(15, None)]),
        (enc(top(K_FOREIGN, {})), None),
        (request([recI1], [[1, saltI, idp]]), [(16, recI1)]),
        (request([recI2], []), [(17, recI2)]),
        (request([recIE], []), [(18, recIE)]),
    ]
    payload_of = {19: [[1, saltO, b"object of 0.99.2"]], 20: [[1, saltP, pP]], 23: [[1, saltR2, pR2]],
                  24: [[1, saltM, pM]], 30: [[1, saltR3, pR3]], 31: [[1, saltM2, pM2]], 36: [[1, saltM3, pM3]]}
    by_item = {}
    for it_no, pos, _, rr in seq:
        by_item.setdefault(it_no, []).append((pos, rr))
    for it_no in sorted(by_item):
        outs = by_item[it_no]
        first_pos, first_rec = outs[0]
        items.append((request([first_rec], payload_of.get(first_pos, [])), outs))
    assert len(items) == 23
    assert check_top(items[5][0]) == keeper_input
    check_link_payload(pL)

    def log_leaf(pos, rec):
        if rec is None:
            return H("hn/db/log-leaf/v1", enc([RANGE, pos, G, [rec_digest(m1), rec_digest(m2)]]))
        return H("hn/db/log-leaf/v1", enc([RANGE, pos, rec_digest(rec)]))

    entries, prev = [], GEN
    for no, (ib, out) in enumerate(items, 1):
        idg = H("hn/db/item/v1", ib)
        if out is None:
            try:
                check_top(ib)
                raise AssertionError("item accepted")
            except Reject as e:
                code = str(e)
            body = {0: RANGE, 1: no, 2: prev, 6: idg, 7: code}
            e_b = enc(top(K_LOG_ENTRY, body))
            entries.append((no, None, None, e_b, code, ib))
        else:
            for k, (pos, rec) in enumerate(out):
                body = {0: RANGE, 1: no, 2: prev, 3: pos, 4: log_leaf(pos, rec), 5: 1 if k == 0 else 2}
                if k == 0:
                    body[6] = idg
                    it = dec(ib)
                    if it[1] == K_REQUEST:                 # key 8: the places with a payload entry (13.4)
                        pl = bytes(e[0] for e in it[2][2])
                        assert all(1 <= x <= 16 for x in pl) and list(pl) == sorted(set(pl))
                        body[8] = pl
                        check_entry_places(body)
                e_b = enc(top(K_LOG_ENTRY, body))
                entries.append((no, pos, body[5], e_b, None, ib))
                prev = H("hn/db/log-entry/v1", e_b)
            continue
        prev = H("hn/db/log-entry/v1", e_b)
    for e in entries:
        assert dec(e[3]) is not None

    doc("### 12.10 Input items and the log: a TEST chain of 23 items")
    doc()
    doc("Items 1 to 9 are the requests and the input of a keeper that give the log of section 12.5. "
        "Item 10 is `[1, 66, {}]`, a record of a different range: the first program rejects it. Items 11 "
        "to 13 make, end and erase the identity `1.9` (12.11). Items 14 to 23 show consent across two "
        "keepers (12.12). The complete bytes of each item and "
        "of each entry, with the item digests, are in the file.")
    doc()
    doc("| Item | Kind | Bytes | Positions |")
    doc("|---|---|---|---|")
    full("INPUT ITEMS")
    full()
    for no, (ib, out) in enumerate(items, 1):
        kind = dec(ib)[1]
        poss = ", ".join(str(p) for p, _ in out) if out else "none (rejected)"
        doc(f"| {no} | {kind} | {len(ib)} | {poss} |")
        vec(f"item {no} (kind {kind})", ib, H("hn/db/item/v1", ib))
    doc()
    ki = items[5][0]
    doc(f"The input of a keeper (item 6) has {len(ki)} bytes. It is the record of position 10 without keys "
        "4 and 5.")
    doc()
    full("LOG ENTRIES (kind 80), in the order of the chain")
    full()
    for no, pos, origin, e_b, code, _ in entries:
        what = f"position {pos}, origin {origin}" if pos else f"rejection, code {code}"
        vec(f"entry of item {no}: {what}", e_b, H("hn/db/log-entry/v1", e_b))
    npos = sum(1 for e in entries if e[1])
    doc(f"The chain has {len(entries)} entries: {npos} position entries and {len(entries) - npos} "
        "rejection entry.")
    doc()
    e1 = entries[0][3]
    doc(f"**The first entry, complete** ({len(e1)} bytes; item 1, position 1, origin 1; key 2 is the "
        "database digest; key 8, `places`, is the byte `01`: record 1 had a payload entry):")
    doc()
    docblock(e1)
    rej = [e for e in entries if e[4]][0]
    doc(f"**The rejection entry** (item 10, code `{rej[4]}`): {len(rej[3])} bytes, digest "
        f"`{H('hn/db/log-entry/v1', rej[3]).hex()}`.")
    doc()
    last = entries[-1]
    doc(f"**The head of the chain** (the digest of the entry of item 23, position 41): "
        f"`{H('hn/db/log-entry/v1', last[3]).hex()}`.")
    doc()

    # ---------------- 12.11 identity ----------------
    doc("### 12.11 The payload of an identity, and its erase")
    doc()
    doc(f"The identity `1.9` (type `0.4.1`, keeper `0.99.1`) has one TEST key, from the seed SHA-256 of "
        f"`hn/db/TEST-KEY/3`: `{pub3.hex()}`. Its payload (kind 33, {len(idp)} bytes, complete):")
    doc()
    docblock(idp)
    doc("| Value | Digest |")
    doc("|---|---|")
    doc(f"| Keys digest `H_d(\"hn/db/id-keys/v1\", bytes of the keys)` | `{dkI.hex()}` |")
    doc(f"| Rest digest `H_d(\"hn/db/payload/v1\", salt ‖ rest)`, salt label `salt/I` | `{drI.hex()}` |")
    doc(f"| `pd` = `H_d(\"hn/db/id-payload/v1\", keys digest ‖ rest digest)` | `{pdI.hex()}` |")
    doc()
    doc("| Pos. | Record | Bytes | Record digest |")
    doc("|---|---|---|---|")
    full("IDENTITY 1.9")
    vec("payload of the identity 1.9 (kind 33)", idp, pdI)
    full(f"  keys digest {dkI.hex()}")
    full(f"  rest digest {drI.hex()}")
    for pos, desc, r in ((16, "Identity `1.9`, version 1", recI1),
                         (17, "Identity `1.9`, version 2, \"ended\", signed", recI2),
                         (18, "Erase record of `1.9`", recIE)):
        doc(f"| {pos} | {desc} | {len(enc(r))} | `{rec_digest(r).hex()}` |")
        vec(f"position {pos}: " + desc.replace("`", "").replace('"', "'"), enc(r), rec_digest(r))
    doc()
    doc("After the erase of position 18, the store keeps the keys (the array of key 0 of the payload) and "
        "the rest digest. It removes the rest and the salt. A range computes the keys digest from the kept "
        "keys and `pd` from the two digests; the result is `pd` of versions 1 and 2. The tool tests this.")
    doc()

    doc("### 12.12 Consent across two keepers (0.1.3.7.4, policy form 1)")
    doc()
    doc("Items 14 to 23. The object `1.11` has the keeper `0.99.2`; `1.8` has `0.99.1`. Each link has the "
        "anchor `1.8` and the first keeper `0.99.1`. Versions 2 and 3 of `relates` (signed by its root keeper "
        "`0.99.2`) have the consent \"each participant\"; version 3 has `sign_n` 1. The causes that name "
        "`1.8` use form 2 (member 1 of position 15). The bytes and digests are in the file.")
    doc()
    doc("| Item | Pos. | Record | Bytes |")
    doc("|---|---|---|---|")
    full("CONSENT ACROSS TWO KEEPERS (items 14 to 23)")
    full()
    for it_no, pos, desc, rr in seq:
        doc(f"| {it_no} | {pos} | {desc} | {len(enc(rr))} |")
        vec(f"position {pos} (item {it_no}): " + desc.replace("`", "").replace('"', "'"), enc(rr), rec_digest(rr))
    doc()

    # ---------------- read-side tokens (13.5; never stored, never logged) ----------------
    cut_tok = top(96, {0: [1, [[RANGE, 41]]]})
    cb = enc(cut_tok)
    assert dec(cb) == cut_tok
    q_map = {0: 2, 1: K1, 2: {0: aA}}            # read_history of 1.5 by the caller 0.99.1 (0.1.3.7.5, 7.7)
    qd = H("hn/db/query/v1", enc(q_map))
    full("READ-SIDE TOKENS (section 13.5; never stored, never logged)")
    vec("cut token, kind 96, the range of 10.7 at position 41", cb)
    vec("query map Q of read_history of 1.5, caller 0.99.1; digest = H_d(hn/db/query/v1, Q)", enc(q_map), qd)
    check_token(cb)
    # the sealed continuation token (13.5; 0.1.3.7.5 draft 9, 7.7), TEST process key, counter k = 0
    P_test = trand("process-key")
    B = enc({0: cut_tok, 1: qd, 2: [5, 1], 3: 41, 4: 0})
    K_enc = hmac.new(P_test, b"hn/db/continuation/key/v1", hashlib.sha256).digest()
    nonce = (0).to_bytes(12, "big")                                 # u96be(k), k = 0
    M = len(B).to_bytes(2, "big") + B + bytes(1982 - len(B))         # u16be(L) || B || zero bytes
    assert len(M) == 1984
    sealed = aead_encrypt(K_enc, nonce, M, b"hn/db/continuation/v1")
    assert len(sealed) == 2000
    ctok = enc(top(97, {0: nonce, 1: sealed}))
    assert len(ctok) == 2023 and check_token(ctok)
    opened = aead_open(K_enc, nonce, sealed, b"hn/db/continuation/v1")    # the Poly1305 tag is tested
    assert opened == M and opened[2:2 + int.from_bytes(opened[:2], "big")] == B
    bad = bytearray(sealed); bad[0] ^= 1
    assert aead_open(K_enc, nonce, bytes(bad), b"hn/db/continuation/v1") is None
    assert aead_open(K_enc, (1).to_bytes(12, "big"), sealed, b"hn/db/continuation/v1") is None
    full(f"  TEST process key P (label process-key): {P_test.hex()}")
    vec("plain body B of a continuation (keys 0 to 4; key 0 = the cut token above; resume [5, 1]; issued 41; given 0)", B)
    full(f"  K_enc = HMAC-SHA-256(P, 'hn/db/continuation/key/v1'): {K_enc.hex()}")
    full(f"  nonce = u96be(k), the counter k = 0: {nonce.hex()}")
    full(f"  M = u16be(L) || B || zero bytes: 1984 bytes; L = {len(B)}; first 32 bytes {M[:32].hex()}")
    full(f"  sealed: 2000 bytes; the Poly1305 tag (last 16 bytes): {sealed[-16:].hex()}")
    full("  The tool opens the token and tests the tag: it opens to M, and B is the L bytes after u16be(L).")
    full("  A changed byte of sealed, and the nonce of k = 1, each fail the tag test.")
    full(f"  SHA-256 of the 2,023 bytes of the token: {hashlib.sha256(ctok).hexdigest()}")
    vec("continuation token, kind 97: [1, 97, {0: nonce, 1: sealed}]", ctok)
    tok_cases = [
        ("cut token with two pairs", enc(top(96, {0: [1, [[RANGE, 41], [RANGE, 42]]]})), "field-form"),
        ("cut token with position 0 (the empty cut)", enc(top(96, {0: [1, [[RANGE, 0]]]})), None),
        ("continuation token with a nonce of 11 bytes", enc(top(97, {0: nonce[:11], 1: sealed})), "field-form"),
        ("continuation token with sealed of 15 bytes", enc(top(97, {0: nonce, 1: sealed[:15]})), "field-form"),
        ("continuation token with sealed of 1,999 bytes", enc(top(97, {0: nonce, 1: sealed[:1999]})), "field-form"),
        ("continuation token with a key 2", enc(top(97, {0: nonce, 1: sealed, 2: 0})), "unknown-field"),
        ("the continuation token above", ctok, None),
        ("cut token of 2,049 bytes", cb + bytes(2049 - len(cb)), "token-too-large"),
        ("a request [1, 64, ...] given as a token", items[0][0], "unsupported-record-kind"),
        ("[1, 98, 0] given as a token", bytes.fromhex("83011862" + "00"), "unsupported-record-kind"),
    ]
    full("  Tests K-F1 to K-F3 of section 13.5 (input -> result):")
    for title, tb, want in tok_cases:
        try:
            check_token(tb)
            got = "accepted"
        except Reject as e:
            got = str(e)
        assert got == (want or "accepted"), (title, got)
        full(f"    {title}  ->  {got}")
    full()
    full()

    # ---------------- form rejections ----------------
    import copy

    def mutate(key, sub=None, value=None):
        r = copy.deepcopy(recA1)
        if sub is None:
            r[2][key] = value
        else:
            r[2][key][sub] = value
        return r
    rule2 = [
        ("leaf 1 is not addr (addr 1.7)", mutate(0, value=A("1.7"))),
        ("leaf 4 is not the keeper of the header (keeper 0.99.2)", mutate(2, 2, K2)),
        ("leaf 5 is not pd of the header (pd of the empty payload)", mutate(2, 4, payload_digest(bytes(32), b""))),
        ("the identity digest is not the digest of idrec (idd of 1.6)", mutate(1, value=iddN)),
    ]
    full("RULE 2 OF SECTION 7.3: four faults of position 1 (each: identity-record-form)")
    full("  Each record keeps the signature of position 1. Rule 2 is a test of form; it comes before each test")
    full("  of a signature (0.1.3.7.2), so the signature is not tested.")
    full()
    check_idrec_rule2(recA1)
    for title, r in rule2:
        vec("record: " + title, enc(r), rec_digest(r))
    bad = [
        ("policy [2, {}] (form 2)", lambda: check_policy([2, {}]), "unsupported-policy-form"),
        ("policy [1, {0: 1}] (a body that is not empty)", lambda: check_policy([1, {0: 1}]),
         "policy-body-form"),
        ("policy [1, null]", lambda: check_policy([1, None]), "policy-body-form"),
        ("root record with class 4 (type-making)", lambda: check_root_class(
            [1, 1, {6: [[1, b"", b""], [4, b"", b""], [5, b"", b""], [7, b"", 4]]}]), "unsupported-type-making"),
        ("root record with class 5", lambda: check_root_class(
            [1, 1, {6: [[1, b"", b""], [4, b"", b""], [5, b"", b""], [7, b"", 5]]}]), "identity-record-form"),
        ("root record with three leaves (no class)", lambda: check_root_class(
            [1, 1, {6: [[1, b"", b""], [4, b"", b""], [5, b"", b""]]}]), "identity-record-form"),
        ("role names `from`, `from`", lambda: check_role_names(["from", "from"]), "type-record-form"),
        ("role names `z`, `aa` (item order, not name order)", lambda: check_role_names(["z", "aa"]),
         "type-record-form"),
        ("item [1, 5, {}]", lambda: check_top(bytes.fromhex("830105a0")), "unsupported-handoff"),
        ("item [1, 6, 0]", lambda: check_top(bytes.fromhex("83010600")), "unsupported-handoff"),
        ("item [1, 5]", lambda: check_top(bytes.fromhex("820105")), "top-level-form"),
        ("item [2, 1, {}]", lambda: check_top(bytes.fromhex("830201a0")), "unsupported-format"),
        ("item [1, 67, {}]", lambda: check_top(bytes.fromhex("83011843a0")), "unsupported-time-item"),
        ("item [1, 33, {}]", lambda: check_top(bytes.fromhex("83011821a0")), "unsupported-record-kind"),
        ("link payload {1: 2} (a key that is not text)", lambda: check_link_payload(bytes.fromhex("a10102")),
         "link-payload-form"),
        ("link payload {\"\": 0} (an empty key)", lambda: check_link_payload(bytes.fromhex("a16000")),
         "link-payload-form"),
        ("link payload [1] (not a map)", lambda: check_link_payload(bytes.fromhex("8101")),
         "link-payload-form"),
        ("replaces: roles new and old with max absent", lambda: check_replaces_roles(top(32, {0: [
            {0: "new", 1: 1, 3: False, 4: [2], 5: 1}, {0: "old", 1: 1, 2: 1, 3: False, 4: [3], 5: 1}],
            1: [1], 5: False})), "replaces-type-form"),
        ("replaces: roles new, old and a third role", lambda: check_replaces_roles(top(32, {0: [
            {0: "new", 1: 1, 2: 1, 3: False, 4: [2], 5: 1}, {0: "note", 1: 0, 2: 1, 3: False, 4: [2], 5: 2},
            {0: "old", 1: 1, 2: 1, 3: False, 4: [3], 5: 1}], 1: [1], 5: False})), "replaces-type-form"),
        ("rule 2 of 7.3: leaf 1 is not addr", lambda: check_idrec_rule2(rule2[0][1]), "identity-record-form"),
        ("rule 2 of 7.3: leaf 4 is not the keeper", lambda: check_idrec_rule2(rule2[1][1]), "identity-record-form"),
        ("rule 2 of 7.3: leaf 5 is not pd", lambda: check_idrec_rule2(rule2[2][1]), "identity-record-form"),
        ("rule 2 of 7.3: the identity digest", lambda: check_idrec_rule2(rule2[3][1]), "identity-record-form"),
        ("input item [1, 1, 0] (a record kind, not an input kind)", lambda: check_input(bytes.fromhex("830101 00".replace(" ", ""))),
         "unsupported-record-kind"),
        ("log entry: keys 3 and 5 with no key 4 and no key 7", lambda: check_entry_shape({0: b"", 1: 1, 2: b"", 3: 1, 5: 1, 6: b""}),
         "log-entry-form"),
        ("group member with sigs = [] (Q3a)", lambda: check_member_sigs(copy.deepcopy(m1)[:2] + [{**m1[2], 5: []}]),
         "group-form"),
        ("idrec of a made type (kinds 1, 2, 4, 5, 7) in the first program", lambda: check_idrec_profile([1, 2, 4, 5, 7]),
         "unsupported-type-making"),
        ("idrec of three leaves (kinds 1, 4, 5)", lambda: check_idrec_profile([1, 4, 5]), "identity-record-form"),
        ("manifest G7a: holds-name with fill [1, [0.4.9]] (no root entry)", lambda: check_fill_roots(
            top(32, {0: [{0: "holder", 1: 1, 2: 1, 3: False, 4: [2], 5: 1},
                         {0: "name", 1: 1, 2: 1, 3: False, 4: [1, [A("0.4.9")]], 5: 1, 6: 1}], 1: [1], 5: True}),
            {A(t) for t, *_ in root_defs}), "fill-not-a-type"),
        ("request with 17 records", lambda: check_request_records([recA1] * 17), "field-form"),
        ("request whose record is kind 5 and larger than 262,144 bytes", lambda: check_request_records(
            [[1, 5, {0: bytes(262200)}]]), "unsupported-handoff"),
        ("request whose record is kind 1 and larger than 262,144 bytes", lambda: check_request_records(
            [[1, 1, {0: bytes(262200)}]]), "record-too-large"),
        ("envelope with 65 conditions, the first [7]", lambda: check_conds_count([[7]] + [[2, aB]] * 64),
         "group-too-many-conditions"),
        ("envelope members [] (a count below the minimum)", lambda: check_count([], 1, 16, "group-too-many-members"),
         "field-form"),
        ("leaf 3 signers [] (a count below the minimum)", lambda: check_count([], 1, 65, "too-many-signers"),
         "field-form"),
        ("manifest with 0 roots", lambda: check_manifest_entries([], [[K1, [[1, pub1]]]]), "genesis-form"),
        ("causes [[0, D], [9]]: out of item order, and [9] is a bad cause", lambda: check_causes(
            [root_ref("0.4.2"), [9]]), "encoding-not-canonical"),
        ("causes [[9], [0, D]]: in item order; [9] is a bad cause", lambda: check_causes(
            [[9], root_ref("0.4.2")]), "cause-form"),
        ("manifest root entry with a salt of 31 bytes", lambda: check_manifest_entries(
            [[roots[0][0], roots[0][1][:31], roots[0][2], roots[0][3]]], keepers), "genesis-form"),
        ("manifest root entry with the name Replaces", lambda: check_manifest_entries(
            [[roots[0][0], roots[0][1], roots[0][2], "Replaces"]], keepers), "genesis-form"),
        ("manifest root entry whose record is kind 2", lambda: check_manifest_entries(
            [[[1, 2, roots[0][0][2]], roots[0][1], roots[0][2], roots[0][3]]], keepers), "genesis-form"),
        ("manifest root entry whose payload is the item [1, 32, body], not a byte string", lambda:
            check_manifest_entries([[roots[2][0], roots[2][1], lt_rel, roots[2][3]]], keepers), "genesis-form"),
        ("payload entry [0, 1-byte salt, 1,048,577 bytes]", lambda: check_payload_entry([0, b"x", bytes(1048577)]),
         "field-form"),
        ("payload entry [1, 32-byte salt, 1,048,577 bytes]", lambda: check_payload_entry([1, bytes(32), bytes(1048577)]),
         "payload-too-large"),
        ("idrec whose first leaf is the integer 1, then 65 leaves of kind 6", lambda: check_leaf_shapes(
            [1] + [[6, bytes(32), ["r", 0, aA]]] * 65), "field-form"),
        ("kind 32 with roles []", lambda: check_linktype_order({0: [], 1: [1], 5: False}), "type-record-form"),
        ("kind 32 with consent [9]", lambda: check_linktype_order({0: lt_rel[2][0], 1: [9], 5: False}),
         "type-record-form"),
        ("kind 32 with key 3 and a role with min 2 and max 1", lambda: check_linktype_order(
            {0: [{0: "a", 1: 2, 2: 1, 3: False, 4: [2], 5: 1}], 1: [1], 3: 0, 5: False}), "unsupported-end-rule"),
        ("kind 32 with no role of cover 1", lambda: check_linktype_order(
            {0: [{0: "a", 1: 1, 2: 1, 3: False, 4: [2], 5: 2}], 1: [1], 5: False}), "type-record-form"),
        ("kind 32 with consent [3, [\"x\"]] and no role x", lambda: check_linktype_order(
            {0: lt_rel[2][0], 1: [3, ["x"]], 5: False}), "type-record-form"),
        ("manifest root record [2, 1, body] (fmt 2)", lambda: check_manifest_entries(
            [[[2, 1, roots[0][0][2]], roots[0][1], roots[0][2], roots[0][3]]], keepers), "unsupported-format"),
        ("manifest root record [1, 1] (two items)", lambda: check_manifest_entries(
            [[[1, 1], roots[0][1], roots[0][2], roots[0][3]]], keepers), "genesis-form"),
        ("root record header keeper 41 00 (key 0 canonical): at G2c, by B1 to B3", lambda: dec_addr(bytes(1)),
         "address-not-canonical"),
        ("idrec of an object address with the kinds {1, 2, 3, 4, 5, 7}", lambda: check_idrec_profile([1, 2, 3, 4, 5, 7]),
         "identity-record-form"),
        ("manifest root body with no key 0", lambda: check_manifest_entries(
            [[[1, 1, {k: v for k, v in roots[0][0][2].items() if k != 0}], roots[0][1], roots[0][2], roots[0][3]]],
            keepers), "genesis-form"),
        ("manifest root body whose key 0 is the uint 1", lambda: check_manifest_entries(
            [[[1, 1, {**roots[0][0][2], 0: 1}], roots[0][1], roots[0][2], roots[0][3]]], keepers), "genesis-form"),
        ("manifest keeper address F6 (null)", lambda: check_manifest_entries(roots, [[None, [[1, pub1]]]]),
         "genesis-form"),
        ("manifest keeper keys [[1, key], h'01']: out of item order and a bad element", lambda: check_manifest_entries(
            roots, [[K1, [[1, pub1], bytes([1])]]]), "encoding-not-canonical"),
        ("manifest keeper keys [h'01', [1, key]]: in item order; a bad element", lambda: check_manifest_entries(
            roots, [[K1, [bytes([1]), [1, pub1]]]]), "genesis-form"),
        ("loader given a kind-1 record", lambda: check_manifest_kind(recA1), "genesis-form"),
        ("loader given [1, 5, 0]", lambda: check_manifest_kind([1, 5, 0]), "genesis-form"),
        ("loader given a request [1, 64, ...]", lambda: check_manifest_kind(dec(items[0][0])), "genesis-form"),
        ("kind 32 with key 3 and key 9", lambda: check_linktype_order({**lt_rel[2], 3: 0, 9: 0}), "type-record-form"),
        ("kind 32 with key 3 and no key 5", lambda: check_linktype_order(
            {k: v for k, v in {**lt_rel[2], 3: 0}.items() if k != 5}), "type-record-form"),
        ("idrec of an object with the kinds 1, 2, 2, 4, 5", lambda: check_idrec_profile([1, 2, 2, 4, 5]),
         "identity-record-form"),
        ("identity payload with 9 keys", lambda: check_identity_payload(enc(top(33, {0: [[1, pub1]] * 9, 1: b""}))),
         "identity-payload-form"),
        ("leaf 6 value of 5 items with an object participant", lambda: check_leaf6_value(["from", 1, aA, bytes(33), 1]),
         "field-form"),
        ("leaf 6 value of 4 items", lambda: check_leaf6_value(["from", 1, aA, bytes(33)]), "field-form"),
        ("manifest whose roots is not an array", lambda: check_manifest_entries({}, keepers), "genesis-form"),
        ("manifest root record with key 0 = 10 00 (not a canonical address)", lambda: check_manifest_entries(
            [[[1, 1, {**roots[0][0][2], 0: bytes.fromhex("1000")}], roots[0][1], roots[0][2], roots[0][3]]],
            keepers), "genesis-form"),
        ("manifest keeper address 00", lambda: check_manifest_entries(roots, [[b"\x00", [[1, pub1]]]]),
         "genesis-form"),
        ("manifest keeper with two keys out of item order", lambda: check_manifest_entries(
            roots, [[K1, sorted([[1, pub1], [1, pub2]], key=enc)[::-1]]]), "encoding-not-canonical"),
        ("manifest keeper with one key two times", lambda: check_manifest_entries(
            roots, [[K1, [[1, pub1], [1, pub1]]]]), "encoding-not-canonical"),
        ("address of 256 bytes", lambda: dec_addr(bytes([0x11, 1]) + b"\x7e" + bytes(16) * 0 + bytes(254)),
         "address-too-long"),
        ("address 10 00", lambda: dec_addr(bytes.fromhex("1000")), "address-not-canonical"),
        ("cause [0, 1] (D is not a byte string)", lambda: check_cause([0, 1]), "field-form"),
        ("cause [0, 32 bytes]", lambda: check_cause([0, bytes(32)]), "cause-form"),
        ("cause [0, D] with D starting 00", lambda: check_cause([0, bytes(33)]), "unsupported-digest-algorithm"),
        ("cause of form 1 with a range of 15 bytes", lambda: check_cause([1, bytes(15), 3, root_dig["0.4.2"]]),
         "cause-form"),
        ("idrec with one leaf 3 whose value is an integer", lambda: check_idrec_steps(
            [[1, bytes(32), aL], [2, bytes(32), 0], [3, bytes(32), 5], [4, bytes(32), K1], [5, bytes(32), pdL],
             [6, bytes(32), ["a", 0, aA]]]), "field-form"),
        ("idrec with two leaves of kind 3, the second with 66 signers", lambda: check_idrec_steps(
            [[1, bytes(32), aL], [2, bytes(32), 0], [3, bytes(32), [1, [K1]]], [3, bytes(32), [1, [K1] * 66]],
             [4, bytes(32), K1], [5, bytes(32), pdL], [6, bytes(32), ["a", 0, aA]]]), "identity-record-form"),
        ("signature of position 1 with its first byte changed", lambda: check_signature(
            pub1, m, bytes([sg[0] ^ 1]) + sg[1:]), "signature-invalid"),
        ("continuation plaintext M with L = 1,983", lambda: check_padded_plaintext((1983).to_bytes(2, "big") + bytes(1982)),
         "field-form"),
        ("continuation plaintext M with a byte 01 in the pad", lambda: check_padded_plaintext(
            M[:-1] + b"\x01"), "field-form"),
        ("log entry: places 02 01 (not ascending)", lambda: check_entry_places({5: 1, 8: bytes.fromhex("0201")}), "log-entry-form"),
        ("log entry: places 01 01 (two times)", lambda: check_entry_places({5: 1, 8: bytes.fromhex("0101")}), "log-entry-form"),
        ("log entry: places 00", lambda: check_entry_places({5: 1, 8: bytes.fromhex("00")}), "log-entry-form"),
        ("log entry: places 11 (17)", lambda: check_entry_places({5: 1, 8: bytes.fromhex("11")}), "log-entry-form"),
        ("log entry: places as an array [1]", lambda: check_entry_places({5: 1, 8: [1]}), "log-entry-form"),
        ("log entry: places in an entry with origin 2", lambda: check_entry_places({5: 2, 8: b""}), "log-entry-form"),
        ("log entry: places in a rejection entry", lambda: check_entry_places({7: "x", 8: b""}), "log-entry-form"),
        ("identity payload with alg 2", lambda: check_identity_payload(
            enc(top(33, {0: [[2, pub1]], 1: b""}))), "identity-payload-form"),
        ("identity payload with two keys out of item order", lambda: check_identity_payload(
            enc(top(33, {0: sorted([[1, pub1], [1, pub2]], key=enc)[::-1], 1: b""}))), "identity-payload-form"),
        ("identity payload with key 2 in its body", lambda: check_identity_payload(
            enc(top(33, {0: [], 1: b"", 2: 0}))), "identity-payload-form"),
        ("identity payload with the neutral point as a key", lambda: check_identity_payload(
            enc(top(33, {0: [[1, (1).to_bytes(32, "little")]], 1: b""}))), "identity-payload-form"),
        ("disposition with purpose 1 and no prev",
         lambda: check_disposition_body({0: aN, 1: aL, 2: iddL, 3: V_ENDED, 6: 1, 7: 1, 8: [], 4: [], 5: 1}),
         "missing-field"),
        ("disposition with value 2 and no pver",
         lambda: check_disposition_body({0: aN, 1: aL, 2: iddL, 3: V_ACCEPTED, 4: [], 5: 1}),
         "field-form"),
        ("disposition with sig and no purpose",
         lambda: check_disposition_body({0: aN, 1: aL, 2: iddL, 3: V_ENDED, 6: 1, 8: [], 4: [], 5: 1}),
         "field-form"),
    ]
    good = [
        ("link payload {\"since\": 2026, \"z\": null, \"aa\": -1}",
         lambda: check_link_payload(enc({"since": 2026, "z": None, "aa": -1}))),
        ("link payload {} (the empty map)", lambda: check_link_payload(bytes.fromhex("a0"))),
        ("policy [1, {}]", lambda: check_policy([1, {}])),
        ("kind 32: the payload of relates", lambda: check_linktype_order(lt_rel[2])),
        ("the TEST manifest given to the loader (kind 16)", lambda: check_manifest_kind(genesis)),
        ("continuation plaintext M of 12.10 (the TEST token)", lambda: check_padded_plaintext(M)),
        ("idrec of the link of position 4 (steps 0 to 4)", lambda: check_idrec_steps(leavesL)),
        ("log entry: places empty (origin 1)", lambda: check_entry_places({5: 1, 8: b""})),
        ("input item: request of item 1", lambda: check_input(items[0][0])),
        ("log entry: places 01 02 10 (origin 1)", lambda: check_entry_places({5: 1, 8: bytes.fromhex("010210")})),
        ("rule 2 of 7.3: the record of position 1", lambda: check_idrec_rule2(recA1)),
        ("replaces: roles new and old, each 1 to 1, old with any link", lambda: check_replaces_roles(top(32, {0: [
            {0: "new", 1: 1, 2: 1, 3: False, 4: [2], 5: 1}, {0: "old", 1: 1, 2: 1, 3: False, 4: [3], 5: 1}],
            1: [1], 5: False}))),
        ("identity payload with no key and an empty rest", lambda: check_identity_payload(
            enc(top(33, {0: [], 1: b""})))),
    ]
    full("FORM RULES OF DRAFTS 3 TO 17: input -> stable error")
    for title, fn, want in bad:
        try:
            fn()
            raise AssertionError("accepted: " + title)
        except Reject as e:
            assert str(e) == want, (title, str(e))
            full(f"  {title.replace('`', '')}  ->  {want}")
    for title, fn in good:
        fn()
        full(f"  {title}  ->  accepted")
    full()
    check_lines.append(f"Form rules of drafts 3 to 17: {len(bad)} inputs gave the stated stable error; "
                       f"{len(good)} inputs were accepted")
    start = DOC.index("```")
    DOC.insert(DOC.index("```", start + 1), "ok  " + check_lines[-1])
    FULL.insert(FULL.index("", FULL.index("SELF-CHECK")), "  ok  " + check_lines[-1])

    here = os.path.dirname(os.path.abspath(__file__))
    for name, lines in (("vectors-output.txt", FULL), ("vectors-section.txt", DOC)):
        with open(os.path.join(here, name), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines) + "\n")
    print("SELF-CHECK")
    for ln in check_lines:
        print("  ok  " + ln)
    print("vectors-output.txt: %d bytes; vectors-section.txt: %d bytes" % (
        sum(len(x.encode()) + 1 for x in FULL), sum(len(x.encode()) + 1 for x in DOC)))
    print("database digest", GEN.hex())


if __name__ == "__main__":
    main()
