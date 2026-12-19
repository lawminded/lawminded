"""Hand-written search-result descriptions, keyed by article slug.

An article's `summary` is on-site card copy: it can run long and often opens
with a narrative hook, which is right on the page and wrong in a search result.
Google and Bing show roughly 155 characters, so anything longer is chopped
mid-phrase — "...and the punishment under Section" — which reads as broken and
costs clicks.

Every entry here is a complete sentence under 155 characters that front-loads
what the reader searched for. A slug with no entry falls back to its summary,
clipped by the `metadesc` filter, so this file never has to be exhaustive.

Kept as a plain module rather than a database column so it deploys with an
ordinary `git push` — no migration, no script run against the production DB.
`test_seo.py` fails if any rendered description exceeds the limit.
"""

# The date this file's titles and descriptions were last revised, as a plain
# ISO date. The sitemap uses it as a floor for <lastmod>: a page whose rendered
# title changed on this date genuinely changed, even though its article body did
# not, and Google has no other way to learn that.
#
# It is deliberately NOT the article's `updated_at`. That column drives
# `dateModified` in the Article schema, and moving it would claim the legal
# content was revised — the wrong thing to overstate on a compliance site.
#
# Bump this ONLY when the titles or descriptions below actually change. It is a
# freshness signal, not a way to nudge the crawler; a date that moves without
# the page moving is the kind of thing Google learns to distrust.
SEARCH_META_CHANGED = '2026-12-19'

# Hand-written <title> tags, keyed by article slug, for the pages that carry the
# traffic. Same reasoning as SEO_DESCRIPTIONS below, and the same deployment
# story: a plain module ships with `git push`, no migration.
#
# The automatic shortener in app.py trims a long editorial headline to Google's
# display width. It cuts at a clause boundary where one exists, but it cannot
# always end on a complete phrase — nothing in the string tells it that "Raise"
# opens a phrase while "Removal" closes one. The pages Search Console shows
# people actually reaching get a title written for the query instead of derived
# from the headline.
#
# Values carry no brand suffix. `seotitle` appends ' - Law Minded' when the
# result still fits in 60 characters.
SEO_TITLES = {
    # 19 Dec 2026, from Search Console (21 Nov-18 Dec): page one, almost no clicks,
    # because the title did not carry the words searched.
    'employee-rights-how-to-enforce':
        'Labour Rights in India: How Employees Enforce Them',  # 'labor rights' 417 impr, 0 clicks
    'pas-3-vs-pas-4':
        'PAS-3 and PAS-4 Difference: Offer Letter vs Return',  # 'pas 3 and pas 4 difference' pos 1.8
    'how-to-file-fir-online':
        'How to File an FIR Online in India: e-FIR and Zero FIR',  # 'how to file zero fir online' pos 8.5
    # Situation pages, 19 Dec 2026 (blog_seed_situations.py): query words first.
    'right-of-private-defence-bns-causing-death':
        'Right of Private Defence: When It Extends to Death',
    'din-deactivated-how-to-reactivate':
        'DIN Deactivated? Reactivate It: Rs 5,000 Fee, New KYC Rule',
    'missed-aoc-4-mgt-7-deadline':
        'Missed AOC-4 or MGT-7 Deadline? Late Fee and Penalty',
    'company-struck-off-restore-nclt':
        'Company Struck Off by ROC? Restore It Under Section 252',
    'director-disqualified-section-164-2':
        'Director Disqualified Under Section 164(2): What Now',
    'remove-director-section-169':
        "Remove a Director Who Won't Resign: Section 169 Steps",
    'director-died-what-company-must-do':
        'Director Died? What the Company Must File and Do',
    'private-company-only-one-director':
        'Only One Director Left in a Private Company? Next Steps',
    'company-name-rejected-run-spice':
        'Company Name Rejected by ROC? Reasons and How to Fix',
    'roc-notice-how-to-reply':
        'Got an ROC Notice? How to Reply Before a Penalty',
    'co-founder-leaving-company-shares-director':
        'Co-Founder Leaving? Shares, Resignation and Filings',
    # Ordered by impressions in the 2026-08-26 Search Console export, which is
    # kept at docs/gsc-performance-2026-08-26.xlsx. The trailing comment on each
    # line is impressions · average position at that time, so a later reader can
    # tell why these slugs and re-check them against a fresh export.
    #
    # Sits at the 60-char ceiling if 'Under' is kept, and Google's real limit is
    # pixel width rather than characters, so the site's biggest page by some
    # distance does not run to the edge of the heuristic.
    'rights-issue-procedure-section-62':
        'Rights Issue Section 62(1)(a): Procedure, Renunciation',  # 554 · 11.1
    'influencer-disclosure-misleading-ads':
        'Influencer Disclosure & Misleading Ad Rules in India 2026',  # 146 · 7.1
    'auditor-appointment-rotation-removal':
        'Auditor Appointment & Rotation: ADT-1, Sections 139-140',  # 136 · 17.8
    'appointment-of-kmp-section-203':
        'Appointment of KMP Under Section 203: MD, CFO & CS Rules',  # 130 · 11.4
    'board-committees-audit-nrc-stakeholders':
        'Audit Committee, NRC and SRC Under Sections 177 and 178',  # 128 · 12.1
    'hindu-undivided-family-huf-tax-guide':
        'HUF Explained: How to Create One and What It Saves in Tax',  # 125 · 68.8
    'private-placement-section-42':
        'Private Placement Under Section 42: PAS-4, PAS-3 & Limits',  # 124 · 13.2
    # Carries its own 107 plus the 160 from the two spokes that 301 into it.
    'sebi-pit-insider-trading-explained':
        'SEBI PIT Regulations 2015: Insider Trading Rules, Penalty',  # 267 · 23.2
    'secretarial-standards-ss-1-ss-2':
        'Secretarial Standards SS-1 & SS-2: Are They Mandatory?',  # 103 · 13.0
    'drafting-maintaining-minutes-section-118':
        'Minutes of Meetings Under Section 118: Rules & Time Limits',  # 80 · 12.4
    'ipo-sebi-icdr-eligibility-process':
        'IPO Under SEBI ICDR 2018: Eligibility & Listing Process',  # 79 · 9.7
    'sebi-sast-takeover-code-open-offer':
        'SEBI SAST Regulations 2011: Open Offer and 25% Trigger',  # 72 · 22.3
    'income-tax-act-2025-what-changed':
        'Income-tax Act 2025: What Changed on 1 April 2026',  # 66 · 65.3
    'perquisite-valuation-rules-2026-salaried':
        'Perquisite Valuation Rules 2026: Car, HRA & Meal Limits',  # 63 · 20.7
    'how-to-terminate-a-contract':
        'How to Terminate a Contract Legally in India',  # 63 · 39.5
    'conducting-agm-egm-companies-act':
        'AGM & EGM Rules: Notice, Quorum, Proxies & E-Voting',  # 58 · 28.2
    'consumer-complaint-guide':
        'e-Jagriti Portal: How to File a Consumer Complaint Online',  # 55 · 8.7
    'fpo-further-public-offer-explained':
        'FPO Explained: How Listed Companies Raise Capital Again',  # 48 · 7.6
    'new-labour-codes-explained':
        "India's New Labour Codes 2025: What Changed for Employers",  # 47 · 73.2
    'bonus-issue-of-shares-section-63':
        'Bonus Issue Under Section 63: Sources, Conditions, Process',  # 44 · 22.0
    'dematerialization-of-shares':
        'Dematerialization of Shares: Rules for Private Companies',  # 41 · 43.4
    'posh-internal-committee-small-company':
        'POSH Internal Committee Rules for Small Companies',  # 39 · 8.0
    'llp-capital-contribution-increase-reduction':
        "LLP Capital Contribution: How to Increase or Reduce It",  # 38 · 7.1
    'alteration-of-moa-aoa-section-13-14':
        'Alteration of MOA & AOA: Sections 13, 14 and MGT-14',  # 38 · 22.8
    'eway-bill-ship-to-gstin-mandatory-2026':
        'Ship-to GSTIN Now Mandatory on E-Way Bills (Aug 2026)',  # 38 · 26.2
    'secretarial-audit-mr-3-section-204':
        'Secretarial Audit Under Section 204: MR-3 Applicability',  # 37 · 12.2
    'dpdp-rules-2025-compliance-timeline':
        'DPDP Rules 2025: The Full Compliance Deadline Calendar',  # 34 · 8.2
    'ccfs-2026-companies-compliance-facilitation-scheme':
        'CCFS-2026: Cut ROC Late Fees by 90% Before 15 September',  # 33 · 14.2
    # The site's biggest query cluster by impressions — "difference between rti
    # and pil" (15), "pil vs rti" (5), "difference between pil and rti" (1) — all
    # already on page one via the RTI guide, which never mentions PIL, and all
    # earning zero clicks. Both halves of the query go in the title.
    'rti-vs-pil-difference':
        'RTI vs PIL: The Difference, and Which One You Need',

    'ccfs-2026-extended-15-september-2026':
        # Not "15 Days Left": a countdown in a <title> is wrong by the next
        # morning and Google may serve a cached copy of it for days. The last
        # date is the query — "ccfs 2026 last date", "ccfs extension date" —
        # and it stays true until the scheme closes.
        'CCFS-2026 Extended: New Last Date 15 September 2026',
    'statutory-registers-and-records':
        'Statutory Registers Every Indian Company Must Keep',  # 33 · 48.1
    'share-transfer-private-company-sh4':
        'Share Transfer in a Private Company: Form SH-4 Procedure',  # 33 · 40.2
    'director-duties':
        'Director Duties Under the Companies Act 2013',  # 32 · 57.3
    'reduction-of-share-capital-section-66':
        'Reduction of Share Capital Under Section 66: NCLT Route',  # 29 · 26.6
    'cci-merger-control-sun-pharma-ranbaxy':
        'CCI Merger Control: Thresholds & the Deal Value Test',  # 28 · 10.4
    'epf-esi-social-security-code':
        'EPF & ESI Rules 2026: Wage Ceilings and Employer Duties',  # 28 · 15.8
    'msme-development-amendment-bill-2026':
        'MSME Amendment Bill 2026: Delayed Payment Rules Explained',  # 26 · 7.0
    'gig-platform-workers-rights-labour-codes':
        "Gig Worker Rights Under India's Labour Codes",  # 26 · 28.8
    'sebi-pit-compliance-solutions-founders-kmp':
        'SEBI PIT Compliance for Founders and KMPs',  # 26 · 38.0
    'mergers-amalgamations-companies-act':
        'Mergers & Amalgamations Under the Companies Act 2013',  # 24 · 30.7
    'limitation-act-1963-guide':
        'Limitation Act 1963: Time Limits to File a Case in India',  # 23 · 50.0

    # No Search Console history: published 28 Aug 2026, three days after the
    # order. The editorial headline leads on the two numbers, which is right on
    # the page and too long for the SERP, so the query terms come first here.
    # "99.97% haircut" and "3 paise" are what the coverage is running and what
    # people are typing; the name carries the rest.
    'subhash-chandra-nclt-order-personal-guarantee':
        'Subhash Chandra 99.97% Haircut: 3 Paise Per Rs 100',

    # No Search Console history: published 29 Aug 2026, two days before the
    # deadline it explains. The date itself is the query term people are
    # typing this week, so it leads.
    'itr-due-date-31-august-2026':
        'ITR Due Date 31 August 2026: Who Gets the Extra Month',

    # No Search Console history: published 30 Aug 2026. Query terms people are
    # actually typing this month are the names and the two headline figures,
    # so both go in the title rather than a generic "SEBI order" framing.
    'sebi-bars-goenka-chandra-zee-land-pledge-order':
        "SEBI Bars Chandra, Goenka: Zee's ₹726 Cr Land Pledge",

    # No Search Console history: published 4 Sep 2026, two days after the
    # judgment. "SARFAESI" and "NBFC loan sold to a bank" are the terms
    # someone whose loan got assigned would actually type; the case name
    # alone is a narrower, secondary search.
    'sarfaesi-nbfc-loan-sold-to-bank-supreme-court':
        'SARFAESI on NBFC Loans Sold to a Bank: SC Rules',

    # No Search Console history: published 12 Sep 2026, an owner-queued topic
    # rather than a news pickup. The editorial headline runs to 83 characters,
    # over Google's practical display width, so the query term itself —
    # "Article 32 vs Article 226" — leads here instead.
    'article-32-vs-article-226':
        'Article 32 vs Article 226: A Right vs a Power',
}


SEO_DESCRIPTIONS = {
    'employee-rights-how-to-enforce':
        "Your labour rights in India and how to enforce them: which Labour Commissioner to go to, the three tiers of complaint, and the deadline that ends cases.",
    # Situation pages, 19 Dec 2026 (blog_seed_situations.py).
    'right-of-private-defence-bns-causing-death':
        'Right of private defence under BNS Sections 34-44: when you can cause death to protect your body or property, the limits, and a 2026 Supreme Court ruling.',
    'din-deactivated-how-to-reactivate':
        'DIN showing Deactivated? File DIR-3 KYC Web with the Rs 5,000 fee to reactivate it. The 2026 change: KYC is now due once every three years, by 30 June.',
    'missed-aoc-4-mgt-7-deadline':
        'Late AOC-4 or MGT-7 costs Rs 100 a day per form, no cap. File within 30 days of an ROC notice and Section 454 says no penalty. The order to catch up in.',
    'company-struck-off-restore-nclt':
        'Company struck off by the ROC? The NCLT can restore it under Section 252: three years to appeal, up to 20 if it was in business. What to collect and file.',
    'director-disqualified-section-164-2':
        "Disqualified under Section 164(2) for a company's three years of missed filings? What it blocks, why it lasts five years, and what you can still do.",
    'remove-director-section-169':
        "Remove a director under Section 169: ordinary resolution, special notice 14 days before the meeting, the director's right to be heard, DIR-12 in 30 days.",
    'director-died-what-company-must-do':
        "When a director dies: DIR-12 within 30 days, the two-director minimum, filling the seat, the deceased's shares and the bank mandate. A plain checklist.",
    'private-company-only-one-director':
        'A private company needs two directors. With one left, Section 174(2) lets them only appoint more or call a meeting. How to add a director, and the filings.',
    'company-name-rejected-run-spice':
        'Company name rejected in RUN or SPICe+? The Rule 8 and 8A grounds MCA applies, the 15-day resubmission window, the Rs 1,000 fee, and how to pick a name.',
    'roc-notice-how-to-reply':
        'Got an ROC notice? Adjudication notices give 15 to 30 days, STK-1 strike-off notices 30. For late AOC-4 or MGT-7, filing within 30 days avoids the penalty.',
    'co-founder-leaving-company-shares-director':
        'Co-founder leaving a private company? Resignation and DIR-12 in 30 days, share transfer in demat under Rule 9B or by SH-4, and the clean-up list.',
    '50-percent-wage-rule':
        "How India's new 50% wage definition changes your basic pay, PF and gratuity. "
        "What shifts on your payslip in 2026, explained in plain English.",
    '54ec-capital-gains-bonds-online-guide':
        "Save tax on a property sale with Section 54EC bonds: the Rs 50 lakh cap, the "
        "5-year lock-in, and SEBI's new rule letting you buy them online.",
    'alteration-of-moa-aoa-section-13-14':
        "Alter your MOA or AOA under Sections 13 and 14: the special resolution, MGT-14 "
        "within 30 days, and the RUN plus INC-24 name-change route.",
    'annual-compliance-companies':
        "The ROC filings every private limited company must make each year, the due "
        "dates, and what late filing actually costs you.",
    'annual-compliance-llps':
        "The annual filings your LLP cannot skip: Form 8, Form 11, the due dates, and "
        "the per-day penalty that runs with no upper cap.",
    'appointment-of-kmp-section-203':
        "Section 203 KMP rules: which companies must appoint an MD, CFO or Company "
        "Secretary, the Rs 10 crore thresholds, and the penalties in lakhs.",
    'article-32-vs-article-226':
        "Article 32 gets you the Supreme Court for a fundamental right. Article 226 "
        "gives a High Court wider reach, but as a power it can decline to use.",
    'auditor-appointment-rotation-removal':
        "First auditor in 30 days, ADT-1 in 15. The 5-year term, when rotation applies, "
        "the cooling-off period, and how removal needs ADT-2 approval.",
    'board-committees-audit-nrc-stakeholders':
        "The three statutory board committees under Sections 177 and 178: who must form "
        "each, their composition rules, and what they actually do.",
    'bonus-issue-of-shares-section-63':
        "Bonus issue under Section 63: which reserves you can capitalise, the "
        "revaluation-reserve bar, the conditions, and why it can't be withdrawn.",
    'buyback-of-shares-unlisted-section-68':
        "Buyback under Section 68 for unlisted companies: the 25% ceiling, the 2:1 "
        "debt-equity cap, SH-8, SH-9, SH-11 and the 7-day extinguishment rule.",
    'cci-merger-control-sun-pharma-ranbaxy':
        "CCI merger control: Section 5 thresholds, the Rs 2,000 crore deal value test, "
        "what counts as gun-jumping, and the Sun Pharma-Ranbaxy case.",
    'change-of-registered-office-section-12':
        "Change your registered office: INC-22 within the city, a special resolution "
        "outside it, and Regional Director approval for inter-state moves.",
    'cheque-bounce-section-138-ni-act':
        "What to do when a cheque bounces: the mandatory legal notice, the 30-day filing "
        "window, the criminal complaint, and the Section 138 punishment.",
    'chg-1-registration-of-charges':
        "Form CHG-1 registers a charge within 30 days. Miss day 120 and the charge is "
        "void forever. Timelines, fees, CHG-4 satisfaction and penalties.",
    'code-of-civil-procedure-guide':
        "How civil cases actually work under the Code of Civil Procedure, 1908: filing "
        "a suit, summons, written statement, trial, decree and appeal.",
    'common-contract-mistakes':
        "The mistakes that quietly make an Indian contract unenforceable, and how to "
        "spot them before you sign rather than when the deal is tested.",
    'company-registration':
        "Register a private limited company in India step by step: DSC, DIN, name "
        "approval, SPICe+ filing, the documents, timelines and real costs.",
    'competition-act-agreements-abuse-dominance':
        "Competition Act 2002: cartels under Section 3(3), vertical agreements, abuse of "
        "dominance under Section 4, and penalties up to 10% of turnover.",
    'compounding-offences-companies-act':
        "Compounding under the Companies Act: what it costs, who decides (Regional "
        "Director or NCLT), and why it won't fix a routine late filing.",
    'conducting-a-valid-board-meeting-section-173':
        "A valid board meeting needs 7 days' notice, the right quorum, four meetings a "
        "year with no 120-day gap, and correct video-conferencing rules.",
    'conducting-agm-egm-companies-act':
        "AGM and EGM rules: the 9-month first AGM, 21 clear days' notice, quorum under "
        "Section 103, proxies, e-voting, and how an EGM is called.",
    'consumer-complaint-guide':
        "A click-by-click walkthrough of filing a consumer case on the e-Jagriti portal: "
        "registration, every screen, the documents, fees and hearings.",
    'consumer-protection-act-2019-guide':
        "Your rights under the Consumer Protection Act, 2019: what counts as a defect or "
        "unfair trade practice, and the forum that enforces them fast.",
    'conversion-private-public-company-section-18':
        "Private to public conversion needs 7 shareholders, 3 directors, MGT-14 and "
        "INC-27. Going back to private needs Regional Director approval.",
    'csr-governance-section-135':
        "CSR under Section 135: the net worth, turnover and profit thresholds, the 2% "
        "spend, CSR-1 and CSR-2, and the penalty for unspent amounts.",
    'cyber-crime-laws':
        "Cyber crime in India: the offences, how to report one, and the remedies you "
        "actually have when your money, identity or reputation is attacked.",
    'dematerialization-of-shares':
        "Why private companies must now dematerialise shares, what it means for "
        "shareholders, and the step-by-step process to convert your holdings.",
    'dir-12-appointment-resignation-directors':
        "Every director appointment, resignation or removal goes to the ROC in DIR-12 "
        "within 30 days. Late filing costs Rs 100 a day, with no cap.",
    'director-duties':
        "What a company director is legally bound to do under the Companies Act, 2013: "
        "the statutory duties and the personal liability for a breach.",
    'dividend-declaration-iepf-compliance':
        "Dividends come only from profits. Pay within 30 days, move unpaid amounts in 7, "
        "and after 7 years both dividend and shares go to the IEPF.",
    'dormant-company-section-455':
        "Park a company legally under Section 455 instead of striking it off: who "
        "qualifies for dormant status, the forms, and what it saves you.",
    'dpdp-act-compliance-guide':
        "A plain-English DPDP Act compliance guide for Indian businesses: what the law "
        "covers, what you must do, and fines of up to Rs 250 crore.",
    'dpdp-childrens-data-parental-consent':
        "The DPDP Act treats under-18 data as a special category. What verifiable "
        "parental consent means, what apps must build, and the penalties.",
    'dpdp-consent-managers':
        "How consent works under the DPDP Act: the notice you must give, the role of "
        "Consent Managers, and the November 2026 compliance deadline.",
    'drafting-maintaining-minutes-section-118':
        "Minutes must be entered within 30 days, signed correctly and never altered. Why "
        "Section 118 makes them evidence of what your board decided.",
    'electronic-signatures-india':
        "Are electronic signatures legally valid in India? What the law recognises, "
        "which documents are excluded, and how to sign so it holds up.",
    'epf-esi-social-security-code':
        "EPF and ESI in 2026: the wage ceilings that trigger each deduction, "
        "the contribution rates, and what employers must file.",
    'esops-sweat-equity-shares':
        "ESOPs under Section 62(1)(b) and sweat equity under Section 54: the special "
        "resolution, one-year vesting, who is eligible, and the limits.",
    'eway-bill-ship-to-gstin-mandatory-2026':
        "Ship-to GSTIN is now mandatory on e-way bills for Bill-to/Ship-to transactions "
        "from 1 August 2026, and what gets your e-way bill rejected.",
    'fdi-reporting-fc-gpr-fc-trs-fla-compliance':
        "FDI reporting deadlines: FC-GPR in 30 days, FC-TRS in 60, FLA by 15 July, APR "
        "by 31 December, and the Late Submission Fee that cures a miss.",
    'fdi-routes-sectoral-caps-press-note-3':
        "FDI in India: automatic vs government route, sectoral caps, prohibited sectors, "
        "and the 2026 Press Note 3 relaxation, explained simply.",
    'fema-1999-explained-current-capital-account':
        "FEMA 1999 explained: current account transactions are free unless restricted, "
        "capital account prohibited unless permitted. Which side you're on.",
    'fema-penalties-violations-case-laws':
        "FEMA penalties: up to three times the sum involved under Section 13, Rs 5,000 a "
        "day for continuing breaches, and Section 37A asset seizure.",
    'fpo-further-public-offer-explained':
        "What an FPO is, how listed companies raise again under the ICDR Regulations, "
        "the fast-track route for seasoned issuers, and the case studies.",
    'fundamental-rights':
        "The Fundamental Rights in Part III of the Constitution, Articles 12 to 35: what "
        "each one guarantees every Indian, and how to enforce them.",
    'gratuity-new-labour-codes':
        "Gratuity in India 2026: who is eligible, how to calculate what you are owed, "
        "and what the Social Security Code quietly changed in your favour.",
    'gst-registration':
        "Do you need to register for GST? The turnover thresholds, who must register "
        "regardless, the process, and the cost of getting it wrong.",
    'how-to-file-fir-online':
        "How to file an FIR online in India: the e-FIR process, when a Zero FIR applies, "
        "and your rights if a police station refuses to register it.",
    'how-to-make-a-valid-will':
        "How to make a legally valid will in India: the requirements, a usable format, "
        "witnesses, and whether registration is actually necessary.",
    'how-to-send-legal-notice':
        "How to send a legal notice in India: the format, the process, what it must "
        "contain, and the cases where sending one is legally mandatory.",
    'how-to-terminate-a-contract':
        "How to end a contract without becoming the party in breach: termination "
        "clauses, notice, frustration, and the mistakes that trigger damages.",
    'increase-authorised-share-capital':
        "Increase authorised share capital with an ordinary resolution and Form SH-7 in "
        "30 days, plus stamp duty. Check the AOA first, and the penalty.",
    'indemnity-vs-guarantee':
        "Indemnity vs guarantee in Indian law: different parties, different liability, "
        "different consequences, and which clause you actually need.",
    'independent-directors-companies-act':
        "Independent directors: who must appoint one, the Section 149(6) test, IICA "
        "databank registration, the proficiency test and the 10-year cap.",
    'influencer-disclosure-misleading-ads':
        "India's disclosure rules for paid posts: what counts as a material "
        "connection, the labels that satisfy the law, and the penalties.",
    'input-tax-credit-gst':
        "Input tax credit under GST: the conditions you must meet, the blocked credits "
        "you cannot claim, and the mistakes that get ITC reversed.",
    'instant-e-pan-apply-online-free':
        "Apply for a free, instant e-PAN on incometax.gov.in using Aadhaar OTP and "
        "DigiLocker, and the Rs 50 fee for a physical card.",
    'ipo-sebi-icdr-eligibility-process':
        "IPO under SEBI ICDR 2018: the Reg 6(1) and 6(2) eligibility tests, promoter "
        "lock-in, investor quotas and the T+3 listing timeline.",
    'law-of-torts-india':
        "The law of torts in India: negligence, liability and the civil remedies you "
        "have when someone's carelessness or lie causes you real harm.",
    'lease-vs-leave-and-licence':
        "Lease vs leave and licence: how the two differ in law, which to use, and why "
        "the wrong choice changes your rights over the property.",
    'lifting-corporate-veil-director-liability-case-study':
        "A case study in when directors stop being protected by their company: "
        "Section 164, Section 339, Section 447 and IBC Section 66, worked through.",
    'limitation-act-1963-guide':
        "How long you have to file: the Limitation Act's periods for contracts, "
        "recovery and appeals, when the clock starts, and when it can be paused.",
    'llp-capital-contribution-increase-reduction':
        "Increase or reduce an LLP's capital contribution: the Form 3 filing, fees, and "
        "the tax a payout to a partner can trigger.",
    'llp-registration':
        "Register an LLP in India step by step: DSC and DPIN, name reservation, FiLLiP, "
        "the LLP agreement, timelines, costs and annual compliance.",
    'mergers-amalgamations-companies-act':
        "Mergers under the Companies Act: the NCLT route, the fast-track Section 233 "
        "route for group companies, and how to pick between them.",
    'msa-vs-sow':
        "Master Service Agreement vs Statement of Work: what belongs in each, why "
        "vendors use both, and how the two documents work together.",
    'msme-1-half-yearly-return':
        "MSME Form 1 reports payments to micro and small suppliers delayed past 45 days. "
        "Due 31 Oct and 30 Apr, with penalties up to Rs 3 lakh.",
    'msme-development-amendment-bill-2026':
        "Parliament passed the MSME Amendment Bill, 2026: a 50% payout guarantee, 90-day "
        "dispute deadlines, mandatory TReDS for CPSEs. Not yet in force.",
    'msme-udyam-registration-guide':
        "Who qualifies as an MSME, how free Udyam registration works, and the real "
        "benefits: delayed-payment protection and collateral-free loans.",
    'nda-key-clauses':
        "The NDA clauses you cannot skip in India: what counts as confidential "
        "information, the term, the carve-outs, and what makes one enforceable.",
    'notice-period-termination-settlement':
        "Notice period, termination and full-and-final settlement under the new Labour "
        "Codes: what your employer owes you when you leave, and by when.",
    'online-fraud-remedies':
        "Scammed online? The first hour matters most. How to report it, freeze the "
        "transaction, and give yourself the best chance of getting money back.",
    'pas-3-vs-pas-4':
        "PAS-4 is the offer letter; PAS-3 is the return filed after allotment. Why "
        "they are not alternatives, and the 15-day deadline that trips companies up.",
    'pmegp-scheme-subsidy-guide':
        "PMEGP gives new entrepreneurs a 15-35% subsidy to start a business, higher "
        "for women and SC/ST applicants. What it covers, and how to apply.",
    'private-placement-section-42':
        "Private placement under Section 42: the special resolution, PAS-4, a separate "
        "bank account, allotment in 60 days, and the 200-person cap.",
    'reduction-of-share-capital-section-66':
        "Reduce share capital under Section 66: the special resolution, NCLT "
        "confirmation, the three methods, the RSC forms and creditor protection.",
    'registration-act-guide':
        "The Registration Act, 1908 explained: which documents must be registered, how "
        "the process works, and why it matters most for property.",
    'related-party-transactions-section-188':
        "Related party transactions under Section 188: board approval, audit committee "
        "sign-off, the Rule 15 thresholds, AOC-2 and director recusal.",
    'rent-agreement-registration':
        "Why almost every Indian rent agreement runs 11 months, when registration "
        "becomes mandatory, the stamp duty, and the process step by step.",
    'rera-homebuyer-rights-complaint':
        "How RERA protects homebuyers: mandatory project registration, the carpet-area "
        "rule, delay penalties, and how to file a complaint.",
    'rights-issue-procedure-section-62':
        "Rights issue under Section 62(1)(a): board resolution only, the 15 to 30 day "
        "offer window, renunciation, unsubscribed shares and PAS-3 filing.",
    'sebi-lodr-explained':
        "SEBI LODR disclosure duties: what a listed company must announce, the "
        "30-minute clock after a board decision, and what catches boards out.",
    'sebi-pit-compliance-solutions-founders-kmp':
        "SEBI PIT compliance for founders and KMPs: the nine internal control systems "
        "Regulation 9A puts personally on the CEO or Managing Director.",
    'sebi-pit-insider-trading-explained':
        "SEBI insider trading rules explained: what counts as UPSI, how the trading "
        "window works, and the penalty that reaches Rs 25 crore.",
    'sebi-sast-takeover-code-open-offer':
        "SEBI Takeover Code 2011: the 25% open offer trigger, 5% creeping acquisition, "
        "and why acquiring control triggers an offer at any level.",
    'secretarial-audit-mr-3-section-204':
        "Secretarial audit under Section 204: which companies need Form MR-3, the "
        "capital, turnover and borrowing thresholds, and the peer-review rule.",
    'secretarial-standards-ss-1-ss-2':
        "SS-1 governs board meetings, SS-2 general meetings, and Section 118(10) makes "
        "both mandatory. The 2024 revisions, exemptions and penalties.",
    'section-185-loan-to-directors':
        "Section 185 bans loans to directors, with four narrow exceptions. What counts "
        "as a loan, who is caught, and the penalty for getting it wrong.",
    'section-186-inter-corporate-loans':
        "Inter-corporate loans under Section 186: the 60% limit, the unanimous board "
        "vote, the special resolution above it, and the Rs 5 lakh fine.",
    'section-8-vs-producer-company':
        "Section 8 company vs producer company: how each is formed, what each can do "
        "with grants or CSR money, and which one your group actually needs.",
    'service-agreement-guide':
        "How to draft a service agreement that holds up in an Indian court: scope, "
        "payment, IP, liability, termination and the clauses people forget.",
    'share-transfer-private-company-sh4':
        "How shares change hands in a private limited company: Form SH-4, stamp duty, "
        "right of first refusal, board approval and the register update.",
    'significant-beneficial-owner-ben-2':
        "An SBO owns 10% or more through other entities. BEN-1 from the individual, "
        "BEN-2 from the company in 30 days, and penalties up to Rs 10 lakh.",
    'statutory-registers-and-records':
        "The statutory registers every Indian company must keep: members, charges, SBOs, "
        "contracts and loans, the 7-day update rule, and the penalties.",
    'striking-off-company-stk-2':
        "How to close a defunct private limited company through Form STK-2: eligibility, "
        "documents, the ROC process, and the dormant-status option.",
    'tds-compliance-guide':
        "TDS compliance for FY 2025-26 and 2026-27: the rates, thresholds, deposit and "
        "return due dates, and the interest and penalties for a miss.",
    'vendor-supplier-agreement':
        "How to draft a vendor or supplier agreement in India: pricing, delivery, "
        "quality, liability, termination and the clauses that prevent disputes.",
    'vigil-mechanism-whistleblower-section-177':
        "Which companies must run a vigil mechanism under Section 177(9), how "
        "whistleblowers are protected, and their direct access to the audit chair.",
    'what-is-gst':
        "What GST is and how it replaced excise, VAT, service tax and octroi. CGST, SGST "
        "and IGST explained simply, with what you actually end up paying.",
    'gig-platform-workers-rights-labour-codes':
        "Gig and platform workers are recognised in law from 21 November 2025. The "
        "aggregator levy, what benefits it funds, and why you must register yourself.",
    'new-labour-codes-explained':
        "India's four labour codes took effect on 21 November 2025, replacing 29 "
        "laws. What changed for wages, hours, social security and termination.",
    'non-compete-clause-enforceability-india':
        "A post-employment non-compete is void in India under Section 27 of the Contract "
        "Act, however reasonable. What your employer can still enforce.",
    'fcra-vs-fema-foreign-funds-india':
        "FEMA governs foreign exchange, FCRA governs foreign donations. One question "
        "decides which applies - and only one of them carries criminal consequences.",
    'dpdp-rules-2025-compliance-timeline':
        "The DPDP Rules were notified in November 2025 with a staggered commencement. "
        "What bites now, what lands in 2027, and what to build in between.",
    'posh-internal-committee-small-company':
        "Ten employees means a mandatory Internal Committee with a prescribed "
        "composition. Below ten, complaints go to the Local Committee instead.",
    'ccfs-2026-companies-compliance-facilitation-scheme':
        "Clear overdue ROC filings for 10% of the additional fees under CCFS-2026. "
        "What it covers, who is excluded, and why 15 September 2026 is the cliff.",
    'rti-vs-pil-difference':
        "An RTI gets information a government office already holds. A PIL asks a "
        "court to order action. Which one you need, and why RTI usually comes first.",
    'ccfs-2026-extended-15-september-2026':
        "MCA Circular 04/2026 extends CCFS-2026 to 15 September 2026. The 10% "
        "additional-fee deal is unchanged. What the fortnight is worth in rupees.",
    'income-tax-act-2025-what-changed':
        "The Income-tax Act, 2025 replaced the 1961 Act on 1 April 2026. The tax year "
        "concept, the renumbering, and why your tax bill probably did not move.",
    'perquisite-valuation-rules-2026-salaried':
        "Company car perquisite jumped to Rs 5,000-7,000 a month from April 2026, while "
        "meal, education and HRA limits rose in your favour. The full table.",
    'will-vs-gift-deed-vs-trust':
        "Will vs gift deed vs trust: how each transfers property in India, what each "
        "costs in stamp duty and tax, and how to choose the right one.",
    'hindu-undivided-family-huf-tax-guide':
        "An HUF is a separate taxpayer under Indian law. What it saves in tax, how to "
        "set one up, and why moving your own property into it usually backfires.",
    'subhash-chandra-nclt-order-personal-guarantee':
        "Rs 6.25 crore against Rs 22,006 crore of claims: a 99.97% haircut, about 3 paise "
        "per Rs 100. What the NCLT order held, and why the banks lost.",
    'itr-due-date-31-august-2026':
        "ITR due date for non-audit business income is 31 August 2026, not 31 July - a "
        "Finance Act 2026 change to the old law, not the new one.",
    'sebi-bars-goenka-chandra-zee-land-pledge-order':
        "SEBI barred Subhash Chandra and Punit Goenka for a year and fined Zee ₹1.48 "
        "crore, over a ₹726 crore Hyderabad land pledge with no board approval.",
    'sarfaesi-nbfc-loan-sold-to-bank-supreme-court':
        "Supreme Court: banks can use SARFAESI on loans bought from NBFCs, even ones "
        "never covered by the Act. What the Kotak Mahindra Bank ruling means.",
}


# Phrases that should become in-body links, mapped to the article they point at.
#
# Before this existed the site had 123 articles and 7 links between them, all
# external — every guide was a dead end for readers and an island for crawlers.
# Rather than editing 150,000 words of stored HTML (which would need a script run
# against the production database), the `autolink` filter applies this map at
# render time: new articles get linked automatically, and a slug rename is a
# one-line fix here.
#
# Rules for adding an entry:
#   * the phrase must be unambiguous — "Section 185" is fine, bare "guarantee"
#     is not, because it appears in unrelated statutory text;
#   * write it lowercase (matching is case-insensitive, display case is kept);
#   * longer phrases win over shorter overlapping ones ("GST registration"
#     beats "GST"), so both can coexist.
INTERNAL_LINKS = {
    # Situation pages, 19 Dec 2026: phrases other guides already use.
    'din deactivated': 'din-deactivated-how-to-reactivate',
    'deactivated din': 'din-deactivated-how-to-reactivate',
    'section 164(2)': 'director-disqualified-section-164-2',
    'section 169': 'remove-director-section-169',
    'section 252': 'company-struck-off-restore-nclt',
    'stk-1': 'company-struck-off-restore-nclt',
    'section 454': 'roc-notice-how-to-reply',
    'reserve unique name': 'company-name-rejected-run-spice',
    'right of private defence': 'right-of-private-defence-bns-causing-death',
    'private defence': 'right-of-private-defence-bns-causing-death',

    # Added Aug 2026 after the Search Console page report: these five guides
    # were earning impressions (how-to-terminate-a-contract at position 9.9,
    # how-to-make-a-valid-will at 20.9) while receiving zero in-body links from
    # anywhere on the site. They already had entries here, but the phrases were
    # ones no other article happens to use, so autolink never fired for them.
    # Each phrase below was checked to occur in at least one other guide.
    #
    # Deliberately excluded: 'will' (appears in 47 articles, almost always the
    # auxiliary verb — linking "the company will file" to a will-drafting guide
    # would be worse than no link) and 'dividend' (too generic, and the only
    # phrase that actually occurs for the IEPF guide; a forced link there would
    # be link-building for its own sake).
    'breach of contract': 'how-to-terminate-a-contract',
    'probate': 'how-to-make-a-valid-will',
    'legal heir': 'how-to-make-a-valid-will',
    'tenancy': 'lease-vs-leave-and-licence',
    'licence agreement': 'lease-vs-leave-and-licence',
    'wrongful termination': 'employee-rights-how-to-enforce',
    'industrial dispute': 'employee-rights-how-to-enforce',

    # ─── Corporate compliance ───────────────────────────────────────────
    'alteration of moa': 'alteration-of-moa-aoa-section-13-14',
    'moa and aoa': 'alteration-of-moa-aoa-section-13-14',
    'inc-24': 'alteration-of-moa-aoa-section-13-14',
    'annual compliance': 'annual-compliance-companies',
    'aoc-4': 'annual-compliance-companies',
    'mgt-7': 'annual-compliance-companies',
    'roc filings': 'annual-compliance-companies',
    'llp annual compliance': 'annual-compliance-llps',
    'section 203': 'appointment-of-kmp-section-203',
    'key managerial personnel': 'appointment-of-kmp-section-203',
    'adt-1': 'auditor-appointment-rotation-removal',
    'auditor rotation': 'auditor-appointment-rotation-removal',
    'section 139': 'auditor-appointment-rotation-removal',
    'audit committee': 'board-committees-audit-nrc-stakeholders',
    'nomination & remuneration committee': 'board-committees-audit-nrc-stakeholders',
    'bonus issue': 'bonus-issue-of-shares-section-63',
    'section 63': 'bonus-issue-of-shares-section-63',
    'buyback': 'buyback-of-shares-unlisted-section-68',
    'buy-back': 'buyback-of-shares-unlisted-section-68',
    'section 68': 'buyback-of-shares-unlisted-section-68',
    'inc-22': 'change-of-registered-office-section-12',
    'registered office': 'change-of-registered-office-section-12',
    'chg-1': 'chg-1-registration-of-charges',
    'registration of charges': 'chg-1-registration-of-charges',
    'compounding of offences': 'compounding-offences-companies-act',
    'section 441': 'compounding-offences-companies-act',
    'gnl-1': 'compounding-offences-companies-act',
    'company registration': 'company-registration',
    'spice+': 'company-registration',
    'board meeting': 'conducting-a-valid-board-meeting-section-173',
    'section 173': 'conducting-a-valid-board-meeting-section-173',
    'annual general meeting': 'conducting-agm-egm-companies-act',
    'agm': 'conducting-agm-egm-companies-act',
    'egm': 'conducting-agm-egm-companies-act',
    'inc-27': 'conversion-private-public-company-section-18',
    'corporate governance': 'corporate-governance',
    'csr': 'csr-governance-section-135',
    'section 135': 'csr-governance-section-135',
    'dematerialisation': 'dematerialization-of-shares',
    'dematerialization': 'dematerialization-of-shares',
    'director identification number': 'din-allotment-kyc-disqualification',
    'dir-3 kyc': 'din-allotment-kyc-disqualification',
    'dir-12': 'dir-12-appointment-resignation-directors',
    'director duties': 'director-duties',
    'duties of a director': 'director-duties',
    # Corporate veil case study, Aug 2026. Each phrase checked against the live
    # DB first: 'separate legal entity' occurs in two other guides, 'director
    # liability' in one, 'section 447' in three. Deliberately not using
    # 'officer in default' (22 articles, and it is the wrong destination for
    # most of them) or 'personally liable' (fema-penalties uses it about
    # individuals under FEMA, not about directors of a company).
    'separate legal entity': 'lifting-corporate-veil-director-liability-case-study',
    'director liability': 'lifting-corporate-veil-director-liability-case-study',
    'section 447': 'lifting-corporate-veil-director-liability-case-study',
    'iepf': 'dividend-declaration-iepf-compliance',
    'unpaid dividend': 'dividend-declaration-iepf-compliance',
    'dormant company': 'dormant-company-section-455',
    'section 455': 'dormant-company-section-455',
    'dpt-3': 'dpt-3-return-filing',
    'return of deposits': 'dpt-3-return-filing',
    'minute book': 'drafting-maintaining-minutes-section-118',
    'section 118': 'drafting-maintaining-minutes-section-118',
    'esop': 'esops-sweat-equity-shares',
    'esops': 'esops-sweat-equity-shares',
    'sweat equity': 'esops-sweat-equity-shares',
    'gst registration': 'gst-registration',
    'authorised share capital': 'increase-authorised-share-capital',
    'sh-7': 'increase-authorised-share-capital',
    'independent director': 'independent-directors-companies-act',
    'independent directors': 'independent-directors-companies-act',
    'llp registration': 'llp-registration',
    'limited liability partnership': 'llp-registration',
    'form 3': 'llp-capital-contribution-increase-reduction',
    'amalgamation': 'mergers-amalgamations-companies-act',
    'fast-track merger': 'mergers-amalgamations-companies-act',
    'msme-1': 'msme-1-half-yearly-return',
    'msme form 1': 'msme-1-half-yearly-return',
    'msme registration': 'msme-udyam-registration-guide',
    'udyam registration': 'msme-udyam-registration-guide',
    'msefc': 'msme-development-amendment-bill-2026',
    'facilitation council': 'msme-development-amendment-bill-2026',
    'pmegp': 'pmegp-scheme-subsidy-guide',
    'margin money subsidy': 'pmegp-scheme-subsidy-guide',
    'khadi and village industries commission': 'pmegp-scheme-subsidy-guide',
    'private placement': 'private-placement-section-42',
    'section 42': 'private-placement-section-42',
    'pas-4': 'private-placement-section-42',
    'pas-3': 'pas-3-vs-pas-4',
    'return of allotment': 'pas-3-vs-pas-4',
    'reduction of share capital': 'reduction-of-share-capital-section-66',
    'section 66': 'reduction-of-share-capital-section-66',
    'related party transaction': 'related-party-transactions-section-188',
    'related party transactions': 'related-party-transactions-section-188',
    'section 188': 'related-party-transactions-section-188',
    'aoc-2': 'related-party-transactions-section-188',
    'rights issue': 'rights-issue-procedure-section-62',
    'lodr': 'sebi-lodr-explained',
    'insider trading': 'sebi-pit-insider-trading-explained',
    'secretarial audit': 'secretarial-audit-mr-3-section-204',
    'mr-3': 'secretarial-audit-mr-3-section-204',
    'section 204': 'secretarial-audit-mr-3-section-204',
    'secretarial standards': 'secretarial-standards-ss-1-ss-2',
    'ss-1': 'secretarial-standards-ss-1-ss-2',
    'ss-2': 'secretarial-standards-ss-1-ss-2',
    'section 185': 'section-185-loan-to-directors',
    'section 186': 'section-186-inter-corporate-loans',
    'section 8 company': 'section-8-vs-producer-company',
    'producer company': 'section-8-vs-producer-company',
    'sh-4': 'share-transfer-private-company-sh4',
    'share transfer': 'share-transfer-private-company-sh4',
    'significant beneficial owner': 'significant-beneficial-owner-ben-2',
    'ben-2': 'significant-beneficial-owner-ben-2',
    'startup india': 'startup-india-registration',
    'dpiit': 'startup-india-registration',
    'statutory registers': 'statutory-registers-and-records',
    'stk-2': 'striking-off-company-stk-2',
    'striking off': 'striking-off-company-stk-2',
    'trademark registration': 'trademark-registration',
    'vigil mechanism': 'vigil-mechanism-whistleblower-section-177',
    'whistleblower': 'vigil-mechanism-whistleblower-section-177',
    'proprietorship': 'convert-proprietorship-partnership-to-company',

    # ─── Acts explained ─────────────────────────────────────────────────
    'anticipatory bail': 'anticipatory-bail-section-482-bnss',
    'bnss': 'bharatiya-nagarik-suraksha-sanhita-guide',
    'bharatiya nagarik suraksha sanhita': 'bharatiya-nagarik-suraksha-sanhita-guide',
    'bharatiya sakshya adhiniyam': 'bharatiya-sakshya-adhiniyam-guide',
    'code of civil procedure': 'code-of-civil-procedure-guide',
    'companies act, 2013': 'companies-act-2013-guide',
    'companies act 2013': 'companies-act-2013-guide',
    'competition act': 'competition-act-2002-guide',
    'constitution of india': 'constitution-of-india-guide',
    'cyber crime': 'cyber-crime-laws',
    'fundamental rights': 'fundamental-rights',
    'zero fir': 'how-to-file-fir-online',
    'intellectual property': 'ipr-explained',
    'law of torts': 'law-of-torts-india',
    'limitation act': 'limitation-act-1963-guide',
    'right to education': 'rte-act',
    'e-stamping': 'stamp-duty-agreements-estamping',
    'gst': 'what-is-gst',

    # ─── Competition ────────────────────────────────────────────────────
    'gun-jumping': 'cci-merger-control-sun-pharma-ranbaxy',
    'merger control': 'cci-merger-control-sun-pharma-ranbaxy',
    'abuse of dominance': 'competition-act-agreements-abuse-dominance',
    'cartel': 'competition-act-agreements-abuse-dominance',
    'cartels': 'competition-act-agreements-abuse-dominance',

    # ─── Consumer ───────────────────────────────────────────────────────
    'cheque bounce': 'cheque-bounce-section-138-ni-act',
    'section 138': 'cheque-bounce-section-138-ni-act',
    'e-jagriti': 'consumer-complaint-guide',
    'consumer complaint': 'consumer-complaint-guide',
    'consumer protection act': 'consumer-protection-act-2019-guide',
    'misleading ads': 'influencer-disclosure-misleading-ads',
    'online fraud': 'online-fraud-remedies',
    'rera': 'rera-homebuyer-rights-complaint',
    'right to information': 'right-to-information-act-guide',
    'rti': 'right-to-information-act-guide',
    # The bare 'rti' and 'fundamental rights' entries keep pointing at the two
    # deep guides, which is right for someone meeting either subject for the
    # first time. These longer phrases win over them (longer phrase wins) and go
    # to the comparison, because anyone writing them is asking which to use.
    'public interest litigation': 'rti-vs-pil-difference',
    'pil': 'rti-vs-pil-difference',
    'rti application': 'rti-vs-pil-difference',
    # Moved from rti-vs-pil-difference on 12 Sep 2026: article-32-vs-article-226
    # is now the deeper writ-petition guide (the five writs, alternate remedy,
    # territorial jurisdiction, discretion to refuse), so a bare "writ petition"
    # mention should land there instead.
    'writ petition': 'article-32-vs-article-226',
    'article 32': 'article-32-vs-article-226',
    'article 226': 'article-32-vs-article-226',

    # ─── Contracts ──────────────────────────────────────────────────────
    'electronic signature': 'electronic-signatures-india',
    'e-signature': 'electronic-signatures-india',
    'force majeure': 'force-majeure-clause',
    'legal notice': 'how-to-send-legal-notice',
    'termination clause': 'how-to-terminate-a-contract',
    'indemnity': 'indemnity-vs-guarantee',
    # Four published guides mention a personal guarantee in passing and none of
    # them explains what happens when one is actually enforced. Both forms are
    # listed because the plural is what director-duties and the veil case study
    # happen to use. 'indemnity' still points at indemnity-vs-guarantee, so the
    # two targets do not compete for the same phrase.
    'personal guarantee': 'subhash-chandra-nclt-order-personal-guarantee',
    'personal guarantees': 'subhash-chandra-nclt-order-personal-guarantee',
    'master service agreement': 'msa-vs-sow',
    'statement of work': 'msa-vs-sow',
    'non-disclosure agreement': 'nda-key-clauses',
    'nda': 'nda-key-clauses',
    'service agreement': 'service-agreement-guide',
    'vendor agreement': 'vendor-supplier-agreement',
    'supplier agreement': 'vendor-supplier-agreement',

    # ─── FEMA ───────────────────────────────────────────────────────────
    'fc-gpr': 'fdi-reporting-fc-gpr-fc-trs-fla-compliance',
    'fc-trs': 'fdi-reporting-fc-gpr-fc-trs-fla-compliance',
    'fla return': 'fdi-reporting-fc-gpr-fc-trs-fla-compliance',
    'press note 3': 'fdi-routes-sectoral-caps-press-note-3',
    'sectoral cap': 'fdi-routes-sectoral-caps-press-note-3',
    'automatic route': 'fdi-routes-sectoral-caps-press-note-3',
    'fema': 'fema-1999-explained-current-capital-account',
    'section 37a': 'fema-penalties-violations-case-laws',

    # ─── Labour ─────────────────────────────────────────────────────────
    '50% wage rule': '50-percent-wage-rule',
    'wage definition': '50-percent-wage-rule',
    'employee rights': 'employee-rights-how-to-enforce',
    'epf': 'epf-esi-social-security-code',
    'esi': 'epf-esi-social-security-code',
    'gratuity': 'gratuity-new-labour-codes',
    'labour codes': 'new-labour-codes-explained',
    'notice period': 'notice-period-termination-settlement',
    'full-and-final settlement': 'notice-period-termination-settlement',

    # ─── Property ───────────────────────────────────────────────────────
    'valid will': 'how-to-make-a-valid-will',
    'indian stamp act': 'indian-stamp-act-guide',
    'leave and licence': 'lease-vs-leave-and-licence',
    'power of attorney': 'power-of-attorney-india',
    'title due diligence': 'property-title-due-diligence',
    'registration act': 'registration-act-guide',
    'rent agreement': 'rent-agreement-registration',
    'gift deed': 'will-vs-gift-deed-vs-trust',

    # ─── SEBI ───────────────────────────────────────────────────────────
    'further public offer': 'fpo-further-public-offer-explained',
    'disgorgement': 'sebi-pit-insider-trading-explained',
    'section 15g': 'sebi-pit-insider-trading-explained',
    'icdr': 'ipo-sebi-icdr-eligibility-process',
    'regulation 9a': 'sebi-pit-compliance-solutions-founders-kmp',
    'pit regulations': 'sebi-pit-insider-trading-explained',
    'connected person': 'sebi-pit-insider-trading-explained',
    'takeover code': 'sebi-sast-takeover-code-open-offer',
    'open offer': 'sebi-sast-takeover-code-open-offer',
    'upsi': 'sebi-pit-insider-trading-explained',

    # ─── Tax ────────────────────────────────────────────────────────────
    '54ec bonds': '54ec-capital-gains-bonds-online-guide',
    'capital gains bonds': '54ec-capital-gains-bonds-online-guide',
    'online bond platform': '54ec-capital-gains-bonds-online-guide',
    'instant e-pan': 'instant-e-pan-apply-online-free',
    'e-pan': 'instant-e-pan-apply-online-free',
    'pan card': 'instant-e-pan-apply-online-free',
    'gstr-1': 'gst-returns-explained',
    'gstr-3b': 'gst-returns-explained',
    'gst returns': 'gst-returns-explained',
    'presumptive taxation': 'income-tax-freelancers',
    'input tax credit': 'input-tax-credit-gst',
    'tds': 'tds-compliance-guide',
    'e-way bill': 'eway-bill-ship-to-gstin-mandatory-2026',
    'ship-to gstin': 'eway-bill-ship-to-gstin-mandatory-2026',

    # ─── Updates ────────────────────────────────────────────────────────
    'new criminal laws': 'bns-bnss-bsa-new-criminal-laws',
    'dpdp act': 'dpdp-act-compliance-guide',
    'parental consent': 'dpdp-childrens-data-parental-consent',
    'consent manager': 'dpdp-consent-managers',
    'consent managers': 'dpdp-consent-managers',
    'data breach': 'dpdp-data-breach-notification',
    'privacy policy': 'dpdp-privacy-policy',

    # ─── Added to close orphan gaps: every article needs at least one way in ──
    'encumbrance certificate': 'property-title-due-diligence',
    'title search': 'property-title-due-diligence',
    'vendor contract': 'vendor-supplier-agreement',
    'negligence': 'law-of-torts-india',
    'digital signature': 'electronic-signatures-india',
    'breach notification': 'dpdp-data-breach-notification',
    'strike off': 'striking-off-company-stk-2',
    'defunct company': 'striking-off-company-stk-2',
    'section 18': 'conversion-private-public-company-section-18',
    'lease agreement': 'lease-vs-leave-and-licence',
    'sbo': 'significant-beneficial-owner-ben-2',
    'ben-1': 'significant-beneficial-owner-ben-2',
    'limitation period': 'limitation-act-1963-guide',
    'time-barred': 'limitation-act-1963-guide',
    'demand notice': 'how-to-send-legal-notice',
    'form 11': 'annual-compliance-llps',
    'form 8': 'annual-compliance-llps',
    'terminate a contract': 'how-to-terminate-a-contract',
    'termination of contract': 'how-to-terminate-a-contract',
    "women's rights": 'rights-of-women',
    'rights of women': 'rights-of-women',
    'fpo': 'fpo-further-public-offer-explained',
    'section 44ada': 'income-tax-freelancers',
    'presumptive scheme': 'income-tax-freelancers',
    'labour commissioner': 'employee-rights-how-to-enforce',
    'cpc': 'code-of-civil-procedure-guide',
    'civil suit': 'code-of-civil-procedure-guide',
    'sast': 'sebi-sast-takeover-code-open-offer',
    'interim dividend': 'dividend-declaration-iepf-compliance',
    'declaration of dividend': 'dividend-declaration-iepf-compliance',
    'practising company secretary': 'secretarial-audit-mr-3-section-204',
    'unenforceable': 'common-contract-mistakes',
    'making a will': 'how-to-make-a-valid-will',
    'confidentiality agreement': 'nda-key-clauses',
    'memorandum of association': 'alteration-of-moa-aoa-section-13-14',
    'articles of association': 'alteration-of-moa-aoa-section-13-14',
    'ipr': 'ipr-explained',
    'section 482': 'anticipatory-bail-section-482-bnss',

    # ─── Content-gap articles (July 2026) ───────────────────────────────
    'gig worker': 'gig-platform-workers-rights-labour-codes',
    'gig workers': 'gig-platform-workers-rights-labour-codes',
    'platform worker': 'gig-platform-workers-rights-labour-codes',
    'aggregator': 'gig-platform-workers-rights-labour-codes',
    'non-compete': 'non-compete-clause-enforceability-india',
    'restraint of trade': 'non-compete-clause-enforceability-india',
    'section 27': 'non-compete-clause-enforceability-india',
    'fcra': 'fcra-vs-fema-foreign-funds-india',
    'foreign contribution': 'fcra-vs-fema-foreign-funds-india',
    'dpdp rules': 'dpdp-rules-2025-compliance-timeline',
    'data protection board': 'dpdp-rules-2025-compliance-timeline',
    'posh': 'posh-internal-committee-small-company',
    'internal committee': 'posh-internal-committee-small-company',
    'sexual harassment': 'posh-internal-committee-small-company',

    # ─── News-driven articles, Aug 2026 ─────────────────────────────────
    'ccfs': 'ccfs-2026-companies-compliance-facilitation-scheme',
    'ccfs-2026': 'ccfs-2026-companies-compliance-facilitation-scheme',
    'compliance facilitation scheme': 'ccfs-2026-companies-compliance-facilitation-scheme',
    'additional fees': 'ccfs-2026-companies-compliance-facilitation-scheme',
    'income-tax act, 2025': 'income-tax-act-2025-what-changed',
    'income tax act 2025': 'income-tax-act-2025-what-changed',
    'tax year': 'income-tax-act-2025-what-changed',
    'perquisite': 'perquisite-valuation-rules-2026-salaried',
    'perquisites': 'perquisite-valuation-rules-2026-salaried',
    'hra': 'perquisite-valuation-rules-2026-salaried',
    'house rent allowance': 'perquisite-valuation-rules-2026-salaried',
    'itr due date': 'itr-due-date-31-august-2026',
    'itr filing deadline': 'itr-due-date-31-august-2026',
    'belated return': 'itr-due-date-31-august-2026',
    # Added 30 Aug 2026 with the SEBI/Zee land-pledge article. Bare "Subhash
    # Chandra" is deliberately left unmapped — the site now has two articles
    # about him (this one and the NCLT personal-guarantee case), so the bare
    # name is ambiguous between them. These phrases are specific to the SEBI
    # matter only, and neither appears anywhere in the NCLT article (checked).
    'punit goenka': 'sebi-bars-goenka-chandra-zee-land-pledge-order',
    'zee entertainment': 'sebi-bars-goenka-chandra-zee-land-pledge-order',
    'hyderabad land pledge': 'sebi-bars-goenka-chandra-zee-land-pledge-order',
    'ceo-cfo certificate': 'sebi-bars-goenka-chandra-zee-land-pledge-order',
    'regulation 23(2)': 'sebi-bars-goenka-chandra-zee-land-pledge-order',
    # The bare 'section 27' entry below points at Section 27 of the Indian
    # Contract Act (restraint of trade). This article's "Section 27" is
    # Section 27 of the SEBI Act — an unrelated provision. This longer phrase
    # outranks the shorter one so the article's own first mention doesn't
    # silently link to the wrong Act, same bug class as the ITR article's
    # Section 139 fix.
    'section 27 of the sebi act': 'sebi-bars-goenka-chandra-zee-land-pledge-order',
    # These three outrank the bare 'section 139' entry above (longer phrase
    # wins), which points at the Companies Act auditor-rotation guide — a
    # different Section 139 in a different Act. Without these, the first
    # "Section 139(1)" in this income-tax article would silently link to the
    # wrong page.
    'section 139(1)': 'itr-due-date-31-august-2026',
    'section 139(4)': 'itr-due-date-31-august-2026',
    'section 139(5)': 'itr-due-date-31-august-2026',

    # The bare 'ccfs' and 'ccfs-2026' entries above still point at the evergreen
    # guide, which is the right destination for someone meeting the scheme for
    # the first time. These longer phrases win over them (longer phrase wins)
    # and go to the news piece, because anyone writing them means the deadline.
    'ccfs extension': 'ccfs-2026-extended-15-september-2026',
    'ccfs-2026 extension': 'ccfs-2026-extended-15-september-2026',
    'ccfs deadline': 'ccfs-2026-extended-15-september-2026',
    'general circular no. 04/2026': 'ccfs-2026-extended-15-september-2026',

    # New 4 Sep 2026. No other article on the site used these phrases yet,
    # so there is no existing mapping to outrank.
    'sarfaesi': 'sarfaesi-nbfc-loan-sold-to-bank-supreme-court',
    'sarfaesi act': 'sarfaesi-nbfc-loan-sold-to-bank-supreme-court',
    'debt recovery tribunal': 'sarfaesi-nbfc-loan-sold-to-bank-supreme-court',
    'secured creditor': 'sarfaesi-nbfc-loan-sold-to-bank-supreme-court',
}


RETIRED_ARTICLES = {
    # Same topic, same category, published the same day. The survivor has the
    # sharper editorial angles (fake-website warnings, the GeM portal, how the
    # delayed-payment remedy actually plays out); the current 1 April 2025
    # thresholds from this one were merged into it first.
    'udyam-registration': 'msme-udyam-registration-guide',
    # Both explained the PIT Regulations end to end at the same depth. The
    # survivor is longer, covers the 2025 UPSI expansion, and carries the FAQ
    # and checklist; this one's disclosure section was merged into it first.
    'sebi-pit-regulations-2015-framework': 'sebi-pit-insider-trading-explained',

    # An earlier round of de-duplication (RETIRED_SLUGS in database.py, which
    # deletes the row outright) left these seven URLs returning 404. Any link or
    # index entry pointing at them has been dropped on the floor ever since;
    # sending them to their replacement recovers it.
    # Merged Aug 2026 into the PIT pillar: all three covered the same ground,
    # and the pillar was going to win every query the spokes targeted.
    'what-is-upsi-regulation-2-1-n': 'sebi-pit-insider-trading-explained',
    'insider-trading-penalties-case-studies': 'sebi-pit-insider-trading-explained',

    # Was retired Aug 2026 when its 31 July deadline passed, then rewritten as
    # the evergreen annual guide and republished at a slug that is not locked to
    # one financial year. The old URL points at the successor, not at the
    # generic compliance page it was parked on.
    'dpt-3-fy-2025-26': 'dpt-3-return-filing',

    'rti-act': 'right-to-information-act-guide',
    'rti-complete-guide': 'right-to-information-act-guide',
    'consumer-protection-act': 'consumer-protection-act-2019-guide',
    'annual-compliance-pvt-ltd': 'annual-compliance-companies',
    'gst-registration-thresholds-composition': 'gst-registration',
    'trademark-registration-india-guide': 'trademark-registration',
    'llp-compliance-calendar': 'annual-compliance-llps',
}
