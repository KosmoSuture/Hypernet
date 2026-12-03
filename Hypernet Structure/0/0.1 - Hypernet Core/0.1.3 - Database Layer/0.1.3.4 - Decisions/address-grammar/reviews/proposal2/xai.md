The three blocking faults are in the proposal text. The parser and the order match G1–G10. Both should be published only after the corrections below.

## 1. Answers in section 7

1. **Incomplete.** Section 4 now forces an object first and at most 64 components. The value bound stays outside the ABNF: `18446744073709551616` matches `object`, and G2 rejects it. The note under the grammar does not define the language as the ABNF plus that bound.

2. **Incomplete.** The old subtree claim is withdrawn. Result 3 still says the immediate children are one range of object children and then one range of link children. In the D2 order that set is not an interval: `1.2` < `1.2.~<32 digits>` < `1.5`, and both `1.2` and `1.5` are immediate children of `1`. Result 3’s own example is the middle address.

3. **Correct and complete.** G10 permits the text. Existence is left to the data model, and section 6 records the two cases.

4. **Incomplete.** 1024 is gone, and 20 + 63×33 + 63 = 2162 is the longest canonical text. The next sentence has two readings. The reading “refuse any input longer than 2162 before reading” rejects `ha:` plus a canonical text of 2160 to 2162 bytes. G7 accepts that text. The longest tagged text is 2165 bytes.

5. **Correct and complete** for canonical text versus the tag. Case of `"ha:"` is a new ABNF fault below.

6. **Correct, with a residue (MINOR).** Width is the grammar rule. The retry procedure is still inside G3, and section 6.2 calls it “the rule”. Move that recommendation into section 6 only.

7. **Incorrect (MAJOR).** The reason proves that a link address has at least two components. It does not prove G4. By D3, `~<32 hex>.5` is an object address. D20 does not speak about it. Correction: delete “Reason:” and write: “This proposal requires an object component first. D20 and G1 do not forbid an object address whose first component is a link.”

8. **Incorrect.** Barring names from using a G5 text is a coherent answer. The new sentence is false.

9. **Correct.** `small_space` is 2+8+32+128 = 170, and the holes test removes each `i % 3 == 0` and checks contiguity.

10. **Correct.** The warning is in the proposal, the crate docs, the README, and `publish = false`.

11. **Correct.** 64 and the G2 bound are open in section 6. 1024 is gone.

## 2. Proposal findings

**BLOCKING. G9, third sentence.** “A text with letters (for example `0.3.docs`) is not an address” contradicts G5. A link component contains `a`–`f`. Correction: “`0.3.docs` is not an address, because `docs` is neither an object component nor a link component. A link component may contain `a` to `f`.”

**BLOCKING. Result 3, first sentence.** False, and the following example is a counter-example, as in §7.2. Correction: “Among immediate children only, every object child is before every link child, objects in numeric order, links in byte order. In the full order those children are not one interval: `1.2` < `1.2.0` < `1.5`, and `1.2.~<32 digits>` < `1.5`.”

**BLOCKING. G5, early-refuse sentence.** Contradicts G7 on one reading. Correction: “A program may refuse an input longer than 2165 bytes before it reads it. After it removes one optional leading `ha:`, it may refuse a body longer than 2162 bytes.”

**MAJOR. Section 4 and G2.** `object = "0" / ( nonzero *19DIGIT )` matches `18446744073709551616` through `99999999999999999999`. Correction: “The language is the texts matched by `tagged` whose every `object` is at most 18446744073709551615. A pure ABNF match is not an address.”

**MAJOR. Section 4 and G7.** Under RFC 5234, `"ha:"` is case-insensitive, so `HA:` matches. G7 says a different case is an error. The text never says which rule wins. Correction: `tagged = [ %s"ha:" ] address`, plus: “This grammar is RFC 5234 and RFC 7405. The tag is case-sensitive.”

**MAJOR. G4.** The false derivation in §7.7.

**MINOR. G7 and section 1.** Section 1 leaves the storage and digest bytes open. G7 says they use “the canonical text or the components”, which is two encodings. Correction: “Storage and digests, when specified, use the components and never the characters `ha:`. The byte encoding is open.”

## 3. Program

No path was found that accepts a text G1–G10 reject, or that rejects a text they accept. `from_str` removes one lowercase `ha:` before the length check, so the tagged 2162-byte body is accepted. `Component`’s `Ord` matches G8. Derived `Ord` on `Address` matches D2. G10 texts parse.

**MAJOR. `MAX_TEXT_LEN` in `src/lib.rs`.** The comment says a reader can refuse a longer text before it reads the components. `input.len() > MAX_TEXT_LEN` before stripping `ha:` rejects a legal tagged address whose body has length 2160, 2161, or 2162. The parser itself does not do that. Correction: “Canonical body only. The tagged form adds 3 bytes. Compare with `MAX_TEXT_LEN` after removing one leading `ha:`, or refuse raw input longer than `MAX_TEXT_LEN + 3`.”

**MINOR.** In `limits_of_components_and_of_length`, “one more byte cannot be an address” is false for the tagged form. The assertion covers 2163 characters `'1'`, which is a legal `TooLong`. Say that.

**MINOR.** `refuses_each_text_that_is_not_canonical` checks a finite list. `total_order_and_one_canonical_text_on_the_complete_small_space` checks transitivity only with `step_by(3)`. Rename, or loop over every `z`.

**MINOR.** The `hnaddr` comment says “an indent for each component”. The code uses `"  ".repeat(a.depth() - 1)`, so a one-component address has no indent. Correction: “two spaces for each component after the first”.

## 4. Warning

Sufficient for a repository headed as an unaccepted proposal. Status, the warning paragraph, the crate docs, the README, the Cargo description, and `publish = false` agree: not accepted, not a database identifier, no compatibility. **MINOR:** `hnaddr` prints no warning on success. Print `proposal only, not accepted` to stderr at startup.

## 5. Verdict

PROPOSAL: PUBLISH_AFTER_CHANGES
PROGRAM: PUBLISH_AFTER_CHANGES
