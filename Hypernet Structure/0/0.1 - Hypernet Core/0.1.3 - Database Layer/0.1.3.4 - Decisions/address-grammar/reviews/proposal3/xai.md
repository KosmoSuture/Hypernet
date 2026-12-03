Section 8 is applied. The ABNF, the numeric sentence under it, G1–G10, and the parser accept the same texts. No new defect.

**Section 8**
1. Result 3: Applied. Immediate children are not a continuous part; the counter-examples are `1.2` before `1.2.0` before `1.5`, and `1.2.~…` before `1.5`. The test asserts those inequalities and does not claim contiguity.
2. Tag case: Applied. `%s"ha:"` and RFC 7405; `strip_prefix("ha:")` is case-sensitive; `HA:` and `Ha:` fail.
3. G9: Applied. A text is an address when G1–G5 accept it; `0.3.docs` is rejected; a link may contain `a`–`f`.
4. Length: Applied. Canonical maximum 2162, tagged maximum 2165. The parser strips one `ha:` and then uses 2162. `20 + 63*33 + 63 = 2162`. The longest tagged text is accepted.
5. Numeric cap: Applied. The language is `tagged` and each object is at most `18446744073709551615`. `u64` enforces that. Only 20-digit overflows are outside the cap.
6. G4: Applied. It is stated as a choice and refuses `~<32 hex>.5`. The ABNF starts with `object`; the code returns `FirstComponentIsLink`.
7. D21: Applied. D21 is gone. The generator rule is open question 2.
8. Encodings: Applied. G7 leaves the byte encoding open and keeps `ha:` out of storage and digests.
9. Termination: Applied. Question 2 says retries end only if the generator is good and the anchor is not near full, and that this is not calculated.
10. Library wording: Applied. Crate docs, README, `publish = false`, the length comment, and the `eprintln` on every `hnaddr` start match the “not accepted” warning. The eleven tests match the claims they name.

**Same texts.** Accepted texts are one optional case-sensitive `ha:` plus 1 to 64 components, the first an object, each object a canonical decimal in `0..=2^64-1`, each link `~` and 32 lowercase hex digits, either kind after a link. `1` and `ha:1` are one address. Order is G8, then D2 (`1.2` before `1.10`; a proper prefix is first). Prefix subtrees are one interval; immediate children are objects then links and are not an interval. The small space has 170 addresses. The wide 64-object text has 1343 bytes. Inspection only; I did not re-run the tests.

**New findings.** None. No new false statement, contradiction, language split, or code mismatch.

**VERDICT**
PROPOSAL: PUBLISH_AS_PROPOSAL
PROGRAM: PUBLISH
