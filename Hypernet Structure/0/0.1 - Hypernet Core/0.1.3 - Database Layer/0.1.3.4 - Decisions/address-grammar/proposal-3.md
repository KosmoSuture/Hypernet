# Address grammar: proposal 3

This document is written to the STE writing rules (documentation standard 0.1.3.2.6, stage 1).

**Status:** proposal 3, 2026-12-03. **Not accepted.** An OpenAI model and an xAI model reviewed proposal 1
(results: "reject" and "accept after changes") and proposal 2 (results: "publish after changes" from the
two). Sections 7 and 8 give the answers to their findings. In a confirmation round on this proposal, the two
said that the library can be published; one asked for a correction in section 6, which is applied. The reviews
are in `reviews/`. An
experimental library in Rust (`Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/0.1.3.8 - Code/hypernet-address`) implements this proposal so that persons can test it.

**Warning.** The library is not a database interface. Do not store, exchange or index its values as database
identifiers. Each choice in this proposal can change with no compatibility. If the library and this proposal
do not agree, this proposal is correct.

## 1. Why this proposal exists

The formal data model (0.1.3.3.14) uses addresses but does not give their grammar. Section 14 of the data model
says that the object model (0.1.3.3.1) must supply "the grammar of an address (D2, D3, D20)" and "the total
order of components (D2)". The object model is an older document that is not rewritten on the new data model.
This proposal supplies the two items for the **text** of an address. It also proposes the width of the value
of D20.

The form in bytes for storage and for digests is a separate decision and is open.

## 2. What the data model fixes

- **D2.** An address is a list of components. "Prefix" compares complete components. The addresses make a tree.
  There is a total order of components. The order of addresses compares component by component from the first;
  if one address is a prefix of the other, the shorter address is first.
- **D3.** An address is a link address if its last component has the mark `~`. All other addresses are object
  addresses.
- **D20.** The address of a link is the address of its anchor with one more component. The component has the
  mark `~` and a random number of a fixed length.

## 3. The proposed rules

All limits apply together.

**G1 (components).** An address has 1 to 64 components. D2 and D3 give the minimum: an address has a last
component. The maximum is a proposed limit for interoperability. Its purpose is that a program can refuse a
very long text early. No rule of the data model gives the number 64.

**G2 (object component).** An object component is a whole number from 0 to 2^64 - 1. The maximum is a proposed
limit for interoperability. D2 does not give it.

**G3 (link component).** A link component is a value of 128 bits. This grammar does not say how the value is
made: each value of 128 bits has a text. D20 says that the value is a random number. How a range makes it is
not a rule of this grammar (see section 6, question 2).

**G4 (first component).** The first component is an object component. This is a choice of this proposal. D20
and G1 give that a link address has a minimum of two components. They do not forbid an object address whose
first component is a link component (for example `~<32 digits>.5`). This proposal refuses such a text.

**G5 (canonical text).** The canonical text of an address is its components in sequence with one full stop
(`.`) between two components.
- The text of an object component is its decimal digits (`0` to `9`). No leading zero is permitted, with the
  exception of the number zero, which is `0`. No sign and no space are permitted.
- The text of a link component is `~` and exactly 32 hexadecimal digits. Only the digits `0` to `9` and the
  lowercase letters `a` to `f` are permitted. The first two digits are the first byte.

From G1 to G5, the longest canonical text has 2162 bytes: a first component of 20 digits, 63 link components
of 33 bytes, and 63 full stops. This number is a result and not a separate rule. The longest tagged form (G7)
has 2165 bytes. A program can refuse an input longer than 2165 bytes before it reads it. After it removes one
optional `ha:` from the start, it can refuse a remaining text longer than 2162 bytes.

**G6 (one canonical text).** Each address has exactly one canonical text, and each canonical text is the text of
exactly one address. Two addresses are equal if and only if their canonical texts are equal as bytes.

**G7 (tag).** A program can write the tag `ha:` before the canonical text to show that the text is a Hypernet
address. This is the tagged form. A reader removes one `ha:` from the start, if it is there, and then applies
G1 to G6 to the remaining text. The tag has lowercase letters only. A second tag, a different case and a space
are errors. The tag is not a part of the address: equality and order use the components. Storage and digests, when
they are specified, use the components and never the characters `ha:`. The encoding in bytes is open. The tag is provisional. It is not a registered URI scheme.

**G8 (order of components).** Each object component is before each link component. Two object components
compare as numbers. Two link components compare as their 16 bytes, from the first byte.

**G9 (names).** A text that G1 to G5 accept is an address. The rules for names, which are a separate decision,
cannot use such a text as a name. The text `0.3.docs` is not an address, because `docs` is not an object
component and is not a link component. A link component can contain the letters `a` to `f`.

**G10 (components after a link component).** The grammar permits a component of each kind after a link
component. Thus `1.~<32 digits>.5` is the text of an object address (D3 uses only the last component), and
`1.~<32 digits>.~<32 digits>` is the text of a link address. Syntax is not existence: the grammar says which
texts are addresses, and the data model says which entities a range can make. The data model must say if a link
can be an anchor (D20 does not prevent it) and if an object can have an address below a link address. A range
can refuse a text that this grammar permits.

## 4. Grammar

```
tagged     = [ %s"ha:" ] address
address    = object *63( "." component )
component  = object / link
object     = "0" / ( nonzero *19DIGIT )
link       = "~" 32HEXLOW
nonzero    = %x31-39
DIGIT      = %x30-39
HEXLOW     = DIGIT / %x61-66
```

This grammar uses RFC 5234 and RFC 7405. The tag is case-sensitive. The language of addresses is the set of
texts that `tagged` matches and in which the value of each `object` is not larger than 18446744073709551615.
A text that matches the grammar but has a larger number is not an address.

## 5. Results that follow

1. All addresses that have a given address as a prefix are one continuous part of the order of addresses. A
   program can thus read a full subtree as one range. This follows from D2 for each order of components. The
   tests of the library check it on a complete small space of 170 addresses, and on that space with a third of
   the addresses removed.
2. `1.2` is before `1.10`, because components compare as numbers. A sort of the canonical texts as text gives a
   different order. A program must not sort addresses as text.
3. If you look only at the immediate children of an address, each object child is before each link child. The
   object children are in the order of their numbers, and the link children are in the order of their bytes.
   In the full order of addresses these children are not one continuous part: `1.2` is before `1.2.0`, which is
   before `1.5`; and `1.2.~<32 digits>` is before `1.5`.

## 6. Questions that stay open

1. The number 64 of G1 and the number 2^64 - 1 of G2 have no reason from storage or from queries yet. The
   storage specification must confirm them or change them.
2. G3: how a range makes the value is a decision for the data model. A possible rule: the home range of the
   anchor takes 16 bytes from a cryptographic random generator, refuses a value that it gave before below the
   same anchor, and tries again, in one atomic step. With that rule each collision causes one more try, and
   it is not sure that the tries end. If the tries are independent and uniform, and a minimum of one value is
   not used, the tries end with probability 1. An implementation must give a limit of tries or say what occurs
   on failure. The largest number of links below one anchor and the chance of a collision are not calculated.
3. G10: the data model must decide the two cases.
4. This proposal was compared with D2, D3 and D20 only. Before acceptance, each rule of the data model that
   says "the order of addresses" must be read again with G8.

## 7. Answers to the reviews of proposal 1

| Finding | Answer |
|---|---|
| The grammar accepted a first link component, more than 64 components and a number with no limit (OpenAI, xAI: blocking) | Section 4 is new. The one constraint that is not in the grammar is stated below it. |
| Result 3 said that a program can read the objects below an address and not read the links (xAI: blocking) | Wrong. Result 3 now speaks of immediate children only and gives the counter-example. |
| The proposal permitted a component after a link and said that it did not decide (OpenAI: blocking) | G10 is new: the grammar permits the text; existence is a decision of the data model. |
| The limit of 1024 bytes refused addresses that G1 permits (the two reviewers) | Removed. The largest length is now a result (2162 bytes). |
| "Text form" and `ha:` gave two accepted spellings (the two reviewers) | G5 and G6 speak of the canonical text. G7 defines the tagged form exactly. |
| "A range makes it at random" is not a rule of text (the two reviewers) | G3 gives the width only and recommends the rule for the range to the data model. |
| G4 had no reason (OpenAI) | The reason is in G4. |
| A name that has only digits is also an address (the two reviewers) | G9 is changed. |
| The tests did not check what result 1 said (xAI) | The library has a test on a complete small space, with and without holes. |
| The label of the library must be stronger (the two reviewers) | The warning is at the top of this proposal, in the library, and in its README. The crate has `publish = false`. |
| The limits 64 and 1024 have no reason from storage (OpenAI) | Agreed for 64. It is in section 6 as an open question. |

## 8. Answers to the reviews of proposal 2

| Finding | Answer |
|---|---|
| Result 3 still said "one range" for the immediate children; they are not one continuous part of the full order (the two reviewers: blocking) | Result 3 is written again with the counter-examples. |
| In ABNF the text `"ha:"` matches each case, but G7 refuses a different case (OpenAI: blocking; xAI: major) | The grammar uses `%s"ha:"` and names RFC 7405. |
| G9 said that a text with letters is not an address; a link component has letters (xAI: blocking; OpenAI: major) | G9 is corrected, and it now refers to G1 to G5. |
| "Refuse a longer text before reading" refused a legal tagged form (xAI: blocking) | G5 gives the two numbers: 2165 bytes with the tag, 2162 after the tag is removed. |
| The ABNF accepts a number larger than the limit (the two reviewers: major) | The text below the grammar now defines the language as the grammar and the limit together. |
| The reason for G4 did not prove G4 (the two reviewers: major) | G4 is now stated as a choice of this proposal, with the case that it refuses. |
| G3 used D21, which this proposal does not quote (OpenAI: major; xAI: minor) | The rule for the range is moved to section 6 as an open question, with no reference to D21. |
| G7 named two encodings for storage (xAI: minor) | Corrected. |
| "One more try" does not show that the rule ends (OpenAI: minor) | Section 6, question 2, gives the conditions. In the confirmation round the OpenAI model said that these conditions were not exact; its correction is applied. |
| Names and comments of tests, the comment of the largest length, the text of the tool, the README (the two reviewers) | Corrected in the library. The tool now prints a warning on each start. |
