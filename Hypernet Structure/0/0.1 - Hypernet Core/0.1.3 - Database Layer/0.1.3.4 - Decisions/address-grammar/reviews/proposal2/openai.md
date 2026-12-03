## 1. Round-1 answers

1. **Incomplete.** Section 4 fixes the first component and component count, but its ABNF still accepts object values above `18446744073709551615`. The prose side constraint fixes proposal conformance, not the claimed grammar mismatch.
2. **Incorrect.** Revised Result 3 still calls immediate children “one range.” In the full address order, descendants intervene: `1.2 < 1.2.0 < 1.5`. The test filters out non-children before checking, so it does not test contiguity.
3. **Correct and complete.** G10 clearly separates permitted syntax from existence.
4. **Correct and complete.**
5. **Incomplete.** G5/G7 distinguish canonical and tagged forms, but the ABNF tag is not case-sensitive; see below.
6. **Mostly correct.** Text and allocation are separated, but the new recommendation depends on unquoted D21.
7. **Incomplete.** D20 explains why an actual link needs a nonempty anchor. It does not, without an explicit prefix-closure rule, prove that syntactic object addresses such as `~<32 hex>.5` must be excluded. State G4 as a proposed root-syntax choice, or quote the rule that makes every prefix an address.
8. **Incomplete.** G9 is itself inaccurate and references G5 rather than all applicable rules.
9. **Correct and complete.** `each_subtree_is_one_continuous_part_of_the_order` checks the complete space and a subset with holes.
10. **Correct.** The warning is sufficiently strong and `publish = false` adds protection.
11. **Correct.** The 1024-byte limit was removed; 64 remains explicitly open.

## 2. New proposal findings

- **BLOCKING — Section 4/G7:** In standard ABNF, `"ha:"` is case-insensitive. Thus the ABNF accepts `HA:1`, while G7 rejects it. Replace it with `%s"ha:"` and state use of RFC 7405, or use `%x68.61.3A`.
- **MAJOR — Section 4/G2:** `object = "0" / (nonzero *19DIGIT)` accepts 20-digit values above `u64::MAX`. Either encode the range in ABNF or formally define accepted text as “the ABNF plus the stated numeric constraint”; do not imply the ABNF alone is exact.
- **BLOCKING — Result 3:** Immediate children are not contiguous ranges in the full order. Replace the first sentence with: “When only immediate children are considered, all object children precede all link children.”
- **MAJOR — G9:** “A text with letters … is not an address” is false: valid link texts contain `a`–`f`. Replace it with: “A component such as `docs` is neither an object nor a link component; therefore `0.3.docs` is not an address.”
- **MAJOR — G9:** “A text that G5 accepts” omits G1, G2 and G4. Replace with “A text accepted by G1 through G5.”
- **MAJOR — G3/Sections 1 and 6:** G3 invokes D21 although the proposal says it depends on and was compared only with D2, D3 and D20. Quote and review D21, or remove that reference and the allocation recommendation.
- **MINOR — Section 6.2:** A collision is not necessarily “one more try”; further collisions or exhaustion can prevent termination. Say that each collision causes a retry and that liveness requires RNG and capacity assumptions.

## 3. Program findings

The implementation’s accepted values and ordering agree with G1–G10. The defects are claims and tests:

- **MAJOR — `the_children_of_an_anchor_are_objects_and_then_links`:** It tests every syntactic address, not known anchors, and only the filtered order of children—not Result 3’s claimed ranges. Rename it to `immediate_children_are_objects_then_links_in_the_small_space`; separately correct Result 3.
- **MINOR — `refuses_each_text_that_is_not_canonical`:** False name: tagged forms are noncanonical but accepted, and only selected invalid texts are tested. Rename to `refuses_selected_invalid_texts`.
- **MINOR — `total_order_and_one_canonical_text_on_the_complete_small_space`:** Transitivity checks only `all.iter().step_by(3)`, not the complete space, and the test does not exhaust accepted spellings. Iterate over all `z` and rename the canonical claim to `display_is_injective_and_round_trips`.
- **MINOR — `hnaddr.rs` tree documentation:** Code indents `depth() - 1`, not “for each component.” Say “one indent for each component after the first.”
- **MINOR — README:** “classification … can change” contradicts the presentation of classification as fixed by D3. Remove “classification” or say that only proposed grammar choices and component order can change.

The publication warning is sufficient, but it does not excuse internal false statements.

PROPOSAL: PUBLISH_AFTER_CHANGES  
PROGRAM: PUBLISH_AFTER_CHANGES
