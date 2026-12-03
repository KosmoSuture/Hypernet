## Proposal review

- **G1 — MAJOR.** Consistent with D2, but the limits 1 and 64 are unsupported policy choices. It is unambiguous, but G1 and G5 jointly mean some 64-component lists are forbidden by length. **Correction:** justify both limits from storage/query requirements and state explicitly that all limits apply conjunctively.
- **G2 — MINOR.** Consistent, complete, and a practical representation choice, but D2 does not require 64 bits. **Correction:** identify it as a proposed interoperability limit, not something derived from D2.
- **G3 — MAJOR.** Fixed-length marked data is consistent with D20, but “makes it at random” does not specify uniformity, cryptographic generation, collision detection, or retry. **Correction:** require 16 uniformly generated cryptographic bytes and atomic reject-and-retry at the anchor’s home range.
- **G4 — MINOR.** Consistent but not implied by D2/D3/D20. It unambiguously excludes a top-level link. The root-namespace reason is absent. **Correction:** give that reason or leave this restriction open.
- **G5 — BLOCKING.** The prose is deterministic, but the displayed grammar fails to enforce the 64-component and 1024-byte limits. Thus “Grammar” accepts texts the rules reject. **Correction:** put the limits in normative semantic constraints beside the grammar, or encode the component bound and explicitly state the byte check.
- **G6 — MAJOR.** Canonicality is sound only if “text form” excludes the accepted `ha:` spelling. G7 otherwise gives two accepted spellings. **Correction:** define “canonical text form” as unprefixed G5 text; define `ha:` plus canonical text as a separate tagged input form. Equality must concern the canonical form.
- **G7 — MINOR.** Consistent and syntactically complete, but calling `ha:` a “scheme” risks implying a registered URI syntax. **Correction:** call it a provisional tag unless a complete URI specification is intended.
- **G8 — MINOR.** Consistent with D2, complete, and useful for separating immediate object and link children. **Correction:** retain it, but narrow Result 3 to *immediate children*; arbitrary object addresses are not one range when object components may follow links.
- **G9 — MINOR.** Consistent and a good namespace separation. It does not decide whether address-shaped numeric strings can also be names. **Correction:** say name/address interpretation requires an external type or namespace.

Result 5 is a **BLOCKING unresolved semantic decision**: the proposal cannot both accept such addresses and say it does not decide whether they can exist. **Correction:** explicitly permit components after links—consistent with D3’s last-component rule—or prohibit them grammatically. I recommend permitting them and stating that links may anchor either kind of child.

## Open questions

1. **128 bits:** Accept with cryptographic uniform generation plus atomic collision rejection/retry. State a maximum population and collision analysis; randomness alone cannot promise no collision.
2. **Limits:** Accept `u64` provisionally. Do not accept depth 64 or 1024 bytes without storage and traversal justification; specify one coherent bound model.
3. **Order:** Retain object-before-link because it gives useful immediate-child ranges and is exactly allowed by D2.
4. **After-link objects:** Permit them explicitly. D3 deliberately classifies by the last component, and D20 does not prohibit a link anchor.
5. **Broken data-model rule:** None follows from quoted D2/D3/D20. This cannot be answered for unquoted rules; audit the complete accepted model before acceptance.
6. **Implementation agreement:** Mostly, but not completely; see below.

## Program review

- **MAJOR — `read_all`:** `let t = line.trim();` makes `sort` and `tree` accept leading/trailing spaces, contrary to G5. **Correction:** parse `line` unchanged; only skip an exactly empty line if that CLI convention is documented.
- **MAJOR — `tree`:** It prints only the last component and indentation. If parents are absent, output such as an indented component is not a valid or intelligible tree and can lose contextual identity. **Correction:** print full addresses, synthesize missing ancestors, or document it as an indented sorted listing.
- **MINOR — `Component::Link` documentation:** “The last component of a link address” contradicts permitted internal link components. **Correction:** “A marked 128-bit component; an address is a link address when this is its last component.”
- **MINOR — `reads_and_writes_the_same_text`:** The `ha:1.1` case demonstrably writes different text (`1.1`). **Correction:** rename it `canonicalizes_and_round_trips_text`, or move prefix handling to a separate test.
- **MAJOR — uniqueness testing:** `read(write(x)) == x` tests round-trip, not “exactly one text form”; the parser deliberately accepts a tagged alternative. **Correction:** test canonical serialization separately and test rejection of every noncanonical unprefixed form.
- **MINOR — generation:** `link(random)` accepts caller-chosen bytes and does not implement G3’s random-generation requirement. **Correction:** describe this crate as a syntax/value library, or add a cryptographically secure creation API with collision handling outside this value type.

The derived order is **exactly correct**: enum declaration order gives `Object < Link`; `u64` is numeric; `[u8;16]` is lexicographic byte order; and `Vec` is lexicographic with a proper prefix first. This matches G8 and D2.

## Publication risk

Publishing can create de facto interoperability through persisted strings and sorted indexes despite disclaimers. The label must say: **“Unaccepted proposal; grammar, limits, classification, and ordering may change incompatibly. Do not persist, exchange, index, or use these values as database identifiers. No compatibility or migration guarantee.”**

PROPOSAL: REJECT  
PROGRAM: PUBLISH_AFTER_CHANGES
