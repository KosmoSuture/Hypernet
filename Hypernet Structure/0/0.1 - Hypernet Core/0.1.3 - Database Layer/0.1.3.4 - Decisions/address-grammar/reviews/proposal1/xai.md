The core of the grammar matches D2, D3, and D20. Two stated consequences are false or unenforceable, and the formal grammar is wider than the prose. The library follows G1–G8; its derived order is exactly D2 plus G8. Publishing it would close open choices.

## Rules

**G1.** Consistent with D2 and with D3 (an address has a last component, so it is non-empty). The bound 64 is a new limit. It is a clear bound. It is a sound denial-of-service cap. It is not reachable for wide components, because G5’s 1024-byte cap is tighter (finding F3).

**G2.** Consistent. D2, D3, and D20 do not fix the domain. With G5’s canonical decimal, each value has one spelling. `u64` is the right bound.

**G3.** The width is a reading of D20’s “fixed length,” which D20 leaves open. “A range makes it at random” is not a text rule. Any 128-bit value has a text form. Uniqueness belongs to the range (D21, cited in question 1), not to the spelling.

**G4.** Consistent and complete. By D20 a link address is an anchor address plus one component, and by G1 the anchor is non-empty, so the first component is an object component. A lone `~…` would have an empty anchor.

**G5.** The character rules are consistent with D3’s mark, complete, and right: no leading zero, no sign, lowercase hex, first hex pair is the first byte. The 1024-byte sentence is a second policy and fights G1.

**G6.** Consistent. G5 makes the map between component lists and canonical texts bijective, so byte equality of canonical texts is component equality. “Text form” must mean that canonical text. The `ha:` spelling is a second external string.

**G7.** Consistent only as a label outside the address. The prose has two readings: letter case, repetition, and whether 1024 is measured before or after the strip. Section 4’s ABNF allows one exact `ha:`.

**G8.** Consistent with D2: D2 requires some total order of components, and address order is then fixed. G8 is total and agrees with equality. Objects before links is the right choice for immediate children. It does not separate object addresses from link addresses in a subtree.

**G9.** Consistent, and right to leave names out. Incomplete for one collision: a name made only of digits is an address under G5.

Section 4 is not G1–G9. The ABNF accepts a leading link, more than 64 components, and integers above `2^64−1`. Those productions contradict G1, G2, and G4. The comments are not productions.

## Open questions

1. **Use 128 bits.** A collision below one anchor must be a retry by the range, which D21 already allows. 64 bits collides under ordinary fan-out. 256 bits lengthens every address and buys nothing once the range refuses a value it already issued. G3 should say “128-bit value,” not “made at random.”

2. **Keep `0 … 2^64−1` and 64 components. Delete the 1024-byte cap,** or replace it with the real maximum under G1–G4, which is 2162 bytes: a 20-digit first component, 63 link components of 33 bytes, and 63 dots. Sixty-four full object components are already 1343 bytes, so the cap rejects addresses G1 counts as legal. Revisit 64 only if a later rule allows long chains of link anchors.

3. **Keep G8.** Immediate children of an anchor then form two ranges: object children in numeric order, then link children. The swapped order is also consistent with D2, and it puts a random range in front of the numeric one. State the child split only. Result 3’s second sentence is false.

4. **The grammar must accept an object component after a link component.** D3 says an address whose last component lacks `~` is an object address, which is `1.~<32 hex>.5`. Refusing that string is a change to D3 and has to be written there. The same holds for a link anchored at a link: D20 does not forbid it. Syntax is not store existence. One normative sentence must say that the store may still refuse the object.

5. **No rule among the quoted D2, D3, and D20 depends on an order that G8 breaks.** D2 asks for a component order and for prefix-first address order. Subtree contiguity follows from that shape for any component order. G8 and raw text order differ on unequal digit lengths (`1.2` before `1.10` as addresses; the texts sort the other way). A rule that sorted texts would already break D2.

6. **`src/lib.rs` agrees with G1–G8.** Parser, `Display`, `from_components`, and the derived order implement those rules. It also implements the open permissions (link then object, link then link). The failures are the tool, two comments, and the tests.

## Order

`Component`’s derived `Ord` is G8. Variants are ordered as written, so every `Object` is before every `Link`. `u64` compares as a number. `[u8; 16]` compares from index 0, and the parser stores the first hex pair in index 0.

`Address`’s derived `Ord` is D2. It compares the `Vec` from the first component, and `Vec`’s order places a proper prefix before the longer vector.

That match depends on `Object` staying the first variant. An explicit `Ord` should cite G8.

## Program defects

`link`’s comment states an open choice as D20:

```rust
/// The address of a link with this address as its anchor (D20).
```

D20 does not say every address may be an anchor. `kind_parent_child_and_prefix` then locks both open shapes: `link.link(...)` and `link.child(1)`.

`Component::Link` is documented as “the last component of a link address.” The type allows it in any later position, and result 5 depends on that.

`hnaddr tree` prints a false tree. After sorting, it prints only the last component, indented by `depth() - 1`. For input `1.1.1` and `1.2.1` both lines are `    1`. Those addresses are cousins. Indent-by-depth shows siblings only for a prefix-closed set. `read_all` also `trim`s lines and `dedup`s. G5 forbids spaces. The help text for `sort` says each line is printed in order, so dropping duplicates is extra.

`reads_and_writes_the_same_text` asserts `ha:1.1` writes as `1.1`. That is scheme stripping, and the input text is different. `properties_on_many_addresses` checks contiguity only inside a sample whose object parts are in `{0,1,2}`, whose link ids differ only in the last byte, and whose depth is at most 5, then `dedup`s. Section 5.1 says the tests check that every subtree is one interval of the full order. They do not. `1.{L1}` before `1.{L2}` also holds if links are compared from the last byte, because those two values differ only in the first byte. `"1".repeat(1025)` is `TooLong` and also larger than `u64`, so it does not test the length rule.

## Risk

Yes. The public types are the open choices: `[u8; 16]` (question 1), `u64` and `MAX_COMPONENTS` (question 2), variant order (question 3), and `child` / `link` returning `Ok` on a link receiver (question 4 and result 5). A `BTreeMap<Address, _>` in another crate freezes G8. The sentence “it does not fix a database decision” is false of a crate other code can depend on.

The label has to say: **PROPOSAL ONLY, not accepted. Not a database interface. Do not depend on this crate. Do not use these types as a storage key, sort key, map key, or digest. Width, depth, text length, object-before-link order, `ha:`, and a link component that is not last are unaccepted choices. The database may refuse a string this crate accepts. `Ord` is the proposal’s order. `publish = false` until the proposal is accepted.** The proposal stays normative if the crate and the text ever disagree.

## Findings

**F1. BLOCKING.** Section 4 ABNF. It accepts a leading link, more than 64 components, and `nonzero *DIGIT` with no upper bound. Correction: first component is `object`; at most 64 components; lexical `object` then reject values above `18446744073709551615`; length measured on the canonical text.

**F2. BLOCKING.** Section 5, result 3, sentence 2. Under anchor `1` the order includes `1.2` (object), `1.2.~L` (link), `1.5` (object), `1.~M` (link), `1.~M.5` (object by D3). Object addresses and link addresses interleave, so a subtree range cannot skip links. Correction: “The immediate children of an anchor are one object range followed by one link range. Deeper addresses do not split that way.”

**F3. MAJOR.** G5’s “not longer than 1024 bytes,” enforced at `from_str` by `s.len() > MAX_TEXT_LEN` and at `from_components` by `to_string().len()`. A 20-digit component plus 31 link components is 32 components and 1074 bytes, so G1 allows it and G5 refuses it. Correction: delete the cap, or set it to 2162 and test that string and one byte more.

**F4. MAJOR.** G7, the sentence that a reader accepts the text with and without `ha:`. Case, repetition, and the moment of the length check have two readings. The code strips one exact `ha:` and then measures. Correction: strip one leading case-sensitive `ha:`, then apply G1–G6; reject `HA:`, `ha:ha:`, and spaces; canonical text, order, equality, storage, and digests have no scheme.

**F5. MAJOR.** `link`’s doc comment and the two `unwrap` assertions in `kind_parent_child_and_prefix`. They treat “a link may be an anchor” and “an object may sit under a link” as settled. Correction: document both as “builds a text the proposal permits; the store may refuse it,” and name the test accordingly.

**F6. MAJOR.** `hnaddr.rs`, the `tree` arm, `println!("{}{}", "  ".repeat(a.depth() - 1), last)`. Correction: print the full address, and if the parent was not in the input, show the missing parent. `read_all`: stop trimming and stop deduplicating, or document both as part of the command.

**F7. MAJOR.** Section 5.1, “the tests of the library check this,” against `Gen::address` (`% 3`, `b[15]`, depth at most 5) and the sample contiguity loop. Correction: delete the sentence, or exhaust a small full space (two object values, two link ids, depth at most 4) where every parent is present and absent cousins are included.

**F8. MINOR.** `order_of_addresses`, the pair `L1`/`L2`. Correction: also compare `~00…02` with `~01…00`, which sorts one way from the first byte and the other way from the last, and assert `"1.10" < "1.2"` as text while the addresses compare the other way.

**F9. MINOR.** `reads_and_writes_the_same_text`, the assertion `a("ha:1.1").to_string() == "1.1"`. Correction: move `ha:` and `to_uri` into a test named for the scheme. Add `a("ha:1.1") == a("1.1")`.

**F10. MINOR.** `"1".repeat(MAX_TEXT_LEN + 1)` expects `TooLong` and is also not a `u64`. Correction: 49 copies of `18446744073709551615` joined by `.` (1028 bytes) expect `TooLong`; 48 copies (1007 bytes) expect `Ok`.

**F11. MINOR.** `Component::Link`’s doc comment. Correction: “128-bit component, written `~` and 32 lowercase hex digits. It makes the address a link address only when it is last (D3).”

**F12. MINOR.** Derived `Ord` on `Component`. It matches today because `Object` is written first. Correction: write `Ord` by hand, cite G8, and test `Object(u64::MAX) < Link([0; 16])`.

**F13. MINOR.** G9, “a name with letters.” Correction: “A text that G5 accepts is an address. Name rules cannot reuse it.”

## Verdict

PROPOSAL: ACCEPT_AFTER_CHANGES  
PROGRAM: PUBLISH_AFTER_CHANGES
