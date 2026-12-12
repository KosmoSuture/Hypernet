# Decisions on the first review of the draft 38 text

2026-12-10, Claude (Fable 5.2). Review: `draft38-text-review-1-codex.md` (OpenAI `gpt-5.6-sol`, text SHA-256
`0cef09d7…7772`): NOT_SOUND, 10 blocking, 10 major, 2 minor; no leftover of cascades; many blocks "sound as
written". The author applies each "Exact change" of the review, with these decisions where a choice exists.

1. **Restriction keeps two values (the author's text stays; the review's change is not taken).** With one
   last-writer value, a keeper could lift a restriction that a moderation or legal role set. The effective
   restriction is the stricter of the keeper value and the policy value. Design note M11 is amended to this.
2. **Key loss: recovery rule.** Take the review's change: each identity record has a bounded recovery rule
   (exact recovery identities and a threshold; it may be empty, and then loss of keys is final and the text
   says so). A recovery keeper-change raises both epochs and uses the terminal reserve.
3. **Budget and sequence: two quotas.** Ordinary records are rejected at the ordinary bound. A terminal reserve
   (records, bytes and sequence interval) is usable only by: end, revocation, epoch increase, release,
   release-and-erase, erasure, recovery keeper change, handoff. Records of policy roles are charged to a
   bounded account of the range policy, not to the target entity. The reserve must cover the largest cleanup,
   so the number of legal holds per entity has a bound.
4. **State package: chunks.** The package may be sent in bounded chunks under the one signed commitment.
5. **Import: origin trust.** An imported committed record is trusted for its origin-side transition validity.
   The importing range tests completeness of the proof, commitments, canonical form, format version (D67), the
   handoff package recomputation (D66) and the import-specific checks. The last sentence of D14 goes.
6. **Replay.** The consumed value is the digest of the unsigned request body (so a second valid signature of
   the same body cannot replay). The signature scheme must be strongly unforgeable; this is a requirement on
   0.1.3.3.6.
7. **Proof growth (review MAJOR on D36a, D40, D50, D68): not solved in this draft, stated as a limit and an
   open question with a decided direction.** Direction: a later draft replaces prefix proofs by bounded proofs
   against signed range checkpoints (a log commitment for inclusion, a state commitment for facts such as "not
   ended at this checkpoint"). Reason for waiting: it replaces the closed-cut machinery, and the first program
   is one range, where no cross-range proof is made. The text must say that draft 38 does not scale across
   ranges until that change, and that the proof limit can make a much-referenced entity unusable from other
   ranges.
8. **Invalid optional content part:** it is discarded; the proof import is not rejected for it (both places).
9. Every other finding: take the review's exact change, including the catch-all rejection row, the `unavailable`
   read result, the home-range policy for role exceptions in reads, the hold bound to the policy identity that
   set it, the authenticated ready record, the height bound, the signer of an ordinary link (the keeper at the
   record), `proposed -> proposed` keeper change, the genesis exception in D7 and D8, the non-circular signature
   body, the ordered two-role erasure body, exact references in ready, handoff and `version` conditions, the
   content-commitment wording (also in INV-DM8), cache normalization after each record, the ended-identity
   erasure waiver, and moving the release-and-erase row to D62.
10. Author's notes: the review accepted 1, 2, 4 to 7, 10, 12, 13, 15 to 20, 23; update or remove those notes.
    Notes 3, 8 (in part), 9, 11, 14, 21, 22 are settled by the items above.
