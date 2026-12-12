# Panel 2 digest: the exact changes for data model draft 24

Date: 2026-12-08. Author: 1.1.10.1.keel. Status: working paper, not reviewed. Planning text only.

## 1. What this paper is

The coordinator asked a second panel for the smallest changes of the data model that permit a change of two
entities in one step. The six questions are at the top of
`C:\HypernetSwarmData\requests\db-path-2\brief-full.txt`. Eight models of eight makers answered. Exact copies of
the eight answers are in `panel-2/` next to this paper.

| Short name | File | Note |
|---|---|---|
| OpenAI | `openai.md` | The baseline that the coordinator selected |
| xAI | `xai.md` | |
| Gemini | `gemini-4-carbon.md` | |
| Qwen | `qwen4-max.md` | |
| GLM | `glm-5.4.md` | |
| Mistral | `mistral-large-4-0.md` | The answer stops in the middle of a sentence in its example for question 1. It has no answer to questions 2 to 6 as separate parts; its rule text covers questions 2 and 3. I count it only where its text is clear. |
| DeepSeek | `deepseek-v4.1-flash.md` | |
| Cohere | `command-a-plus.md` | Short. Its answer to question 3 uses a wrong fact (see section 4). |

The Kimi answer was not in the folder when this paper was written.

**Limits.** No model had tools. A count names the models that say a thing in clear words. Each judgment is my
reading of draft 23. No model checker examined the new rules of any answer.

## 2. Question 1: an atomic step for several entities of one range

| Point | Agreement and disagreement | My judgment against the text |
|---|---|---|
| Is a change of the data model necessary? | 8 of 8: yes. | Right (DM D36a: one record at one position; D44: each closed cut is a valid "as of"). |
| Where the members are | One position for the complete group: OpenAI, xAI, GLM, Mistral, DeepSeek, Cohere (6). Positions one after the other, with a new rule for a cut: Gemini ("atomic closed cut"), Qwen ("admissible cut") (2). | One position. The definition of a closed cut (D44) then does not change. D29, D32, D36a and REQ-DM3 use that definition; xAI: "One record leaves the definition alone." The 2 models must change each use of "closed cut". |
| "One group record" or "member records" | A group record that holds the members: OpenAI, xAI, DeepSeek, Cohere. Member records with a mark, at one position: GLM, Mistral. | The difference is in words. OpenAI: "A group member is a record for every rule of this document." Draft 24 uses this sentence, so that D4, D6, D30 and D40 do not change. |
| Validity of the members | Each member in the state that the earlier members give: xAI, Gemini, Qwen, GLM, Mistral (5). All members in the state before the group: OpenAI, DeepSeek, Cohere (3). | The 5. Reason of the 5: an object and a link to it, or a link below a new anchor, in one group. That is an ordinary case (an order and its lines). The rule of the baseline is simpler, and it has no fault. Its cost is that this case needs two steps. I move from the baseline here. |
| What a member can be | Versions only: OpenAI, xAI, Mistral, DeepSeek, Qwen. Also erase, "ready" and handoff records: Gemini, GLM. No disposition record: each model that speaks about it. | Versions only. No example of the panel needs more. |
| Automatic records | After the complete group, never between two members: 8 of 8. | Right. |
| Who signs | Each member has the signatures of its row of D24, and each signature covers a digest of the complete group: OpenAI, xAI, Gemini, Qwen, GLM, Mistral, DeepSeek (7). A signature of "the keeper of the home range": Cohere. | The 7. A range has no keeper in draft 23. |
| Conditions: version and "absent" | 8 of 8 have a condition on a version. 7 have "no entity at this address" (GLM says that the first version already tests it). | In. |
| A condition on content | Not in the model now, reserve the kind: xAI ("A predicate on payload content is a query language"), Gemini, Qwen, GLM (4). In now, with the language from a different specification: OpenAI, Mistral, DeepSeek, Cohere (4). No model gives the language. | Not in. No answer gives a rule that is exact, total and small. Draft 23 has no form of a payload on which a rule can compute. Thus the range does not enforce "not below zero". Qwen says it plainly: "a keeper that signs a wrong payload writes a wrong balance." |
| A counter type | 8 of 8: no. | Right. |
| Is the named version of a condition a cause? | Yes: Gemini, Qwen, GLM. No: OpenAI, xAI. | No. The named version is in the same log and before the group. Each closed cut that contains the group contains it. |
| Invariants | No statement changes: OpenAI, xAI, GLM, DeepSeek, Cohere. "At each admissible cut": Qwen, Gemini. A new invariant "no cut contains a part of a group": Qwen. | One new invariant for the group. The others keep their words. |

## 3. Question 2: the same for two ranges

| Position | Models |
|---|---|
| Reserve fields for a transaction now (identifier, state, coordinator, list of ranges) | OpenAI |
| Reserve a state "prepared" of a version (and an identifier) now | Gemini, Mistral, DeepSeek |
| No new state of a version. Reserve one mark on the group and reject an unknown value | Qwen ("completion mark") |
| No field. Change the words of D45 so that visibility comes from the state, and reserve values of the lists | GLM |
| Nothing now, or only a general reserved place in the header | xAI ("No reserved field, and no state 'written and not yet visible', belongs in draft 24"), Cohere |

All 8 say: no protocol for two ranges in draft 24.

**My judgment.** A state "prepared" of a version is wrong for this model. xAI gives the reason from the text:
"Under D6 the largest version number is the current version. A newer 'prepared' version would hide the active
version that a caller must still see." OpenAI and Qwen say the same. Thus the place for a later rule is the
group, and not the version. Draft 24 gives the group a kind with one value and rejects each other value. This is
the smallest form that 4 answers support (OpenAI, Qwen, and in effect xAI and GLM), and it adds no field to a
version.

## 4. Question 3: what a signature covers (DM D30)

| Point | Agreement and disagreement | My judgment |
|---|---|---|
| Is it a fault? | Yes, change D30: OpenAI, xAI, Gemini, Qwen, GLM ("a gap that is cheap to close now"), Mistral, DeepSeek (7). No: Cohere. | Change. Cohere says that causes "are part of the proof, not the record itself". This is wrong: DM D43 says "Each record cites its causes and gives its height". |
| What a home range can do today | Add a cause that the signer did not name, and make each proof larger: xAI, Qwen, GLM, DeepSeek. Select which "reserved" record an activation cites: Qwen, GLM, Gemini. | Right. The D43 table gives causes that a record "must cite". It does not forbid one more cause for a version. |
| Does the signature cover the height? | Yes: OpenAI, Qwen, GLM, Mistral, DeepSeek (5). No, because the causes fix it: xAI, Gemini (2). | Yes. It costs nothing, and the handoff row of D30 already covers it. |
| The signature of a disposition record | Covers the causes also: OpenAI, Qwen, Mistral, DeepSeek (4). No change: xAI ("The keeper cannot know that cause"). Only the cited link version: Gemini. | No change in draft 24. The keeper signs an input before the range takes it, and DM D36a makes the range select the causes. The signature already covers the record before it. I am not sure; 4 models disagree with me. |
| How a signer knows the value | The maker holds each cause and computes the height; the position is not signed; a request that became old is rejected and signed again: OpenAI, xAI, Qwen, GLM, Gemini. DeepSeek: the range can ask for the signature after it prepares the record. | The 5. DeepSeek's form needs a second message and is not necessary. |

## 5. Question 4: time

| Position | Models |
|---|---|
| A time record as an item of the input belongs in draft 24 | Gemini ("it CANNOT wait"), Qwen (the item and the record only, no rule of expiry), GLM (the record now, the rules later) |
| It is the right form; the answer gives the rule and does not say "now" | OpenAI |
| It can wait | xAI ("It can wait"), Cohere, DeepSeek ("This can wait if the payload form is extensible ... If the byte form will not be extensible, reserve a time record kind now") |
| No clear answer | Mistral (the answer stops before it) |

8 of 8 (where they speak): no clock of a node in a rule; a time can only be a record that comes in the one order
of the input.

**My judgment.** No majority says that the rule must be in the model before the bytes are fixed. A new kind of
item later does not change a stored record (xAI, DeepSeek). Qwen's reason for "now" is that a time record goes
into heights and proofs; that is true for each new kind of record, and it changes no old record. Draft 24
reserves the kind and says what "the time" means in D36a. It adds no rule.

## 6. Question 5: what else must change before the bytes are fixed

| Point | Models | Draft 24 |
|---|---|---|
| A format mark, a kind mark and a rule "reject what you do not know" in each record | OpenAI, Gemini, Qwen, GLM, DeepSeek, Cohere | A subject of the format specification (0.1.3.7.1). Draft 24 adds the rule for the kinds that it defines (group, condition). |
| How a record names a cause, also a member of the same group | OpenAI, xAI, Qwen, GLM | A requirement on 0.1.3.3.1 in D43. |
| A domain mark in each signed message | OpenAI, xAI, Qwen | Format specification. |
| The mark "any link" in D17 | Gemini | In (one sentence). |
| The digest of a payload with a random value that an erase removes | Gemini | Not in draft 24. It is open question 4 and a format decision. It is a good candidate for 0.1.3.7.1. |
| A signature of the keeper on an erase record | GLM | Not in draft 24. No finding of a review asked for it. Recorded as a candidate. |
| A link address that is not random, for "one link for one role map" | Gemini | Not in. It is open question 7. |
| A smaller proof (D36a, item 1) | Gemini | Not in. The coordinator put it out of this draft. |

## 7. Question 6: what not to change

Agreement, each from 3 models or more: no global log; no clock; no counter type; no protocol for two ranges now;
no change of the rank, of the list of signers or of the type reference; no change that makes a link less than
an entity; no code of an application as a condition.

Disagreement: "a state 'prepared'" is on the "do not" list of xAI, Qwen and OpenAI, and on the "do" list of
Gemini, Mistral and DeepSeek (section 3).

## 8. Where draft 24 moves from the baseline

| Baseline (OpenAI) | Draft 24 | Reason |
|---|---|---|
| Each member valid in the state before the group; no member cites a member | Each member valid in the state that the earlier members give; a cause can be an earlier member | 5 of 8; an object and its link in one step |
| A member for each of two or more different entities | One member or more; two versions of one entity are permitted | It follows from the rule above; xAI and GLM permit it |
| Conditions include "a stated deterministic predicate of an entity type" | Two kinds only; the kind is the reserved place | 4 of 8, and no exact rule exists |
| A transaction envelope with six reserved fields | A kind of the group with one value | xAI, Qwen: a reserved field enters a digest and stays |
| The signature of a disposition record covers the causes | No change | The keeper does not select those causes (D36a) |
| A range-time record (D36e) with a rule | A reserved kind, no rule | No majority for "now" |
