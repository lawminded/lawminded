# Situation pages, written 19 Dec 2026 at the owner's request.
#
# Each page answers one moment of trouble a director or small-company owner
# searches for ("DIN deactivated", "company struck off"), instead of explaining a
# topic. The idea came from a reel the owner shared about an advocate who grew
# from ~87k to 1M+ monthly Google impressions with pages like these. Every page
# that matches a paid service ends in a quote box (C.PAGE_SERVICE in content.py).
#
# Facts were checked against the Companies Act text in content/companies-act-2013.json
# and the consolidated rule texts listed in REVIEW-BEFORE-PUBLISH.md.
#
# Named blog_seed_situations.py, not blog_seedN.py, so a parallel session picking
# the next number cannot collide with it. Same 7-tuple shape as the others:
# (title, slug, category, act, read_time, summary, content).

BLOG_ARTICLES_SITUATIONS = [

    ('DIN Deactivated? How to Reactivate It, the Rs 5,000 Fee and the New Three-Year KYC Rule',
     'din-deactivated-how-to-reactivate',
     'corp',
     'Companies Act, 2013',
     '7 min read',
     "If your DIN shows 'Deactivated' on the MCA portal, a DIR-3 KYC was missed. Filing DIR-3 KYC Web with the Rs 5,000 fee brings it back. From 31 March 2026 the KYC is due once every three years, not every year.",
     """<p><em>Recently, several Directors have noticed that when they submit e-forms on the MCA V3 site, their DIN is listed as ‘Deactivated’. Rest assured that the DIN has not been cancelled and in most cases this is due to not having filed a KYC.</em></p>
<p class="short-answer"><strong>Short answer</strong> By filing DIR-3 KYC Web together with a fee of Rs. 5,000/-, the DIN re-activates once the form has been accepted. Further, from 31.03.2026, KYC must be filed only once in every three consecutive financial years, on or before 30th June.</p>
<blockquote>A ‘deactivated’ DIN signifies that the Director did not file his/her KYC by the deadline. The situation is resolved as soon as the KYC (with fee) is filed. Disqualification (under Section 164) occurs when a company fails to comply with certain requirements and lasts five years. Should your DIN be shown as ‘disqualified’, then please refer to our <a href="/article/director-disqualified-section-164-2">Section 164(2) disqualification</a> page for further information.</blockquote>
<h2>What "Deactivated" actually means</h2>
<p>All Directors of companies in India must have a DIN (Director Identification Number). To maintain an active DIN, Directors must periodically update their KYC information (name, PAN, mobile number, email address and residential address) which is authenticated using an OTP and digitally signed by the Director using his/her DSC.</p>
<p>Where a Director fails to file his/her KYC by the stipulated period, then MCA deactivates that DIN, showing it as ‘Deactivated due to non-filing of DIR-3 KYC’. Until the KYC (plus fee of Rs. 5,000/-) is filed, the DIN remains in this state. However, the DIN does not get cancelled: it remains with that Director and is merely suspended.</p>
<h2>The rule changed on 31 March 2026</h2>
<p>Until recently, KYC was an annual requirement to be filed on or before 30th September each year, and many Directors (and even some of MCA’s previous FAQs) continue to follow this practice.</p>
<p>However, MCA has issued a Notification (No. G.S.R. 943(E) dated 31.12.2025) notifying the Companies (Appointment and Qualification of Directors) Amendment Rules, 2025, which substituted Rule 12A. From 31.03.2026, all persons with a DIN are required to file their KYC once in every three consecutive financial years (on or before 30th June). The e-Form DIR-3 KYC is no longer available and only DIR-3 KYC Web can be used.</p>
<p>Also, if there is any alteration to a Director’s mobile number, email address and/or residential address, then he/she must re-file DIR-3 KYC Web within 30 days of making such changes. Often Directors fail to re-file in these circumstances and then receive the OTP on their old mobile number when attempting to file.</p>
<h2>What it costs</h2>
<p>Under the Companies (Registration Offices and Fees) Rules, 2014 (amended on 21.04.2026), the fees are:</p>
<p>(i) NIL for DIR-3 KYC Web filed within the required period;<br>(ii) Rs. 5,000/- for DIR-3 KYC Web filed after the required period (or for re-activating a DIN); and<br>(iii) Rs. 500/- for re-filing where there is a change in mobile number, email address and/or residential address.</p>
<p>As mentioned earlier, the Rs. 5,000/- is a fixed charge for each DIN and is not based on the number of days that pass after the original deadline (unlike for e-Forms AOC-4 and MGT-7). Therefore, the fee does not increase if the KYC is filed later; however, until then the DIN will remain deactivated and this is generally where companies face problems.</p>
<h2>How to reactivate the DIN, step by step</h2>
<p>Everything can be done on-line. However, most of the time is spent preparing the necessary documentation and DSC prior to submitting the form, which itself takes only a short time.</p>
<p>First, check your DIN status using the ‘Enquire DIN Status’ facility on the MCA site. The status should indicate that it is ‘Deactivated due to non-filing of DIR-3 KYC’. If it indicates something else (for example, ‘disqualified’) then a different solution applies and this procedure will not assist.</p>
<p>Next, ensure that your DSC is valid, as an expired DSC is the most common obstacle to successfully completing this part of the process. Also, have to hand both your PAN and Aadhaar information as the name and date of birth must correspond exactly (including correct spelling) with those given on your PAN. Lastly, enter your own mobile number and email address, not those of your accountant or office, as both will receive the OTP when you submit the form.</p>
<p>Log in and open the DIR-3 KYC Web form. Allow it to retrieve information and then confirm the OTPs. Sign the form using your DSC and pay the Rs. 5,000/- fee. Once submitted, re-check your DIN status on the MCA site. It should now show as active.</p>
<h2>Why we'd fix it straight away</h2>
<p>A deactivated DIN tends to come to light at particularly inconvenient times, for example, when a company needs to file its annual return and/or appoint a new Director to its Board, or when incorporating a new company. It is therefore better to resolve such issues on the day that you recognise them.</p>
<p>Whilst carrying out this action, also check the DIN status of other Directors of the company. Often, where one Director fails to file his/her KYC, the same is true for others, as typically one person was responsible for managing all Directors’ information at the company.</p>
<h2>Common mistakes</h2>
<p>Some wrongly equate ‘deactivated’ with ‘disqualified’, but the reasons and solutions for these two situations differ. Others continue to use the old annual deadline of 30th September for filing KYC despite the 2026 changes and also attempt to use the previously available e-Form DIR-3 KYC (which is no longer available). Additionally, entering the office manager’s mobile number (and possibly email address) into the form is also problematic as the OTPs are sent to the Directors’ personal mobiles and emails. Finally, few Directors realise that they must re-file their KYC within 30 days of moving house or changing their mobile number.</p>
<p>For further information relating to DIN (including how they are allocated) and the maximum number of Boards on which a person may serve, please see our <a href="/article/din-allotment-kyc-disqualification">DIN, KYC and disqualification</a> page.</p>
<h2>Frequently asked questions</h2>
<p><strong>Is my DIN cancelled if it shows deactivated?</strong> No. The DIN is just suspended until the DIR-3 KYC Web form (plus the Rs. 5,000/- fee) has been filed. After that, the same DIN may continue to be used for all purposes, so there is no need to apply for a new DIN.</p>
<p><strong>How much is the fee to reactivate a DIN?</strong> The cost is Rs. 5,000/- for each DIN. Again, this is a fixed cost and does not rise with each passing day, although the DIN remains deactivated for that period.</p>
<p><strong>Do I still have to file DIR-3 KYC every year?</strong> No. Following the changes, KYC is now required only once in every three consecutive financial years (on or before 30th June) and must only be re-filed where there is a change to a Director’s mobile number, email address and/or residential address.</p>
<p><strong>What if my phone number changed since my last KYC?</strong> You must re-file DIR-3 KYC Web within 30 days of changing your mobile number. The associated cost is Rs. 500/-.</p>
<p><strong>Can someone else file my KYC for me?</strong> Whilst another person (for example, your Company Secretary or accountant) can prepare the form for you, the OTPs are sent to your personal mobile and email address and the form is digitally signed by you using your DSC. Thus, you will need to be present to complete the filing.</p>
<p><strong>My DIN says disqualified, not deactivated. Does this fix it?</strong> No. Section 164(2) disqualifies the directors of a company which has not filed its financial statements or annual returns for three continuous financial years, or has defaulted on deposits or debentures. This is addressed under separate provisions and is not affected by re-filing of Directors’ KYCs.</p>
"""),

    ('Missed the AOC-4 or MGT-7 Deadline? The Rs 100-a-Day Late Fee, the Penalty and How to Catch Up',
     'missed-aoc-4-mgt-7-deadline',
     'corp',
     'Companies Act, 2013',
     '8 min read',
     'Late AOC-4 or MGT-7 costs Rs 100 a day per form in late fees, with no upper limit. File within 30 days of an ROC notice and Section 454 says no penalty is imposed. Here is the arithmetic and the order to catch up in.',
     """<p><em>If you have missed the deadlines for submitting AOC-4 and MGT-7, there is a way to avoid paying the majority of any applicable penalty by taking the correct steps.</em></p>
<p class="short-answer"><strong>Short answer</strong> Both the late AOC-4 and MGT-7 must be filed and the daily Rs 100 late fee paid for each. If a company files within 30 days of a notice issued by the Registrar of Companies (ROC), then it does not have to pay the penalty (Section 454(3)); only the late fees are payable.</p>
<blockquote>A late fee of Rs 100 per day per form is payable for late submissions (and there is no upper limit). In addition, where the ROC takes enforcement action against a company, a further ‘penalty’ may be imposed which can reach up to Rs 2 lakh (for the company) and Rs 50,000 (for an officer), again per form. Fortunately, companies can avoid having to pay this penalty by filing either before, or within 30 days of, a notice from the ROC’s adjudicating officer. However, late fees cannot be avoided.</blockquote>
<h2>What the deadlines are</h2>
<p>Apart from One Person Companies, all companies must hold an Annual General Meeting (AGM), i.e. a shareholders’ meeting. Section 96 states that these may be held up to six months (and nine months for the first AGM) after the end of a financial year. For example, for a financial year ending on 31st March, an AGM should generally be held by 30th September.</p>
<p>A company’s financial statements (balance sheet, profit and loss account and auditor’s report together with directors’ report) are provided in AOC-4. Section 137(1) provides that this must be filed within 30 days after the AGM.</p>
<p>MGT-7 (or MGT-7A for small companies and OPCs) is the annual return. This provides information relating to a company’s shareholders and directors as well as any meetings held. Section 92(4) provides that MGT-7 must be filed within 60 days of the AGM (or of the date on which the AGM should have been held, where no AGM was held).</p>
<p>As mentioned above, the time-limit for filing MGT-7 begins on the date on which an AGM should have been held, even if no meeting was held.</p>
<h2>The late fee: Rs 100 a day, per form, no ceiling</h2>
<p>From 1st July 2018, companies must pay a late fee of Rs 100 for each day that AOC-4 and/or MGT-7 are late, for each form. This is confirmed in General Circular 01/2026 issued by the MCA. Again, there is no limit. For example, where both AOC-4 and MGT-7 for one year are 120 days late:</p>
<p>AOC-4: 120 x Rs 100 = Rs 12,000<br>MGT-7: 120 x Rs 100 = Rs 12,000<br>Total late fees for that year: Rs 24,000 (as well as standard filing fees).</p>
<p>For two years late, the total increases further as the first year’s forms continue to accumulate late days as well as the second year’s forms beginning to do so.</p>
<h2>The penalty, and the 30-day window that removes it</h2>
<p>As noted previously, the MCA charges a late fee to receive a company’s documents. However, companies may avoid paying the separate penalty (of up to Rs 2 lakh for the company and Rs 50,000 for an officer, again per form) by correcting late filings either before or within 30 days of a notice from the ROC’s adjudicating officer.</p>
<p>Under Section 137(3) and Section 92(5), Rs 10,000 plus Rs 100 per day (up to a maximum of Rs 2 lakh) is payable by the company and Rs 10,000 plus Rs 100 per day (up to Rs 50,000) by the officer(s) in default. For AOC-4, these are the managing director and Chief Financial Officer (or, in their absence, another director so designated by the Board).</p>
<p>Penalties are imposed following an adjudication procedure under Section 454. An adjudicating officer of the ROC serves a ‘show cause’ notice on companies requiring them to state why a penalty should not be imposed. However, if a default occurs under Section 92(4) or Section 137 and companies correct this either before or within 30 days of such a show cause notice, then no penalty is imposed and the proceedings are deemed to be concluded.</p>
<p>Therefore, if you have been served with a show cause notice, one of the most helpful things you can do within the 30 day period is to submit the required forms. Merely responding to the notice without submitting forms does not achieve this.</p>
<h2>What happens if it drags on for years</h2>
<p>Companies face serious consequences for not filing.</p>
<p>Should companies fail to file for three years, all of their directors are disqualified under Section 164(2)(a) for a period of five years: they cannot be re-appointed as directors of that company, nor may they be appointed as directors of any other company. See <a href="/article/director-disqualified-section-164-2">what Section 164(2) blocks</a>.</p>
<p>Moreover, where a company has not conducted any business activity for two financial years and has not sought to become a ‘dormant’ company, the ROC may remove it from the register under Section 248. See <a href="/article/company-struck-off-restore-nclt">how to get a struck-off company restored</a>.</p>
<h2>How to catch up, in order</h2>
<p>Prepare and audit accounts for the furthest behind year(s), as AOC-4 can only be filed where audited accounts are available.</p>
<p>Hold (even if late) an AGM and approve the accounts. Take minutes of the meeting.</p>
<p>File AOC-4 within 30 days of this meeting and pay the late fee (calculated by the filing system).</p>
<p>Then file MGT-7 or MGT-7A. Again, the late fee will be calculated from the date on which the AGM should have been held.</p>
<p>Repeat this process for each year that you are late, starting with the furthest.</p>
<p>If you have been served with a show cause notice, keep copies of all form acknowledgement receipts and reply to the ROC’s adjudicating officer within the time period given in the notice, attaching relevant documentation to support your response.</p>
<p>From time-to-time the MCA runs special ‘amnesty’ programmes. The latest (CCFS-2026) lowered late fees to one-tenth of original amounts and closed on 15th September 2026. At present however, there is no active amnesty scheme and so you should not wait for one.</p>
<h2>Common mistakes</h2>
<p>Thinking that where no AGM has been held then no annual return is required. In fact, the 60 day period for filing MGT-7 starts from the date on which an AGM should have been held.</p>
<p>Responding to ROC notices providing reasons for late filings but without filing. To avoid the penalty (Section 454(3)) companies must correct their late filings.</p>
<p>Only filing for the latest year and not earlier years, allowing late fees to continue to be incurred for earlier years.</p>
<p>Thinking that small and inactive companies are not required to file. They are, unless they have formally become a <a href="/article/dormant-company-section-455">dormant company</a>.</p>
<p>For further information on the various documents which must be filed by companies each year, see our article on <a href="/article/annual-compliance-companies">annual compliance for companies</a>.</p>
<h2>Frequently asked questions</h2>
<p><strong>What is the late fee for filing AOC-4 late?</strong> A late fee of Rs 100 is payable for each day that AOC-4 is late (and similarly for MGT-7, separately), in addition to the standard filing fee. Again there is no limit.</p>
<p><strong>Is the late fee the same as the penalty?</strong> No. Whilst the late fee is payable when companies file their returns, the further penalty (of up to Rs 2 lakh for the company and Rs 50,000 for an officer, per form) is only imposed where the ROC instigates an adjudication process against a company.</p>
<p><strong>Can I avoid the penalty if I have already received a notice?</strong> Yes, for both AOC-4 and MGT-7. By filing either before, or within 30 days of, a notice from the ROC’s adjudicating officer, companies avoid having to pay the penalty and the proceedings are deemed to be concluded. Late fees still have to be paid.</p>
<p><strong>We never held the AGM. When was MGT-7 due?</strong> Within 60 days of the date on which an AGM should have been held. For example, for a company with a year-end of 31st March and AGM deadline of 30th September, the MGT-7 period began on that date.</p>
<p><strong>What happens after three years of not filing?</strong> All directors are disqualified under Section 164(2)(a) for five years and cannot be re-appointed as directors of that company or appointed as directors of any other company. Additionally, the company is at risk of being struck off.</p>
<p><strong>Is there an amnesty scheme open now?</strong> No. The last (CCFS-2026) closed on 15th September 2026.</p>
"""),

    ('Company Struck Off by the ROC? How to Get It Restored Under Section 252',
     'company-struck-off-restore-nclt',
     'corp',
     'Companies Act, 2013',
     '8 min read',
     'A company struck off under Section 248 can be restored by the NCLT. You get three years to appeal the ROC order, and up to 20 years if the company was really in business. What the Tribunal looks for, and what it usually asks you to file.',
     """<p><em>Banks may refuse to accept payments, or searches on the MCA website indicate that a company has been ‘Strike Off’, i.e. removed from the register. Often this results from a company failing to make required filings for a number of years. Fortunately, in many instances such companies can be restored.</em></p>
<p class="short-answer"><strong>Short answer</strong> An appeal may be made to the National Company Law Tribunal (NCLT) under Section 252, within three years, challenging the ROC’s decision to strike off. Where a company was engaged in business at the time of being struck off, an application may be made within 20 years. Following receipt of the NCLT order, the company must then submit it to the ROC within 30 days and its name is restored.</p>
<blockquote>A company does not automatically get restored, and it is not a form filed with the ROC. Rather, the NCLT makes an order after hearing the ROC. Benches have restored companies where they could confirm that the companies were in fact conducting business (and typically ordered them to file all overdue returns); but have rejected applications from companies which were not in fact carrying on any business. Further, directors’ and members’ liability continues as if the company had never been dissolved.</blockquote>
<h2>Why the ROC strikes a company off</h2>
<p>Section 248 gives several reasons why the Registrar of Companies (ROC) may remove a company’s name from the register. For smaller companies these include:</p>
<ul>
<li>that the company failed to commence business within one year of being incorporated;</li>
<li>that it has not conducted any business or operations for the last two financial years and did not apply for <a href="/article/dormant-company-section-455">dormant company</a> status; and</li>
<li>that subscribers failed to pay for shares as promised at incorporation, and no declaration to that effect was filed.</li>
</ul>
<p>Prior to taking any action, the ROC serves a notice (Form STK-1) on both the company and all directors at their addresses on record. They have 30 days from the date of the notice to respond. However, many notices are sent to obsolete addresses and are never seen, and it is often only later that company owners discover that their company has been struck off (for example when a bank rejects their cheques).</p>
<p>If no satisfactory response is received within 30 days, the ROC then removes the company’s name from the register and publishes this in the Official Gazette. From this publication, Section 248(5) provides that the company stands dissolved.</p>
<h2>What being struck off does and does not do</h2>
<p>A dissolved company cannot continue to operate as such. However, Section 248(7) provides that the liability of all directors, managers and officers who were responsible for managing the company, together with all members, continues and may be enforced as if the company had never been dissolved. Being struck off does not release those responsible.</p>
<h2>The two routes back</h2>
<p>There are two ways under Section 252 to restore a company, which may be used depending on both time and particular circumstances.</p>
<h3>Route one: appeal within three years</h3>
<p>Under Section 252(1), any person aggrieved by the ROC’s order may appeal to the NCLT within three years of that order. The Tribunal may restore the company if it determines that the ROC’s decision to strike it off was unjustified, i.e. that none of the reasons relied on by the ROC for doing so were true. Prior to making such a determination the Tribunal must hear the ROC and the company (and others concerned).</p>
<p>Furthermore, the ROC itself may apply to the NCLT within three years where it discovers that a company’s name was struck off by mistake, or on the basis of incorrect information provided by the company and/or its directors.</p>
<h3>Route two: application within 20 years</h3>
<p>Under Section 252(3), within 20 years of publication of the Gazette notice, either the company or any of its members, creditors or workmen may apply to restore it. The Tribunal then decides whether, at the time of being struck off, the company was carrying on business or in operation, or whether it is otherwise just to restore it.</p>
<p>This is the method by which most company owners seek to restore their companies. Companies which were actively trading, dealing with banks and submitting both GST and income tax returns (but failing to file with the ROC) have much stronger claims than those which were effectively not trading.</p>
<h2>What to collect before you apply</h2>
<p>The application is a legal filing before the Tribunal, so you will wish to engage a professional who appears before the NCLT. However, you can collect information to demonstrate that your company was in fact operating, including:</p>
<ul>
<li>bank statements showing business transactions;</li>
<li>GST and income tax returns of the company;</li>
<li>sales and purchase documentation plus contracts;</li>
<li>copies of both the STK-1 and Gazette notices (if received);</li>
<li>any available annual accounts (whether audited or not).</li>
</ul>
<h2>What the Tribunal usually asks in return</h2>
<p>Many NCLT orders restoring companies require them to file all overdue financial statements and annual returns (plus late fees) within a specified period. In some cases the company is also ordered to pay costs. Section 252(3) itself provides that the Tribunal may make any order it considers just to place all parties in the position they would have been in had the company not been struck off.</p>
<p>So most of the work (and the late fees) lies in those overdue filings after the order. For how those fees are worked out, please see <a href="/article/missed-aoc-4-mgt-7-deadline">missed AOC-4 and MGT-7 deadlines</a>.</p>
<h2>After the order: 30 days to file it</h2>
<p>Under Section 252(2), following receipt of the NCLT order, the company has 30 days in which to file a copy with the ROC. On receiving this, the ROC restores the company’s name on the register and issues a fresh certificate of incorporation.</p>
<p>If however you wish to voluntarily close a company (for example where it is no longer required), then please see our information on <a href="/article/striking-off-company-stk-2">closing a company through STK-2</a>.</p>
<p>Law Minded does not act for clients in court or before tribunals, so the NCLT application itself is for your advocate or professional. However, we can assist with the ROC work relating to the overdue returns which may be required following a restoration order.</p>
<h2>Common mistakes</h2>
<ul>
<li>Not responding to an STK-1 notice. The ROC requires just 30 days’ silence.</li>
<li>Not updating registered office and directors’ addresses, resulting in notices not being delivered.</li>
<li>Thinking that a company’s debts are extinguished when it is struck off. Under Section 248(7), directors’ and members’ liabilities survive.</li>
<li>Making an application without establishing that the company was in fact operating (as required for the 20-year route).</li>
<li>Receiving an order but not filing it with the ROC within 30 days.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Can a struck-off company be revived?</strong> Yes. The NCLT may restore a company’s name under Section 252, either on an appeal within 3 years of the ROC’s order, or on an application within 20 years where the company was in business at the time of being struck off.</p>
<p><strong>Who can apply for restoration?</strong> Either the company or any of its members, creditors or workmen (Section 252(3)), or any person aggrieved by the ROC’s order (Section 252(1)).</p>
<p><strong>Can the ROC restore the company on its own?</strong> No. However, if the ROC identifies that a company’s name was struck off by mistake (or on the basis of incorrect information provided by the company and/or its directors) then it may apply to the NCLT within 3 years. Restoration is still by means of an NCLT order.</p>
<p><strong>Do the directors' liabilities end when the company is struck off?</strong> No. Under Section 248(7), their and members’ liabilities continue as if the company had never been dissolved.</p>
<p><strong>How long do we have to file the NCLT order with the ROC?</strong> Within 30 days of the order (Section 252(2)). The ROC then restores the company’s name and issues a fresh certificate of incorporation.</p>
<p><strong>Will we have to file all the old returns?</strong> Almost certainly. Restoration orders frequently require companies to file all overdue financial statements and annual returns (plus late fees).</p>
"""),

    ('Director Disqualified Under Section 164(2)? What It Blocks, How Long It Lasts and What You Can Do',
     'director-disqualified-section-164-2',
     'corp',
     'Companies Act, 2013',
     '7 min read',
     'Section 164(2) disqualifies every director of a company that skips its financial statements or annual returns for three continuous years. It lasts five years, empties your seats on other boards, and has no form that lifts it. What it means and what you can still do.',
     """<p><em>You attempt to become a director of a friend’s company and are rejected. Your DIN appears ‘disqualified’ as a result of a company which you had co-founded (and which had ceased to file) many years ago. Section 164(2) attaches to directors wherever they go.</em></p>
<p class="short-answer"><strong>Short answer</strong> Where a company does not file its financial statements or annual returns for three continuous financial years, then every person who is or was its director may not be appointed as a director of any other company, and cannot be re-appointed as a director of that company, for a period of five years. Directors cease to hold office at all companies except the one which defaulted. There is no MCA form to override this.</p>
<blockquote>Disqualification under Section 164(2) is not overcome by payment or by submitting a KYC form. It lasts for five years from when the company failed to file. Directors (even those who had no involvement in the company’s accounts) are affected. However, you can take steps to ensure that the company does file going forward, and determine whether (or not) you were covered by the six month period during which newly-appointed directors are protected.</blockquote>
<h2>What triggers it</h2>
<p>A person who is, or has been, a director of a company which:</p>
<ul>
<li>has not filed financial statements or annual returns for any continuous period of three financial years; or</li>
<li>has failed to repay deposits or pay interest thereon, redeem debentures or pay interest thereon, or pay a declared dividend, and this continues for a period of one year or more,</li>
</ul>
<p>is prevented from being re-appointed as a director of that company and also from being appointed as a director of any other company for a period of five years from the date the company defaulted.</p>
<p>For smaller private companies it is the first situation which affects directors. Financial statements are filed in AOC-4 and annual returns in MGT-7/MGT-7A. Where these are not filed for three consecutive years then all directors of that company are affected.</p>
<h2>What it blocks</h2>
<p>As mentioned, you cannot be appointed as a director of any other company for five years. Nor can you be re-appointed at the company which defaulted.</p>
<p>Further, pursuant to the proviso to Section 167(1)(a) you cease to be a director of all companies except the one which defaulted. So, you are removed from the boards of well-functioning companies.</p>
<p>Interestingly, you remain as a director of the company which defaulted, as someone has to remain to put things right. You are not retained at other companies.</p>
<h2>The six-month grace for new directors</h2>
<p>Under the proviso to Section 164(2), those appointed as directors of companies which have already defaulted are protected from being disqualified for six months from their date of appointment. This allows them to address the company’s non-filing without immediately facing the consequences.</p>
<p>If you are asked to become a director to help revive a company’s compliance then check the company’s filing history and make use of this six month period.</p>
<h2>What you can do about it</h2>
<p>There is no form to remove a Section 164(2) disqualification; the law provides for a five year period which simply runs its course. However, you can:</p>
<p>Identify the company which has defaulted. If you were on more than one company’s board then check the filing status of each on the MCA website. Remember that only that particular company and those particular years will cause your disqualification.</p>
<p>Update that company’s filings. Submitting late AOC-4 and MGT-7 forms prevents the company continuing to default and allows problems to be addressed. Late fees are Rs 100 per form per day (see <a href="/article/missed-aoc-4-mgt-7-deadline">missed AOC-4 and MGT-7 deadlines</a>).</p>
<p>Determine whether the company has been struck off. Many companies which stop filing are later struck off under Section 248. If so, then see <a href="/article/company-struck-off-restore-nclt">restoring a struck-off company</a>.</p>
<p>Seek professional advice. Some directors have challenged their disqualifications in the High Court. Again, this will depend upon your particular circumstances and is legal work.</p>
<h2>Disqualified is not the same as deactivated</h2>
<p>A DIN marked ‘Deactivated’ indicates that a KYC was not submitted and can be reactivated the same day by submitting one form and paying Rs 5,000. However, a Section 164(2) disqualification arises where a company has defaulted for three years, and there is no fee to overcome it. If you are uncertain which type of problem you have then look at the precise description of your DIN status on the MCA site. For further information, see <a href="/article/din-deactivated-how-to-reactivate">how to reactivate a deactivated DIN</a>.</p>
<h2>Common mistakes</h2>
<ul>
<li>Walking away from a company (without formally resigning) and not ensuring that the company continues to file. Your name remains on that company’s board and you thereby inherit its non-filing.</li>
<li>Believing that a company which is not actively working (dormant in fact) does not have to file anything. Unless it has formally become a <a href="/article/dormant-company-section-455">dormant company</a>, it still needs to file annual returns.</li>
<li>Becoming a director of a company which has defaulted and not using the six month period to correct that company’s non-filing.</li>
<li>Paying a KYC fee to overcome a Section 164(2) disqualification.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>How long does disqualification under Section 164(2) last?</strong> For five years from the date that the company failed to file (or pay), whichever applies.</p>
<p><strong>Does it apply to directors who were not responsible for the filings?</strong> Yes. All persons who are or have been directors of the company which defaulted are affected; no distinction is made between directors according to their involvement with filing.</p>
<p><strong>Do I lose my directorship in other companies?</strong> Yes. Apart from the company which defaulted, your directorships at all other companies become vacant (under the proviso to Section 167(1)(a)).</p>
<p><strong>I joined the company recently. Am I disqualified too?</strong> For the first six months following your appointment you are not (under the proviso to Section 164(2)). After this period, if the company continues to default then you are disqualified.</p>
<p><strong>Can I pay a fee to remove the disqualification?</strong> No. There is no form or payment which does so. However, by submitting late filings for the company, you prevent its continuing to default. The five year period is set by the Act.</p>
<p><strong>Is this the same as a deactivated DIN?</strong> No. Deactivation relates to not submitting a DIR-3 KYC and can be reversed by submitting a form and paying Rs 5,000. Disqualification relates to the company’s defaults.</p>
"""),

    ("How to Remove a Director Who Won't Resign: Section 169, Special Notice and the 14-Day Rule",
     'remove-director-section-169',
     'corp',
     'Companies Act, 2013',
     '8 min read',
     "Shareholders can remove a director by ordinary resolution under Section 169. It needs special notice at least 14 days before the meeting, the director's right to be heard, and DIR-12 within 30 days. The full sequence, step by step.",
     """<p><em>One co-founder refuses to attend and/or a director is opposing all decisions, and requests for that director to resign have failed. The board cannot remove directors but shareholders can, and there is a specific process to do so (set out in Section 169).</em></p>
<p class="short-answer"><strong>Short answer</strong> Shareholders may remove a director using an ordinary resolution at a general meeting under Section 169. Members with 1% or more of voting power (or shares on which Rs 5 lakh or more has been paid up) give special notice to the company at least 14 days prior to the meeting. The director has to be sent a copy and has the right to be heard. Form DIR-12 has to be filed within 30 days.</p>
<blockquote>Shareholders, and never the board, can remove directors. In order to pass a resolution to remove a director, a simple majority of votes cast at a general meeting will suffice. However, if any of the specified procedures (special notice, a copy to the director, the director’s right to speak and to circulate a written reply) are not followed then the removal may be challenged. Further, directors appointed by the Tribunal cannot be removed in this manner.</blockquote>
<h2>Who can be removed, and who decides</h2>
<p>Section 169(1) provides that a company may remove a director (before the expiry of their period of office) by ordinary resolution. An ordinary resolution is one where more votes are cast in favour than against. Prior to voting, the director is entitled to a reasonable opportunity of being heard.</p>
<p>There are two further exclusions:</p>
<ul>
<li>Directors appointed by the Tribunal (under Section 242) cannot be removed under Section 169.</li>
<li>Independent directors who are re-appointed for a second term can only be removed by a special resolution requiring three times as many votes in favour as against.</li>
</ul>
<p>Again, the board has no authority to remove directors; this is a shareholders’ function exercised at general meetings.</p>
<h2>Step 1: the special notice</h2>
<p>Section 169(2) specifies that both resolutions to remove a director and to appoint another in his or her place at the same meeting require special notice.</p>
<p>Under Section 115 and Rule 23 of the Companies (Management and Administration) Rules, 2014, special notice is given by members who have 1% or more of the company’s total voting power (or shares on which at least Rs 5 lakh has been paid up). It must reach the company not earlier than three months and at least 14 days before the meeting; neither the day the notice is given nor the meeting day counts towards this period.</p>
<p>The company then gives its members notice of the proposed resolution at least seven days before the meeting.</p>
<h2>Step 2: get the meeting called</h2>
<p>If the AGM is some way off then an Extraordinary General Meeting (EGM) is typically used to effect removal. The board calls such meetings.</p>
<p>However, if the board refuses to call a meeting (for example where the director concerned is obstructing it), then Section 100 permits members with at least one-tenth of the paid-up voting share capital to requisition one. The board then has to call it. For further information, including required notice periods and quorums, see our guide to <a href="/article/conducting-agm-egm-companies-act">conducting an AGM or EGM</a>.</p>
<h2>Step 3: the director's right to reply</h2>
<p>Sections 169(3) and (4) provide:</p>
<ul>
<li>On receipt of special notice, the company must send a copy to the director.</li>
<li>Whether or not they own shares, directors have the right to be heard on the proposed resolution at the meeting.</li>
<li>They may also submit a written representation requesting that it be sent to members. If time allows, the company must mention it in its notice of meeting and send copies to all members. If it is not sent in time, the director may request that it be read out at the meeting.</li>
</ul>
<p>These procedures are the ones most often used later to contest a director’s removal. Therefore, strictly follow them and retain evidence that each has been complied with.</p>
<h2>Step 4: vote, and fill the seat if you want to</h2>
<p>At a general meeting members may vote to remove a director. Section 169(5) provides that a new director may also be appointed at the same time (provided that special notice of that appointment was also given). The newly-appointed director continues to serve only until the original director’s period of office would have expired.</p>
<p>If a new director is not appointed at that meeting then the vacancy may subsequently be filled as a ‘casual’ vacancy.</p>
<p>Private companies must have a minimum of two directors (Section 149(1)). Should only one remain following removal then that director’s authority is restricted until another is appointed; see <a href="/article/private-company-only-one-director">when only one director is left</a>.</p>
<h2>Step 5: file DIR-12 within 30 days</h2>
<p>Under Rule 18 of the Companies (Appointment and Qualification of Directors) Rules, 2014, Form DIR-12 must be filed with the Registrar of Companies within 30 days of the change. If a new director was appointed, that appointment is reported in the same form. For further information on the form itself, see our <a href="/article/dir-12-appointment-resignation-directors">DIR-12 guide</a>.</p>
<p>Also amend the company’s register of directors and bank authorisations (and any other authorisations held by the director being removed).</p>
<h2>Common mistakes</h2>
<ul>
<li>Trying to use a board resolution to remove a director; the board does not have this power.</li>
<li>Giving special notice 10 days before a meeting; it should be at least 14 clear days.</li>
<li>Failing to send the director a copy of the notice and/or refusing to circulate the director’s written representation.</li>
<li>Overlooking that special notice is also required for appointing a new director at the same meeting.</li>
<li>Failing to alter the company’s bank authorisation, so that the removed director can continue to sign cheques.</li>
<li>Not filing DIR-12 within 30 days of the meeting.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Can the board of directors remove a director?</strong> No. Only shareholders may remove directors, using an ordinary resolution at a general meeting (Section 169).</p>
<p><strong>How much notice is needed to remove a director?</strong> Members give special notice to the company at least 14 days and no earlier than 3 months before the meeting. The company then gives members notice of the resolution at least 7 days before.</p>
<p><strong>Who can give special notice?</strong> Members with 1% or more of the company’s total voting power, or shares on which Rs 5 lakh or more has been paid up.</p>
<p><strong>Does the director get to defend themselves?</strong> Yes. They must be sent a copy of the notice and may present their case at the meeting. They may also send in a written representation which may be sent to members (or read out at the meeting if time does not permit).</p>
<p><strong>Which form is filed after removing a director?</strong> Form DIR-12 is filed with the ROC within 30 days of the change, under Rule 18 of the Appointment and Qualification of Directors Rules. If a new director is appointed, that is reported in the same form.</p>
<p><strong>Can a director appointed by the NCLT be removed this way?</strong> No. Section 169(1) excludes those appointed by the Tribunal (under Section 242).</p>
"""),

    ('A Director Has Died: What the Company Must Do, File and Decide in the First 30 Days',
     'director-died-what-company-must-do',
     'corp',
     'Companies Act, 2013',
     '7 min read',
     "When a director dies, the company files DIR-12 within 30 days, checks it still has the minimum two directors, fills the seat, and fixes bank mandates. The deceased director's shares pass to the nominee or heirs separately. A calm checklist for a hard week.",
     """<p><em>In some companies directors also perform a range of functions, for example signing cheques and filing GST and MCA information. When a director dies, both his/her family and company are affected. Below is a summary of steps which need to be undertaken by a company.</em></p>
<p class="short-answer"><strong>Short answer</strong> When a director dies his or her position becomes vacant. Within 30 days the company files Form DIR-12 with the Registrar of Companies (ROC). If as a result there are fewer than two directors for a private company then only that remaining director may act to appoint further directors or to call a general meeting. Shares of the deceased pass to either a nominated person or to the deceased’s legal heirs.</p>
<blockquote>The director’s position becomes vacant at once and has to be reported to the ROC within 30 days. The deceased’s shares, however, do not get cancelled and are not returned to the company; they pass to either a nominated person or to the deceased’s legal heirs. Provided these two matters are kept separate then most issues can be avoided.</blockquote>
<h2>First: what the company must report</h2>
<p>Under Rule 18 of the Companies (Appointment and Qualification of Directors) Rules, 2014, Form DIR-12 must be filed with the ROC within 30 days of changes among the directors. A director’s death is such a change. A copy of the death certificate should be retained to support the reason for the director’s office becoming vacant.</p>
<p>Form DIR-12 is to be digitally signed by another director or company secretary. From the date of death onwards the late director’s digital signature must not be used for any purpose.</p>
<p>The same change is made to the company’s register of directors and should also be recorded at the next board meeting.</p>
<h2>Second: does the company still have enough directors?</h2>
<p>Under Section 149(1), private and public companies are required to have a minimum of two and three directors respectively. One Person Companies require only one director. Many small private companies have just two directors. Following the death of one such director, the company will have fewer than the required number.</p>
<p>Whilst there is a vacancy, existing directors may continue to carry out functions. However, under Section 174(2), where the number of directors is fewer than the quorum (one-third of the board or two directors, whichever is higher) they may only act to appoint further directors to restore the quorum (or to call a general meeting), and for no other purpose. Again, where only one director remains, this will always be below the quorum.</p>
<p>Usually the first step taken by the remaining director is to appoint a new director. For further detail see <a href="/article/private-company-only-one-director">only one director left in a private company</a>.</p>
<h2>Third: filling the seat</h2>
<p>Depending on a company’s articles of association there are various ways to appoint a new director:</p>
<ul>
<li>Casual vacancy: under Section 161(4), if the deceased was appointed by shareholders at a general meeting then the board may appoint someone to fill the gap. Shareholders then approve this at their next general meeting. The newly appointed director holds office for the rest of the originally appointed term.</li>
<li>Additional director: under Section 161(1), provided that the company’s articles allow, the board may also appoint an additional director to hold office until the next Annual General Meeting (AGM).</li>
<li>Shareholders: directors may also be appointed by shareholders at a general meeting.</li>
</ul>
<p>All newly appointed directors must have a DIN and provide written consent to act. As previously mentioned, both the cessation of the late director and the appointment of a new director must be reported to the ROC using Form DIR-12, again within 30 days. Often both can be reported on the same form.</p>
<h2>Fourth: the shares</h2>
<p>As mentioned above, the deceased’s shares are not cancelled and do not return to the company. Instead, under Section 72, each security holder may nominate a person in whom his or her securities will vest on death; where no person is nominated, the shares pass to the legal heirs. Generally, legal heirs will require a succession certificate or probated will (or other documents accepted under the company’s articles) to establish entitlement to the shares.</p>
<p>Until the shares have been transmitted, legal heirs are not recognised as company members. This may be relevant where remaining shareholders want to hold a general meeting soon following the death of a director.</p>
<h2>Fifth: the practical list</h2>
<ul>
<li>Notify banks and pass a board resolution to update the list of authorised signatories. Also cancel any pre-existing instructions given by the late director.</li>
<li>Update authorised signatories on all relevant sites (for example, for GST, income tax and EPFO etc.)</li>
<li>Stop using the late director’s digital signature (DSC) on all sites.</li>
<li>Review all loans, leases and guarantees which mention the late director personally, as they may need to be dealt with by the deceased’s estate.</li>
</ul>
<h2>Common mistakes</h2>
<ul>
<li>Continuing to use the late director’s digital signature to sign documents to ‘keep things moving’.</li>
<li>Not filing Form DIR-12 within 30 days.</li>
<li>Assuming that a single remaining director can continue to control the board. As explained above, Section 174(2) does not permit this where the board does not have a quorum.</li>
<li>Confusing the director’s position with his or her shares.</li>
<li>Failing to update bank authorisations, so that payments stop since no-one on the authorised list can sign on behalf of the company.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Which form is filed when a director dies?</strong> Form DIR-12 must be filed within 30 days of the date of death (Rule 18 of the Companies (Appointment and Qualification of Directors) Rules, 2014). Keep a copy of the death certificate to establish why the director’s office became vacant.</p>
<p><strong>Who signs DIR-12 if the director who died was the main signatory?</strong> Another director or company secretary (using their own digital signature), never the late director’s digital signature.</p>
<p><strong>Can one surviving director run the company?</strong> Only to a limited extent. Under Section 174(2), where the board does not have a quorum then the remaining director may only act to appoint further directors (to restore the quorum) or to call a general meeting.</p>
<p><strong>What happens to the deceased director's shares?</strong> They pass to either a nominated person (pursuant to Section 72) or to the deceased’s legal heirs. They do not go to the company.</p>
<p><strong>Do we have to appoint a new director?</strong> Yes, if the company has fallen below the minimum number of directors (two for private companies) as specified in Section 149(1). Both the death of a director and any new director appointments should be reported to the ROC using Form DIR-12 within 30 days.</p>
"""),

    ('Only One Director Left in Your Private Company? What You Can Do Until You Appoint Another',
     'private-company-only-one-director',
     'corp',
     'Companies Act, 2013',
     '7 min read',
     'A private company needs at least two directors under Section 149(1). If a resignation leaves one, Section 174(2) lets that director act only to appoint more directors or call a general meeting. How to bring in the second director, and the filings.',
     """<p><em>If your co-director has left and there is just one director remaining, can you continue to sign cheques and hold board meetings, and approve accounts? Basically you can only properly address one issue, namely to correct the board situation. All other matters should be postponed until then.</em></p>
<p class="short-answer"><strong>Short answer</strong> A private company must have a minimum of two directors (Section 149(1)). With just one director the board does not satisfy the quorum requirement, and under Section 174(2) the remaining director can only take action to appoint further directors (to achieve a quorate board) or to convene a general meeting. Appoint a further director and then submit Form DIR-12 to report both the director’s resignation and the new appointment, within 30 days.</p>
<blockquote>Although not illegal, a company with just one director is impaired. The remaining director can still appoint another or call a meeting of shareholders. However, they cannot properly conduct board business since a single-member board cannot meet. Therefore, correct the board situation first and then address other pending issues.</blockquote>
<h2>Why one is not enough</h2>
<p>Section 149(1) requires a minimum of three directors for a public company, two for a private company and one for a One Person Company, so a private company with one director falls short of the required minimum. Further, Section 174(1) provides that a board quorum is one-third of the total strength or two directors, whichever is greater. Consequently, a private company cannot hold a properly constituted board meeting where there is just one director. And anything requiring board approval (for example, approving accounts and opening bank accounts) cannot proceed.</p>
<h2>What the remaining director can do</h2>
<p>To overcome this, Section 174(2) provides that directors may continue to act despite any board vacancies. However, whilst the board does not meet the quorum requirement, they may only take action to:</p>
<ul>
<li>increase the number of directors to meet the quorum; or</li>
<li>call a general meeting of the company.</li>
</ul>
<p>Nothing else may be done. So the remaining director needs to either appoint a further director (or call shareholders to do so) to correct the board situation.</p>
<h2>How the second director gets appointed</h2>
<p>Depending on your company’s articles of association, different procedures may apply.</p>
<p>Where the articles permit the board to appoint additional directors, then Section 161(1) permits this. Again, Section 174(2) enables the remaining director to take action to reconstitute the board. The additional director will serve until the next Annual General Meeting (AGM), at which point shareholders can confirm them.</p>
<p>Where the resigning director was appointed by shareholders, the board may appoint someone to fill that casual vacancy (subject to shareholder approval at the next general meeting) under Section 161(4).</p>
<p>Alternatively, the remaining director calls a general meeting (permitted under Section 174(2)) and shareholders then appoint a new director by passing a resolution.</p>
<p>In all cases a new director needs a DIN (or applies for one as part of the appointment), provides written consent to act and confirms that they are not disqualified.</p>
<h2>The filings</h2>
<p>Under Rule 18 of the Companies (Appointment and Qualification of Directors) Rules, 2014, Form DIR-12 has to be submitted to the Registrar of Companies (ROC) within 30 days of the changes (resignation and new appointment). Where these occur around the same time, they can generally be reported on a single form.</p>
<p>Under Section 168(1), on receipt of a director’s letter of resignation, the board notes it and the company notifies the ROC. The director’s resignation comes into effect on the date the company receives the letter (or a later date specified by the director, whichever is later). The resigning director may also submit a copy of their letter (with reasons) to the ROC within 30 days using Form DIR-11. For further information on the form itself, see our <a href="/article/dir-12-appointment-resignation-directors">DIR-12 guide</a>.</p>
<h2>Do not forget the resident director</h2>
<p>Every company must have at least one ‘resident’ director, i.e. someone who stays in India for at least 182 days during the financial year (Section 149(3)). So if the exiting director was the only such person then the new director should also satisfy this requirement.</p>
<h2>What if every director has gone?</h2>
<p>Under Section 168(3), where all directors of a company resign or vacate office under Section 167, the promoter (or, in the promoter’s absence, the Central Government) appoints the necessary number of directors. These directors serve until directors are appointed by shareholders at a general meeting.</p>
<h2>Common mistakes</h2>
<ul>
<li>Continuing to operate as usual and passing ‘board’ resolutions when no proper board meeting could have taken place.</li>
<li>Allowing a director’s resignation to go unreported, so that the ROC continues to show two directors for many months.</li>
<li>Appointing a disqualified director (or one with a deactivated DIN); always check before making such appointments (see <a href="/article/din-deactivated-how-to-reactivate">reactivating a deactivated DIN</a>).</li>
<li>Losing a company’s only resident director and failing to replace them.</li>
<li>Failing to submit Form DIR-12 within 30 days of a director’s resignation and/or new appointment.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Can a private limited company have only one director?</strong> No. A minimum of two directors is required for a private company (Section 149(1)). Only a One Person Company may have one director.</p>
<p><strong>Can one director appoint another director?</strong> Yes. Under Section 174(2), the remaining director may take action to increase the number of directors to the quorum, for example by appointing an additional director where the articles permit this.</p>
<p><strong>Can the single director approve the accounts or sign contracts?</strong> Board action should be deferred. With just one director the board does not satisfy the quorum requirement, and under Section 174(2) the remaining director may only appoint further directors or call a general meeting.</p>
<p><strong>When does a director's resignation take effect?</strong> On the day that the company receives the letter of resignation (or on a later date stated in the letter, whichever is later), under Section 168(2).</p>
<p><strong>Which form reports the change?</strong> Form DIR-12 is used to report both the director’s resignation and the new appointment, within 30 days.</p>
"""),

    ('Company Name Rejected by the ROC? The Common Reasons and How to Get It Approved',
     'company-name-rejected-run-spice',
     'corp',
     'Companies Act, 2013',
     '7 min read',
     'Most company names are rejected for being too close to an existing name or a registered trademark. Here are the grounds MCA uses, the 15-day resubmission window, the Rs 1,000 RUN fee, and how to pick a name that gets through.',
     """<p><em>After selecting and perhaps registering a domain name and designing a company logo, you may receive notification that your chosen name(s) have been rejected by the Registrar of Companies (ROC). Fortunately, once you understand what checks are made by the Central Registration Centre, name rejections can generally be avoided.</em></p>
<p class="short-answer"><strong>Short answer</strong> Names are generally rejected either because they are too similar to an existing company/LLP name, correspond to a registered trademark or contain words which need approval. You can re-submit your application to correct these issues within 15 days. Alternatively, you may re-apply with a different (more original) name. A RUN application costs Rs 1,000 and allows two names to be submitted.</p>
<blockquote>Altering a name from singular to plural and/or reversing the order of words (as well as translating it into Hindi, or adding the name of a city) does not create a new name in the eyes of the ROC. However, a sufficiently original name, which has been checked against both the company register and the trademark register, will almost certainly be accepted.</blockquote>
<h2>How names are applied for</h2>
<p>A new company may apply for name approval via either SPICe+ Part A (to reserve a name as the first step of the company setting-up process) or via RUN (Reserve Unique Name), a separate web form. Both methods are recognised under Rule 9 of the Companies (Incorporation) Rules, 2014. The MCA’s RUN instruction kit specifies that the fee for RUN is Rs 1,000 and that two names may be submitted, i.e. a first proposed name and an optional second one.</p>
<h2>The grounds the ROC uses</h2>
<p>Section 4(2) of the Companies Act prohibits the use of names that are either identical to or too nearly resemble those of existing companies, and also ‘undesirable’ names. Further details are given in Rules 8 and 8A of the Incorporation Rules. In its advisory to stakeholders issued in April 2026, the MCA identified a range of reasons for which names may be rejected. Most problematic are:</p>
<h3>Too close to an existing name (Rule 8)</h3>
<p>A name is deemed too similar to an existing name if it is merely:</p>
<ul>
<li>the singular/plural version;</li>
<li>a different tense;</li>
<li>the same words in a different order;</li>
<li>an exact translation (either into Hindi or English); or</li>
<li>an existing name with a place name appended, where the original name did not include one.</li>
</ul>
<p>Also rejected are names which sound similar to other names, for example ‘Met Technologies’ and ‘Meet Technologies’ (this example is given in the advisory).</p>
<h3>Undesirable names (Rule 8A)</h3>
<ul>
<li>Names identical to registered trade marks. Only registered word marks are relevant here (not logos), and a no-objection from the trade mark owner is required to use such names.</li>
<li>Names containing terms relating to other types of entity, including Co-operative, Sahakari, Trust, LLP, Partnership, Society, Proprietor, HUF, Firm and overseas terms such as Inc., PLC, GmbH and Pte.</li>
<li>Names of companies struck off within the last 20 years, or dissolved as a result of liquidation within the last two.</li>
<li>The word ‘State’ (apart from government companies).</li>
<li>Names of foreign countries or cities (unless you can demonstrate business links with them).</li>
<li>Names which are offensive to any section of the people.</li>
</ul>
<h3>Words that need someone else's approval</h3>
<p>Under Section 4(3), names implying a connection with, or the patronage of, the Central or any State Government cannot be used unless approved. Further, the advisory requires an in-principle approval or no-objection from the appropriate regulator for names incorporating words such as Bank and Insurance. Similarly, a no-objection from the relevant professional body is required for names containing words such as Chartered Accountants, Company Secretaries, Cost Accountants and Advocates.</p>
<h2>If your name is sent back for resubmission</h2>
<p>As noted earlier, Rule 9 allows you to re-submit the form within 15 days to address any defects highlighted by the ROC. The ROC’s remark should be read carefully, as usually it will identify the other company or trade mark with which there is a conflict. If the problem is a missing document (for example, a no-objection from the trade mark owner and/or a board resolution from an associated company), you can attach it and re-submit. If the name itself is the problem, then usually the most efficient option is to submit a fresh application with an alternative name.</p>
<h2>How long an approved name stays reserved</h2>
<p>Under Section 4(5), approved names for new companies are reserved for 20 days from the date of approval. For an existing company changing its name, the period is 60 days. Under Rule 9A, a new company’s reservation may be extended: to 40 days (for a fee of Rs 1,000) paid before the initial 20 day period expires; or to 60 days (for Rs 2,000) paid before the 40 days expire. Alternatively, an extension to 60 days may be obtained within the first 20 days for a fee of Rs 3,000.</p>
<p>If incorporation documents are not ready, extending the period is less costly than losing the name and having to re-apply.</p>
<h2>How to pick a name that gets through</h2>
<ol>
<li>Check for your key word(s) on the MCA company and LLP master data.</li>
<li>Then check for the same word(s) on the trade mark register, in the classes corresponding to your business.</li>
<li>Develop a distinctive name (a coined word, or a combination of words) not currently used by anyone else.</li>
<li>Ensure that any words relating to your business (for example ‘Finance’ or ‘Infra’) correspond with the objects to be included in your company’s memorandum.</li>
<li>Submit two names. A sensible second name enables you to avoid a full further round if the first is rejected.</li>
</ol>
<p>For further information on the process of setting up a company after the name, see our <a href="/article/company-registration">step-by-step company registration guide</a>.</p>
<h2>Common mistakes</h2>
<ul>
<li>Assuming that ‘Sharma Traders’ and ‘Sharma Trader’ are different names; singular and plural are regarded as the same.</li>
<li>Opting for a name which is a registered trade mark of a well-known brand.</li>
<li>Appending ‘India’ or a city to an existing company name and hoping that this will enable your name to be accepted.</li>
<li>Allowing the 20 day period for reserving an approved name to expire whilst gathering documents.</li>
<li>Using words such as Bank, Insurance and Stock Exchange without first obtaining approval from the relevant regulator.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Why was my company name rejected?</strong> Most commonly because it was too similar to an existing company or LLP name, matched a registered trade mark or used a word which needs approval. Often the ROC’s remark will specify which conflicting entry caused the rejection.</p>
<p><strong>How many names can I propose in RUN?</strong> Two, i.e. a first proposed name and an optional second one.</p>
<p><strong>What is the fee for RUN?</strong> Rs 1,000 (as specified in the MCA’s RUN instruction kit).</p>
<p><strong>How long is an approved company name reserved?</strong> For 20 days from the date of approval for new companies under Section 4(5), extendable under Rule 9A (at an additional cost) to 40 or 60 days. For an existing company changing its name, 60 days.</p>
<p><strong>Can I resubmit a rejected name application?</strong> Yes, Rule 9 allows re-submission within 15 days to rectify defects. If the name itself is the problem, however, you should re-apply with a different name.</p>
<p><strong>Can I use a word that is someone's trademark?</strong> Not if the name is identical to a registered word mark, unless the trade mark owner gives a no-objection.</p>
"""),

    ('Got a Notice From the ROC? Which Kind It Is and How to Reply Before a Penalty Is Imposed',
     'roc-notice-how-to-reply',
     'corp',
     'Companies Act, 2013',
     '8 min read',
     'Most ROC notices to small companies are adjudication notices for late filings or STK-1 strike-off notices. You usually get 15 to 30 days, or 30 days, to reply. For late AOC-4 or MGT-7, filing within 30 days of the notice means no penalty.',
     """<p><em>You may receive notices from the Registrar of Companies (ROC) with section numbers and a time limit by which you must reply. People often wait for their accountants to help them before taking action. However, many ROC notices impose short time limits, and whether or not you respond (and what you say) will determine whether you have to pay a penalty.</em></p>
<p class="short-answer"><strong>Short answer</strong> The two notices most often received are an adjudication show cause notice (section 454), which allows between 15 and 30 days to reply, and a strike-off notice (form STK-1), which allows 30 days. If a late AOC-4 or MGT-7 is involved then submitting these forms within 30 days of the notice avoids having to pay a penalty.</p>
<blockquote>Generally, replies explaining delays do not prove particularly helpful. However, where late annual filings are concerned, the law provides that if you remedy a non-filing within 30 days of the notice then no penalty is payable. For strike-off notices, demonstrating (by producing appropriate documentation) that your company is still trading can avoid the company being struck off. You should check which section relates to your notice to establish which case applies.</blockquote>
<h2>Step one: identify the notice</h2>
<p>Three types of notice most commonly apply to small companies.</p>
<h3>An adjudication show-cause notice (Section 454)</h3>
<p>This relates to a company’s non-filing (or late filing) and potential penalty. The relevant officer is known as the ‘adjudicating officer’. By Rule 3 of the Companies (Adjudication of Penalties) Rules, 2014, the notice sets out the nature of the breach and the applicable penalty (and maximum amount) and allows you between 15 and 30 days from service of the notice to make a reply.</p>
<h3>A strike-off notice (Section 248, Form STK-1)</h3>
<p>This signifies that the ROC intends to remove a company’s name from the register, usually because it has not carried on business for two years or has never started business. Under section 248(1) and Rule 3 of the strike-off rules, both the company and directors have 30 days from the date of the notice within which to make and submit any representations and relevant supporting documents.</p>
<h3>A request for information (Section 206)</h3>
<p>Under section 206(1), the ROC may send a request to a company for information, an explanation and/or documents (often following examination of a company document) and allows a reasonable period within which to reply.</p>
<h2>Replying to an adjudication notice</h2>
<p>As noted above, where companies do not file annual returns (s.92(4)) or financial statements (s.137) but then file them either prior to, or within 30 days of, the adjudication notice, then no penalty is payable and the proceedings are deemed to be concluded (proviso to s.454(3)).</p>
<p>So the order of work is:</p>
<ol>
<li>File any outstanding forms within 30 days of the notice and pay any late filing fee due via the portal (see <a href="/article/missed-aoc-4-mgt-7-deadline">how the late fee is worked out</a>).</li>
<li>Within the time specified in the notice, also supply a reply (including confirmation of filing, i.e. the SRN and challan) to show that you have done so.</li>
<li>Provide factual information regarding when and what was filed.</li>
</ol>
<p>Replies must be made in electronic form within the specified time (Rule 3(4)). The adjudicating officer may extend this period by a further 15 days (for reasons recorded in writing) if necessary. Request such an extension prior to the initial time period expiring if you need more time.</p>
<p>Apart from breaches under sections 92 and 137, there is no automatic 30 day relief. You should therefore provide information to show that you have remedied the breach and, where appropriate, attend any hearing to be held. As stated in section 454(4) the adjudicating officer must allow a ‘reasonable opportunity of being heard’ before deciding to impose a penalty.</p>
<h2>If a penalty order is passed</h2>
<ul>
<li>Appeal: you may appeal against a penalty order to the Regional Director within 60 days of receiving it (s.454(5) and (6)).</li>
<li>Non-payment: under s.454(8), if a penalty is not paid within 90 days then the company is liable to a fine of between Rs 25,000 and Rs 5 lakh. The officer in default may also be sentenced to up to 6 months’ imprisonment, or fined between Rs 25,000 and Rs 1 lakh (or both).</li>
</ul>
<p>As mentioned, 90 days is a firm deadline. Non-payment transforms a company’s issue from a civil default into a criminal matter.</p>
<h2>Replying to an STK-1 strike-off notice</h2>
<p>If your company is trading and you wish to continue to have its name on the register then within 30 days you should provide evidence that you continue to trade, such as recent bank statements, GST returns and invoices, plus a brief statement to that effect. Companies which continue to trade but do not file are specifically targeted by such notices. Therefore, bring any outstanding filings up to date as soon as possible.</p>
<p>Should you not respond within 30 days then the ROC may remove your company’s name from the register and publish this in the Gazette. To restore your company you would need to obtain an order from the NCLT (see <a href="/article/company-struck-off-restore-nclt">restoring a struck-off company</a>).</p>
<h2>Why notices go unseen</h2>
<p>Many notices are sent to both a company’s registered office and directors’ addresses. If a company changes its address and/or a director does not update their address then notices may not be received. Always maintain accurate details of your registered office (see <a href="/article/change-of-registered-office-section-12">changing a registered office</a>) and ensure that all directors update their details on DIR-3 KYC Web.</p>
<h2>Common mistakes</h2>
<ul>
<li>Preparing a reply without first filing any overdue documents. As noted earlier, to benefit from the 30 day period (proviso to s.454(3)), the breach must be remedied.</li>
<li>Letting the time period lapse and later asking for further time.</li>
<li>Ignoring an STK-1 notice on the grounds that ‘the company is clearly still trading’; the ROC has no information about a company other than what is filed.</li>
<li>Not paying a penalty within 90 days.</li>
<li>Not updating registered office details and consequently not receiving further notices.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>How many days do I get to reply to an ROC show-cause notice?</strong> Under Rule 3 of the Adjudication Rules, at least 15 and no more than 30 days from when the notice is served. The adjudicating officer may extend this by a further 15 days (for reasons recorded in writing).</p>
<p><strong>Can I avoid the penalty for a late annual return?</strong> Yes, if you file it before, or within 30 days of, the adjudication notice then no penalty is payable (proviso to s.454(3)). However, you will still have to pay a late fee.</p>
<p><strong>How long do I have to reply to an STK-1 notice?</strong> 30 days from the date of the notice. Both s.248(1) and Rule 3 of the strike-off rules specify this.</p>
<p><strong>Can I appeal an ROC penalty order?</strong> Yes, to the Regional Director within 60 days of receiving such an order (s.454(5) and (6)).</p>
<p><strong>What if the penalty is not paid?</strong> If you do not pay within 90 days then, under s.454(8), the company is liable to a fine of between Rs 25,000 and Rs 5 lakh and the officer in default may be imprisoned for up to 6 months, or fined between Rs 25,000 and Rs 1 lakh (or both).</p>
"""),

    ('Co-Founder Leaving Your Company? Shares, Director Exit and Every Filing, in Order',
     'co-founder-leaving-company-shares-director',
     'corp',
     'Companies Act, 2013',
     '8 min read',
     'When a co-founder leaves a private company, two things must happen: their shares move to someone else, and they step down as director. DIR-12 is due within 30 days of the resignation, and most private companies that are not small companies must now transfer shares in demat form.',
     """<p><em>Co-founders may leave a business, and neither may necessarily be at fault. One may take up different work and another may move abroad. A third may simply get fed up. At some point suitable documents need to be prepared. Failure to prepare these in the correct sequence may result in a co-founder continuing to be recognised as a director (and/or holding shares which were never meant for them).</em></p>
<p class="short-answer"><strong>Short answer</strong> Two matters must be dealt with: the shares and the directorship. A co-founder provides written notice of their resignation, which is noted by the board. Then within 30 days the company makes a filing (DIR-12) with the Registrar of Companies (ROC). Shares are then transferred to a new owner (either in demat form, for private companies other than small companies, or otherwise by a duly stamped instrument of transfer). Appropriate changes are then made to both the company registers and bank records.</p>
<blockquote>Resigning and selling shares are separate legal acts, and doing one does not achieve the other. A co-founder may resign (as director) and still hold shares. Alternatively, a co-founder may sell their shares and continue to act as a director until they resign. Both of these actions should be formally completed, in writing, before executing any additional documents.</blockquote>
<h2>Before anything: read the paperwork you already have</h2>
<p>Both a shareholders’ agreement (if there is one) and a company’s articles of association typically set out how shares of a leaving co-founder are to be dealt with, including, for example, priority to buy, price and whether unvested shares come back. For private companies, articles of association must also restrict the right to transfer shares, and so should be referred to in order to ascertain who can acquire shares from a leaving co-founder.</p>
<h2>Track one: stepping down as director</h2>
<p>Section 168(1) provides that:</p>
<ol>
<li>A co-founder gives written notice of his/her resignation to the company.</li>
<li>The board takes note of this at its meeting.</li>
<li>Within 30 days the company makes a DIR-12 filing with the ROC (per Rule 18 of the Companies (Appointment and Qualification of Directors) Rules, 2014).</li>
<li>The resignation is set out in the directors’ report to be presented to the next general meeting of the company.</li>
</ol>
<p>Furthermore, within 30 days a co-founder may also submit a copy (with detailed reasons) of their letter of resignation to the ROC using Form DIR-11. Many do this to ensure that the ROC is informed even if the company does not make the DIR-12 filing within 30 days.</p>
<p>Section 168(2) provides that a co-founder’s resignation comes into force on the day on which the company receives the notice (or on a later day specified by the co-founder), whichever is later. Furthermore, a director continues to be liable for any offences which occurred whilst they were a director, even after they have resigned.</p>
<p>Subsequently, check that there is more than one director (for private companies); if there is just one remaining, see <a href="/article/private-company-only-one-director">only one director left</a>. If the co-founder was the sole director to stay in India for 182 days or more in the relevant financial year then a new director (also meeting this criterion) must be appointed (per Section 149(3)).</p>
<h2>Track two: moving the shares</h2>
<p>As mentioned above, different processes apply depending on whether or not a company is a small company.</p>
<h3>Private companies that are not small companies: demat only</h3>
<p>All private companies other than small companies must issue securities solely in demat form (per Rule 9B of the Companies (Prospectus and Allotment of Securities) Rules, 2014) and help shareholders to convert paper shares to demat. For existing companies, the compliance deadline was extended to 30 June 2025, which has now lapsed. From that date onwards, Rule 9B(4) provides that in order to transfer shares, a shareholder must first convert them to demat form. Consequently, a co-founder must open a demat account and shares will then be electronically transferred through the depository system, rather than by paper. For further information on converting paper shares, see our guide on <a href="/article/dematerialization-of-shares">dematerialisation of shares</a>.</p>
<h3>Small companies: the transfer instrument</h3>
<p>Small companies are exempt from Rule 9B. For paper shares, Section 56(1) provides that a company may not register a share transfer unless a proper instrument of transfer (Form SH-4), duly stamped, dated and signed by both the seller and the buyer, is delivered to it. Our <a href="/article/share-transfer-private-company-sh4">SH-4 share transfer guide</a> describes this form together with issues around paying stamp duty and obtaining board approval for share transfers.</p>
<p>Whether or not your company is classified as a small company will depend on its paid-up capital and turnover. Confirm this using your most recent audited accounts.</p>
<h2>Track three: the clean-up</h2>
<ul>
<li>Update the company registers for members and directors.</li>
<li>Amend the company’s bank mandate (by board resolution) so that the former co-founder cannot sign on behalf of the company.</li>
<li>Also amend all authorisations (for example for GST, income tax and EPFO, and any other on-line services) to remove the former co-founder.</li>
<li>Transfer company domain names, trademarks and/or computer accounts which were set up in the former co-founder’s name.</li>
<li>Draw up a brief ‘exit’ agreement to record arrangements relating to the co-founder’s departure. This can help to avoid later disagreements regarding such arrangements.</li>
</ul>
<h2>Common mistakes</h2>
<ul>
<li>Assuming that shares are transferred on a co-founder’s resignation (or the opposite).</li>
<li>Preparing a paper SH-4 form for a company subject to Rule 9B without first converting shares to demat form, as required before shares can be transferred.</li>
<li>Allowing a co-founder to continue to be recognised as a director by the Registrar of Companies (ROC) by failing to file DIR-12 within 30 days.</li>
<li>Failing to amend bank and on-line authorisations.</li>
<li>Ignoring a ‘right of first refusal’ contained in a shareholders’ agreement, which may lead to later disagreements.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Does resigning as director mean the co-founder loses their shares?</strong> No. A co-founder continues to hold their shares following resignation, until they are transferred.</p>
<p><strong>Which form is filed when a director resigns?</strong> Form DIR-12 is filed by a company within 30 days. Furthermore, within 30 days a director may also submit Form DIR-11 (stating reasons) to the ROC.</p>
<p><strong>When does the resignation take effect?</strong> From the day on which the company receives a director’s letter of resignation (or from a later date specified by the director), whichever is later (Section 168(2)).</p>
<p><strong>Do private company shares have to be in demat form to transfer?</strong> Yes, for private companies other than small companies: shares must be converted into demat form before they can be transferred, as specified in Rule 9B. For existing companies the compliance date was extended to 30 June 2025.</p>
<p><strong>Is a resigned director still liable for the past?</strong> Yes. They remain liable for any offences which took place during their period as a director (Section 168(2)).</p>
"""),
    ('Right of Private Defence in India: When Self-Defence Can Extend to Causing Death, and the Supreme Court Ruling of 17 December 2026',
     'right-of-private-defence-bns-causing-death',
     'acts',
     'BNS, 2023',
     '9 min read',
     "Sections 34 to 44 of the BNS let you defend your body, property and other people. Sections 38 and 41 list when the right extends to causing death. A Supreme Court ruling of 17 December 2026 shows how it works.",
     """
<p><em>Someone attacks you. A group breaks into your house, or a number of people enter your field to cut your crop. Can you defend yourself, and can you kill? Indian law provides answers, and most people have only heard part of them.</em></p>
<p class="short-answer"><strong>Short answer</strong> You may defend your own body and that of others, and your property and that of others, and even cause death in certain situations specified in sections 38 (body) and 41 (property) of the Bharatiya Nyaya Sanhita (BNS), 2023. These situations include an attack which causes you to reasonably fear death or serious injury; attacks with the intention of committing rape, kidnapping or abducting; throwing (or attempting to throw) acid; and house-breaking at night and robbery. However, you may not use more force than is necessary to defend yourself.</p>
<blockquote>While you are under attack, the law protects you and does not require you to assess precisely how much force to use. Protection does not continue once the attacker has left, or where you had the opportunity to contact the police. Nor does it continue if you used much more force than was necessary to meet the threat. On 17 December 2026 the Supreme Court acquitted the accused in a 1997 paddy field killing on precisely this basis.</blockquote>
<h2>What the right of private defence is</h2>
<p>Nothing is an offence where it is done in exercise of the right of private defence (i.e. self-defence), under section 34 of the BNS. This also includes defence of other people.</p>
<p>Under section 35, you may defend:</p>
<ul>
<li>your own body and that of any other person against any offence affecting the human body; and</li>
<li>your own property and that of any other person (movable or immovable) against theft, robbery, criminal trespass and damage to property (mischief), and also attempts to commit these offences.</li>
</ul>
<p>Previously, these provisions were contained in sections 96 to 106 of the Indian Penal Code (IPC). From 1 July 2024 (by notification S.O. 850(E) dated 23 February 2024) the BNS replaced the IPC, and the same provisions are now found in sections 34 to 44. For more information on the new laws, see <a href="/article/bns-bnss-bsa-new-criminal-laws">India’s new criminal laws explained</a>.</p>
<h2>When you can cause death to protect your body</h2>
<p>Section 38 lists seven scenarios in which you may cause the death of an attacker in defence of your body. These are:</p>
<ul>
<li>assault creating a reasonable fear that death will otherwise be the consequence;</li>
<li>assault creating a reasonable fear that grievous hurt (serious injury) will otherwise be the consequence;</li>
<li>assault with intent to commit rape;</li>
<li>assault with intent to gratify unnatural lust;</li>
<li>assault with intent to kidnap or abduct;</li>
<li>assault with intent to wrongfully confine someone, with reasonable fear that the person will not be able to seek assistance from the authorities to be released; and</li>
<li>throwing or attempting to throw acid in a manner which causes a reasonable fear of grievous hurt.</li>
</ul>
<p>You do not need to be injured before exercising this defence; the test is reasonable fear, judged from where you stood.</p>
<h2>When you can cause death to protect property</h2>
<p>Section 41 lists four scenarios in which you may cause the death of offenders in defence of property. These are:</p>
<ul>
<li>robbery;</li>
<li>house-breaking at night (between sunset and sunrise);</li>
<li>mischief involving fire or explosives on a building, tent or vessel used for living in or to store property; and</li>
<li>theft, mischief and/or house-trespass where there is a reasonable fear that death or grievous hurt will result if you do not defend.</li>
</ul>
<p>A simple theft is not on this list. You cannot kill thieves or people stealing from you (for example, in your shop) unless you also reasonably fear death or serious injury.</p>
<h2>Everything else: harm, but not death</h2>
<p>If an attack does not come within one of the seven scenarios mentioned above then you may still use force (but not kill) to defend yourself, under section 39. Similarly, if an offence against property (theft, criminal trespass or mischief) does not come within one of the four scenarios mentioned above then again you may use force (but not kill), under section&nbsp;42.</p>
<h2>The limits: when there is no right at all</h2>
<p>Under section 37, three categories of situations are excluded from the right of private defence. Firstly, acts carried out by public officials in good faith in the course of their duties (even if they are not strictly following the law), provided they do not cause a reasonable fear of death or serious injury. Secondly, such acts carried out at the direction of a public official. And thirdly, where there has been time to contact the relevant public authorities (such as the police). As regards public officials, you lose the defence only if you know, or have reason to believe, that the person is a public official or is acting on the directions of one.</p>
<p>Most importantly, the law provides that you may never cause more harm than is necessary to defend yourself.</p>
<h2>When the right starts and when it ends</h2>
<p>For defence of the body, section 40 states that the right arises as soon as there is a reasonable apprehension of danger from an attempt or threat to commit an offence, even if the offence has not actually taken place. It continues whilst such apprehension remains.</p>
<p>For defence of property, section 43 states how long the right continues:</p>
<ul>
<li>for theft, until the thief has escaped with the property, or the help of the authorities has been obtained, or the property has been recovered;</li>
<li>for robbery, as long as the robber causes (or attempts to cause) death, hurt or wrongful restraint, or as long as the fear of instant death, hurt or restraint remains;</li>
<li>for criminal trespass and/or mischief, as long as the offender continues the offence; and</li>
<li>for house-breaking at night, as long as the house-trespass continues.</li>
</ul>
<p>After the threat has passed, so does the defence. Pursuing and beating an attacker who has already fled does not constitute private defence.</p>
<h2>Attackers who are not to blame, and people caught in between</h2>
<p>Section 36 provides that you also have the right to defend yourself against someone who cannot be held responsible, for instance because they are mentally ill, very young or drunk and/or made a mistake. You may defend yourself against such persons as if they were of sound mind.</p>
<p>Section 44 provides that where, facing a deadly attack, you cannot defend yourself without putting an innocent person at risk, then you may take that risk. For example, if a man is attacked by a mob seeking to kill him and can only defend himself by shooting at the mob (which includes children), then he does not commit an offence if some of the children are harmed.</p>
<h2>What the Supreme Court decided on 17 December 2026</h2>
<p>In <em>Shyam Lal v. State of Madhya Pradesh (now State of Chhattisgarh)</em>, 2026 INSC 1382, a bench comprising Justices Sandeep Mehta and Devendra Kumar Upadhyaya acquitted the accused in relation to a killing which occurred on 28 October 1997 in Village Bakalo (now in Chhattisgarh).</p>
<p>Land had been recorded in the name of Sukwaro Bai following a civil court partition decree in 1993. Her sons cultivated paddy on this land. On the morning of the incident members of the opposing family, accompanied by outsiders, started to harvest and remove the paddy. Ten accused, all armed, objected, and a fight ensued during which two people were killed. All ten were sentenced to life imprisonment by the trial court in 2000. This was confirmed by the High Court in 2016.</p>
<p>The Supreme Court held that the action of five or more people to forcibly harvest and remove the paddy constituted an attempt to commit robbery (and dacoity), one of the scenarios in which private defence of property extends to causing death (section 103 of the IPC, now section 41 of the BNS). It emphasised that the accused could not be expected ‘to weigh the force required in golden scales’ when facing the loss of their paddy crop.</p>
<p>Further, even if the accused had exceeded the scope of their defence, the prosecution failed to establish who did what, and therefore all of them could not be held responsible simply for being part of the group. Finally, the Court extended the acquittal to those accused who had not appealed to the Supreme Court. Although this case was determined under the IPC (as the incident occurred in 1997), the principles are the same under the BNS.</p>
<h2>Who has to prove it</h2>
<p>It is for the accused to show that they had a right of private defence (including the right to cause death). The Court referred to <em>James Martin v. State of Kerala</em> (2004) on this point. The Court also takes into account all relevant facts and any injuries suffered by both parties.</p>
<p>Please notify the police as soon as possible regarding any events. Information supplied at an early stage is far more useful than information supplied later. For further information on notifying the police, either by way of a First Information Report (FIR) or a ‘Zero FIR’, see <a href="/article/how-to-file-fir-online">how to file an FIR online</a>; and on applying for <a href="/article/anticipatory-bail-section-482-bnss">anticipatory bail (section 482 BNSS)</a> where you expect to be arrested.</p>
<h2>Common mistakes</h2>
<ul>
<li>Believing that you may kill anyone entering your home, whether as an intruder or a thief. Death may only be caused in the situations mentioned in sections 38 and 41.</li>
<li>Carrying on to attack a person who has already left and/or fallen to the ground. Private defence ends once the danger has passed.</li>
<li>Enforcing your own version of the law without first contacting the police when you had opportunity to do so.</li>
<li>Believing that you need to be attacked before you can exercise your right of private defence. It is permissible where you have a reasonable apprehension of being attacked.</li>
<li>Not recognising that you may exercise private defence for other people as well as yourself and members of your family.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Is killing in self-defence legal in India?</strong> Yes, but only in the situations mentioned in sections 38 (defence of the body) and 41 (defence of property) of the BNS. For example, where you have a reasonable apprehension of death or grievous hurt, and in instances of robbery and house-breaking at night. You must not cause more harm than is necessary.</p>
<p><strong>Which section of the BNS covers the right of private defence?</strong> Sections 34 to 44 of the Bharatiya Nyaya Sanhita, 2023. These sections superseded sections 96 to 106 of the Indian Penal Code from 1st July 2024.</p>
<p><strong>Can I use force to protect another person?</strong> Yes. As stated in section 35 of the BNS you may defend both your own and other people’s bodies, as well as those of your family.</p>
<p><strong>Can I kill a thief to protect my property?</strong> Not for a simple theft. However, causing death is allowed in cases of robbery, house-breaking at night, mischief by fire on a building, tent or vessel which is used as a residence or for keeping property, and also in cases of theft, mischief and house-trespass where you have a reasonable fear of death or grievous hurt.</p>
<p><strong>Is there a right of private defence against the police?</strong> No, except where a public servant performs an act in good faith in the execution of their official function and this gives rise to a reasonable fear of death or grievous hurt.</p>
<p><strong>Who has to prove private defence in court?</strong> The accused. As stressed by the Supreme Court, it is for the accused to prove that they had a right of private defence and that this included the right to cause death.</p>
"""),
]
