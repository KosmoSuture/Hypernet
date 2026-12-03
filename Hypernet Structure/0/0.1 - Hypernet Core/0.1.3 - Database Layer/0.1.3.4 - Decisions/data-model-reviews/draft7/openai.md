## Findings

1. **BLOCKING — D33/D36 give no writer for a disposition of a nonexistent participant.**

   D14a permits a link to name an object address with no entity. D33 then says the disposition sequence is held by “the home range of the participant,” while D6 says an absent entity has no home range. D22a authorizes only an entity’s home range to add its disposition records. Therefore the `not known -> refused` case for a nonexistent participant has no authorized range that can commit it.

   This bites whenever an allowed absent object address is named and a refusal with D33 item 5 set to `none` is required.

   Smallest sound fix: define the range obtained by applying D22’s resolution rule to an absent object address as the sole disposition writer for that address. State that the same sequence belongs to the object when it is later created.

2. **BLOCKING — D17’s “ends when a participant ends” option is false at valid closed cuts.**

   D39 ignores ended participants unless they fill a hard-limit role. For a link with only non-hard roles, a closed cut can contain the participant’s end version while the link remains active under all three conditions of D39. D29 only requires the link’s home range to add an end version later; until then, the model still calls the link active.

   This bites when the type enables D17 item 8 and a non-hard participant ends. A valid query can return the link as active after the event that its type says ends it.

   Smallest sound fix: add to D39 that, when D17 item 8 is enabled, no participant is ended at the cut. Keep D29 as the subsequent state-cleanup rule.

3. **MAJOR — “The keeper withdraws” is not a defined or verifiable transition condition.**

   Several D36 rows depend on “the keeper of the participant withdraws” or “did not withdraw.” D33 gives no withdrawal field or required signature, and D43 names no withdrawal record or cause. D31 merely says that the keeper “controls the dispositions.”

   This bites when validating `reserved -> released`, `accepted -> ended`, or `accepted -> refused`: the material supplies no record-level fact by which two implementations can determine whether withdrawal occurred.

   Smallest sound fix: define withdrawal as an authenticated input to the disposition transition. Either require the current keeper’s signature on the resulting disposition record, or introduce a signed withdrawal record and cite it as a cause.

4. **MAJOR — D43 omits causes that D14a requires.**

   D14a requires the first version to cite the current version of every existing participant except those covered by its absent-object exception. The D43 row for “First version of a link” includes current participant versions only for participants covered by D26.

   This bites for an `anchor only` link with an existing object in a type-restricted, non-hard role. D14a requires the object version as a cause, but neither D26 nor the D43 row does.

   Smallest sound fix: add “the current version of every participant whose existence D14a requires” to D43’s first-version-of-a-link row.

5. **MAJOR — INV-DM6 assumes finite cause sets without requiring them.**

   The proof says “each record has a finite list of causes,” but D43 never states that requirement. In particular, D32 says a replacement rule supplies “a list of one or more identities” without saying it is finite, and a handoff cites the last record of every disposition sequence.

   An allowed record with infinitely many direct causes can have height 1 and infinitely many root causes. Heights then bound chain length but do not make the past finite.

   Smallest sound fix: state that every record has finitely many causes, every signer list is finite, and the disposition-sequence snapshot cited by a handoff is finite.

## Draft 6 findings

NOT answered: none, as narrowly stated. All six listed findings have direct fixes. The D14a and absent-participant changes nevertheless leave the neighboring defects in findings 1 and 4.

## Sound points

- Apart from the findings above, no D24/D36 transition was shown to break INV-DM2, INV-DM3, or INV-DM4.
- D38/D39’s reservation accounting prevents an active link from exceeding a hard limit.
- D25–D32 give determinate, nonempty signer sets, assuming the referenced security specification supplies usable keys.
- D3 and D11–D15 make participant-link chains strictly decrease in rank; INV-DM1 follows.
- Root records make the cause structure bootstrap-capable, and heights prevent cause cycles.
- D42 and INV-DM5 describe a single-writer handoff; no two-writer or no-writer entity state was found.
- D46–D47 define the viewer view deterministically from caller, closed cut, access decisions, and rank.

## Not assessable from the material

The replication protocol, model-checking results, key validity and loss, access-policy decisions, and root-identity key bootstrap are in referenced specifications that were not supplied. Draft 4 was not supplied, so the current defects cannot be attributed specifically to that draft.

OVERALL: NOT_SOUND