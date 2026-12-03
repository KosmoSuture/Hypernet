1. **BLOCKING — D32/D29: supersession is not monotonic.** D32 says, “A link is superseded at a cut when an active ‘replaces’ link at the cut names it as ‘old’.” Let old link O be superseded by active replacement R. Before O’s home range adds the D29 case-3 end version, R can end normally under D24. At a closed cut containing R’s end but not O’s end, R is no longer active, so O is no longer superseded and can become active again under D39. D29 case 3 also ceases to apply, so O’s required causal end is no longer permitted. Smallest sound fix: make supersession permanent once a replacement has been active at any closed subcut, and let D29 cite that first-active event.

2. **BLOCKING — D24: “current disposition” has no defined cross-range meaning during activation.** The activation row requires “the current disposition ‘reserved’,” but D34 defines current disposition only at a cut. Unlike D6a and D36, D24 does not say whether the link range uses its last proved record, the causally current record, or the latest record actually committed in the participant range. A participant can reserve, then withdraw, while the link range still holds only the reservation and commits an active version citing it. The validity of that version is therefore undefined. Smallest sound fix: define activation validity from the cited reservation records, leaving D39 to determine whether they remain effective; alternatively add a participant-range authorization serialized against withdrawal.

3. **MAJOR — D4/D40: “type” is not defined as an immutable property.** D40 chooses destructive behavior based on whether “the entity is a type,” but section 2 defines only “link type,” and neither D7 nor another rule marks an entity permanently as a type. If an ended entity is erased and is later named by a type reference, one implementation can have deleted the payload that D18 and D14a require while another retained it. Smallest sound fix: define an immutable type kind or an equivalent immutable type-hierarchy predicate, require every type reference to target such an entity, and make D4/D40 use that predicate.

Section 16: all four cited draft-13 findings are directly answered. D4 now agrees with D40; D43 lists the cause for each D29 case; D36a supplies a total sequence order; and D38 now matches D36a item 2. Findings 1 and 3 above are neighbouring defects those edits did not resolve.

Sound checks:

- D11–D15 and bounded decreasing ranks establish INV-DM1.
- D36–D39 conservatively count reservations, so no hard-limit excess was found.
- D25–D32 otherwise give determinate signature sets and thresholds for admitted records.
- D42 provides one causally chained writer; no two-home-range state was found.
- D43’s first-record cases and decreasing finite heights support INV-DM6.
- D46–D47 define a unique viewer view once the external access decision is supplied.

I could not assess the replication protocol, security decision, key-loss behavior, address/rank limits, or the claimed model-check results because their referenced specifications and models were not provided. I also could not determine which defects draft 4 introduced without draft 4 or a diff.

OVERALL: SOUND_AFTER_CHANGES