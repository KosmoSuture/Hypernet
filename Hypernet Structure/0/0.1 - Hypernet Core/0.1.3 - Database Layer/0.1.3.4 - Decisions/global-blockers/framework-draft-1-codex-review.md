Findings

1. BLOCKING — P2, P3. “Rights first, law second” is unsafe language. It can be read as permission to violate binding law. Change it to: “Law is a hard constraint. Rights and safety govern choices within the lawful range. Unlawful demands are challenged through lawful process.”

2. MAJOR — P1. “Serious harm” is undefined. An operator or state could use it to suppress dissent. Add a closed definition, evidence standard, necessity test, proportionality test, written reasons, appeal, and periodic review.

3. BLOCKING — P4, D13, D19. “A delete hides” is not a lawful global deletion policy. GDPR Articles 5, 16, and 17 require storage limitation, rectification, and erasure in defined cases. Public-interest archiving is a limited exception. It is not a permanent-platform exemption. Replace hiding with three distinct actions: visibility restriction, legal preservation, and irreversible erasure. Permit permanent audit records only when minimized and lawfully retained. [GDPR Articles 5 and 17](https://eur-lex.europa.eu/eli/reg/2016/679).

4. MAJOR — D1. Encryption does not place private space outside the law. The operator still processes metadata, account information, ciphertext, and access logs. The household exemption does not exempt the service provider. Change “Private content is yours alone” to a precise encryption and metadata statement. [GDPR recital 18](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/).

5. MAJOR — D1. The framework omits reports about private content. Once employees, automated systems, or users supply actual knowledge, legal duties can arise even without general screening. Add a process for user reports, accidental discovery, emergency threats, preservation, and lawful disclosure. U.S. law does not require proactive CSAM scanning, but it requires reporting after actual knowledge. [18 U.S.C. 2258A(a), (f)](https://uscode.house.gov/us/usc/119-124/t18/s2258A/).

6. MAJOR — D1. “The owner can destroy the key” does not prove that all keys are gone. Recipients, backups, devices, custodians, and recovery services may retain copies. Replace it with a documented key lifecycle and an honest crypto-erasure limitation.

7. MAJOR — D2, D3. These decisions conflict. D2 makes publication automatic after sharing beyond a threshold. D3 says publication is an explicit act. Change the system to block the attempted transition and show a publication confirmation. Never convert silently.

8. BLOCKING — D2, D13. An uploader cannot consent to permanent processing for every person depicted or named in content. Add third-party privacy complaints, rectification, erasure, victim removal, copyright claims, and court remedies. Publication consent must not waive other persons’ rights.

9. MAJOR — D4. “Declared jurisdiction” invites jurisdiction shopping. It does not determine applicable law. Establishment, user location, processing location, targeting, and custodian location all matter. Replace self-declaration with a counsel-approved jurisdiction matrix.

10. MAJOR — D4. Offshore key shares are not outside state power. Custodians can be coerced, compromised, sanctioned, acquired, or ordered locally. Cross-border handling may also invoke GDPR Chapter V. Add transfer mechanisms, conflict-of-law rules, collusion analysis, rotation, revocation, availability rules, and custodian audits. [GDPR Article 44](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/pdf#page=60).

11. BLOCKING — D5. A signature proves control of a key. It does not prove a civil identity. A court cannot recover an identity that was never reliably collected. Replace “a person who does serious harm can be found” with: “Available account and connection records may identify a user. Identification is not guaranteed.” Do not impose universal real-name verification.

12. MAJOR — D6. “No bulk access” is too absolute. Binding process, regulatory inspection, discovery, national-security law, or platform-scale oversight may demand large datasets. Replace it with: “No voluntary generalized access. Every compulsory demand is authenticated, minimized, logged, challenged where lawful, and disclosed when permitted.”

13. MAJOR — D7. A CSAM-only proactive screen is defensible. A CSAM-only compliance system is not. The DSA requires notice mechanisms and action after knowledge of other illegal content. It also requires prompt reporting of suspected crimes threatening life or safety. Add separate reactive systems for all legally actionable content. [DSA Articles 6–9](https://eur-lex.europa.eu/eli/reg/2022/2065), [DSA Article 18](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32022R2065).

14. MAJOR — D7. “Child sexual abuse material” needs a jurisdiction-specific legal definition. U.S. law distinguishes actual-minor material, certain adapted depictions, obscenity, and other categories. Use counsel-maintained legal definitions. Do not let a model invent the boundary.

15. MAJOR — D8. Human review of every unknown match may delay a report that must be made “as soon as reasonably possible.” Known-hash and urgent cases need separate deadlines. Report facts and apparent violations. Do not frame a report as a finding of guilt. [18 U.S.C. 2258A](https://uscode.house.gov/us/usc/119-124/t18/s2258A/).

16. MAJOR — D8, D18. One human decision is not enough for ambiguous sexual-content classification. It is also not scalable for every moderation act. Require two-person review for ambiguous CSAM and high-impact identity disclosure. Permit routine automation with reasons, quality testing, appeal, and meaningful human review.

17. MINOR — D9. “Controlled environment” is undefined. Require isolation, least privilege, no raw-content telemetry, access logging, secure displays, export controls, reviewer welfare, and verified disposal.

18. BLOCKING — D10. The U.S. rule is not merely “keep it for the time law requires.” A completed CyberTipline report creates a one-year preservation obligation. It can include reasonably accessible commingled material. Preserved material must be secured and access-limited. Separate CyberTipline preservation, other legal holds, and ordinary retention. [18 U.S.C. 2258A(h)](https://uscode.house.gov/us/usc/119-124/t18/s2258A/).

19. MAJOR — D10. Reporting directly to “the police” is not the complete U.S. workflow. Covered providers report apparent violations to NCMEC’s CyberTipline. Change D8 and D10 to use jurisdiction-specific reporting destinations and disclosure rules.

20. BLOCKING — D11. No waiting period makes physically undeletable user content safe. Illegal material can be recognized years later. Remove user payloads from physically irreversible media. Keep append-only, non-content commitments instead.

21. BLOCKING — D12. Transferring the key does not necessarily end possession or control of the ciphertext. Sections 2252 and 2252A prohibit knowing possession of material containing prohibited images. The statutes do not create a general “encrypted ciphertext is not possession” rule. D12 relies on an unresolved criminal-law theory. [18 U.S.C. 2252](https://uscode.house.gov/us/usc/119-120/t18/s2252/), [18 U.S.C. 2252A](https://uscode.house.gov/us/usc/119-118/t18/s2252A/).

22. BLOCKING — D12. Custodians cannot simply give shares to any “competent authority.” Disclosure must follow the applicable reporting statute, warrant, order, or other authorized process. Change D12 to require counsel-approved process, evidence preservation, chain of custody, and documented authority to receive the material.

23. MAJOR — D12. Destroying shares can violate a preservation request, litigation hold, warrant, or CyberTipline retention duty. Add a hold check before any destruction. Preserve only for the authorized period.

24. MAJOR — D12. Keeping fingerprints forever is not automatically lawful. A fingerprint linked to an account or incident can be personal data. Set a lawful purpose, access controls, review interval, and retention period. Use irreversible block-list hashes separately from person-linked evidence.

25. BLOCKING — D14. Local geoblocking is not a universal legal answer. Some laws prohibit hosting or possession. Some orders require removal. Some authorities can issue broader injunctions. The DSA recognizes judicial and administrative orders and requires their territorial scope to be assessed individually. [DSA Article 9](https://eur-lex.europa.eu/eli/reg/2022/2065).

26. MAJOR — D14. Country detection is unreliable. VPNs, relays, roaming, caches, mirrors, federation, and shared accounts defeat it. Replace “hidden in ranges” with risk-based access controls. Document expected error rates and evasion handling.

27. MAJOR — D14. “One country acts in that country” is too categorical. EU de-referencing normally covers all EU versions and must discourage circumvention. Other courts have issued global injunctions. Require case-by-case territorial analysis. [CJEU C-507/17](https://infocuria.curia.europa.eu/tabs/redirect/juris/liste.jsf?language=en&num=C-507%2F17), [Google v. Equustek](https://scc-csc.lexum.com/scc-csc/scc-csc/en/16701/1/document.do#page=2).

28. BLOCKING — D15. A court order is not the only valid process. U.S. law recognizes warrants, court orders, subpoenas, preservation requests, statutory authorizations, consent, and emergency disclosures. Subscriber records can be obtained by subpoena. [18 U.S.C. 2702–2703](https://uscode.house.gov/us/usc/t18/partI-chapter121.html).

29. BLOCKING — D15. “Declared jurisdiction” does not limit a provider’s disclosure obligations. Under the CLOUD Act, qualifying U.S. providers must produce data in their possession, custody, or control regardless of storage location. [18 U.S.C. 2713](https://uscode.house.gov/us/usc/119-120/t18/s2713/).

30. MAJOR — D15. Notice cannot always have a fixed final date chosen by the first court. U.S. delayed-notice and nondisclosure orders can be extended. Change the promise to: “Notice when legally permitted. Every restriction is reviewed at fixed internal intervals and challenged when unsupported.” [18 U.S.C. 2705](https://uscode.house.gov/us/usc/119-138/t18/s2705/).

31. BLOCKING — D15. Custodians cannot decide that they “need not” obey a binding order in their own jurisdictions. Replace this with a conflicts process. It must include local counsel, standing, challenge rights, preservation during litigation, and escalation.

32. BLOCKING — D16. Delete the democratic recovery path. A user vote cannot authorize disclosure of another person’s private data. It cannot replace consent, legal authority, or due process.

33. MAJOR — D17. Emergency hiding is necessary but easily abused. Add identity verification where safe, a defined threat standard, temporary scope, rapid review, restoration rules, uploader appeal, anti-retaliation controls, and protection against stalkers impersonating victims.

34. MAJOR — D18. Publishing a reviewer’s name creates retaliation and coercion risks. Use an auditable internal staff identifier. Disclose identity only to authorized investigators or courts.

35. BLOCKING — D19. The proposed statement is false. Some lawful preservation requires holding prohibited evidence temporarily. Private content is not “yours alone” when metadata and ciphertext are processed. Hidden content can return through owner action, appeal, or safety review, not only due process. Rewrite the statement after the actual architecture is fixed.

Answers

1. Is the two-space split defensible?

The privacy/permanence distinction is defensible. The two-space implementation is not.

Use three spaces:

- Private. One user. End-to-end encrypted.
- Restricted shared. Enumerated recipients. No public link. No indexing. No permanent media.
- Published. Accessible to an unenumerated or potentially unlimited audience.

The published threshold should not be a number. It should occur when any unenumerated person can gain access. Public links, feeds, indexing, federation, open groups, and onward public sharing all cross it.

A request for permanence must be a separate explicit act. It must not follow automatically from audience size.

2. Is D12 better than a long pre-WORM hold?

D12 is worse.

A long erasable hold reduces the chance of permanently storing known illegal material. Key transfer after WORM storage leaves unresolved possession, control, disclosure, and erasure problems.

No finite hold solves later identification. The safer design is to keep user payloads off physically undeletable media entirely. Put only signed event records and non-content commitments on permanent media.

3. Is D14 workable?

Not as written.

It is technically porous. It is legally overbroad. It assumes every law regulates reader access rather than hosting, possession, processing, or distribution. It also ignores administrative orders and extraterritorial remedies.

Use a jurisdiction and order engine. Permit local blocking, regional blocking, global disabling, preservation, or erasure according to the particular law and order.

4. What is missing entirely?

- The operating legal entities and places of establishment.
- Controller, processor, and joint-controller roles.
- Lawful bases for every processing purpose.
- GDPR access, correction, objection, portability, restriction, and erasure workflows.
- A DPIA and prior-consultation trigger. [GDPR Article 35](https://eur-lex.europa.eu/eli/reg/2016/679).
- Data-protection representatives and a DPO.
- International transfer mechanisms.
- Security, breach response, and regulator notification.
- Child accounts, age assurance, and child-safety design.
- A DSA notice-and-action system.
- Statements of reasons, complaints, appeals, and out-of-court dispute handling.
- Copyright and DMCA process.
- Defamation, fraud, terrorism, threats, stalking, doxxing, and non-consensual intimate imagery.
- Sanctions and export-control compliance.
- Emergency disclosure rules.
- Civil discovery and litigation holds.
- Evidence handling and chain of custody.
- Transparency-reporting exceptions for secrecy orders and victim safety.
- Custodian failure, collusion, compromise, rotation, death, and insolvency.
- Key recovery abuse and compelled client-update attacks.
- Model accuracy testing, bias testing, and adversarial evasion.
- Reporter abuse and false-report sanctions.
- Incident response and independent audits.
- A real governance body. The founder alone is not adequate oversight.
- A launch rule. No real-user data before counsel, DPIA, threat model, and tested deletion exist.

OVERALL: NOT_SOUND
