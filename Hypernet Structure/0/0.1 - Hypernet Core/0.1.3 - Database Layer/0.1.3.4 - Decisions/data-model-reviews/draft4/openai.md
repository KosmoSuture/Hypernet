## Findings

1. **BLOCKING — The model has no satisfiable genesis for types.**

   Definition: D18 requires every entity to have a type reference. D43 requires every first object or link version to cite “the version of the type that the type reference names.”

   Concrete case: In an empty database, the first type is itself an entity and therefore needs an already committed type version. Self-typing creates a causal self-cycle; two mutually typed entities create a causal cycle. Both violate D43’s requirement that causes already exist and have lower height.

   Smallest sound fix: Define one or more genesis type versions that do not require a type cause, or add a well-founded type level and require every type reference to point to a lower-level, already committed type.

2. **BLOCKING — A normal reservation authorizes an irreversible unsigned end.**

   Definition: D39(2) deliberately treats a cited `"reserved"` disposition as sufficient for activation. D29(2), however, permits an unsigned end whenever a hard-limit participant’s effective disposition is “not `accepted`.”

   Concrete case: A link activates while its disposition remains `"reserved"`, exactly as D39 permits. The home range can immediately add an irreversible `"ended"` version citing that reservation, even though nobody withdrew, ended, or refused.

   Smallest sound fix: In D29(2), enumerate actual terminating values—`released`, `ended`, and, where reachable, `refused`—and expressly exclude the activation-cited reservation.

3. **BLOCKING — The signer set for a `replaces` link has two definitions and an incomplete causal basis.**

   Definition: D25 says the signer list is computed from the consent rule of the link’s own type. D32 instead says a `replaces` link’s signers come from the replacement rule of the old link’s type.

   Concrete case: If those rules name different identities, the model does not determine which signer list is stored or used by D27. Moreover, D43 requires the old link’s identity record as a participant-link cause, but not the old link’s referenced type version whose replacement rule must be evaluated. A closed cut can therefore contain the `replaces` proposal without the record needed to validate its signer list.

   Smallest sound fix: State explicitly that D32 overrides D25 for `replaces` links, define the replacement rule’s output as a nonempty list of identities, and require the first `replaces` version to cite the old link’s referenced type version plus any versions needed to resolve dynamic signers.

4. **MAJOR — `reserved → accepted` does not preserve INV-DM3 as written.**

   Definition: D33(5) makes every disposition record name the participant version whose policy was used. INV-DM3 requires that policy to permit every accepted record. The D36 row `reserved → accepted` contains no policy condition and does not constrain D33(5).

   Concrete case: Version 1 of a participant permits the reservation. Version 2 denies it. The link activates, and D36 permits an accepted record naming version 2 because the only stated condition is that the active version cites the reservation. That record violates INV-DM3.

   Smallest sound fix: Require the accepted record to name the same policy version as the reservation, or require the policy in the version named by the accepted record to permit acceptance.

5. **MAJOR — D37 counts dispositions from the wrong roles against a hard limit.**

   Definition: D37 counts every reserved or accepted link of the type. It does not require the participant to fill the role name to which the particular hard limit applies.

   Concrete case: Type T has hard limit 1 on role `owner` and no hard limit on role `viewer`. Participant P has one accepted T link only as `viewer`. D37 counts that link against P’s `owner` limit, so P cannot reserve its first link as `owner`, even though the invariant’s owner count is zero. If P fills several hard-limited roles, D36’s singular phrase “the limit” also fails to select which limits must pass.

   Smallest sound fix: Define each count as links where the participant fills the specific role governed by that limit, and require all applicable role limits to remain below their respective bounds.

6. **MAJOR — The history viewer view is not a defined function.**

   Definition: D47 precisely builds the visible-state view from entities, but says only that a history view is built “in the same way from all versions.”

   Concrete case: A participant has one version visible to the caller and a later version hidden. The document does not say whether the participant is “in the view” for covering a link version, whether view elements are entities or `(entity, version)` pairs, or which participant version accompanies a historical disposition. Different implementations can return different histories for the same caller and cut.

   Smallest sound fix: Define history-view elements as version-qualified records and give explicit covering, redaction, and disposition rules for those elements.

7. **MINOR — “Current version” is undefined before an entity’s first version.**

   Definition: D6 selects the largest version at or before the cut but defines no result when none exists.

   Concrete case: A closed cut can precede an entity’s first record. D45 and D46 then refer to its current state and access policy without defining whether the entity is absent or the expressions are undefined.

   Smallest sound fix: Define an entity with no version at the cut as absent, with no current version, state, payload, keeper, or access policy.

## Draft-3 finding disposition

| Draft-3 finding | Answered in draft 4? |
|---|---|
| Finite past did not follow from causes | YES |
| Retry could add a second accepted disposition above a limit | YES |
| No selected current version | YES |
| Signers could not be computed for a nonexistent participant | YES |
| Keeper was both fixed and changeable | YES |
| Conflicting signatures for end | YES for the original conflict; finding 2 is a new D29 defect |
| Missing handoff/type/disposition causes | YES for those listed omissions |
| No disposition order after move | YES |
| First active link had no cause | YES |
| Ended participant still had an accepted attachment | YES |
| No unique first home range | YES |
| Missing object could later become a link and close a cycle | YES |
| Role map appeared twice in the identity digest | YES |
| One participant in two roles could not reserve | YES |
| D14 identity unavailable after end | YES |
| Visibility and covering were undefined | YES for visible state; history remains defective |
| Handoff could disagree with the log | YES |

Thus none of the exact draft-3 findings remains unanswered, but draft 4 introduces or exposes the defects above.

## Sound points

- D3 and D11–D15 give participant-link chains a strict, bounded rank descent; no participant cycle or unbounded participant-link chain remains.
- D24, D37 and D39 do not permit an active hard-limited link above the limit; D37’s defect is overcounting, not undercounting.
- D42’s causal handoff gives one eligible home range and writer at a closed cut.
- D43’s decreasing natural-number height establishes finite causal pasts once a satisfiable genesis exists.
- The visible-state part of D46–D47 is rank-ordered and deterministic, assuming the security specification supplies a deterministic access decision.
- No model-level permanent deadlock follows from a released proposal reservation: D24 still permits the current link keeper to cancel. Whether key loss removes that actor is outside the supplied material.

## Could not assess

The supplied material does not define key loss and signature-key validity, the access-policy decision, concrete replacement rules, replication behavior, proof formats, or protocol preservation of the stated invariants. Those parts cannot be assessed here. There is no code to review.

OVERALL: NOT_SOUND