"""Vectors I1 to I6 of 0.1.3.7.4 (identity_payload_ok), with the functions of compute_vectors.py.

Planning tool, standard library only. It is not database code. Run: python -I security_vectors.py
(from this folder). It prints each payload in hex, its length, and the result of the form test of FMT 7.10.
"""
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compute_vectors as cv  # noqa: E402  (the format tool; its main() does not run on import)


def key(label):
    return cv.ed_public(hashlib.sha256(label.encode("ascii")).digest())


def payload(keys, rest):
    return cv.enc(cv.top(cv.K_ID_PAYLOAD, {0: keys, 1: rest}))


def result(b):
    try:
        cv.check_identity_payload(b)
        return "yes"
    except cv.Reject as r:
        return "no (" + str(r) + ")"


pub3 = key("hn/db/TEST-KEY/3")
rest = b"identity 1.9: profile text"
nine = sorted(([cv.ALG_ED25519, key("hn/db/TEST-KEY/SEC/%d" % i)] for i in range(1, 10)),
              key=lambda k: cv.enc(k))

cases = [
    ("I1", "the payload of FMT 12.11", payload([[1, pub3]], rest)),
    ("I2", "as I1, alg 2", payload([[2, pub3]], rest)),
    ("I3", "as I1, a key of 31 bytes (the first 31 bytes of the key of I1)", payload([[1, pub3[:31]]], rest)),
    ("I4", "9 keys (seeds hn/db/TEST-KEY/SEC/1 to 9), in item order", payload(nine, rest)),
    ("I5", "one key 0100..00 (the neutral point)", payload([[1, b"\x01" + b"\x00" * 31]], rest)),
    ("I6", "keys empty, rest as I1", payload([], rest)),
]

for name, text, b in cases:
    print("%s  %s" % (name, text))
    print("    %d bytes; identity_payload_ok: %s" % (len(b), result(b)))
    print("    sha256 %s" % hashlib.sha256(b).hexdigest())
    for i in range(0, len(b), 48):
        print("    " + b[i:i + 48].hex())
