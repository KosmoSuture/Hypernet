---
title: "Proposal: the class of a type (answer to 0.1.3.3.14, section 15, item 25)"
status: "proposal for draft 32 of 0.1.3.3.14; not applied; not reviewed"
date: "2026-12-08"
author: "editor of 0.1.3.3.14 (drafts 29 to 31)"
---

# Proposal: the class of a type

This is a proposal only. It does not change 0.1.3.3.14. Draft 31 stays as it is while the model check of
draft 31 runs. A draft 32 can take the text of section 2 below.

## 1. The problem

Section 15, item 25, of draft 31 asks how a range knows that a type is a link type, or that an entity is an
identity. D17, D25, D30 and D40 need this. The first joint review of the first program (OpenAI, finding F2,
blocking) found that the first program classifies types by their names in a "profile table". The class
decides the digest of a payload (D40), the keys of a signature (D30), and if the rules of a link type apply
(D14a, D17). Thus the classification is a rule of the data model, not a limit of one program.

A mark on a root type alone is not sufficient. D18a permits a type whose type reference names a type-making
root type. Such a type (for example, a type "person" for identities) is not a root type, and a mark on root
types does not give its class.

## 2. The proposed text

**D7, new item 7** (after item 6):

> 7. for a type (D18a): its class (D18b).

**D8, one changed sentence.** Before: "items 1, 4 and 5 for each entity; item 2 for each entity that is not a
root type; item 3 for a link only." After: "items 1, 4 and 5 for each entity; item 2 for each entity that is
not a root type; item 3 for a link only; item 7 for a type only."

**D18b (class), new rule after D18a:**

> **D18b (class).** Each type has exactly one class: "object", "link", "identity", or "type-making". The
> class is item 7 of the identity record of the type (D7). Thus it does not change in a later version of the
> type.
>
> 1. A root type can have each of the four classes. The genesis set gives it, in the identity record of the
>    root record (D18, condition 3).
> 2. A type that is not a root type has the class "object", "link" or "identity". It never has the class
>    "type-making".
> 3. A type that is not a root type is valid only if its class is the class that the named version of its
>    type gives for the types that it makes (D18, the type reference). That version is a version of a
>    root type with the class "type-making", and its payload gives exactly one class. The type reference
>    does not change (D7). Thus a later version of that root type does not change the class of an existing
>    type.
>
> For an entity that is not a root type, let C be the class of the type that its type reference names. The
> entity is a link if C is "link", an identity if C is "identity", and a type if C is "type-making" (D18a).
> If C is "object", the entity is an object that is not an identity and not a type. A link type is a type with the class "link". A root type is
> an object, and it has no class of its own as an entity. An entity whose class is "link" has a link address,
> and each other entity has an object address (D3). The first version of an entity is not valid if this is
> not so.

**D18a, one changed sentence.** Before: "An entity is a type when it is a root type, or when its type
reference names a type-making root type." After: "An entity is a type when it is a root type, or when its
type reference names a root type with the class "type-making" (D18b)." The sentence "Specification 0.1.3.3.1
marks some root types as "type-making"" is removed: the class of D18b takes its place. The sentence on "the
marks" in the genesis set becomes "the classes".

**D14a, one added condition** (to the list of the first sentence): "the type reference names a type with the
class "link" (D18b)".

**D24, row "make an object", one added condition:** "the type reference names a type whose class is not
"link" (D18b)". (A root record does not obey D24; D18, condition 3, covers it.)

**D30, one added sentence** (after "A signature is valid if ..."): "The cited version is a version of an
entity with the class "identity" (D18b). If it is not, the signature is not valid."

**Section 15, item 25:** replaced by "Answered in draft 32 by D18b."

**Section 14, row 0.1.3.3.1:** "The list of the root types with their marks (D18a)" becomes "the class of
each root type, in its root record (D18b); the form of item 7 of D7; and the form by which the payload of a
version of a type-making root type gives one class."

## 3. Test against the rules

- **D17 and D14a.** A link names a link type by its type reference. D14a now tests that the class of that
  type is "link". The rules of D17 are in the payload of each version of a type with the class "link". A
  type with the class "link" that has no valid D17 payload is a question for 0.1.3.3.1 and 0.1.3.3.2, as
  today.
- **D18.** The root records give the class of each root type (condition 3 already says that a root record
  obeys D7). A keeper that a root record names and that has no version has no class to test. The exception
  of D30 covers it, as today. When it gets a first version, its type must have the class "identity", or no
  signature by it is valid (new sentence of D30).
- **D18a.** The depth of types does not change: a type is a root type or a type that a type-making root type
  made. D18b, item 2, keeps this: a type that is not a root type can not be type-making.
- **D30.** The test of a signature now also reads the class of the identity. The class is in the identity
  record of the type, which the first version of the identity cites (D43, row "first version of an object").
  Each range that holds the cited version holds that type version and its identity record (D36a, item 1).
  Thus the test stays a function of the record and its smallest closed cut. The list of inputs (D36a,
  section 14, row 0.1.3.3.6) needs "the type of the cited version of the identity".
- **D40.** "If the entity is an identity" now has one meaning: its class is "identity". The two-part digest
  applies to such an entity only. For each other entity, nothing changes. A type has a class, but an erase
  of a type removes no payload (D40, item 2), as today.
- **The rank and the version of a type (D13, D14, D32).** No change. The rank rules use the version of the
  link type that the type reference names. The class does not depend on a version.
- **D3.** The address mark and the class must agree. D18b adds this as a condition of the first version.
  Thus no entity is a link by its address and an object by its class.

## 4. What a byte format needs

- The class is item 7 of the identity record of each type, in its own leaf of the identity digest (D8). It
  is in the first version. It never changes, and an erase does not remove it (D15).
- A type-making root type gives, in the payload of each version, the one class of the types that it makes.
  The payload of a type is never removed (D40, item 2).
- The class of a root type is in its root record. The genesis set fixes it.
- A reader finds the class of an entity from the identity record of the type that its type reference names.
  That type version is a cause of the first version of the entity (D43). Thus each range that holds the
  entity holds it.
- The profile table of the first program then becomes a list of root records with their classes. It needs
  no rule of its own.

## 5. What it closes, and what it breaks

- **Closes item 25.** A range knows the class of each entity from records that it holds. D17, D25, D30 and
  D40 then have one meaning for "link type" and "identity".
- **Breaks the identity digest of each type.** Each type gets one more leaf. No database exists yet, so no
  stored record changes. The digests in the test vectors of the format specification change.
- **Adds a fixed limit.** A type can not change its class. A type-making root type makes types of one class
  only. A database that wants identity types and link types needs two type-making root types (or more). The
  genesis set must contain them.
- **Shows one more fact to a host** (section 15, item 9): the leaf of item 7 shows that an entity is a type.
  The address and the type reference show this already.
- **Does not decide** if a keeper (D9, D31) or a signer (D25, D32) must be an identity. The new sentence of
  D30 makes a signature by an entity that is not an identity invalid, thus such a keeper can not act. A
  later draft can add the rule "a keeper is an identity" as a condition of D9 and D31.
- **Open choice, not taken here:** item 3 of D18b permits each type-making root type exactly one class. A
  type-making root type could give a list of classes instead. One class is the smaller rule.

## 6. Judgment

The form of the coordinator works with two changes. First, the class of a made type must come from the
version of the type-making type that the type reference names, and not from its current version. The type
reference is fixed (D7, D18), so the class does not change. Second, the class must also be stored in the
identity record of each type, so that a format reads it from a part that never changes and that the identity
digest covers. Item 2 of D18b ("a type that is not a root type is never type-making") keeps D18a as it is.
With these two changes, the rule closes item 25 and makes the profile table of the first program a genesis
list. The rule touches D3, D7, D8, D14a, D18a, D24, D30, D40 (only the meaning of "identity"), sections 14 and
15. No review examined this text. A model check of draft 31 does not cover it.
