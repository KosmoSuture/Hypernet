Section 8, in row order:

1. Correct — Result 3 now expressly denies continuity and supplies valid counterexamples.
2. Correct — `%s"ha:"` makes the tag case-sensitive under RFC 7405.
3. Correct — G9 no longer excludes all letters and correctly delegates acceptance to G1–G5.
4. Correct — 2165 bytes before tag removal and 2162 afterward are the correct maxima.
5. Correct — the post-ABNF numeric constraint excludes syntactically matching values above `u64::MAX`.
6. Correct — G4 is identified as a proposal choice, not a consequence of D20.
7. Correct — generation is separated from textual representation and moved to the open questions.
8. Correct — G7 specifies no storage encoding; it says only that the tag is excluded and byte encoding remains open.
9. Incorrect — the new termination conditions are vague and neither necessary nor sufficient.
10. Correct — the supplied library, tests, tool, and README consistently carry the proposal warning; the tool warns on every start.

Findings:

- MAJOR — Section 6.2 falsely suggests that a “good” generator and an anchor “not near full” characterize termination. Even an independent uniform generator can collide indefinitely, although with probability zero; conversely, an unspecified “bad” generator can terminate immediately. Replace the sentence with: “Termination is not guaranteed. If attempts are independent and uniform and at least one value remains unused, the loop terminates with probability 1; an implementation must specify an attempt limit or failure behavior.” Define any weaker randomness model before making probabilistic claims.
- No new disagreement was found among the constrained ABNF, G1–G10, and the accepted texts.
- No proposal–library disagreement was found. Parsing, canonical output, tagging, component limits, ordering, prefix behavior, and components after links agree.

PROPOSAL: PUBLISH_AFTER_CHANGES  
PROGRAM: PUBLISH
