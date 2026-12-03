## Finding

1. **BLOCKING — D40 gives contradictory erase semantics for type versions.**

   D40 first says: “An erase record does not remove the payload of a version of a type.” It later says: “The erase record removes the payload of each version of the entity.”

   When the erased entity is a type, both statements apply. One requires the type payload to remain; the other removes it. If removed, later validation cannot evaluate the D17 rules used by D14a, D25, D27–D29, D32, D37, and D39.

   Smallest sound fix: change the latter sentence to: “The erase record removes the payload of each version of the entity, except a version of a type.” D4 should continue to defer to this qualified D40 rule.

## Section 16

- Withdrawal versus ended participant: answered by D36a items 1–2.
- Erased type rules: **NOT answered**, because D40 states both retention and removal.
- Causes of a first disposition record: answered by D43.
- Visible effective dispositions: answered by D45 and consistent with D47.
- Reserved-to-accepted after later active versions: answered by D36a item 4 and D43.
- Handoff of an ended entity: answered by D42 and the explicit D6a exception.
- Ending a superseded link: answered by D29 case 3; D24 and D36a permit the consequent changes.

## Sound checks

- D24 and D36 define the required activation, cancellation, ending, withdrawal, and acceptance transitions; no additional invariant-breaking transition was found.
- D38–D39 prevent a link from remaining active after a required hard-limit disposition becomes ineffective; D29 provides an ending cause.
- D25–D32 give determinate signer sets and signature requirements for the cases shown.
- INV-DM1 follows from verified, strictly decreasing positive ranks.
- D43 supplies the previously missing first-disposition causes, and its finite branching plus decreasing heights supports INV-DM6.
- D42 preserves one writer across handoff, including for ended entities.
- D46–D47 define the viewer view by caller, closed cut, access decision, and ascending rank.

I could not assess defects introduced specifically by draft 4 because neither draft 4 nor a diff was supplied. I also could not assess the referenced replication models, protocol, key rules, access-decision specification, proof format, or address/rank limits because those materials were not provided.

OVERALL: NOT_SOUND