# CA Foundation: Business Laws notes (plan and queue)

Owner's request, 17 Dec 2026: free plain-English explanations for CA Foundation
students, built from the official ICAI material, with titles written for what
students actually search, so the notes rank on Google and in the site search.

## Sources (downloaded 17 Dec 2026)

Kept OUTSIDE git at `~/LawMinded-sources/icai-foundation-business-laws/`:

- `aug-2026-edition/`: the ICAI BoS study material, Paper 2 Business Laws,
  August 2026 edition, 21 PDFs (initial pages + 7 chapters, 20 units, about 650
  pages) and a `txt/` copy of each. ICAI's notice of 2 Dec 2026 says this edition
  plus the RTP is what applies to the May 2027 exam.
- `rtp-jan2027-p2-business-laws.pdf`: the Revision Test Paper for January 2027.
  Part I lists the only amendment for that attempt: small company limits raised to
  paid-up capital Rs 10 crore and turnover Rs 100 crore (G.S.R. 880(E), 1 Dec 2025).
- `exam-schedule-jan2027.pdf`: Foundation exams on 3, 5, 7 and 9 January 2027.

Check for new material before each batch: BoS portal (boslive.icai.org), Study
Material (New Scheme) > Foundation > English > "Relevant for May 2027 and
onwards", plus Revision Test Papers > Foundation. The May 2027 RTP should appear
around March 2027 and may add amendments.

## Copyright rule (non-negotiable)

The study material is ICAI's copyright (every page says so). We use it only to
know what the syllabus covers, in what order and to what depth. We do NOT copy
its text, its examples, its tables or its questions, and we do not reproduce RTP,
MTP or past-paper questions. Every note is written fresh from the Act itself
(India Code), with our own examples and our own practice questions. Case names and
section numbers are facts and are fine. Each note says it is written by Law Minded
and is not affiliated with ICAI.

## What a note looks like (owner's format, 17 Dec 2026)

The owner rejected a blog-style first draft: "it is like a blog, but I want to make it
like a chapter explained in the simpler words." So:

- No introduction blog, no hook, no "this is Chapter 2 of CA Foundation", no bottom-line
  box, no FAQ. Open with one or two plain sentences on the topic itself and go straight in.
- For each section: the Act's own words, exactly as India Code prints them, in
  `<blockquote class="act-quote">` (shown under the label "The Act says"; undash.py leaves
  these blocks alone, so statute dashes survive). Then "In simple words, ..." in simple
  English (not baby-basic, but short sentences and everyday words; explain every legal
  word), then an example with Indian names and rupees.
- Rules that come from case law rather than the Act get a numbered h3 each.
- Each case in `<div class="case-law">` with an h4 title (name and year), then three
  separate paragraphs in this order: **Facts**, **Principle**, **Held**.
- End with a revision table (section and its rule in one line), 3 to 5 practice
  questions of our own with short answers, and the "not affiliated with ICAI" line.
- Check every act-quote against the India Code text before staging (script in the
  17 Dec session: normalise both and test the quote is a substring).
- Title pattern stays: `<Topic> (<Act>, Sections x to y): CA Foundation Business Laws Notes`.
- No em dashes in our own words, and no promise that anything "stays free".

The sample that set this format: `automation/ca-foundation-drafts/offer-and-acceptance-ca-foundation.html`.

## Where it lives on the site

- New category `ca-foundation` ("CA Foundation: Business Laws"); each note is an
  ordinary article at /article/<slug>, so search, sitemap and internal links work.
- A series page, /ca-foundation/business-laws, listing chapters and units in syllabus
  order with every published note, and the current amendments at the top.
- Each note shows "Chapter 2, Unit 1" and previous / next links.

## Schedule

Nothing goes live without the owner's go-ahead; each batch is shown first.

| Batch | Ready for review by | Notes |
|---|---|---|
| 1 | 24 Dec 2026 | Series page (a plain list, no intro text) + 12 most-searched topics (for the 5 Jan paper) |
| 2 | 7 Jan 2027 | Rest of the Contract Act (14) |
| 3 | 21 Jan 2027 | Rest of Sale of Goods and Partnership (11) |
| 4 | 4 Feb 2027 | Chapter 1, LLP, Companies Act, NI Act, answer-writing (15) |
| then | each attempt | Update the amendments note when ICAI issues the next RTP |

## Queue

Status: `todo`, `draft`, `review` (shown to owner), `live`.

### Batch 1: before the January 2027 paper

| # | Unit | Working title | Slug | Main searches | Status |
|---|---|---|---|---|---|
| 1 | All | CA Foundation Business Laws Amendments for January 2027 and May 2027 | ca-foundation-law-amendments | ca foundation law amendments, small company amendment | todo |
| 2 | Ch2 U1 | Essentials of a Valid Contract (Section 10): CA Foundation Law Notes | essentials-of-valid-contract-ca-foundation | essentials of valid contract | todo |
| 3 | Ch2 U1 | Offer and Acceptance (Sections 2 to 9): Communication and Revocation | offer-and-acceptance-ca-foundation | offer and acceptance, communication of offer | review (sample, 17 Dec) |
| 4 | Ch2 U2 | Consideration (Section 2(d) and 25): Rules, Stranger to Contract, Exceptions | consideration-contract-act-ca-foundation | consideration in contract act, no consideration no contract | todo |
| 5 | Ch2 U3 | Free Consent (Sections 13 to 22): Coercion, Undue Influence, Fraud, Misrepresentation, Mistake | free-consent-ca-foundation | free consent, coercion vs undue influence | todo |
| 6 | Ch3 U2 | Condition and Warranty (Sections 11 to 17): Difference and Implied Conditions | condition-and-warranty-ca-foundation | condition and warranty difference | todo |
| 7 | Ch3 U2 | Caveat Emptor: Meaning and Exceptions under the Sale of Goods Act | caveat-emptor-exceptions-ca-foundation | caveat emptor exceptions | todo |
| 8 | Ch3 U4 | Rights of an Unpaid Seller: Lien, Stoppage in Transit and Resale | unpaid-seller-rights-ca-foundation | unpaid seller rights | todo |
| 9 | Ch7 | Holder and Holder in Due Course (Sections 8 and 9), with Privileges | holder-in-due-course-ca-foundation | holder in due course | todo |
| 10 | Ch6 | Doctrine of Indoor Management and Constructive Notice, with Exceptions | doctrine-of-indoor-management-ca-foundation | doctrine of indoor management | todo |
| 11 | Ch6 | Corporate Veil: Separate Legal Entity and When Courts Lift the Veil | corporate-veil-ca-foundation | lifting of corporate veil | todo |
| 12 | Ch4 U2 | Minor Admitted to the Benefits of Partnership (Section 30) | minor-partner-section-30-ca-foundation | minor partner | todo |
| 13 | Ch3 U1 | Sale vs Agreement to Sell (Section 4): Difference, with Examples | sale-vs-agreement-to-sell-ca-foundation | sale and agreement to sell difference | todo |

### Batch 2: the rest of the Indian Contract Act, 1872

| # | Unit | Working title | Slug | Status |
|---|---|---|---|---|
| 14 | U1 | Types of Contracts: Void, Voidable, Illegal, Executed, Executory and More | types-of-contracts-ca-foundation | todo |
| 15 | U3 | Capacity to Contract: Minors, Persons of Unsound Mind, Disqualified Persons | capacity-to-contract-minor-ca-foundation | todo |
| 16 | U3 | Legality of Object and Void Agreements (Sections 23 to 30) | void-agreements-sections-24-30-ca-foundation | todo |
| 17 | U4 | Performance of Contract: Tender, Who Performs, Joint Promisors | performance-of-contract-ca-foundation | todo |
| 18 | U4 | Reciprocal Promises, Time and Place, Appropriation of Payments | reciprocal-promises-appropriation-ca-foundation | todo |
| 19 | U4 | Discharge of a Contract, including Novation and Frustration (Section 56) | discharge-of-contract-ca-foundation | todo |
| 20 | U5 | Breach of Contract and Damages (Sections 73 to 75), Penalty vs Liquidated Damages | breach-of-contract-damages-ca-foundation | todo |
| 21 | U6 | Contingent Contracts (Sections 31 to 36) | contingent-contracts-ca-foundation | todo |
| 22 | U6 | Quasi Contracts (Sections 68 to 72) | quasi-contracts-ca-foundation | todo |
| 23 | U7 | Indemnity vs Guarantee, and Kinds of Guarantee | indemnity-and-guarantee-ca-foundation | todo |
| 24 | U7 | Surety: Liability, Discharge and Rights (Sections 128 to 147) | surety-discharge-rights-ca-foundation | todo |
| 25 | U8 | Bailment: Duties and Rights of Bailor and Bailee, Finder of Goods, Lien | bailment-ca-foundation | todo |
| 26 | U8 | Pledge, Pledge by Non-Owners, and Bailment vs Pledge | pledge-vs-bailment-ca-foundation | todo |
| 27 | U9 | Agency: Creation, Authority, Sub-Agent vs Substituted Agent | agency-creation-authority-ca-foundation | todo |
| 28 | U9 | Agent's Duties and Rights, Principal's Liability, Termination of Agency | agent-duties-rights-termination-ca-foundation | todo |

### Batch 3: Sale of Goods Act, 1930 and Indian Partnership Act, 1932

| # | Unit | Working title | Slug | Status |
|---|---|---|---|---|
| 29 | SGA U1 | Goods and Price: Existing, Future and Contingent Goods (Sections 6 to 10) | goods-and-price-sale-of-goods-ca-foundation | todo |
| 30 | SGA U3 | Transfer of Property and Risk (Sections 18 to 26) | transfer-of-property-sale-of-goods-ca-foundation | todo |
| 31 | SGA U3 | Sale by a Non-Owner: Nemo Dat and its Exceptions (Sections 27 to 30) | nemo-dat-sale-by-non-owner-ca-foundation | todo |
| 32 | SGA U3 | Delivery of Goods and Rules (Sections 31 to 44) | delivery-of-goods-rules-ca-foundation | todo |
| 33 | SGA U4 | Auction Sale (Section 64) and Buyer's Remedies | auction-sale-buyer-remedies-ca-foundation | todo |
| 34 | IPA U1 | Partnership: Definition, Essentials and the True Test (Sections 4 to 6) | partnership-definition-true-test-ca-foundation | todo |
| 35 | IPA U1 | Kinds of Partnership and Types of Partners, including Holding Out | types-of-partners-ca-foundation | todo |
| 36 | IPA U2 | Rights and Duties of Partners, Partnership Property | rights-duties-of-partners-ca-foundation | todo |
| 37 | IPA U2 | Partners and Third Parties: Implied Authority and Liability; Incoming and Outgoing Partners | partners-third-parties-ca-foundation | todo |
| 38 | IPA U3 | Registration of a Firm and Effects of Non-Registration (Section 69) | registration-of-firm-section-69-ca-foundation | todo |
| 39 | IPA U3 | Dissolution of a Firm (Sections 39 to 55) | dissolution-of-firm-ca-foundation | todo |

### Batch 4: Chapter 1, LLP, Companies Act, NI Act, answer writing

| # | Chapter | Working title | Slug | Status |
|---|---|---|---|---|
| 40 | Ch1 | Indian Regulatory Framework: Sources of Law and How a Law is Made | indian-regulatory-framework-ca-foundation | todo |
| 41 | Ch1 | India's Courts and Regulators: MCA, SEBI, RBI, IBBI and the Ministries | indian-regulators-court-structure-ca-foundation | todo |
| 42 | Ch5 | LLP Act, 2008: Meaning, Features and Incorporation | llp-act-2008-ca-foundation | todo |
| 43 | Ch5 | LLP vs Partnership vs Company: Difference Table | llp-vs-partnership-vs-company-ca-foundation | todo |
| 44 | Ch6 | Classes of Companies: Private, Public, OPC, Small Company and More | classes-of-companies-ca-foundation | todo |
| 45 | Ch6 | Incorporation of a Company (Section 7) and Promoters | incorporation-of-company-ca-foundation | todo |
| 46 | Ch6 | Share Capital and Types of Shares | share-capital-types-of-shares-ca-foundation | todo |
| 47 | Ch6 | Memorandum of Association and the Doctrine of Ultra Vires | memorandum-ultra-vires-ca-foundation | todo |
| 48 | Ch6 | Articles of Association: Contents, Alteration, Entrenchment | articles-of-association-ca-foundation | todo |
| 49 | Ch7 | Promissory Note, Bill of Exchange and Cheque (Sections 4 to 6): Differences | promissory-note-bill-of-exchange-cheque-ca-foundation | todo |
| 50 | Ch7 | Classification of Negotiable Instruments | classification-negotiable-instruments-ca-foundation | todo |
| 51 | Ch7 | Negotiation and Endorsement: Kinds and Rules | negotiation-endorsement-ca-foundation | todo |
| 52 | Ch7 | Dishonour of Cheque (Sections 138 to 142) for CA Foundation | dishonour-of-cheque-138-ca-foundation | todo |
| 53 | Ch7 | Presentment and Rules of Compensation | presentment-rules-of-compensation-ca-foundation | todo |
| 54 | All | How to Write CA Foundation Law Answers: the Case-Study Format (only if the owner wants it; no intro-style blogs) | ca-foundation-law-answer-writing | hold |

Existing site articles to link to, not duplicate: indemnity-vs-guarantee,
cheque-bounce-section-138-ni-act, lifting-corporate-veil-director-liability-case-study,
llp-registration, company-registration.
