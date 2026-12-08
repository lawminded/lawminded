"""Law Minded's plain-English summary of each section of the Companies Act, 2013.

These are not decoration. Section 52(1)(q)(ii) of the Copyright Act, 1957 permits
reproducing an Act of a Legislature only where it is published *together with
commentary or other original matter*. The summary is that commentary, which is
why `act.py` refuses to render a section that does not have one.

House rules for writing them, from the owner:

  * Plain English a fifteen-year-old can follow. Not legal language.
  * Short sections get 2 to 4 lines. Long ones get 5 to 7.
  * Nothing goes past 10 lines, however long the section is.
  * Say what the section is about and what it covers — not a paraphrase of
    every sub-clause.

Say what the law does, never what a reader should do about it: this is a
summary, not advice. Where a section is omitted or repealed, say so and say
what replaced it, because that is the question someone landing on it has.

Keyed by section number exactly as it appears in the Act, including letter
suffixes ("3A", "378ZA").
"""

SUMMARIES = {

    # ── Chapter I — Preliminary ──────────────────────────────────────────────
    '1': (
        "This is the section that switches the Act on. It gives the law its name, "
        "says it applies to the whole of India, and explains that different parts "
        "of it could be brought into force on different dates rather than all at "
        "once.\n\n"
        "It also sets out who the Act governs: companies registered under this Act "
        "or any older company law, plus insurance companies, banking companies, "
        "electricity companies and a few other special types, but for those, only "
        "where this Act does not clash with the law made specially for them.\n\n"
        "Nothing here creates a duty you can breach. It is the boundary line of "
        "everything that follows."
    ),

    '2': (
        "This is the dictionary of the Act, and it is the most quietly powerful "
        "section in it. Around ninety-five terms are defined here, and every one "
        "of those definitions travels into every other section that uses the "
        "word.\n\n"
        "It is where you find out what actually counts as a \"company\", a "
        "\"private company\", a \"subsidiary\", a \"related party\", a \"key "
        "managerial personnel\", \"control\", or a \"small company\". A single "
        "word in this list can decide whether an entire chapter applies to a "
        "business.\n\n"
        "That matters in practice: whether your company is \"small\" changes what "
        "you must file, and whether someone is a \"related party\" changes "
        "whether a contract needs board approval. When a section elsewhere in the "
        "Act seems unclear, the answer is usually a definition sitting here."
    ),

    # ── Chapter II — Incorporation of company and matters incidental thereto ──
    '3': (
        "This is the section that lets a company exist at all, and it sets the "
        "smallest number of people you need to start one.\n\n"
        "Seven or more people can form a public company. Two or more can form a "
        "private company. One person on their own can form a One Person Company, "
        "which the Act treats as a kind of private company.\n\n"
        "It also sets out the three ways the members' liability can be capped: "
        "limited by shares, limited by guarantee, or unlimited, where members carry "
        "the company's debts without any ceiling."
    ),

    '3A': (
        "A short section with sharp teeth. If a company's membership drops below "
        "the legal minimum (seven for a public company, two for a private one) and "
        "it keeps trading for more than six months anyway, the protection of "
        "limited liability falls away.\n\n"
        "Every member who knows about the shortfall and stays on becomes personally "
        "liable for the debts run up during that time, and can be sued for them "
        "individually."
    ),

    '4': (
        "The memorandum is a company's founding document, and this section lists "
        "what it must contain: the name, the state where the registered office will "
        "be, what the company is there to do, how far the members' liability goes, "
        "and how much share capital it starts with.\n\n"
        "The name rules live here too. A name cannot be identical or nearly "
        "identical to an existing company's, cannot be offensive, and cannot "
        "suggest a connection with the government without permission. You can ask "
        "the Registrar to reserve a name before you incorporate.\n\n"
        "Get the reservation by lying about it and the consequences are steep. The "
        "reservation can be cancelled, and the company can be struck off."
    ),

    '5': (
        "If the memorandum is what the company is, the articles are how it runs. "
        "This section says the articles hold the rules for managing the company: "
        "meetings, directors, shares, voting.\n\n"
        "It also allows entrenchment: certain rules can be locked so that changing "
        "them needs more than the usual special resolution. That is how a founder "
        "or an investor protects a right they do not want a future majority to vote "
        "away."
    ),

    '6': (
        "A tie-breaker. Where the Companies Act says one thing and a company's own "
        "memorandum, articles, agreements or board resolutions say another, the "
        "Act wins.\n\n"
        "Anything in those documents that conflicts with the Act is simply void. A "
        "company cannot contract its way out of the law by writing something "
        "different into its own rulebook."
    ),

    '7': (
        "This is the actual act of incorporation: what you file, and what you get "
        "back.\n\n"
        "The subscribers file the memorandum and articles with the Registrar, along "
        "with declarations that the requirements have been met, the address and "
        "identity details of everyone involved, and the first directors' consent. "
        "If the Registrar is satisfied, the company is registered and issued a "
        "certificate of incorporation carrying its CIN, its permanent identity "
        "number.\n\n"
        "The section is unusually severe about lying to get there. False or "
        "incorrect information brings the fraud punishment under section 447, and "
        "if a company was incorporated by fraud, the Tribunal can order almost "
        "anything, including winding it up or removing the members' limited "
        "liability altogether."
    ),

    '8': (
        "Section 8 is the route for non-profit companies: those set up for charity, "
        "education, science, sport, art, research, religion, environmental "
        "protection or social welfare.\n\n"
        "The Central Government grants a licence allowing the company to drop "
        "\"Limited\" or \"Private Limited\" from its name. In exchange, every rupee of "
        "profit has to go back into the objects, and no dividend may be paid to "
        "members.\n\n"
        "The licence can be revoked if the company breaks those terms or works "
        "against the public interest, and conversion into an ordinary company is "
        "tightly controlled."
    ),

    '9': (
        "The moment named on the certificate of incorporation, the company becomes "
        "a legal person in its own right.\n\n"
        "From that date it can own property, sign contracts, sue and be sued in "
        "its own name, and it keeps going regardless of members joining, leaving "
        "or dying. That last quality is called perpetual succession."
    ),

    '10': (
        "Once registered, the memorandum and articles bind the company and every "
        "member as if each of them had personally signed the documents and promised "
        "to keep to them.\n\n"
        "In practice that makes the articles a contract, between the company and "
        "its members, and between the members themselves. Money owed by a member to "
        "the company under those documents counts as a debt."
    ),

    '10A': (
        "A company with share capital cannot simply start trading the day it is "
        "registered.\n\n"
        "Within 180 days of incorporation, a director must file a declaration that "
        "every subscriber has paid for the shares they agreed to take. The company "
        "must also have told the Registrar where its registered office is. Until "
        "both are done, it may not begin business or borrow money.\n\n"
        "Miss it and there are penalties, and the Registrar may conclude the "
        "company is not carrying on business and move to strike its name off."
    ),

    '11': (
        "This section no longer exists. It was omitted by the Companies "
        "(Amendment) Act, 2015, which removed the old requirement to file a "
        "declaration before starting business.\n\n"
        "The requirement came back in a different form in 2019 and now lives in "
        "section 10A. If you are looking for the rule about when a new company may "
        "begin trading, that is the section to read."
    ),

    '12': (
        "Every company must have a registered office within thirty days of "
        "incorporation, and keep one at all times. It is the address where "
        "official letters and legal notices can be delivered.\n\n"
        "The company has to tell the Registrar where it is, and paint or affix its "
        "name and address outside every office it works from, in a language the "
        "area uses. The name has to appear on letterheads, bills, notices and its "
        "seal as well.\n\n"
        "Moving the office is a formal step: within the same city needs a board "
        "resolution, further afield needs the members' approval, and moving to "
        "another state needs the Central Government's confirmation."
    ),

    '13': (
        "The memorandum can be changed, but not casually. Every alteration needs a "
        "special resolution: three-quarters of the votes cast, not a simple "
        "majority.\n\n"
        "Some changes need more than that. Changing the company's name needs the "
        "Central Government's approval. Shifting the registered office from one "
        "state to another needs the Central Government's confirmation, and anyone "
        "whose interests are affected gets a hearing first.\n\n"
        "If the company raised money from the public and has not spent it yet, it "
        "cannot quietly change its objects: it needs a special resolution and it "
        "must offer an exit to any dissenting shareholder."
    ),

    '14': (
        "The articles can be altered by special resolution, and that includes "
        "changing what kind of company it is: private to public, or public to "
        "private.\n\n"
        "Turning a public company private is the harder direction: it needs the "
        "approval of the Tribunal, whose order then has to be filed with the "
        "Registrar. Every alteration must reach the Registrar, who records it."
    ),

    '15': (
        "A housekeeping rule with a real point behind it. Every alteration made to "
        "the memorandum or articles must be written into every copy the company "
        "hands out.\n\n"
        "The idea is that nobody should be given an out-of-date rulebook and left "
        "to act on it. Ignore this and there is a penalty of a thousand rupees for "
        "each copy issued without the change."
    ),

    '16': (
        "This is what happens when a company ends up with a name it should not "
        "have.\n\n"
        "If the Central Government finds the name is identical to, or too close "
        "to, one already registered, it can direct the company to change it. If "
        "the name is too close to a registered trade mark, the trade mark owner "
        "can complain within three years and the government can order a change.\n\n"
        "The company then has a fixed window to adopt a new name by ordinary "
        "resolution. If it does not, the Registrar allots one itself."
    ),

    '17': (
        "A member is entitled to read the documents that govern the company they "
        "part-own.\n\n"
        "Ask, and the company must send a copy of the memorandum, the articles, "
        "and every agreement and resolution that has to be filed with the "
        "Registrar, within seven days. It may charge a prescribed fee. Refusing "
        "carries a penalty on the company and on the officers responsible."
    ),

    '18': (
        "A company can change what class it belongs to (private to public, limited "
        "to unlimited, and so on) by altering its memorandum and articles under "
        "this Chapter.\n\n"
        "The Registrar closes the old registration and issues a fresh certificate "
        "of incorporation. What does not change is the company's history: debts, "
        "contracts and liabilities from before the conversion follow it across "
        "untouched."
    ),

    '19': (
        "A subsidiary is not allowed to hold shares in its own holding company, and "
        "the holding company cannot allot or transfer shares to it. Any such "
        "allotment or transfer is void.\n\n"
        "The reason is circularity: a parent funding itself through a company it "
        "already controls would let the same money count twice.\n\n"
        "There are three narrow exceptions: where the subsidiary holds the shares "
        "as a legal representative of a dead member, where it holds them as a "
        "trustee, and where it was already a shareholder before it became a "
        "subsidiary. Even then it usually cannot vote those shares."
    ),

    '20': (
        "How you deliver a document to a company so that it counts in law.\n\n"
        "Anything sent to the company or one of its officers goes to the registered "
        "office, by registered post, speed post, courier, by hand, or "
        "electronically in the prescribed way.\n\n"
        "Documents for a member go to the address on the register, and a member can "
        "ask for delivery by a particular method if they pay for it. Getting "
        "service wrong is a common way for a case to stall, which is why the Act "
        "spells it out."
    ),

    '21': (
        "A company is not a person and cannot sign anything itself, so this "
        "section says who signs for it.\n\n"
        "Documents, proceedings and contracts may be signed by any key managerial "
        "personnel, or by an officer or employee the Board has authorised for that "
        "purpose. Without that authority, a signature does not bind the company."
    ),

    '22': (
        "This section covers negotiable instruments and formal deeds.\n\n"
        "A bill of exchange, hundi or promissory note counts as the company's own "
        "if it is made, accepted, drawn or endorsed in the company's name by "
        "someone acting with its authority.\n\n"
        "For deeds and contracts signed elsewhere, the company can authorise a "
        "person in writing to act as its attorney, and what that attorney signs "
        "binds the company."
    ),

    # ── Chapter III — Prospectus and allotment of securities ─────────────────
    '23': (
        "There are only two lawful ways for a company to raise money by issuing "
        "securities, and this section names them.\n\n"
        "A public company can make a public offer through a prospectus, or go the "
        "private placement route to a selected group. A private company can only do "
        "the second. It may not invite the public to subscribe at all.\n\n"
        "Everything else in this Chapter hangs off that split: Part I governs "
        "public offers, Part II governs private placements."
    ),

    '24': (
        "This section draws the line between two regulators.\n\n"
        "Where the issue or transfer of securities and the non-payment of dividend "
        "concerns listed companies, or companies that intend to list, SEBI makes "
        "the rules and enforces them. For everything else, and for all other "
        "companies, it is the Central Government and the Registrar.\n\n"
        "It is the reason a listed company answers to both the Companies Act and "
        "the SEBI rulebook, and why the two do not contradict each other on the "
        "same point."
    ),

    '25': (
        "A company cannot dodge the prospectus rules by selling shares to a "
        "middleman and letting the middleman sell them on to the public.\n\n"
        "Where securities are allotted with a view to being offered to the public, "
        "the document that makes that offer is treated as a prospectus issued by "
        "the company itself, with all the duties and liabilities that carries.\n\n"
        "The Act even tells you when to be suspicious: if the offer comes within "
        "six months of allotment, or the company has not been paid in full, the "
        "arrangement is presumed to have been a way around the law."
    ),

    '26': (
        "The contents list for a prospectus. It says what a company must tell "
        "people before asking them for money.\n\n"
        "That includes who runs the company, what it does, what it intends to do "
        "with the money raised, its financial position, the risks, any litigation, "
        "and the terms of the offer. The prospectus must be dated, signed, and "
        "delivered to the Registrar before it goes out.\n\n"
        "Issue one that leaves out what this section requires and there are "
        "penalties for the company and for every person who authorised it."
    ),

    '27': (
        "Money raised on a prospectus has to be used for what the prospectus said "
        "it would be used for.\n\n"
        "Changing those objects, or the terms of a contract mentioned in the "
        "prospectus, needs a special resolution of the members. The company also "
        "has to advertise the proposal so shareholders actually learn of it.\n\n"
        "Anyone who disagrees gets an exit: dissenting shareholders must be offered "
        "the chance to have their shares bought back, on terms SEBI prescribes."
    ),

    '28': (
        "This covers existing shareholders selling their own shares to the public, "
        "rather than the company issuing new ones.\n\n"
        "They may do it in consultation with the Board, and the document offering "
        "the shares counts as a prospectus, so the same disclosure duties and the "
        "same liabilities apply.\n\n"
        "The selling shareholders, not the company, bear the cost of the offer, in "
        "proportion to what each of them sells."
    ),

    '29': (
        "Certain securities can only exist electronically.\n\n"
        "Every company making a public offer must issue those securities in "
        "dematerialised form, held in a depository account rather than as paper "
        "certificates. Other classes of company can be brought into the same rule "
        "by the government.\n\n"
        "Physical share certificates are easy to forge, lose and transfer "
        "invisibly, which is the problem this addresses."
    ),

    '30': (
        "A short rule about advertising.\n\n"
        "Whenever a prospectus is advertised anywhere, the advertisement itself "
        "must carry the company's objects, the liability of its members, the amount "
        "of share capital, and the names of the signatories.\n\n"
        "The point is that a person should not be drawn in by a headline promise "
        "without the basic facts alongside it."
    ),

    '31': (
        "A shelf prospectus saves a company from writing a fresh prospectus for "
        "every tranche of a series of issues.\n\n"
        "It is filed once and stays valid for up to one year from the first offer. "
        "For each later offer within that year, the company files only an "
        "information memorandum updating what has changed: new financial position, "
        "new charges created, and so on.\n\n"
        "The shelf prospectus plus the memorandum together count as the prospectus "
        "for that offer."
    ),

    '32': (
        "A red herring prospectus is issued before the full prospectus and leaves "
        "out the details that are not fixed yet, typically the price of the "
        "securities or the number on offer.\n\n"
        "It has to be filed with the Registrar at least three days before the offer "
        "opens, and it carries the same obligations as a prospectus.\n\n"
        "Once the offer closes, the complete prospectus with the final details goes "
        "to the Registrar and to SEBI."
    ),

    '33': (
        "You cannot hand someone an application form for securities on its own.\n\n"
        "Every form must come with an abridged prospectus, a short-form version of "
        "the real thing, so that nobody applies for securities without at least a "
        "summary of what they are buying.\n\n"
        "The exception is where the form is issued in connection with a genuine "
        "invitation to enter into an underwriting agreement, which is a deal "
        "between professionals rather than an offer to the public."
    ),

    '34': (
        "If a prospectus contains a statement that is untrue or misleading, or "
        "leaves out something that makes it misleading, this is the criminal "
        "consequence.\n\n"
        "Every person who authorised the issue of that prospectus is liable to the "
        "punishment for fraud under section 447, which can mean imprisonment as "
        "well as a fine.\n\n"
        "There is one way out: a person escapes if they prove the statement was "
        "immaterial, or that they had reasonable grounds to believe it was true and "
        "did believe it, right up until the prospectus was issued."
    ),

    '35': (
        "The same misleading prospectus, but the civil side: compensation for "
        "people who lost money.\n\n"
        "Anyone who subscribed for securities relying on it and suffered a loss can "
        "claim against the company, its directors, its promoters, the experts named "
        "in it, and everyone who authorised its issue. They are liable jointly and "
        "severally, so a claimant can pursue any one of them for the whole loss.\n\n"
        "A director escapes by showing they withdrew before the prospectus was "
        "issued, or that it went out without their knowledge or consent, or that "
        "they reasonably believed the statement was true.\n\n"
        "Where the misleading statement was made to defraud, the people responsible "
        "carry personal liability without limit."
    ),

    '36': (
        "This one is not about prospectuses at all. It is about the sales pitch.\n\n"
        "Anyone who knowingly or recklessly makes a false, deceptive or misleading "
        "statement, promise or forecast, or deliberately hides a material fact, in "
        "order to persuade someone to invest, commits fraud under section 447.\n\n"
        "It reaches agreements to acquire or subscribe for securities, and "
        "agreements whose purpose is to make money from the movement of a "
        "security's price."
    ),

    '37': (
        "A short but useful section: it says who can bring the case.\n\n"
        "An action under section 34, 35 or 36 can be brought not only by one "
        "affected person but by a group of people or an association of them acting "
        "together.\n\n"
        "Small investors rarely sue alone, because the loss is too small to justify "
        "the cost. This lets them combine."
    ),

    '38': (
        "This targets people who apply for securities under false identities, "
        "usually to grab more of an oversubscribed issue than their share.\n\n"
        "Applying in a fictitious name, making multiple applications under different "
        "names or different combinations of names, or inducing a company to allot "
        "securities to a false identity, all attract the fraud punishment under "
        "section 447.\n\n"
        "A court can also order the securities and any profit from them forfeited "
        "to the Investor Education and Protection Fund."
    ),

    '39': (
        "An offer to the public has a floor, and this section sets it.\n\n"
        "No allotment can be made unless the minimum amount stated in the "
        "prospectus has actually been subscribed and the application money "
        "received. That money cannot be less than five per cent of the nominal "
        "value of the security.\n\n"
        "If the minimum is not reached within thirty days, the money has to go back "
        "to the applicants. The idea is that a company should not begin a project "
        "on money that only half arrived."
    ),

    '40': (
        "Before a company makes a public offer, it must apply to one or more "
        "recognised stock exchanges for permission for the securities to be traded "
        "there, and say in the prospectus which exchanges it applied to.\n\n"
        "If permission is refused, the allotment is void and the money must be "
        "returned. Application money is held in a separate bank account and can "
        "only be used for allotment or for repaying it.\n\n"
        "The section is what stops a company selling shares that then turn out to "
        "have nowhere to be sold on."
    ),

    '41': (
        "A single sentence with a wide reach. A company may issue depository "
        "receipts in a foreign country: the instrument that lets an overseas "
        "investor hold an Indian company's shares through a foreign bank.\n\n"
        "It needs a special resolution of the members first, and the manner and "
        "conditions are set by rules."
    ),

    '42': (
        "This is the private placement route: raising money from a chosen group "
        "instead of from the public.\n\n"
        "The offer goes only to people the Board has identified in advance, and to "
        "no more than two hundred people in a financial year for each kind of "
        "security, leaving out qualified institutional buyers and employees holding "
        "stock options. Go past that and it is treated as a public offer, with "
        "every prospectus obligation that brings.\n\n"
        "The money must arrive by banking channels, never in cash, into a separate "
        "account, and it cannot be touched until the return of allotment is filed. "
        "Allotment has to happen within sixty days, or the money goes back within "
        "fifteen more, with interest after that.\n\n"
        "The company also may not advertise the offer to anyone outside the "
        "identified group."
    ),

    # ── Chapter IV — Share capital and debentures ────────────────────────────
    '43': ("A company limited by shares can issue two kinds of share capital: equity and preference.\n\n"
           "Equity shares carry voting rights, or come with differential rights as to dividend or voting. "
           "Preference shares get their dividend first and rank ahead of equity if the company is wound up, "
           "but normally carry no vote on general matters.\n\n"
           "A One Person Company and a private company can be exempted from this split by their own articles."),
    '44': ("Shares and debentures are movable property. You can sell or transfer them the way the company's "
           "articles allow, and they pass like any other asset a person owns.\n\n"
           "It sounds obvious, but it is the legal foundation for every share transfer, inheritance and pledge."),
    '45': (
        "Every share must carry its own distinctive number, so one can be told "
        "apart from another.\n\n"
        "The exception is shares held in electronic form with a depository. There, "
        "the depository's records do the identifying, so numbering is not required."
    ),
    '46': (
        "A share certificate is the company's formal proof of who owns what.\n\n"
        "It has to be issued under the common seal or signed by two directors, and "
        "it names the member, the shares and how much has been paid on them. In law "
        "it is prima facie evidence of ownership.\n\n"
        "Issuing a duplicate certificate fraudulently is treated seriously: the "
        "company faces a heavy fine and the officers responsible face the fraud "
        "punishment under section 447."
    ),
    '47': (
        "The default voting rules. Every equity shareholder votes on every "
        "resolution, and their voting power is proportional to their share of the "
        "paid-up capital.\n\n"
        "Preference shareholders normally vote only on resolutions that affect them "
        "directly. But if their dividend goes unpaid for two years or more, they "
        "get a vote on everything: the Act's way of giving them leverage when the "
        "company stops paying."
    ),
    '48': ("Where shares are split into classes, the rights of one class cannot be changed at the whim of the "
           "majority.\n\n"
           "Varying them needs the written consent of three-quarters of that class, or a special resolution "
           "passed at a separate meeting of that class. If the change affects another class too, that class has "
           "to agree as well.\n\n"
           "Holders of at least ten per cent of the class who did not consent can apply to the Tribunal to have "
           "the variation cancelled."),
    '49': ("When a company calls for the unpaid part of share money, it must ask everyone in the same class on "
           "the same basis.\n\n"
           "It cannot demand from one shareholder and spare another holding the same kind of share. Shares of "
           "different amounts paid up are not treated as the same class for this purpose."),
    '50': (
        "A company may, if its articles allow, accept money a shareholder offers on "
        "shares before it has actually called for it.\n\n"
        "The shareholder gains no extra voting rights by paying early. The vote "
        "still follows what has been called up, not what has been paid."
    ),
    '51': ("If the articles permit, a company can pay dividends in proportion to how much has actually been paid "
           "on each share, rather than treating all shares alike.\n\n"
           "So someone who has paid the full amount can receive more than someone who has paid only part."),
    '52': ("When shares are sold above face value, the extra is the premium, and it does not belong to the "
           "company as ordinary profit.\n\n"
           "It goes into a securities premium account and can only be used for a short list of things: issuing "
           "bonus shares, writing off preliminary expenses or the expenses of an issue, providing for the "
           "premium on redeeming redeemable preference shares or debentures, and buying back shares.\n\n"
           "It cannot be paid out as a dividend. The premium is treated almost like capital."),
    '53': (
        "A company may not issue shares at a discount, and any share it does issue "
        "that way is simply void.\n\n"
        "The reason is creditor protection: share capital is what creditors look "
        "to, and selling shares below value quietly hollows it out.\n\n"
        "There are two exceptions: sweat equity shares under section 54, and shares "
        "issued to lenders when a debt is converted into shares under a statutory "
        "resolution scheme."
    ),
    '54': (
        "Sweat equity shares are issued to directors or employees for what they "
        "have contributed rather than for cash: know-how, intellectual property, or "
        "value they have added.\n\n"
        "They are the one ordinary exception to the ban on issuing shares at a "
        "discount. The issue needs a special resolution stating the number, the "
        "price, the consideration and who gets them, and the shares carry the same "
        "rights as ordinary equity."
    ),
    '55': (
        "Preference shares must be redeemable. A company cannot issue preference "
        "shares that last forever.\n\n"
        "They have to be redeemed within twenty years, except for infrastructure "
        "projects, where a longer period is allowed if a portion is redeemed each "
        "year from the twenty-first.\n\n"
        "Only fully paid shares can be redeemed, and the money must come out of "
        "profits available for dividend or from a fresh issue made for the purpose, "
        "never out of capital. Where profits are used, an equivalent amount goes "
        "into the capital redemption reserve."
    ),
    '56': (
        "How ownership of shares actually moves from one person to another.\n\n"
        "For a transfer, a proper instrument of transfer signed by both sides must "
        "reach the company within sixty days. For a transmission, where shares pass "
        "on death or insolvency, the law does the transferring and the company "
        "needs proof rather than a transfer deed.\n\n"
        "The company must deliver the new certificates within a month of receiving "
        "the transfer. Registering a transfer fraudulently attracts the section 447 "
        "fraud punishment."
    ),
    '57': ("Pretending to be the owner of someone else's shares in order to get them transferred, or to collect "
           "money due on them, is a criminal offence.\n\n"
           "It carries imprisonment of at least one year and up to three, and a fine between one lakh and five "
           "lakh rupees."),
    '58': (
        "A private company can refuse to register a transfer of its shares. That "
        "restriction is part of what makes it private. But it must give reasons, in "
        "writing, within thirty days.\n\n"
        "The person refused can appeal to the Tribunal: within thirty days of "
        "getting the notice, or within sixty days of sending the transfer if no "
        "notice ever came.\n\n"
        "Shares of a public company are freely transferable, and the Tribunal can "
        "order a refused transfer to be registered and compensation to be paid."
    ),
    '59': ("The register of members decides who legally owns shares, so this section provides the way to correct "
           "it when it is wrong.\n\n"
           "Anyone whose name has been entered without good reason, or wrongly left out or removed, can apply to "
           "the Tribunal. It can order the register rectified and damages paid.\n\n"
           "Where shares were transferred or transmitted in breach of the law, the Tribunal can direct the "
           "company to set the transfer aside."),
    '60': ("If a company states its authorised capital on a notice, advertisement, letterhead or bill, it must "
           "state the subscribed and paid-up capital just as prominently.\n\n"
           "Authorised capital is only a ceiling. Showing it alone lets a company look far larger than the money "
           "actually put into it, which is precisely what this prevents."),
    '61': ("A limited company with share capital can reshape that capital in general meeting, if its articles "
           "allow.\n\n"
           "It can increase the authorised amount, consolidate shares into larger ones, split them into smaller "
           "ones, convert fully paid shares into stock and back, or cancel shares that were never taken up.\n\n"
           "Consolidation that changes the voting rights of shareholders also needs the Tribunal's approval. "
           "Cancelling unissued shares is not a reduction of capital, so it does not need the section 66 route."),
    '62': ("When a company issues new shares, existing shareholders get first refusal. This is the pre-emption "
           "right, and it exists so that a shareholding is not quietly diluted.\n\n"
           "The offer must go to existing holders in proportion to what they already hold, by notice giving at "
           "least fifteen days and not more than thirty to accept. The right can be renounced in someone else's "
           "favour unless the articles say otherwise, and shares nobody takes can then be offered elsewhere.\n\n"
           "There are two ways round it: an issue to employees under an approved stock option scheme, and an "
           "issue to anyone else where the members pass a special resolution.\n\n"
           "Shares issued to a lender when a government-approved debt conversion takes effect fall outside the "
           "section altogether."),
    '63': (
        "Bonus shares are fully paid shares given free to existing members, funded "
        "from the company's own reserves.\n\n"
        "They can only come from free reserves, the securities premium account or "
        "the capital redemption reserve, never from a revaluation of assets, "
        "because that would be issuing shares against a paper gain.\n\n"
        "The articles must permit it, the members must approve, and the company "
        "must not have defaulted on deposits, debentures or employee dues. Once "
        "announced, a bonus issue cannot be withdrawn."
    ),
    '64': ("Whenever a company alters its share capital, redeems preference shares, or has its capital changed by "
           "a government order, the Registrar has to be told within thirty days.\n\n"
           "The notice includes the altered memorandum. The public register is only useful if it matches "
           "reality, and this is the section that keeps it matching."),
    '65': (
        "An unlimited company converting into a limited one can set aside part of "
        "its capital as reserve: an amount that can only ever be called up if the "
        "company is wound up.\n\n"
        "It is a cushion held back for creditors at the end, and once designated it "
        "cannot be called for ordinary trading purposes."
    ),
    '66': (
        "Reducing share capital means giving capital back to shareholders or "
        "writing off capital already lost, and creditors have an obvious interest "
        "in it.\n\n"
        "So it needs a special resolution and confirmation by the Tribunal. The "
        "Tribunal notifies the Registrar, SEBI where the company is listed, and "
        "every creditor, and it will not confirm a reduction while any creditor's "
        "objection is unsettled, unless the debt is secured or the creditor has "
        "agreed.\n\n"
        "A company cannot reduce capital at all while it is in arrears on repaying "
        "deposits or the interest on them. Hiding a creditor's name from the list "
        "is a fraud offence under section 447."
    ),
    '67': ("A company generally may not buy its own shares, and may not lend money or give security to help "
           "anyone else buy them.\n\n"
           "The concern is a company funding the purchase of itself, which weakens the capital creditors rely "
           "on.\n\n"
           "There are exceptions: a lending company doing it in the ordinary course of business, loans to a "
           "trust that holds shares for employees, and loans to employees other than directors and key "
           "managerial personnel, up to their salary for six months."),
    '68': ("Buy-back is the controlled route by which a company may purchase its own shares.\n\n"
           "The money can only come from free reserves, the securities premium account or the proceeds of a "
           "fresh issue. The buy-back cannot exceed twenty-five per cent of paid-up capital and free reserves, "
           "and after it, debt must not be more than twice capital and free reserves.\n\n"
           "Up to ten per cent can be done on a board resolution; beyond that it needs a special resolution. "
           "The shares bought back must be destroyed within seven days, and the company cannot make a further "
           "issue of the same kind of shares for a year.\n\n"
           "A declaration of solvency signed by directors has to be filed first."),
    '69': ("Where a company buys back shares out of free reserves or the securities premium account, an amount "
           "equal to the nominal value of those shares must be moved into the capital redemption reserve.\n\n"
           "The reserve keeps the company's capital base intact on paper even though shares have gone. It can be "
           "used to issue fully paid bonus shares."),
    '70': ("Some buy-backs are barred outright.\n\n"
           "A company cannot buy its own shares through a subsidiary, through an investment company or group of "
           "them, or at any time when it is in default on deposits, debentures, preference share redemption, "
           "dividends or loans from a bank.\n\n"
           "It also cannot buy back if it has failed to comply with the rules on annual returns, dividends or "
           "financial statements. The default has to be made good and three years passed."),
    '71': (
        "Debentures are borrowing, not ownership, and this section governs them.\n\n"
        "They may be issued convertible into shares, wholly or partly, if the "
        "members approve by special resolution. They cannot carry voting rights. A "
        "lender does not get to vote.\n\n"
        "Where debentures are offered to the public or to more than five hundred "
        "people, the company must appoint a debenture trustee to protect holders' "
        "interests and create a debenture redemption reserve out of profits. A "
        "holder who is not paid can go to the Tribunal, which can order repayment."
    ),
    '72': ("Any holder of shares or debentures can name a person to inherit them on death.\n\n"
           "The nomination overrides anything in a will or any other law about who gets the securities, which is "
           "why it matters that it is kept up to date.\n\n"
           "Where the nominee is a minor, the holder can appoint someone to take them if the minor is still "
           "under age at the time."),

    # ── Chapter V — Acceptance of deposits by companies ──────────────────────
    '73': ("A company cannot take deposits from the general public. This is the section that closes that door.\n\n"
           "A private company may accept deposits from its own members, and only after a long list of conditions: "
           "a circular to members, a copy filed with the Registrar, a deposit repayment reserve holding at least "
           "twenty per cent of the deposits due next year, deposit insurance, and a certificate that the company "
           "has not defaulted before.\n\n"
           "It also has to disclose any past default. The point is to stop unregulated deposit-taking dressed up "
           "as company finance."),
    '74': ("Deposits taken before this Act came into force could not simply be left outstanding.\n\n"
           "A company holding them had to file details with the Registrar and repay within three years, or by "
           "whatever date the deposit fell due, whichever came first.\n\n"
           "The Tribunal can allow more time if the company can show it will be able to pay."),
    '75': (
        "If a company fails to repay a deposit and it turns out the deposits were "
        "accepted with intent to defraud depositors, the protection of the "
        "company's separate personality falls away.\n\n"
        "Every officer responsible becomes personally liable, without any limit, "
        "for the losses depositors suffered, on top of the fraud punishment under "
        "section 447.\n\n"
        "The claim can be brought by any depositor affected."
    ),
    '76': ("Some public companies can take deposits from people who are not members, but only if they are large "
           "enough and only on stricter terms.\n\n"
           "They must meet a prescribed net worth or turnover, get a credit rating every year, and follow "
           "everything section 73 requires.\n\n"
           "Where the deposits are secured, a charge must be created on the company's assets within thirty days."),
    '76A': ("The penalty section for deposit-taking gone wrong, and it is deliberately severe.\n\n"
            "A company that accepts deposits in breach of the rules repays the deposit with interest and pays a "
            "penalty of at least one crore rupees or twice the deposit, whichever is lower, up to ten crore.\n\n"
            "Every officer in default can face imprisonment of up to seven years plus a fine. Where the default "
            "was knowingly done to defraud, it is also fraud under section 447."),

    # ── Chapter VI — Registration of charges ─────────────────────────────────
    '77': (
        "A charge is security given over a company's property for a loan, and it "
        "has to be on the public record.\n\n"
        "The company must register every charge it creates with the Registrar "
        "within thirty days. Late registration is possible on payment of additional "
        "fees: up to sixty days more, and a further sixty beyond that on an "
        "application with reasons.\n\n"
        "The consequence of not registering is the real point: an unregistered "
        "charge cannot be relied on against a liquidator or any other creditor. The "
        "lender falls back to being unsecured, which is where the money is actually "
        "lost."
    ),
    '78': ("If a company does not register a charge it created, the lender does not have to wait and lose its "
           "security.\n\n"
           "The person in whose favour the charge was made can apply to the Registrar and register it "
           "themselves, and recover the cost from the company.\n\n"
           "The Registrar gives the company fourteen days to object first."),
    '79': ("The registration rules apply beyond the simple case of a company creating a fresh charge.\n\n"
           "They cover a company buying property that already has a charge on it, and any change to the terms, "
           "the amount secured, or the identity of the charge-holder."),
    '80': ("Once a charge is registered, everyone dealing with that property is treated as knowing about it.\n\n"
           "A buyer cannot later claim they had no idea the asset was already secured. This deemed notice is "
           "what makes the public register worth keeping."),
    '81': ("The Registrar keeps a register of all charges for every company, and it is open to inspection by "
           "anyone on payment of a fee.\n\n"
           "That openness is the whole mechanism: a lender can check what is already secured before agreeing to "
           "lend."),
    '82': ("When a charge is paid off, the company must tell the Registrar within thirty days so the entry can "
           "be closed.\n\n"
           "Late intimation is allowed on additional fees. The Registrar notifies the charge-holder and gives "
           "fourteen days to object before recording the satisfaction.\n\n"
           "A charge left on the register after the debt is gone makes the company look more encumbered than it "
           "is, which quietly raises the cost of its next loan."),
    '83': ("The Registrar does not have to wait for the company to report that a charge is finished.\n\n"
           "On satisfactory evidence that the debt has been paid, or that part of the property has been released "
           "or has ceased to be the company's, the Registrar can enter that on the register directly and inform "
           "the company."),
    '84': (
        "When a receiver or manager is appointed over property that is subject to a "
        "charge, the Registrar has to be told within thirty days, by whoever "
        "obtained the order or made the appointment.\n\n"
        "The same applies when that person stops acting. A receiver taking control "
        "of secured assets is something anyone dealing with the company needs to be "
        "able to see."
    ),
    '85': ("Separately from the Registrar's register, every company keeps its own register of charges at its "
           "registered office, together with copies of the instruments creating them.\n\n"
           "It is open to members and creditors free of charge, and to anyone else on payment. The company's "
           "records have to be preserved for eight years after the charge is satisfied."),
    '86': ("The penalty for breaking any rule in this Chapter: five lakh rupees on the company, and up to fifty "
           "thousand on every officer in default.\n\n"
           "Where someone wilfully gives false information or suppresses it in a charge filing, that is fraud "
           "under section 447."),
    '87': (
        "A safety valve. Where a charge was not registered in time, or a "
        "satisfaction was not reported, because of genuine oversight or accident "
        "(or where leaving it uncorrected would prejudice creditors or "
        "shareholders) the Central Government can order the record corrected.\n\n"
        "It cannot be used to rewrite a charge after someone has relied on the "
        "register in good faith."
    ),

    # ── Chapter VII — Management and administration ──────────────────────────
    '88': ("Every company keeps registers of who owns it: a register of members, one of debenture holders, and "
           "one of any other security holders.\n\n"
           "The register of members has to show each person's shareholding and whether anyone else holds the "
           "beneficial interest behind it. Companies with more than fifty members also keep an index.\n\n"
           "A foreign register may be kept abroad for members living outside India."),
    '89': ("Sometimes the person named in the register is not the person who really owns the shares. This "
           "section makes both of them declare it.\n\n"
           "The registered holder files a declaration saying they are not the beneficial owner; the real owner "
           "files one saying they are. The company then records it and tells the Registrar within thirty days.\n\n"
           "Until that declaration is made, no right attached to those shares can be enforced by the person "
           "hiding behind them."),
    '90': (
        "This is the beneficial ownership section: the law aimed at finding the "
        "human being at the end of a chain of companies and trusts.\n\n"
        "Anyone holding a significant beneficial interest, alone or with others, "
        "must declare it, and the company keeps a register of significant "
        "beneficial owners and files it with the Registrar.\n\n"
        "A company can require any member it believes holds such an interest to "
        "answer. If they do not, it applies to the Tribunal, which can freeze the "
        "shares altogether: no transfer, no dividend, no vote.\n\n"
        "Making a false declaration is fraud under section 447."
    ),
    '91': ("A company can close its register of members or security holders for a period, typically so it can "
           "fix who is entitled to a dividend or to vote.\n\n"
           "It must give at least seven days' notice, and cannot close the register for more than thirty days at "
           "a time or forty-five days in a year."),
    '92': ("The annual return is the company's yearly statement of what it is and who runs it.\n\n"
           "It covers the registered office, the business, shareholding, changes in members and directors, "
           "meetings held, remuneration of directors and key managerial personnel, and any penalties imposed.\n\n"
           "It is signed by a director and the company secretary, and for larger companies certified by a "
           "practising company secretary. Filing late carries penalties on the company and its officers.\n\n"
           "Along with the financial statements, this is the filing that keeps a company on the register."),
    '93': ("This section no longer exists. It was omitted by the Companies (Amendment) Act, 2017, with effect "
           "from June 2018.\n\n"
           "It used to require a listed company to file a return whenever a promoter's or top shareholder's "
           "stake changed by two per cent or more. That disclosure is now handled by SEBI's own rules for listed "
           "companies rather than by this Act."),
    '94': ("Registers and annual returns are normally kept at the registered office, where members can inspect "
           "them.\n\n"
           "They can be kept somewhere else in the same city if members approve by special resolution and the "
           "Registrar is given advance notice.\n\n"
           "Members and debenture holders may inspect free of charge; anyone else on payment. Refusing "
           "inspection carries a penalty."),
    '95': (
        "A short evidential rule. The registers, their indices and the annual "
        "returns count as prima facie evidence of what they contain.\n\n"
        "In a dispute, that means the register is taken as correct unless someone "
        "proves otherwise. The burden sits with the person challenging it."
    ),
    '96': ("Every company except a One Person Company must hold an annual general meeting each year.\n\n"
           "The first one comes within nine months of the end of the first financial year; after that, within "
           "six months of the year end, and never more than fifteen months after the last one.\n\n"
           "It must be held during business hours, on a day that is not a national holiday, at the registered "
           "office or somewhere in the same city. The Registrar can extend the deadline by up to three months, "
           "but not for the first meeting."),
    '97': ("If a company simply does not hold its annual general meeting, a member can ask the Tribunal to order "
           "one.\n\n"
           "The Tribunal can call the meeting, direct how it is to be held, and even rule that a meeting of one "
           "member present in person or by proxy counts as a valid general meeting.\n\n"
           "A meeting held on that order is treated as the company's annual general meeting."),
    '98': ("Where it has become impracticable to call or conduct any other meeting, the Tribunal can step in.\n\n"
           "It can order the meeting to be held and give directions about how, including the one-member rule. It "
           "acts on its own motion, or on the application of a director or a member entitled to vote."),
    '99': ("The penalty for failing to hold a meeting required by sections 96 to 98, or to obey the Tribunal's "
           "directions about one.\n\n"
           "The company and every officer in default face a fine of up to one lakh rupees, and a further five "
           "thousand a day for each day the default continues."),
    '100': (
        "An extraordinary general meeting is any general meeting that is not the "
        "annual one. It is called when something cannot wait a year.\n\n"
        "The Board can call one whenever it sees fit, and must call one if members "
        "holding at least one tenth of the paid-up voting capital requisition it.\n\n"
        "If the Board does not proceed within twenty-one days of a valid "
        "requisition, the requisitionists can call the meeting themselves within "
        "three months, and the company must reimburse their expenses out of the "
        "fees owed to the defaulting directors."
    ),
    '101': (
        "A general meeting needs at least twenty-one clear days' notice, in writing "
        "or electronically.\n\n"
        "The notice states the place, date, time and the business to be transacted, "
        "and goes to every member, legal representative of a deceased member, "
        "assignee of an insolvent member, auditor and director.\n\n"
        "Shorter notice is possible if enough members agree: ninety-five per cent "
        "for an extraordinary general meeting, and for an annual general meeting "
        "the consent of ninety-five per cent of those entitled to vote. An "
        "accidental failure to give notice to someone does not invalidate the "
        "meeting."
    ),
    '102': (
        "For any item of special business, the notice must be accompanied by a "
        "statement setting out the material facts: what the item really involves, "
        "and the nature and extent of any interest held by a director, manager, key "
        "managerial personnel or their relatives.\n\n"
        "The point is that nobody votes blind, and nobody hides a personal stake in "
        "what they are asking shareholders to approve.\n\n"
        "If a benefit reaches a promoter or director because a fact was left out, "
        "they must compensate the company for it."
    ),
    '103': ("Quorum is the minimum attendance a meeting needs to be valid.\n\n"
            "For a public company it rises with size: five members present in person where there are up to a "
            "thousand members, fifteen up to five thousand, and thirty beyond that. For a private company, two "
            "members present.\n\n"
            "If quorum is not there within half an hour, a meeting called by requisition is cancelled; any other "
            "meeting stands adjourned to the same day next week. If quorum fails again, those present are the "
            "quorum."),
    '104': ("Unless the articles say otherwise, the members present elect one of themselves as chairman by a "
            "show of hands.\n\n"
            "If a poll is demanded on that election, it is taken immediately, and the chairman elected on the "
            "show of hands continues until the poll result is known."),
    '105': (
        "A member entitled to attend and vote can appoint a proxy to attend and "
        "vote for them.\n\n"
        "A proxy cannot speak at the meeting, and can only vote on a poll, not on a "
        "show of hands, unless the company has no share capital. The proxy form has "
        "to reach the company at least forty-eight hours before the meeting.\n\n"
        "One person cannot act as proxy for more than fifty members, or for members "
        "holding more than ten per cent of the voting capital. Every notice of a "
        "meeting must tell members, prominently, that they have this right."
    ),
    '106': ("The articles may bar a member from voting while calls on their shares are unpaid, or where the "
            "company has exercised a lien over the shares.\n\n"
            "Apart from those grounds, no other restriction may be imposed. A member who votes cannot be "
            "stopped from splitting their votes on the same resolution."),
    '107': (
        "The default method of voting at a general meeting is a show of hands: one "
        "person, one hand, regardless of shareholding.\n\n"
        "The chairman's declaration of the result, recorded in the minutes, is "
        "conclusive proof unless a poll is demanded under section 109 or the voting "
        "is done electronically."
    ),
    '108': ("A short enabling section. The Central Government can prescribe which classes of company must let "
            "members vote by electronic means, and how.\n\n"
            "It is what makes remote e-voting possible for listed and larger companies, so a shareholder does "
            "not have to travel to vote."),
    '109': ("A poll replaces the show of hands with voting by shareholding, so a large holder's vote counts for "
            "what it is worth.\n\n"
            "The chairman can order one, and must order one if it is demanded by members holding at least a "
            "tenth of the voting power or shares on which at least five lakh rupees is paid up.\n\n"
            "A poll on adjournment or on the chairman's election is taken at once. Any other poll is taken "
            "within forty-eight hours. A demand can be withdrawn by the person who made it."),
    '110': ("Some business must be transacted by postal ballot rather than at a meeting, and the Central "
            "Government says which.\n\n"
            "The company sends a notice with the draft resolution and a form, and members return it or vote "
            "electronically. A resolution passed by postal ballot counts as if it had been passed at a properly "
            "held general meeting.\n\n"
            "Ordinary business, and anything on which the law requires the auditors or directors to be heard, "
            "cannot go to a postal ballot."),
    '111': ("Members are not limited to voting on what the Board puts in front of them.\n\n"
            "On a requisition by members holding the same stake needed to call an extraordinary general meeting, "
            "the company must give notice of a resolution they propose, and circulate a statement of up to a "
            "thousand words about any matter to be dealt with at the meeting.\n\n"
            "The requisitionists pay the cost unless the company resolves otherwise. The company can refuse if "
            "the Tribunal agrees the right is being abused to secure needless publicity or defame someone."),
    '112': ("Where the President of India or a Governor of a State is a member of a company, they may appoint "
            "someone to represent them at meetings.\n\n"
            "That representative has all the rights an individual member would have, including the right to "
            "appoint a proxy."),
    '113': (
        "A company or other body corporate cannot personally attend a meeting, so "
        "it authorises a representative by resolution of its board.\n\n"
        "That person can exercise all the powers the body corporate itself would "
        "have: speaking, voting on a show of hands, and appointing a proxy.\n\n"
        "The same applies where a body corporate is a creditor and attends a "
        "meeting of creditors."
    ),
    '114': (
        "The Act's two levels of shareholder approval.\n\n"
        "An ordinary resolution passes if the votes in favour outnumber the votes "
        "against. A special resolution needs at least three times as many votes for "
        "as against (the three-quarters majority), and the notice must have said "
        "that it is being proposed as a special resolution.\n\n"
        "Which one applies is set by the section dealing with the subject, which is "
        "why the distinction runs through the whole Act."
    ),
    '115': (
        "Certain resolutions need special notice, for example removing an auditor "
        "or a director before their term ends.\n\n"
        "Members holding at least one per cent of the voting power, or shares on "
        "which five lakh rupees is paid up, give the company notice of their "
        "intention, and the company then notifies the members."
    ),
    '116': ("A resolution passed at an adjourned meeting is treated as having been passed on the day it was "
            "actually passed, not backdated to the original meeting.\n\n"
            "It settles what would otherwise be an argument about which date governs the resolution's effect."),
    '117': ("Certain resolutions and agreements have to be filed with the Registrar within thirty days, so they "
            "become part of the public record.\n\n"
            "They include every special resolution, resolutions the members agreed to unanimously that would "
            "otherwise need a special resolution, board resolutions on borrowing and investment powers, and "
            "resolutions to wind up voluntarily.\n\n"
            "Failing to file carries penalties on the company and its officers. Banking companies do not have to "
            "file resolutions about ordinary lending."),
    '118': ("Minutes are the official record of what a meeting decided, and this section makes keeping them "
            "compulsory.\n\n"
            "Every general meeting, board meeting, committee meeting and postal ballot resolution must be minuted "
            "within thirty days, in books kept for the purpose, with pages numbered consecutively.\n\n"
            "Minutes must be a fair and correct summary. The chairman decides what goes in, and can leave out "
            "anything defamatory, irrelevant or detrimental to the company. Once signed, they are evidence that "
            "the meeting happened and the resolutions were passed.\n\n"
            "Tampering with them is an offence, and the secretarial standards on minutes must be followed."),
    '119': (
        "Members can inspect the minute books of general meetings free of charge "
        "during business hours, and ask for copies within seven days on payment.\n\n"
        "Refusing inspection carries a penalty, and the Tribunal can order the "
        "inspection or the copy to be provided immediately.\n\n"
        "The right covers general meetings, not board meetings: board minutes are "
        "not open to members."
    ),
    '120': (
        "Anything a company must keep or allow to be inspected (records, registers, "
        "minutes, returns) may be kept in electronic form instead of on paper.\n\n"
        "It is what allows a modern company to run without physical registers, "
        "subject to the manner prescribed by rules."
    ),
    '121': ("Every listed public company must prepare a report on each annual general meeting, confirming that "
            "the meeting was called, held and conducted as the Act requires.\n\n"
            "The report goes to the Registrar within thirty days. Failing to file it carries penalties on the "
            "company and on the officers in default."),
    '122': (
        "A One Person Company has one member, so most of the machinery of meetings "
        "makes no sense for it.\n\n"
        "Sections 98 and 100 to 111 do not apply. It need not hold an annual "
        "general meeting at all.\n\n"
        "Instead, the member simply communicates the resolution, enters it in the "
        "minutes book, signs and dates it, and that is the date the meeting is "
        "treated as having been held. Where the company has one director, a board "
        "resolution works the same way."
    ),

    # ── Chapter VIII — Declaration and payment of dividend ───────────────────
    '123': ("Dividend is a share of profit, and this section controls where it can come from.\n\n"
            "It may be paid out of the year's profits after providing for depreciation, out of profits from "
            "previous years left undistributed, or out of money the government has provided for the purpose. "
            "Capital cannot be used.\n\n"
            "Where profits are inadequate, a company can dip into free reserves, but only on prescribed terms. "
            "A company that has not repaid deposits or their interest cannot declare a dividend at all.\n\n"
            "Dividend goes to a separate bank account within five days of declaration, and interim dividend is "
            "declared by the Board out of surplus or the current year's profits."),
    '124': (
        "Dividend that is declared but not claimed does not stay with the company.\n\n"
        "Anything unpaid or unclaimed thirty days after declaration goes into a "
        "special Unpaid Dividend Account within seven days. The company publishes "
        "the list of names on its website.\n\n"
        "Money still unclaimed after seven years goes to the Investor Education and "
        "Protection Fund, and so do the shares it relates to. The shareholder can "
        "still claim them back from the Fund, which is why the transfer is not a "
        "forfeiture."
    ),
    '125': ("The Investor Education and Protection Fund is where unclaimed investor money ends up.\n\n"
            "It receives unpaid dividends, matured deposits and debentures, application money due for refund, "
            "and the interest on all of them, once seven years have passed.\n\n"
            "The Fund is used to refund claimants who come forward, to promote investor education and awareness, "
            "and to reimburse the legal costs of class actions brought by members or depositors.\n\n"
            "It is administered by an authority appointed by the Central Government and audited by the "
            "Comptroller and Auditor-General."),
    '126': ("Where a share transfer has been lodged with the company but not yet registered, the dividend and "
            "any rights or bonus shares are held in abeyance.\n\n"
            "The company keeps the dividend in the Unpaid Dividend Account unless the registered holder "
            "authorises paying it to the transferee.\n\n"
            "It stops the money going to the wrong person while the paperwork is still moving."),
    '127': (
        "Declaring a dividend and then not paying it is an offence, not merely a "
        "debt.\n\n"
        "If the dividend is not paid or the warrant not posted within thirty days "
        "of declaration, every director who knew about the default can face "
        "imprisonment of up to two years and a fine of at least one thousand rupees "
        "for each day it continues. The company pays eighteen per cent interest.\n\n"
        "There are defences: where the failure was the shareholder's own doing, or "
        "a lawful adjustment, or a dispute over entitlement, or where it was not "
        "the company's fault."
    ),

    # ── Chapter IX — Accounts of companies ───────────────────────────────────
    '128': ("Every company keeps proper books of account at its registered office, showing all money received "
            "and spent, all sales and purchases, its assets and liabilities.\n\n"
            "They can be kept electronically, and at another place in India if the Registrar is told. Books must "
            "be preserved for at least eight financial years.\n\n"
            "Directors can inspect them. Keeping them badly is not a paperwork slip: officers in default face a "
            "fine, and books are the foundation everything else in this Chapter rests on."),
    '129': ("Financial statements must give a true and fair view of the company's affairs and follow the "
            "accounting standards.\n\n"
            "The Board lays them before the annual general meeting each year. Where a company has subsidiaries, "
            "associates or joint ventures, it also prepares consolidated statements covering the whole group.\n\n"
            "\"True and fair\" is the legal standard: statements that technically comply with a standard but "
            "leave a misleading impression do not meet it."),
    '129A': ("A short enabling section. The Central Government can require prescribed classes of unlisted "
             "companies to prepare financial results during the year, not just at the end of it.\n\n"
             "Those results must be approved by the Board, audited or reviewed, and filed with the Registrar. It "
             "brings some unlisted companies closer to the quarterly rhythm listed ones already follow."),
    '130': (
        "Accounts once approved are normally final. This section is the narrow "
        "exception.\n\n"
        "A court or the Tribunal can order a company to re-open its books and "
        "recast its financial statements, but only on an application by the Central "
        "Government, an income-tax authority, SEBI, another regulator, or a person "
        "the Tribunal permits.\n\n"
        "The grounds are serious: the accounts were prepared fraudulently, or the "
        "company's affairs were mismanaged and the accounts cannot be relied on. "
        "Books cannot be re-opened beyond eight financial years back."
    ),
    '131': ("Where the directors themselves realise the accounts or the Board's report do not comply with the "
            "Act, they can revise them voluntarily.\n\n"
            "It needs the Tribunal's approval, and the Tribunal hears the Central Government and the income-tax "
            "authorities first. Revision is allowed only for the three preceding financial years, and only once "
            "in a year.\n\n"
            "The point is that a company can correct itself without waiting to be caught, but not quietly."),
    '132': (
        "This constitutes the National Financial Reporting Authority: the regulator "
        "that oversees auditors and accounting standards.\n\n"
        "It recommends accounting and auditing standards to the Central Government, "
        "monitors compliance, and oversees the quality of the audit profession.\n\n"
        "It can investigate professional misconduct by chartered accountants and "
        "firms, and where it finds misconduct it can impose penalties and debar a "
        "member or firm from practice for up to ten years. Its proceedings carry "
        "the powers of a civil court."
    ),
    '133': (
        "The Central Government prescribes the accounting standards, on the "
        "recommendation of the Institute of Chartered Accountants of India and in "
        "consultation with the National Financial Reporting Authority.\n\n"
        "It is the section that gives the standards their legal force. Without it "
        "they would be professional guidance rather than law."
    ),
    '134': (
        "This section covers what goes out with the accounts: the Board's report.\n\n"
        "The financial statements are approved by the Board and signed by the "
        "chairperson or two directors, including the managing director, along with "
        "the chief executive, chief financial officer and company secretary where "
        "appointed.\n\n"
        "The Board's report must cover the state of the company's affairs, dividend "
        "recommended, reserves, material changes since the year end, conservation "
        "of energy, risk management, related party contracts and corporate social "
        "responsibility.\n\n"
        "It also carries the directors' responsibility statement: a signed "
        "declaration that the accounts were properly prepared and that internal "
        "controls were adequate."
    ),
    '135': ("Corporate social responsibility is a spending obligation, not a suggestion.\n\n"
            "A company with net worth of five hundred crore or more, turnover of a thousand crore or more, or "
            "net profit of five crore or more in a financial year must form a CSR Committee of the Board with at "
            "least one independent director.\n\n"
            "It must spend at least two per cent of its average net profits of the preceding three years on the "
            "activities listed in Schedule VII. If it does not, the Board explains why in its report.\n\n"
            "Unspent money attached to an ongoing project moves to a special account and must be used within "
            "three years; anything else goes to a fund named in Schedule VII."),
    '136': ("A member is entitled to see the accounts before the meeting that adopts them.\n\n"
            "The financial statements, the auditor's report and every document to be laid at the annual general "
            "meeting must be sent to every member, trustee for debenture holders and other entitled person at "
            "least twenty-one days beforehand.\n\n"
            "Listed companies also place them on their website. A company with a subsidiary must make the "
            "subsidiary's accounts available too."),
    '137': ("The accounts do not stay inside the company. A copy of the financial statements, adopted at the "
            "annual general meeting, goes to the Registrar within thirty days.\n\n"
            "If they were not adopted, they are still filed as unadopted, and the adopted set follows within "
            "thirty days of the adjourned meeting.\n\n"
            "Filing late carries penalties on the company, on the managing director or the director responsible, "
            "and on the chief financial officer."),
    '138': (
        "Prescribed classes of company must appoint an internal auditor: a "
        "chartered accountant, cost accountant, or another professional the Board "
        "decides on.\n\n"
        "The internal auditor checks the company's own systems and controls as it "
        "goes along, which is a different job from the statutory audit at the end "
        "of the year."
    ),

    # ── Chapter X — Audit and auditors ───────────────────────────────────────
    '139': (
        "How a company gets its auditor, and for how long.\n\n"
        "At the first annual general meeting a company appoints an auditor to hold "
        "office until the conclusion of the sixth annual general meeting: a "
        "five-year term, ratified as prescribed.\n\n"
        "Listed and prescribed companies must rotate: an individual auditor for one "
        "term of five years, an audit firm for two terms of five years, and then a "
        "cooling-off of five years before returning. The idea is that familiarity "
        "between auditor and company should not be allowed to set.\n\n"
        "The first auditor is appointed by the Board within thirty days of "
        "incorporation, and a casual vacancy is filled by the Board, or by the "
        "members if the vacancy came from a resignation."
    ),
    '140': ("Getting rid of an auditor is deliberately hard, because an auditor who can be dismissed easily "
            "cannot report honestly.\n\n"
            "Removal before the term ends needs a special resolution and the Central Government's prior "
            "approval, and the auditor must be given a chance to be heard.\n\n"
            "A resigning auditor files a statement of the reasons with the company and the Registrar within "
            "thirty days. Where the Tribunal is satisfied an auditor acted fraudulently or colluded with the "
            "company, it can order a change of auditor, and that auditor cannot be appointed by any company for "
            "five years."),
    '141': ("Who may be an auditor, and who may not.\n\n"
            "Only a chartered accountant, or a firm where the majority of partners practising in India are "
            "chartered accountants, is eligible.\n\n"
            "Disqualified are: a body corporate other than an LLP, an officer or employee of the company, a "
            "partner or employee of such a person, anyone holding securities in the company or indebted to it "
            "beyond the prescribed limit, anyone with a business relationship with it, a relative of a director, "
            "and a person already auditing twenty companies.\n\n"
            "A person convicted of fraud cannot be appointed for ten years."),
    '142': (
        "The auditor's fee is fixed in general meeting, or in the manner the "
        "members decide there, not by the management the auditor is checking.\n\n"
        "The first auditor's fee can be fixed by the Board. The fee includes "
        "out-of-pocket expenses, but not payment for other services rendered at the "
        "company's request."
    ),
    '143': (
        "This is the heart of the audit: what an auditor may do and must do.\n\n"
        "The auditor has a right of access at all times to the company's books and "
        "vouchers, wherever they are kept, and can require information from "
        "officers. For a holding company, the same access extends to subsidiaries "
        "and associates.\n\n"
        "The report must say whether the accounts give a true and fair view, "
        "whether the company has adequate internal financial controls, and answer a "
        "list of specific questions including whether loans made are prejudicial to "
        "the company's interests.\n\n"
        "The duty that matters most is reporting fraud. Where an auditor has reason "
        "to believe an offence involving fraud is being committed, they must report "
        "it: to the Central Government above the prescribed amount, and to the "
        "audit committee or Board below it. Failing to report is itself punishable."
    ),
    '144': ("An auditor cannot audit work they did themselves, so this section lists the services they may not "
            "provide to the company, its holding company or its subsidiary.\n\n"
            "Barred are accounting and book-keeping, internal audit, design of financial information systems, "
            "actuarial services, investment advisory, investment banking, outsourced financial services and "
            "management services.\n\n"
            "Anything else needs the approval of the Board or the audit committee."),
    '145': ("The person appointed as auditor signs the audit report personally.\n\n"
            "Qualifications, observations or comments on financial matters in that report must be read out at "
            "the general meeting, and are open to inspection by any member. An adverse remark cannot be buried "
            "in a document nobody reads aloud."),
    '146': ("Auditors receive notice of every general meeting and are entitled to attend, either personally or "
            "through an authorised representative who is qualified to be an auditor.\n\n"
            "They have the right to be heard at the meeting on any part of the business that concerns them as "
            "auditor. Unless the company exempts them, attendance is expected."),
    '147': ("The penalties for breaking the audit provisions.\n\n"
            "A company in contravention faces a fine, and its officers in default a fine and possible "
            "imprisonment. An auditor who contravenes sections 139 to 146 faces a fine from twenty-five thousand "
            "to five lakh rupees, or four times the audit fee, whichever is less.\n\n"
            "Where the auditor acted knowingly or wilfully with intent to deceive, it becomes imprisonment of up "
            "to one year plus a larger fine, and the auditor must refund the fee and pay damages. Where a firm's "
            "partner acted fraudulently, the firm is jointly and severally liable."),
    '148': ("Some companies must audit not just their money but their costs.\n\n"
            "For prescribed classes engaged in production, processing, manufacturing or mining, the Central "
            "Government can direct that particulars of cost be included in the books, and order a cost audit.\n\n"
            "The cost audit is done by a cost accountant, appointed by the Board, and the report goes to the "
            "Board and then to the Central Government. The auditor of the accounts cannot do the cost audit."),

    # ── Chapter XI — Appointment and qualifications of directors ─────────────
    '149': (
        "Every company has a Board made up of individuals, never another company.\n\n"
        "The minimum is three directors for a public company, two for a private one "
        "and one for a One Person Company; the maximum is fifteen, and more than "
        "that needs a special resolution.\n\n"
        "Every company must have at least one director who stayed in India for 182 "
        "days or more in the previous year. Listed companies must have at least one "
        "woman director and at least a third of the Board independent.\n\n"
        "The section defines what independence means (no pecuniary relationship, no "
        "relatives among the directors, no past employment) and independent "
        "directors are not entitled to stock options and can serve two consecutive "
        "five-year terms at most."
    ),
    '150': ("Independent directors can be picked from a data bank maintained by an approved institute, holding "
            "the names and qualifications of eligible people.\n\n"
            "The company remains responsible for checking that the person it appoints is suitable, and the "
            "appointment is approved by the members at a general meeting."),
    '151': (
        "A listed company may have one director elected by its small shareholders: "
        "those holding shares of nominal value of twenty thousand rupees or less.\n\n"
        "It gives the smallest investors a seat rather than leaving the Board "
        "entirely to the large holders who can outvote them."
    ),
    '152': (
        "The general rules for appointing directors.\n\n"
        "Where the articles are silent, the individual subscribers to the "
        "memorandum are the first directors until the first annual general meeting. "
        "Every director is appointed by the members in general meeting, must have a "
        "Director Identification Number, and must give written consent, which the "
        "company files with the Registrar.\n\n"
        "In a public company, at least two-thirds of the directors are liable to "
        "retire by rotation, and a third of them retire at each annual general "
        "meeting: the longest-serving first."
    ),
    '153': ("Anyone who intends to be a director applies to the Central Government for a Director Identification "
            "Number, in the prescribed form and with the prescribed fee.\n\n"
            "The DIN is the permanent identifier that follows a person across every company they serve, which is "
            "what makes disqualification enforceable."),
    '154': ("The Central Government allots the Director Identification Number within one month of receiving the "
            "application.\n\n"
            "A short procedural section, but it is the step that turns an applicant into someone eligible to be "
            "appointed."),
    '155': ("No one may hold more than one Director Identification Number.\n\n"
            "A second number would let a disqualified person reappear as somebody new, which is exactly what the "
            "single-number rule prevents."),
    '156': ("Every existing director must tell all the companies where they are a director of their DIN, within "
            "one month of receiving it.\n\n"
            "It is how the number reaches the company's own records and, from there, the public register."),
    '157': ("Once a director gives their DIN, the company passes it to the Registrar within fifteen days.\n\n"
            "Failure carries a penalty on the company and on every officer in default. The chain is deliberate: "
            "person to company, company to Registrar, so the identity is verifiable at both ends."),
    '158': ("Whenever a person or company files a return, information or particulars under this Act that relate "
            "to a director, the DIN must be mentioned.\n\n"
            "It makes every filing traceable to a specific individual rather than to a common name."),
    '159': (
        "The penalty for failing to comply with the DIN provisions: sections 152, "
        "155 and 156.\n\n"
        "The individual or director in default faces a penalty of up to fifty "
        "thousand rupees, and a further five hundred rupees for each day the "
        "default continues."
    ),
    '160': ("Someone who is not a retiring director can still stand for the Board.\n\n"
            "They, or a member proposing them, give the company at least fourteen days' notice before the "
            "meeting along with a deposit of one lakh rupees. The deposit comes back if the person is elected or "
            "gets more than twenty-five per cent of the votes cast.\n\n"
            "The deposit is not required for an independent director or a person recommended by the Board."),
    '161': ("Three ways a director can join the Board between general meetings, if the articles allow.\n\n"
            "An additional director can be appointed by the Board, but only holds office until the next annual "
            "general meeting. An alternate director can be appointed to act for a director absent from India for "
            "at least three months. A nominee director can be appointed by a financial institution, the "
            "government or under an agreement.\n\n"
            "The Board can also fill a casual vacancy caused by a director leaving before their term ends."),
    '162': ("At a general meeting, two or more directors cannot be appointed by a single resolution.\n\n"
            "Each appointment is voted on separately, unless the members first agree unanimously to do it "
            "together. A resolution passed in breach of this is void.\n\n"
            "It stops a Board being presented as a package, where members must accept an unwanted candidate to "
            "get a wanted one."),
    '163': (
        "A company's articles may provide for at least two-thirds of its directors "
        "to be appointed by proportional representation, by single transferable "
        "vote or cumulative voting.\n\n"
        "Under ordinary majority voting, a group holding just over half the shares "
        "elects the entire Board. Proportional representation lets a substantial "
        "minority elect someone. Those appointments are made once every three "
        "years."
    ),
    '164': ("The list of things that stop a person being a director.\n\n"
            "Unsoundness of mind, undischarged insolvency, a pending insolvency application, conviction for an "
            "offence with a sentence of six months or more in the last five years, a court order disqualifying "
            "them, unpaid calls on shares for six months, and conviction for related party dealings in the last "
            "five years.\n\n"
            "The one that catches most people is sub-section (2): a director of a company that has failed to "
            "file financial statements or annual returns for three continuous years, or failed to repay deposits "
            "or debentures for a year, cannot be reappointed there or appointed anywhere else for five years."),
    '165': ("A person may hold directorships in up to twenty companies, and of those no more than ten may be "
            "public companies.\n\n"
            "The members can set a lower number for their own company by special resolution.\n\n"
            "Someone over the limit must resign from the excess within a year. Continuing beyond that carries a "
            "penalty of two thousand rupees a day, and there is a ceiling on the total."),
    '166': ("The statutory statement of what a director owes the company.\n\n"
            "A director must act in accordance with the articles, in good faith to promote the objects of the "
            "company for the benefit of its members as a whole, and in the best interests of the company, its "
            "employees, the shareholders, the community and the environment.\n\n"
            "They must exercise reasonable care, skill and independent judgement, must not put themselves in a "
            "position where their interest conflicts with the company's, must not make any undue gain, and must "
            "not assign their office to someone else.\n\n"
            "A director who makes an undue gain has to hand it back to the company."),
    '167': ("When a director's seat empties automatically, without anyone voting.\n\n"
            "It happens on incurring a disqualification, on missing every Board meeting for twelve months, on "
            "breaching the related-party rules in section 184 or 188, on being disqualified by a court or "
            "Tribunal order, on conviction with a sentence of six months or more, and on being removed under the "
            "Act.\n\n"
            "Someone who carries on acting as a director after their office has become vacant faces imprisonment "
            "of up to a year or a fine, or both."),
    '168': ("A director resigns by giving written notice to the company, and the resignation takes effect from "
            "the date the company receives it or a later date stated in it.\n\n"
            "The Board takes note, the company tells the Registrar, and the resignation appears in the next "
            "Board's report. The director may also send a copy with reasons to the Registrar themselves.\n\n"
            "Resigning does not wipe the slate: a director stays liable for offences committed while in office."),
    '169': ("Members can remove a director by ordinary resolution before their term ends, after giving the "
            "director a reasonable opportunity of being heard.\n\n"
            "A director appointed by the Tribunal under section 242 cannot be removed this way, and neither can "
            "one appointed by proportional representation under section 163.\n\n"
            "The director has the right to be heard at the meeting, and to have their written representation "
            "circulated to members. If it arrives too late, they can require it to be read out."),
    '170': (
        "Every company keeps a register at its registered office of its directors "
        "and key managerial personnel: their particulars and their shareholding, "
        "including in the holding, subsidiary and associate companies.\n\n"
        "A return of the register and of any change in it goes to the Registrar "
        "within thirty days."
    ),
    '171': ("The register of directors and key managerial personnel is open to members for inspection during "
            "business hours, free of charge, and they can take extracts.\n\n"
            "It must also be kept open at the annual general meeting and made accessible to anyone attending. "
            "Refusing inspection carries a penalty, and the Tribunal can order it immediately."),
    '172': ("The residual penalty for this Chapter. Where a company breaks any provision about directors and no "
            "specific punishment is set out for it, the company and every officer in default face a penalty of "
            "fifty thousand rupees, and five hundred rupees a day while it continues, up to a ceiling."),

    # ── Chapter XII — Meetings of Board and its powers ───────────────────────
    '173': (
        "The Board must meet, and this section sets the rhythm.\n\n"
        "The first meeting comes within thirty days of incorporation. After that, "
        "at least four meetings a year, with no more than one hundred and twenty "
        "days between two of them.\n\n"
        "Meetings need at least seven days' notice in writing. Directors can take "
        "part by video conference or other audio-visual means, though certain "
        "sensitive items (approving accounts, a merger) may be barred from being "
        "decided that way.\n\n"
        "A One Person Company, small company or dormant company needs only one "
        "meeting in each half of the year, at least ninety days apart."
    ),
    '174': (
        "Quorum for a Board meeting is one-third of the total strength or two "
        "directors, whichever is higher.\n\n"
        "Directors joining by video conference count towards it. If interested "
        "directors have to be excluded and the remaining number falls below quorum, "
        "those left, if two or more, become the quorum.\n\n"
        "Where a meeting cannot be held for want of quorum, it stands adjourned to "
        "the same day, time and place next week."
    ),
    '175': (
        "Not every Board decision needs a meeting. A resolution can be passed by "
        "circulation. The draft is sent to every director at their registered "
        "address and approved by a majority.\n\n"
        "But if at least one-third of the directors want the matter decided at a "
        "meeting, it has to be. And a circulated resolution must still be noted at "
        "the next Board meeting and recorded in the minutes."
    ),
    '176': (
        "A safety net for third parties. If it later turns out a director's "
        "appointment was invalid or had ended, the acts they did in the meantime "
        "are still valid.\n\n"
        "Someone dealing with a company cannot be expected to audit its internal "
        "appointments. The section stops that being a way to escape a contract, "
        "though it does not validate acts done after the defect was known."
    ),
    '177': (
        "Every listed public company and prescribed classes must have an audit "
        "committee of at least three directors, a majority of them independent, and "
        "a majority able to read financial statements.\n\n"
        "It recommends the appointment and remuneration of auditors, reviews the "
        "financial statements and the auditor's report, examines related party "
        "transactions, evaluates internal controls, and can call for outside "
        "professional advice.\n\n"
        "It also runs the vigil mechanism (the whistle-blower channel), which "
        "prescribed companies must establish, with safeguards against victimisation "
        "and direct access to the committee's chairperson."
    ),
    '178': ("Two more committees for listed public companies and prescribed classes.\n\n"
            "The Nomination and Remuneration Committee, of three or more non-executive directors with at least "
            "half independent, identifies who is fit to be a director, evaluates performance and frames the "
            "remuneration policy for directors, key managerial personnel and other employees.\n\n"
            "The Stakeholders Relationship Committee is required where a company has more than a thousand "
            "shareholders, debenture holders or deposit holders, and deals with their grievances."),
    '179': ("The Board can exercise every power the company itself has, subject to the Act and the articles.\n\n"
            "Some powers can only be exercised at a Board meeting, by resolution: calls on shares, buy-back "
            "under section 68, issuing securities, borrowing, investing the company's funds, granting loans, "
            "approving financial statements and the Board's report, diversifying the business, approving a "
            "merger, and taking over another company.\n\n"
            "Certain of those can be delegated to a committee, the managing director or the manager, on terms "
            "the Board sets."),
    '180': (
        "Four things the Board cannot do without the members' consent by special "
        "resolution.\n\n"
        "Selling or leasing the whole or substantially the whole of an undertaking. "
        "Investing the compensation from a compulsory acquisition in anything other "
        "than trust securities. Borrowing beyond the company's paid-up capital, "
        "free reserves and securities premium taken together, with temporary bank "
        "loans in the ordinary course excepted. And giving time or waiving "
        "repayment of a debt owed by a director.\n\n"
        "A borrowing beyond the limit is not valid against the lender unless the "
        "lender did not know."
    ),
    '181': ("The Board may contribute to genuine charitable funds.\n\n"
            "But if the total in a financial year exceeds five per cent of the company's average net profits for "
            "the three preceding years, prior permission of the members in general meeting is needed."),
    '182': ("Political contributions, and the limits on them.\n\n"
            "A government company cannot contribute at all, and neither can a company less than three years old. "
            "Any other company can, but only with a Board resolution.\n\n"
            "Contributions must be made only by a route other than cash, and disclosed in the profit and loss "
            "account. Contravening carries a fine of up to five times the amount contributed, and imprisonment "
            "of up to six months for officers in default."),
    '183': (
        "A company can contribute to the National Defence Fund or any other fund "
        "the Central Government approves for national defence.\n\n"
        "This one is deliberately unrestricted, with no ceiling, and the Board or "
        "anyone exercising its powers can decide it. The total contributed in a "
        "year is disclosed in the profit and loss account."
    ),
    '184': ("Every director must disclose their interest.\n\n"
            "At the first Board meeting they attend, and at the first meeting of each financial year, and "
            "whenever their interests change, a director discloses their concern or interest in any company, "
            "firm or other body.\n\n"
            "Where a contract is proposed with a body in which a director is interested, they must disclose it "
            "at the meeting and must not take part in the discussion or the vote. A contract entered in breach "
            "is voidable at the company's option, and the director faces a penalty."),
    '185': ("A company generally may not lend to its own directors, or to anyone connected with them, or give a "
            "guarantee or security for their borrowing.\n\n"
            "The prohibition covers directors of the company and of its holding company, their partners and "
            "relatives, and firms in which they are partners.\n\n"
            "A company can lend to a person in whom a director is interested if the members approve by special "
            "resolution and the loan is used for the borrowing company's principal business. There are "
            "exceptions for a managing or whole-time director under a scheme available to all employees, and for "
            "companies whose ordinary business is lending."),
    '186': ("Limits on how far a company can lend, invest, or guarantee for others.\n\n"
            "Investments are normally made through no more than two layers of investment companies. Loans, "
            "guarantees and securities to any other body corporate are capped at sixty per cent of paid-up "
            "capital, free reserves and securities premium, or one hundred per cent of free reserves and "
            "securities premium, whichever is more.\n\n"
            "Going beyond needs a special resolution. The interest charged cannot be below the yield on "
            "government securities of comparable tenure, and a company in default on deposits cannot lend at "
            "all. Every loan, guarantee and investment goes into a register open to members."),
    '187': (
        "A company must hold its investments in its own name.\n\n"
        "It stops assets being parked in a nominee's name where they are hard to "
        "trace and easy to move.\n\n"
        "There are exceptions: shares held through a depository, shares in a "
        "subsidiary held by nominees to meet the minimum member requirement, and "
        "deposits with a bank as security. Where an investment is not held in the "
        "company's own name, the reason goes in a register kept for the purpose."
    ),
    '188': (
        "Related party transactions: deals between a company and people close to "
        "it.\n\n"
        "Sale or purchase of goods or property, leasing, availing or rendering "
        "services, appointing an agent, appointing a related party to an office of "
        "profit, and underwriting the company's securities all need the Board's "
        "consent by resolution at a meeting.\n\n"
        "Beyond prescribed limits, they also need a prior resolution of the "
        "members, and a member who is a related party cannot vote on it. Deals in "
        "the ordinary course of business on an arm's length basis fall outside the "
        "section.\n\n"
        "A contract made without approval is voidable, the director must indemnify "
        "the company for its loss, and in a listed company the officer in default "
        "faces a penalty."
    ),
    '189': ("Every company keeps a register of the contracts and arrangements in which its directors are "
            "interested, with the particulars of each.\n\n"
            "The register is placed before the next Board meeting and signed by the directors present. It is "
            "kept at the registered office and is open to members, who can take extracts.\n\n"
            "It is the written trail behind section 184's disclosure duty."),
    '190': (
        "Where a company has a contract of service with a managing or whole-time "
        "director, it keeps a copy at its registered office, or a written "
        "memorandum of the terms if the contract is not in writing.\n\n"
        "Members can inspect it without charge. A private company is exempt."
    ),
    '191': (
        "A director cannot take a personal payment for loss of office in connection "
        "with the transfer of the company's undertaking, property or shares, unless "
        "the members approve it.\n\n"
        "The concern is a director being quietly bought off to support a deal that "
        "is not in the company's interest.\n\n"
        "Where the payment is made without approval, the money is held in trust for "
        "the company, or, where it relates to a share transfer, for the "
        "shareholders who sold."
    ),
    '192': ("A company cannot enter into an arrangement to buy an asset from a director, or sell one to them, "
            "for consideration other than cash, unless the members approve it in general meeting.\n\n"
            "The same applies to directors of the holding, subsidiary or associate company, and to people "
            "connected with them. The notice of the meeting must include a valuation of the asset by a "
            "registered valuer.\n\n"
            "An arrangement made without approval is voidable at the company's option."),
    '193': ("A One Person Company where the sole member is also the sole director presents an obvious problem: "
            "there is nobody on the other side of the table.\n\n"
            "So where such a company contracts with that member, and the contract is not in the ordinary course "
            "of business, the terms must be recorded in the minutes of the first Board meeting after it.\n\n"
            "The company must also inform the Registrar of every such contract."),
    '194': ("This section no longer exists. It was omitted by the Companies (Amendment) Act, 2017, with effect "
            "from February 2018.\n\n"
            "It used to prohibit directors and key managerial personnel from forward dealing in the company's "
            "securities. That conduct is now dealt with under SEBI's regulations rather than this Act."),
    '195': ("This section no longer exists either. It was omitted at the same time as section 194, in February "
            "2018.\n\n"
            "It contained the Companies Act's own prohibition on insider trading. Insider trading is now governed "
            "entirely by SEBI's Prohibition of Insider Trading Regulations, which is where that subject lives."),

    # ── Chapter XIII — Appointment and remuneration of managerial personnel ──
    '196': (
        "A company cannot have a managing director and a manager at the same time: "
        "the two roles overlap and the Act makes you choose.\n\n"
        "The term is up to five years at a time, and reappointment cannot be made "
        "earlier than one year before the current term expires.\n\n"
        "The person must be at least twenty-one and under seventy, though someone "
        "over seventy can be appointed by special resolution. They must not be an "
        "undischarged insolvent, must not have suspended payment to creditors, and "
        "must not have been convicted of an offence carrying more than six months. "
        "Appointment is approved by the Board and then by the members."
    ),
    '197': ("The ceiling on what a public company can pay its managerial people.\n\n"
            "Total managerial remuneration cannot exceed eleven per cent of net profits. Within that, one "
            "managing or whole-time director or manager is capped at five per cent, and all of them together at "
            "ten per cent; other directors at one per cent where there is a managing director, three per cent "
            "where there is not.\n\n"
            "Paying more needs a resolution of the members, and if the company has defaulted to banks or "
            "debenture holders, their prior approval as well.\n\n"
            "Where profits are inadequate, Schedule V applies. Money paid over the limit has to be refunded, and "
            "the company cannot waive it without approval."),
    '198': ("This is the arithmetic behind section 197: how net profit is worked out for remuneration.\n\n"
            "It says which credits go in and which are left out, and which expenses are deducted and which are "
            "not.\n\n"
            "Profits from the sale of undertakings or immovable property, and unrealised gains on revaluation, "
            "are excluded. Income tax is not deducted; voluntary compensation, damages and legitimate business "
            "expenses are. The point is a consistent figure that cannot be shaped to enlarge a pay packet."),
    '199': ("Where a company has to restate its financial statements because of fraud or non-compliance, it must "
            "claw back what it overpaid.\n\n"
            "Remuneration, including stock options, received by any past or present managing director, "
            "whole-time director, manager or chief executive in excess of what the restated accounts justify has "
            "to be recovered for the two preceding financial years."),
    '200': ("When approving an appointment or a remuneration package, the Central Government or the company must "
            "have regard to a list of factors.\n\n"
            "They include the financial position of the company, the remuneration of comparable people elsewhere, "
            "the person's professional qualifications and experience, responsibilities, past performance, and "
            "the industry standard.\n\n"
            "It exists so a figure can be justified against something other than the Board's own goodwill."),
    '201': (
        "The procedural section for applications to the Central Government under "
        "this Chapter.\n\n"
        "The application must be in the prescribed form, and before it is made the "
        "company must publish a notice in newspapers (one in English and one in the "
        "regional language of the district where the registered office is) inviting "
        "objections from members.\n\n"
        "A copy of the notice goes to the members, and any objections received go "
        "to the government with the application."
    ),
    '202': (
        "A company may compensate a managing director, whole-time director or "
        "manager for loss of office, but not any other director.\n\n"
        "No compensation is payable where the director resigns because of a "
        "reconstruction and is reappointed, where they resign otherwise, where "
        "their office is vacated under section 167, where the company is wound up "
        "through their own fault, or where they were guilty of fraud, breach of "
        "trust or gross negligence.\n\n"
        "The amount cannot exceed the remuneration they would have earned for the "
        "unexpired term, or three years, whichever is shorter."
    ),
    '203': ("Prescribed classes of company must appoint whole-time key managerial personnel: a managing "
            "director or chief executive officer or manager and, where there is none of those, a whole-time "
            "director; a company secretary; and a chief financial officer.\n\n"
            "They are appointed by a Board resolution setting out the terms. A person cannot hold office as key "
            "managerial personnel in more than one company at a time, apart from its subsidiary.\n\n"
            "A vacancy has to be filled within six months. Failing to appoint carries a penalty on the company "
            "and on every director and officer in default."),
    '204': (
        "Every listed company, and prescribed classes of other companies, must "
        "attach a secretarial audit report to the Board's report.\n\n"
        "The audit is carried out by a company secretary in practice, and it "
        "examines whether the company has complied with the applicable laws, not "
        "just the Companies Act.\n\n"
        "The Board must explain in its report any qualification or observation the "
        "secretarial auditor makes. It is the compliance equivalent of a financial "
        "audit."
    ),
    '205': ("What a company secretary is actually for.\n\n"
            "Reporting to the Board on compliance with this Act, the rules and other laws; ensuring the company "
            "follows the applicable secretarial standards; and discharging the other duties prescribed.\n\n"
            "The section makes the role a statutory one rather than an administrative title, which is why the "
            "secretary is one of the key managerial personnel who signs the accounts."),

    # ── Chapter XIV — Inspection, Inquiry and Investigation ──────────────────
    '206': ("The Registrar's first tool when something in a company's filings looks wrong. It can send a "
            "written notice asking for information, an explanation or documents within a set time, and former "
            "officers can be asked about the years they were there.\n\n"
            "If nothing comes back, or the answer is inadequate, the Registrar can call for the books themselves "
            "after recording reasons. Where it hears that the business is run for a fraudulent or unlawful "
            "purpose, or that investors' grievances are being ignored, it can hold an inquiry after hearing the "
            "company. The Central Government can also send in its own inspector.\n\n"
            "Not replying is punishable with a fine of up to one lakh rupees, plus up to five hundred rupees a "
            "day while it continues."),
    '207': ("How an inspection under section 206 is carried out.\n\n"
            "Directors, officers and employees must hand over the documents and give whatever statements and "
            "help the Registrar or inspector asks for. The Registrar or inspector can copy the books, mark them "
            "as inspected, and has a civil court's powers to call for documents, summon people and examine them "
            "on oath.\n\n"
            "A director or officer who disobeys faces up to a year in prison and a fine of twenty-five thousand "
            "to one lakh rupees. A conviction also ends their office and disqualifies them from holding office "
            "in any company."),
    '208': ("After an inspection or inquiry, the Registrar or inspector sends a written report to the Central "
            "Government, with any documents.\n\n"
            "The report can recommend a full investigation into the company's affairs, with reasons. That "
            "recommendation is one of the routes into an investigation under section 210 or section 212."),
    '209': ("Search and seizure. If the Registrar or inspector has reasonable grounds to believe that a "
            "company's books, or papers relating to its directors, key managerial personnel or auditor, are "
            "likely to be destroyed, altered or hidden, they can enter and seize them, but only with an order "
            "from the Special Court.\n\n"
            "The company may take copies first. The papers must be returned within 180 days, though they can be "
            "called back for another 180. The search rules of the Code of Criminal Procedure apply."),
    '210': ("When the Central Government can order a full investigation into a company's affairs: on a report "
            "from the Registrar or inspector under section 208, when the company itself passes a special "
            "resolution asking for one, or in the public interest.\n\n"
            "If a court or the Tribunal orders that a company's affairs ought to be investigated, the Government "
            "has no choice and must order it. It appoints one or more inspectors to carry it out and report "
            "back."),
    '211': ("Sets up the Serious Fraud Investigation Office, the SFIO, as a statutory body to investigate company "
            "fraud. The office that already existed under a 2003 government resolution was treated as the SFIO "
            "until the new one was notified.\n\n"
            "It is headed by a Director of at least Joint Secretary rank with corporate affairs experience, and "
            "staffed by experts in banking, corporate affairs, taxation, forensic audit, capital markets, "
            "information technology and law."),
    '212': ("The Central Government can hand a company's investigation to the SFIO on a Registrar's report, a company's special "
            "resolution, the public interest, or a request from any government department. Once it does, no "
            "other agency may investigate the same offences under this Act, and any agency already doing so must "
            "hand its records over.\n\n"
            "Fraud under section 447 is cognizable and bail is restricted: the prosecutor must be heard, and the "
            "court must believe the accused is not guilty and unlikely to offend while on bail. An authorised "
            "SFIO officer of Assistant Director rank or above can arrest on recorded reasons, and must bring the "
            "person before a court within 24 hours.\n\n"
            "The final report can lead to prosecution, and the Government can ask the Tribunal to make anyone "
            "who profited from the fraud give it back, with no cap on their personal liability."),
    '213': ("Members can ask the Tribunal to order an investigation. In a company with share capital that takes "
            "at least 100 members or members with a tenth of the voting power; in one without share capital, a "
            "fifth of the members. They must show good reason.\n\n"
            "Anyone else can apply too, if there are signs the business is run to defraud creditors or members, "
            "that the people running it are guilty of fraud or misconduct, or that members are being kept in the "
            "dark. If the Tribunal agrees, the Central Government appoints the inspectors.\n\n"
            "If the investigation proves fraud, every officer in default and the people behind it are "
            "punishable under section 447."),
    '214': ("Before appointing an inspector on a company's own resolution under section 210, or on a Tribunal "
            "order under section 213, the Central Government can ask the applicant to deposit security of up to "
            "twenty-five thousand rupees towards the cost.\n\n"
            "The deposit is refunded if the investigation ends in a prosecution."),
    '215': ("Only an individual can be appointed as an inspector. A firm, company or other association cannot."),
    '216': ("An investigation into who really owns or controls a company. The Central Government can appoint "
            "inspectors to find the people who are financially interested in its success or failure, who "
            "control or materially influence its policy, or who are its beneficial or significant beneficial "
            "owners.\n\n"
            "It must do so when the Tribunal directs it. The scope can be narrowed to particular shares, "
            "debentures or periods, and the inspector can look into informal understandings that are not legally "
            "binding but are followed in practice."),
    '217': ("The inspector's working powers, which apply to every investigation in this chapter.\n\n"
            "Present and former officers, employees and agents must preserve and produce the books and help the "
            "inspector. The inspector can call for papers from other companies, examine people on oath, and has "
            "a civil court's powers to summon and to inspect documents. Papers can be kept for 180 days, "
            "extendable by another 180. Notes of an examination are signed by the person examined and can be "
            "used as evidence against them.\n\n"
            "Refusing to produce documents, answer questions or sign the notes carries up to six months in "
            "prison and a fine of twenty-five thousand to one lakh rupees, plus up to two thousand rupees a day. "
            "The section also covers gathering evidence abroad through letters of request to foreign courts."),
    '218': ("Protects employees while a company is under investigation, or while oppression and mismanagement "
            "proceedings under Chapter XVI are pending.\n\n"
            "During that time the company cannot dismiss, suspend, demote or otherwise punish an employee, or "
            "change their terms for the worse, without first applying to the Tribunal. If the company hears "
            "nothing from the Tribunal within thirty days of applying, it can go ahead. If the Tribunal objects, "
            "the company can appeal to the Appellate Tribunal within thirty days, and that decision is final."),
    '219': ("Lets an inspector widen the investigation to related bodies: the company's holding company and "
            "subsidiaries, other companies run by the same managing director or manager, companies whose board "
            "follows the company's instructions, and the managing director, manager or employees personally.\n\n"
            "The inspector needs the Central Government's prior approval, and reports on them only as far as it "
            "matters to the main investigation."),
    '220': ("During an investigation, if the inspector believes books and papers are likely to be destroyed, "
            "altered or hidden, they can enter the premises and seize them, after letting the company take "
            "copies.\n\n"
            "The papers can be kept until the investigation ends and are then returned. Unlike the Registrar's "
            "search under section 209, this section does not call for a court order. The search and seizure "
            "rules of the Code of Criminal Procedure apply."),
    '221': ("Lets the Tribunal freeze a company's assets. It can act on a reference from the Central Government, "
            "during an inquiry or investigation, or on a complaint from members who qualify under section 244, a "
            "creditor owed at least one lakh rupees, or anyone with reasonable grounds.\n\n"
            "If it believes funds, assets or property are about to be moved in a way that harms the company, its "
            "shareholders, its creditors or the public, it can stop the transfer for up to three years, or allow "
            "it only on conditions.\n\n"
            "Breaking the order means a fine of one lakh to twenty-five lakh rupees for the company, and up to "
            "three years in prison or a fine of fifty thousand to five lakh rupees, or both, for officers in "
            "default."),
    '222': ("The Tribunal can put restrictions on a company's securities, for up to three years, where the facts "
            "about them cannot otherwise be found out. It can act during an ownership investigation under "
            "section 216 or on anyone's complaint.\n\n"
            "Issuing, transferring or acting on securities against such an order carries a fine of one lakh to "
            "twenty-five lakh rupees for the company, and up to six months in prison or a fine of twenty-five "
            "thousand to five lakh rupees, or both, for officers in default."),
    '223': ("The inspector can file interim reports, must file them when the Government asks, and files a final "
            "report at the end.\n\n"
            "Members, creditors and anyone else whose interests are affected can apply to the Central Government "
            "for a copy. An authenticated report is admissible as evidence in any legal proceeding. SFIO reports "
            "are dealt with separately, under section 212."),
    '224': ("What the Central Government can do with an inspector's report.\n\n"
            "It can prosecute anyone the report shows to be criminally liable, and the company's officers and "
            "employees must help. Where the report shows the kind of misconduct described in section 213, it can "
            "petition the Tribunal to wind the company up as just and equitable, apply for relief under section "
            "241, or both. It can also sue in the company's name, at the company's cost, to recover damages for "
            "fraud or misconduct, or property that was misapplied.\n\n"
            "Where the report finds that someone gained from a fraud, the Government can ask the Tribunal to "
            "order the gain handed back, with unlimited personal liability."),
    '225': ("Who pays for an investigation. The Central Government pays first, then recovers the cost.\n\n"
            "A person convicted, or ordered to pay damages or return property, can be ordered to repay the "
            "expenses. A company that recovers money through the proceedings repays out of that recovery, which "
            "becomes a first charge on it. If there is no prosecution, the Government can recover the cost from "
            "the company or managers named in the report, and from the members who applied under section 213."),
    '226': ("An investigation is not stopped by an oppression application under section 241, a resolution for "
            "voluntary winding up, or a pending winding up petition.\n\n"
            "If the Tribunal does order winding up, the inspector tells it about the investigation and the "
            "Tribunal decides what follows. The winding up order does not excuse directors or employees from "
            "taking part, or from any liability the inspector finds."),
    '227': ("Two exceptions to the duty to disclose. A lawyer does not have to reveal privileged communications "
            "with a client, only the client's name and address. A bank does not have to reveal information "
            "about its other customers, only about the company or person being investigated."),
    '228': ("Everything in this chapter, from inspection and inquiry to investigation, applies to foreign "
            "companies as it does to Indian ones."),
    '229': ("During an inspection, inquiry or investigation, destroying, falsifying, hiding or removing the "
            "company's documents, making false entries, or giving an explanation the person knows to be false, "
            "is treated as fraud and punished under section 447.\n\n"
            "It applies both to people required to give statements and to officers and employees of a company "
            "under investigation."),

    # ── Chapter XV — Compromises, Arrangements and Amalgamations ─────────────
    '230': ("How a company restructures through the Tribunal: a compromise or arrangement with its creditors or "
            "members, or any class of them.\n\n"
            "The company, a creditor, a member or a liquidator applies, disclosing the company's finances, any "
            "pending investigation and any capital reduction. The Tribunal orders meetings. Notice goes to every "
            "creditor and member, and to regulators including the Registrar, the RBI, SEBI and the income-tax "
            "authorities, who have thirty days to object. Only holders of at least ten per cent of the shares or "
            "five per cent of the debt can object.\n\n"
            "If a majority holding three-fourths in value of those voting agree, and the Tribunal sanctions the "
            "scheme, it binds the whole class. The Tribunal can skip a creditors' meeting where ninety per cent "
            "in value consent by affidavit."),
    '231': ("Once a scheme under section 230 is sanctioned, the Tribunal supervises it and can give directions or "
            "modify it so that it is properly carried out.\n\n"
            "If the scheme cannot work even with changes, and the company cannot pay its debts under it, the "
            "Tribunal can order the company to be wound up, as if under section 273."),
    '232': ("Mergers, amalgamations and demergers through the Tribunal, using the section 230 process of "
            "meetings and votes.\n\n"
            "The merging companies must circulate the draft scheme, confirmation that it was filed with the "
            "Registrar, a directors' report on its effect on each class of shareholders including the share "
            "exchange ratio, any valuation report, and a supplementary accounting statement if the last accounts "
            "are more than six months old. The auditor must certify that the accounting treatment follows the "
            "accounting standards.\n\n"
            "The Tribunal's order transfers the property, liabilities, legal proceedings and employees, and "
            "dissolves the transferor without winding up. Where a listed company merges into an unlisted one, "
            "shareholders get an exit at a fair price. The scheme takes effect from its appointed date, and "
            "until it is complete the company files a yearly compliance statement with the Registrar."),
    '233': ("The fast-track merger, approved by the Central Government without going to the Tribunal. It is "
            "open to two or more small companies, a holding company and its wholly owned subsidiary, and other "
            "classes the rules add.\n\n"
            "The companies invite objections from the Registrar and the Official Liquidator, members holding "
            "ninety per cent of the shares approve the scheme, each company files a declaration of solvency, and "
            "creditors holding nine-tenths in value approve. The transferee then files the scheme with the "
            "Central Government, the Registrar and the Official Liquidator.\n\n"
            "If no one objects, the Government registers it and the transferor is dissolved without winding up. "
            "If the Government thinks the scheme is against the public interest or creditors' interests, it can "
            "send it to the Tribunal for the full section 232 process."),
    '234': ("Cross-border mergers. With the RBI's prior approval, a foreign company can merge into an Indian "
            "company, or an Indian company into a foreign one, where the foreign company is from a country the "
            "Central Government has notified.\n\n"
            "The rest of this chapter applies to these mergers, and the scheme can pay the shareholders of the "
            "merging company in cash, depository receipts or both."),
    '235': ("Buying out shareholders who turn down a takeover offer. If holders of nine-tenths in value of the "
            "shares involved accept the offer within four months, the buyer can, within the next two months, "
            "give notice that it will acquire the shares of those who did not accept.\n\n"
            "The dissenting shareholders have one month to ask the Tribunal to stop it. If the Tribunal does "
            "not, their shares are transferred on the same terms as everyone else's. The money is held in a "
            "separate bank account in trust for them and paid out within sixty days."),
    '236': ("Once a person or group holds ninety per cent or more of a company's issued equity shares, through an "
            "amalgamation, a share exchange, a conversion or any other way, they must tell the company they "
            "intend to buy the remaining shares.\n\n"
            "The price is set by a registered valuer, and the minority can also offer their shares to the "
            "majority at that price. The majority deposits the money in a separate account run by the company "
            "for at least a year, and payment starts within sixty days.\n\n"
            "If a higher price for those shares was negotiated around the time of the buy-out and not "
            "disclosed, the majority must share the extra money pro rata with the minority shareholders who "
            "were bought out."),
    '237': ("The Central Government can order two or more companies to amalgamate when it is satisfied that "
            "this is essential in the public interest, by an order in the Official Gazette.\n\n"
            "Members and creditors must end up with, as nearly as possible, the same rights in the merged "
            "company. If they lose out, they are compensated at an amount set by a prescribed authority, with an "
            "appeal to the Tribunal within thirty days. The companies get the draft order and at least two "
            "months to object, and the final order is laid before Parliament."),
    '238': ("When a takeover offer is made under section 235, the circular recommending it to shareholders must "
            "carry the prescribed information and say how the buyer will have the cash to pay. It must be "
            "registered with the Registrar before it goes out.\n\n"
            "The Registrar can refuse a circular that leaves information out or could mislead, with an appeal "
            "to the Tribunal. A director who issues an unregistered circular faces a penalty of one lakh "
            "rupees."),
    '239': ("After a merger or share acquisition under this chapter, the transferor company's books and papers "
            "cannot be disposed of without the Central Government's permission. Before giving it, the Government "
            "can have them examined for evidence of offences in the company's formation, management or "
            "merger."),
    '240': ("A merger does not wipe out criminal liability. Officers in default of the transferor company remain "
            "liable for offences under this Act committed before the merger, amalgamation or acquisition."),

    # ── Chapter XVI — Prevention of Oppression and Mismanagement ─────────────
    '241': ("Oppression and mismanagement petitions start here. A member can apply to the Tribunal if the "
            "company's affairs are being run in a way that is oppressive or prejudicial to them or other "
            "members, to the company itself, or to the public interest. A member can also apply where a material "
            "change in management or control, such as a new board or a change in shareholding, is likely to "
            "lead to that.\n\n"
            "The member must qualify under section 244. The Central Government can apply itself where the public "
            "interest is at stake. It can also ask the Tribunal to decide whether a person guilty of fraud, "
            "misfeasance, persistent negligence or breach of trust in running a company is fit and proper to "
            "hold office as a director."),
    '242': ("What the Tribunal can do on an oppression or mismanagement petition. It must find that the affairs "
            "are being run oppressively or prejudicially, and that winding up would be justified as just and "
            "equitable but would unfairly hurt the members. It can then make any order it thinks fit to end the "
            "problem.\n\n"
            "The list includes regulating how the company is run, ordering members or the company to buy out "
            "other members' shares, restricting share transfers, ending or changing agreements with directors, "
            "setting aside recent transfers of property, removing directors, recovering undue gains, and "
            "appointing directors who report to the Tribunal. It can also pass interim orders.\n\n"
            "If its order changes the memorandum or articles, the company cannot alter them against the order "
            "without the Tribunal's leave."),
    '243': ("When the Tribunal ends or changes a director's agreement under section 242, no one can claim "
            "damages or compensation for loss of office because of it.\n\n"
            "A managing director, director or manager whose agreement is set aside cannot be appointed to or act "
            "in that office in the company for five years without the Tribunal's leave. A person found not fit "
            "and proper under section 242 cannot hold office in any company for five years, unless the Central "
            "Government allows it with the Tribunal's leave. Acting in breach carries a fine of up to five lakh "
            "rupees."),
    '244': ("Who can file an oppression or mismanagement petition under section 241.\n\n"
            "In a company with share capital: at least 100 members or one-tenth of the members, whichever is "
            "less, or members holding one-tenth of the issued share capital, as long as they have paid all calls "
            "on their shares. In a company without share capital: one-fifth of the members. Joint holders count "
            "as one member.\n\n"
            "The Tribunal can waive these thresholds on application, and one qualifying member can file for all "
            "of them with their written consent."),
    '245': ("Class actions. A group of members or depositors who believe the company's affairs are being run "
            "against the interests of the company, its members or its depositors can apply to the Tribunal on "
            "behalf of the whole class.\n\n"
            "They can ask the Tribunal to stop acts that break the memorandum, the articles or the law, to set "
            "aside resolutions passed by hiding facts, and to award damages against the company, its directors, "
            "its auditors (the audit firm and each partner involved), or experts and advisers who made "
            "misleading statements.\n\n"
            "Similar cases are consolidated under a lead applicant, and the order binds everyone. The section "
            "does not apply to banking companies, and a frivolous application can draw costs of up to one lakh "
            "rupees."),
    '246': ("Sections 337 to 341, which deal with fraud by officers and the personal liability of the people "
            "who ran a company, also apply to oppression petitions under section 241 and class actions under "
            "section 245."),

    # ── Chapter XVII — Registered Valuers ────────────────────────────────────
    '247': ("Wherever the Act requires a company's property, shares, securities, goodwill, other assets, net "
            "worth or liabilities to be valued, the valuation must be done by a registered valuer: a person with "
            "the prescribed qualifications, registered, and a member of a recognised valuers' organisation. The "
            "audit committee appoints the valuer, or the Board where there is no audit committee.\n\n"
            "The valuer must be impartial and diligent, follow the rules, and not value anything they had an "
            "interest in during the three years before or after the valuation. A breach carries a penalty of "
            "fifty thousand rupees. If it was meant to defraud, up to a year in prison and a fine of one to five "
            "lakh rupees, along with refunding the fee and paying damages."),

    # ── Chapter XVIII — Removal of Names of Companies from the Register ──────
    '248': ("Striking a company off the register. The Registrar can start it where a company has not begun "
            "business within a year of incorporation, has done no business for two financial years without "
            "applying for dormant status, its subscribers have not paid their subscription money and declared it "
            "within 180 days of incorporation, or a physical check shows it is not operating. The company and its "
            "directors get thirty days to respond.\n\n"
            "A company can also apply itself, after clearing all its liabilities, by special resolution or with "
            "the consent of members holding seventy-five per cent of the paid-up capital. Section 8 companies "
            "cannot use this route.\n\n"
            "After a public notice, the Registrar strikes the name off and the company stands dissolved. Its "
            "directors' and members' liability continues, and the Tribunal can still wind it up."),
    '249': ("A company cannot apply to be struck off if, in the previous three months, it changed its name or "
            "moved its registered office to another state, sold property or rights for gain, did anything beyond "
            "closing its affairs and meeting legal requirements, or has a scheme pending before the Tribunal. It "
            "also cannot apply while it is being wound up under the Act or the Insolvency and Bankruptcy "
            "Code.\n\n"
            "An application made anyway carries a fine of up to one lakh rupees, and has to be withdrawn or "
            "rejected."),
    '250': ("Once the dissolution notice is published, the company stops operating and its certificate of "
            "incorporation is treated as cancelled from that date. The only things it can still do are collect "
            "money owed to it and pay off its liabilities."),
    '251': ("If a company applies to be struck off to escape its liabilities or deceive its creditors, the people "
            "who managed it are personally liable, jointly and severally, to anyone who lost money because of the "
            "dissolution. They are also punishable for fraud under section 447, even though the company no "
            "longer exists. The Registrar can recommend their prosecution."),
    '252': ("Getting a struck-off company back. Anyone aggrieved by the Registrar's order can appeal to the "
            "Tribunal within three years, and if the grounds for striking it off did not exist, the Tribunal can "
            "restore the name. The Registrar can also apply within three years if the name was struck off by "
            "mistake or on wrong information.\n\n"
            "Separately, the company, a member, a creditor or a workman can apply within twenty years of the "
            "Gazette notice. The Tribunal can restore the company if it was carrying on business when it was "
            "struck off, or if restoring it is otherwise just. The company files the order with the Registrar "
            "within thirty days and gets a fresh certificate of incorporation."),
    '253': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It set out when a company counted as sick and could be taken to the Tribunal for revival. A company "
            "that defaults on its debts now goes through the corporate insolvency resolution process under the "
            "Code."),
    '254': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It let a sick company or its creditors apply to the Tribunal for revival and rehabilitation. The "
            "equivalent today is an application to start insolvency resolution under sections 7, 9 or 10 of the "
            "Code."),
    '255': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It left certain periods out when counting limitation time during revival proceedings. Limitation in "
            "insolvency matters is now dealt with under the Code."),
    '256': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It provided for an interim administrator to take charge of a sick company. Under the Code, that role"
            " belongs to the interim resolution professional."),
    '257': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It set up a committee of the sick company's creditors. The Code has its own committee of creditors, "
            "which votes on the company's resolution plan."),
    '258': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It covered the Tribunal's order on the interim administrator's report. Under the Code, the Tribunal "
            "admits or rejects an insolvency application and declares a moratorium."),
    '259': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It provided for a company administrator to prepare a revival scheme. Under the Code, a resolution "
            "professional runs the company during insolvency."),
    '260': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It set out the company administrator's powers and duties. The equivalent powers and duties now "
            "belong to the resolution professional under the Code."),
    '261': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It dealt with preparing a scheme of revival and rehabilitation. Under the Code, a rescue happens "
            "through a resolution plan voted on by the committee of creditors."),
    '262': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It covered the Tribunal's sanction of a revival scheme. The Tribunal now approves resolution plans "
            "under section 31 of the Code."),
    '263': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It made a sanctioned revival scheme binding on the company and its creditors. Under section 31 of "
            "the Code, an approved resolution plan binds the company, its creditors, employees, guarantors and "
            "other stakeholders."),
    '264': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It dealt with carrying out a sanctioned revival scheme. Carrying out a resolution plan is now "
            "governed by the plan itself and the Code."),
    '265': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It let the Tribunal wind up a company when the administrator reported that revival was not possible."
            " Under the Code, a company whose resolution fails goes into liquidation under section 33."),
    '266': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It let the Tribunal make delinquent directors and officers of a sick company pay damages. Liability "
            "for fraudulent and wrongful trading now sits in section 66 of the Code, and section 340 of this Act "
            "still covers delinquent directors in a winding up."),
    '267': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It made certain acts during revival proceedings punishable. Offences in insolvency proceedings are "
            "now set out in the Code."),
    '268': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It barred civil courts from hearing matters that belonged to the revival process. The Code has its "
            "own bar on civil court jurisdiction."),
    '269': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted the whole of Chapter"
            " XIX, on reviving sick companies, with effect from 15 November 2016.\n\n"
            "It created a Rehabilitation and Insolvency Fund, paid into by companies, to fund revivals. The Code "
            "set up the Insolvency and Bankruptcy Fund under section 224 in its place."),
    '270': ("This opens Part I of the chapter, which governs winding up by the Tribunal.\n\n"
            "Winding up because a company cannot pay its debts is no longer here. Since 2016 that happens under "
            "the Insolvency and Bankruptcy Code. What remains in this Act is winding up on the other grounds "
            "listed in section 271."),
    '271': ("The grounds on which the Tribunal can wind up a company: the company passes a special resolution "
            "asking for it; it has acted against India's sovereignty, security, public order, decency or "
            "morality; on the Registrar's application, it was run fraudulently or formed for a fraudulent "
            "purpose; it has not filed its financial statements or annual returns for five years in a row; or the"
            " Tribunal thinks it just and equitable.\n\n"
            "Inability to pay debts is not on the list. That ground moved to the Insolvency and Bankruptcy Code "
            "in 2016."),
    '272': ("Who can file a winding up petition: the company, its contributories (members liable to pay towards "
            "its debts), the Registrar, a person authorised by the Central Government and, where the ground is a "
            "threat to sovereignty or public order, the Central or a State Government.\n\n"
            "A contributory can petition even with fully paid shares, if they have held the shares for at least "
            "six of the eighteen months before the winding up, or inherited them. The Registrar needs the Central"
            " Government's sanction. A company's own petition must come with a statement of affairs, and every "
            "petition is copied to the Registrar, who gives views within sixty days."),
    '273': ("What the Tribunal can do with a winding up petition: dismiss it, pass interim orders, appoint a "
            "provisional liquidator, order the winding up, or make any other order. It must decide within ninety "
            "days of the petition.\n\n"
            "It cannot refuse winding up only because the assets are fully mortgaged or there are none. On a just"
            " and equitable petition, it can refuse if another remedy is available and the petitioners are being "
            "unreasonable in insisting on winding up."),
    '274': ("If someone other than the company files the petition and there is a prima facie case, the Tribunal "
            "directs the company to file objections and a statement of affairs within thirty days, extendable by "
            "thirty more. A company that does not file loses the right to oppose the petition.\n\n"
            "Once winding up is ordered, the directors must hand the liquidator audited books of account up to "
            "the date of the order within thirty days. Breach: up to six months in prison or a fine of twenty-"
            "five thousand to five lakh rupees, or both."),
    '275': ("When it orders winding up, the Tribunal appoints a Company Liquidator. The provisional liquidator "
            "and the Company Liquidator are chosen from insolvency professionals registered under the Insolvency "
            "and Bankruptcy Code.\n\n"
            "The Tribunal sets the liquidator's terms and fee by the work involved, their experience and the size"
            " of the company. Within seven days of appointment the liquidator must declare any conflict of "
            "interest, a duty that lasts the whole term."),
    '276': ("The Tribunal can remove a liquidator for misconduct, fraud, misfeasance, professional incompetence, "
            "failure to take due care, inability to act, or a conflict of interest, after a hearing and with "
            "recorded reasons.\n\n"
            "If a liquidator dies, resigns or is removed, the work goes to another. A liquidator who causes the "
            "company loss through fraud or lack of care can be made to pay for it."),
    '277': ("Within seven days of a winding up or provisional liquidator order, the Tribunal tells the liquidator"
            " and the Registrar. The Registrar publishes it in the Gazette and, for a listed company, tells the "
            "stock exchanges. The order acts as a notice of discharge to officers, employees and workmen, unless "
            "the business carries on.\n\n"
            "Within three weeks the liquidator applies for a winding up committee made up of the Official "
            "Liquidator, a nominee of the secured creditors and a professional named by the Tribunal. It oversees"
            " the sale of assets, claims and payouts. The liquidator reports to the Tribunal every month, and the"
            " committee approves the final report on which the company is dissolved."),
    '278': ("A winding up order works for the benefit of every creditor and contributory, as if all of them had "
            "filed the petition together, whoever actually filed it."),
    '279': ("Once a winding up order is made or a provisional liquidator appointed, no suit or legal proceeding "
            "can be started or continued by or against the company without the Tribunal's leave. The Tribunal has"
            " to decide a leave application within sixty days.\n\n"
            "Appeals already pending before the Supreme Court or a High Court are not affected."),
    '280': ("Gives the Tribunal jurisdiction, overriding other laws, over every suit, proceeding and claim by or "
            "against a company in winding up, including its branches in India, applications under section 233, "
            "and every question of law, fact or priority arising in the winding up, whether it arose before or "
            "after the winding up order."),
    '281': ("Within sixty days of the order, the liquidator reports to the Tribunal on the company's assets "
            "(valued by registered valuers), capital, liabilities and creditors, debts owed to it, guarantees, "
            "contributories, intellectual property, contracts, group companies and pending cases.\n\n"
            "The report also says how the company was formed, whether anyone committed fraud in forming or "
            "running it, and whether the business is viable or how to get the most for its assets. Creditors and "
            "contributories can inspect it."),
    '282': ("On the liquidator's report, the Tribunal fixes a deadline for completing the winding up and "
            "dissolving the company, and can revise it if carrying on would not be worthwhile.\n\n"
            "It can order the company or its assets sold, as a going concern or in parts, with a sale committee "
            "to help. Where fraud is reported, it orders an investigation under section 210 and can then act "
            "against those responsible or have the liquidator file a criminal complaint."),
    '283': ("Once winding up is ordered or a provisional liquidator appointed, the liquidator takes custody of "
            "all the company's property and claims and protects them. From the date of the order, the company's "
            "property is treated as being in the Tribunal's custody.\n\n"
            "The Tribunal can order contributories, bankers, agents, officers and employees to hand over any "
            "money, property or books that belong to the company."),
    '284': ("Promoters, directors, officers and employees, past and present, must cooperate fully with the "
            "liquidator. If someone does not, the liquidator can ask the Tribunal to order them to comply."),
    '285': ("After the winding up order, the Tribunal settles the list of contributories (present and past "
            "members who may have to pay towards the company's debts) and applies the assets to its liabilities."
            "\n\n"
            "A past member does not pay if they left a year or more before the winding up, for debts incurred "
            "after they left, or if present members can cover it. In a company limited by shares nobody pays more"
            " than the amount unpaid on their shares; in one limited by guarantee, nobody pays more than the "
            "amount they guaranteed."),
    '286': ("In a limited company where a director or manager has unlimited liability under the Act, that person "
            "may have to contribute beyond what an ordinary member pays, as if the company were unlimited.\n\n"
            "Not if they left office a year or more before the winding up, not for debts incurred after they "
            "left, and only if the Tribunal finds it necessary to meet the company's debts and the costs of the "
            "winding up."),
    '287': ("The Tribunal can set up an advisory committee of up to twelve creditors, contributories or others to"
            " advise the liquidator and report to the Tribunal.\n\n"
            "The liquidator calls a meeting of creditors and contributories within thirty days of the order so "
            "the Tribunal can choose the members. The committee can inspect the books and assets, and the "
            "liquidator chairs its meetings."),
    '288': ("The liquidator reports to the Tribunal on the progress of the winding up regularly, and at least at "
            "the end of every quarter. The Tribunal can review and change its own orders on the liquidator's "
            "application."),
    '289': ("This section no longer exists. It was omitted by the Insolvency and Bankruptcy Code, 2016, with "
            "effect from 15 November 2016.\n\n"
            "It let the Tribunal, on application, stay winding up proceedings. There is no replacement in this "
            "Act."),
    '290': ("The Company Liquidator's powers in a winding up by the Tribunal, all under the Tribunal's overall "
            "control.\n\n"
            "The liquidator can carry on the business as far as needed for a better winding up, sell the "
            "company's property by auction or private sale or sell the whole undertaking as a going concern, "
            "borrow against the assets, sue and defend cases in the company's name, settle claims and pay out the"
            " proceeds in the order of priority the Act sets, and hire professionals. The liquidator can also "
            "sign documents and cheques for the company and ask the Tribunal for directions."),
    '291': ("With the Tribunal's sanction, the liquidator can appoint chartered accountants, company secretaries,"
            " cost accountants, lawyers or other professionals to help. Each must disclose any conflict of "
            "interest to the Tribunal straight away."),
    '292': ("In handling and distributing the assets, the liquidator must take into account directions from "
            "creditors or contributories in general meeting and from the advisory committee. Where they conflict,"
            " the general meeting wins.\n\n"
            "The liquidator can call meetings to find out their wishes, and must call one when a tenth in value "
            "of the creditors or contributories asks in writing. Anyone unhappy with a liquidator's decision can "
            "ask the Tribunal to confirm, reverse or change it."),
    '293': ("The liquidator keeps proper books recording meetings and other prescribed matters. Any creditor or "
            "contributory can inspect them, subject to the Tribunal's control."),
    '294': ("The liquidator keeps proper accounts of receipts and payments and presents them to the Tribunal at "
            "least twice a year. The Tribunal has them audited.\n\n"
            "The audited accounts go to the Tribunal and the Registrar, where creditors, contributories and other"
            " interested people can inspect them, and to the Central or State Government for a government "
            "company. A printed copy or summary is posted to every creditor and contributory unless the Tribunal "
            "excuses it."),
    '295': ("After the winding up order, the Tribunal can order any contributory to pay money they owe the "
            "company, apart from calls on shares.\n\n"
            "In an unlimited company the contributory can set off money the company owes them on separate "
            "dealings, but not unpaid dividends or profits. Once all creditors are paid in full, any company can "
            "set off money it owes a contributory against later calls."),
    '296': ("After a winding up order, the Tribunal can make calls on the contributories, up to the limit of "
            "their liability, to raise what is needed to pay the company's debts and the costs of the winding up,"
            " and order the calls to be paid."),
    '297': ("The Tribunal settles the rights of contributories among themselves and distributes any money left "
            "over to the people entitled to it."),
    '298': ("If the company's assets are not enough to pay its liabilities, the Tribunal decides the order in "
            "which the costs and expenses of the winding up are paid out of them."),
    '299': ("Once a provisional liquidator is appointed or winding up ordered, the Tribunal can summon any "
            "officer, or anyone thought to hold the company's property or papers, to owe it money, or to know "
            "about its affairs, and examine them on oath.\n\n"
            "If it finds that someone owes the company money or holds its property, it can order them to pay or "
            "hand it over, and the order is enforced like a civil court decree. Failing to turn up without "
            "reasonable cause can draw costs."),
    '300': ("When the liquidator reports that someone committed fraud in forming or running the company, the "
            "Tribunal can order that person to appear and be examined on oath about the company's formation, its "
            "business and their own conduct.\n\n"
            "The person gets a copy of the report and may bring a chartered accountant, company secretary, cost "
            "accountant or lawyer. The written notes of the examination can be used as evidence against them, and"
            " creditors and contributories can inspect them. A person cleared of the charges can be awarded "
            "costs."),
    '301': ("If a contributory, or someone holding the company's property or papers, is about to leave India, "
            "abscond, or hide property to avoid paying calls or being examined, the Tribunal can have them "
            "detained and their books, papers and movable property seized, before or after the winding up order."),
    '302': ("Once the company's affairs are fully wound up, the liquidator applies to the Tribunal, which orders "
            "the company dissolved from the date of the order. The Tribunal can also order dissolution where it "
            "is just and reasonable.\n\n"
            "Within thirty days a copy of the order goes to the Registrar, who records the dissolution."),
    '303': ("Winding up orders made by courts before this Act came into force are unaffected, and appeals against"
            " them go to whichever authority could hear them before.\n\n"
            "Part II of this chapter, on voluntary winding up (sections 304 to 323), was omitted by the "
            "Insolvency and Bankruptcy Code, 2016. Voluntary winding up now happens under section 59 of the Code."),
    '304': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It set out when a company could wind itself up voluntarily. A solvent company that wants to close "
            "itself down now goes through voluntary liquidation under section 59 of the Code."),
    '305': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It required the directors to declare that the company could pay its debts before a voluntary winding"
            " up. A solvent company that wants to close itself down now goes through voluntary liquidation under "
            "section 59 of the Code."),
    '306': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It covered the meeting of creditors in a voluntary winding up. A solvent company that wants to close"
            " itself down now goes through voluntary liquidation under section 59 of the Code."),
    '307': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It required the resolution to wind up voluntarily to be published. A solvent company that wants to "
            "close itself down now goes through voluntary liquidation under section 59 of the Code."),
    '308': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It fixed the date on which a voluntary winding up began. A solvent company that wants to close "
            "itself down now goes through voluntary liquidation under section 59 of the Code."),
    '309': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It set out what happened to the company's business and status once a voluntary winding up began. A "
            "solvent company that wants to close itself down now goes through voluntary liquidation under section"
            " 59 of the Code."),
    '310': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It covered appointing the Company Liquidator in a voluntary winding up. A solvent company that wants"
            " to close itself down now goes through voluntary liquidation under section 59 of the Code."),
    '311': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It covered removing a liquidator in a voluntary winding up and filling a vacancy. A solvent company "
            "that wants to close itself down now goes through voluntary liquidation under section 59 of the Code."),
    '312': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It required the Registrar to be told of the liquidator's appointment. A solvent company that wants "
            "to close itself down now goes through voluntary liquidation under section 59 of the Code."),
    '313': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It ended the Board's powers once a liquidator was appointed. A solvent company that wants to close "
            "itself down now goes through voluntary liquidation under section 59 of the Code."),
    '314': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It set out the liquidator's powers and duties in a voluntary winding up. A solvent company that "
            "wants to close itself down now goes through voluntary liquidation under section 59 of the Code."),
    '315': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It allowed committees to be appointed in a voluntary winding up. A solvent company that wants to "
            "close itself down now goes through voluntary liquidation under section 59 of the Code."),
    '316': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It required the liquidator to report on the progress of the winding up. A solvent company that wants"
            " to close itself down now goes through voluntary liquidation under section 59 of the Code."),
    '317': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It let the liquidator report to the Tribunal so that people could be examined. A solvent company "
            "that wants to close itself down now goes through voluntary liquidation under section 59 of the Code."),
    '318': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It covered the final meeting and the dissolution of the company. A solvent company that wants to "
            "close itself down now goes through voluntary liquidation under section 59 of the Code."),
    '319': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It let the liquidator accept shares in another company as payment when selling the company's "
            "property. A solvent company that wants to close itself down now goes through voluntary liquidation "
            "under section 59 of the Code."),
    '320': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It covered how the company's property was distributed. A solvent company that wants to close itself "
            "down now goes through voluntary liquidation under section 59 of the Code."),
    '321': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It set out when an arrangement bound the company and its creditors. A solvent company that wants to "
            "close itself down now goes through voluntary liquidation under section 59 of the Code."),
    '322': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It let the liquidator or others ask the Tribunal to decide questions arising in the winding up. A "
            "solvent company that wants to close itself down now goes through voluntary liquidation under section"
            " 59 of the Code."),
    '323': ("This section no longer exists. The Insolvency and Bankruptcy Code, 2016 omitted all of Part II of "
            "this chapter, on voluntary winding up, with effect from 15 November 2016.\n\n"
            "It covered the costs of a voluntary winding up. A solvent company that wants to close itself down "
            "now goes through voluntary liquidation under section 59 of the Code."),
    '324': ("In any winding up, every kind of claim against the company can be proved: debts due now or in "
            "future, certain or contingent, and claims for damages. Where a claim depends on a contingency or has"
            " no fixed value, a fair estimate of its value is made."),
    '325': ("This section no longer exists. It was omitted by the Insolvency and Bankruptcy Code, 2016, with "
            "effect from 15 November 2016.\n\n"
            "It applied the insolvency rules to the winding up of insolvent companies. Insolvent companies are "
            "now dealt with under the Code."),
    '326': ("The debts paid first in a winding up under this Act. Workmen's dues come first, ranking equally with"
            " the part of a secured creditor's debt equal to the workmen's share of the security.\n\n"
            "Wages and accrued holiday pay owed to workmen for the two years before the winding up order are paid"
            " ahead of even secured creditors, within thirty days of the assets being sold. Workmen's dues "
            "include wages, holiday pay, injury compensation, and provident, pension and gratuity fund dues.\n\n"
            "This order of payment does not apply to a liquidation under the Insolvency and Bankruptcy Code, "
            "which has its own."),
    '327': ("Next in line after section 326: government taxes, cesses and rates that fell due in the twelve "
            "months before the relevant date, employees' salary for up to four months within that year, accrued "
            "holiday pay, ESI contributions, workmen's compensation, provident, pension and gratuity fund dues, "
            "and the cost of certain investigations.\n\n"
            "These rank equally among themselves, are paid in full if the assets allow and cut down "
            "proportionately if not, and come ahead of debenture holders with a floating charge. Like section "
            "326, it does not apply to a liquidation under the Insolvency and Bankruptcy Code."),
    '328': ("Fraudulent preference. If, in the six months before the winding up application, a company does "
            "something that puts one creditor, surety or guarantor in a better position than they would otherwise"
            " have had in a liquidation, the Tribunal can undo it.\n\n"
            "It can declare such a transfer of property, delivery of goods or payment invalid and restore the "
            "position."),
    '329': ("A transfer of property or delivery of goods made in the year before a winding up petition is void "
            "against the liquidator, unless it was made in the ordinary course of business or to a buyer or "
            "lender acting in good faith and for value."),
    '330': ("A company's transfer of all its property to trustees for the benefit of all its creditors is void."),
    '331': ("Where a transaction is set aside as a fraudulent preference under section 328 and it benefited "
            "someone with an interest in property mortgaged for the company's debt, that person is treated as if "
            "they had personally guaranteed the debt, up to the lower of the mortgage amount and the value of "
            "their interest.\n\n"
            "The Tribunal can also settle disputes between the creditor who was paid and a surety or guarantor, "
            "and bring the guarantor in as a party."),
    '332': ("A floating charge created in the twelve months before a winding up is invalid unless the company was"
            " solvent right after creating it. It survives only for cash actually paid to the company for the "
            "charge, with interest at five per cent a year or the notified rate."),
    '333': ("The liquidator can, with the Tribunal's leave, give up property that is more burden than benefit: "
            "land with onerous covenants, shares, unsaleable property and unprofitable contracts. This must be "
            "done within twelve months of the winding up starting, or of the liquidator learning of the property."
            "\n\n"
            "The disclaimer ends the company's rights and liabilities in the property from that date. Anyone "
            "interested can push the liquidator to decide within twenty-eight days, failing which a contract is "
            "treated as adopted. The Tribunal can vest disclaimed property in someone else, and anyone who loses "
            "out can claim damages as a creditor."),
    '334': ("In a winding up by the Tribunal, any disposal of the company's property, any transfer of its shares "
            "and any change in its members' status after the winding up starts is void, unless the Tribunal "
            "orders otherwise."),
    '335': ("In a winding up by the Tribunal, any attachment, distress or execution against the company's "
            "property, and any sale of its property, made after the winding up starts without the Tribunal's "
            "leave is void.\n\n"
            "This does not apply to recovering taxes or other government dues."),
    '336': ("Offences by officers of a company in winding up. They include not disclosing or handing over the "
            "company's property, books and papers to the liquidator; in the twelve months before the winding up "
            "or after it, hiding or removing property worth a thousand rupees or more, falsifying or destroying "
            "books, or getting goods on credit by fraud; leaving material facts out of statements; and inventing "
            "losses or expenses to explain away property.\n\n"
            "The punishment is three to five years in prison and a fine of one to three lakh rupees. It is a "
            "defence to prove there was no intent to defraud or conceal. Anyone who knowingly takes property "
            "pawned in this way is punished too."),
    '337': ("An officer of a company later wound up by the Tribunal who got credit for the company by fraud, gave"
            " away, transferred or charged its property to defraud creditors, or hid its property around an "
            "unpaid judgment, faces one to three years in prison and a fine of one to three lakh rupees."),
    '338': ("If a company being wound up did not keep proper books of account for the two years before the "
            "winding up (or since incorporation, if shorter), every officer in default faces one to three years "
            "in prison and a fine of one to three lakh rupees, unless they show they acted honestly and the "
            "default was excusable.\n\n"
            "Proper books mean day-to-day records of cash received and paid and, for a trading business, yearly "
            "stock-takings and records of goods bought and sold."),
    '339': ("If the winding up shows the business was carried on to defraud creditors or for any fraudulent "
            "purpose, the Tribunal can declare the directors, managers, officers and anyone knowingly involved "
            "personally liable, without limit, for the company's debts.\n\n"
            "The liquidator, a creditor or a contributory applies. The Tribunal can secure the liability as a "
            "charge on money the company owes them, and everyone knowingly involved also faces action for fraud "
            "under section 447."),
    '340': ("In a winding up, if a promoter, director, manager, liquidator or officer has misapplied or kept the "
            "company's money or property, or committed misfeasance or breach of trust, the Tribunal can order "
            "them to repay it with interest or pay compensation.\n\n"
            "The liquidator, a creditor or a contributory must apply within five years of the winding up order, "
            "the liquidator's appointment or the wrongdoing, whichever is longest. Possible criminal liability "
            "does not stop it."),
    '341': ("Where the Tribunal makes a declaration under section 339 or an order under section 340 against a "
            "firm or a body corporate, it can make the same declaration or order against anyone who was a partner"
            " in that firm, or a director of that body corporate, at the relevant time."),
    '342': ("If, during a winding up by the Tribunal, it appears that a past or present officer or member has "
            "committed an offence in relation to the company, the Tribunal can direct the liquidator to prosecute"
            " or to refer the matter to the Registrar. It can act on anyone's application or on its own.\n\n"
            "The liquidator and every past or present officer and agent of the company must give all the help "
            "they reasonably can with the prosecution. Agent here includes the company's bankers, legal advisers "
            "and auditors."),
    '343': ("With the Tribunal's sanction, the Company Liquidator in a winding up by the Tribunal can pay any "
            "class of creditors in full, make a compromise or arrangement with creditors, and settle calls, debts"
            " and claims between the company and its contributories or debtors, taking security and giving a full"
            " discharge.\n\n"
            "Rules can let the liquidator do some of this without sanction. Any creditor or contributory can ask "
            "the Tribunal to review how the liquidator uses these powers."),
    '344': ("While a company is being wound up, every invoice, order for goods and business letter issued in its "
            "name must state that it is being wound up.\n\n"
            "If this is not done, the company and every officer, liquidator, receiver or manager who wilfully "
            "allows it faces a fine of fifty thousand to three lakh rupees."),
    '345': ("In a winding up, the books and papers of the company and of its liquidator are treated as prima "
            "facie evidence of what they record, as between the contributories."),
    '346': ("After a winding up order, any creditor or contributory can inspect the company's books and papers, "
            "but only as the rules allow. This does not limit the rights of the Central or State Governments, "
            "their officers, or anyone acting under their authority."),
    '347': ("When a company has been fully wound up and is about to be dissolved, its books and papers, and the "
            "liquidator's, are disposed of as the Tribunal directs. Five years after dissolution, nobody is "
            "responsible if a book or paper cannot be produced.\n\n"
            "The Central Government can make rules stopping these records being destroyed for a period. Breaking "
            "those rules carries a fine of up to fifty thousand rupees."),
    '348': ("If a winding up is not finished within a year, the Company Liquidator files an audited statement on "
            "its progress with the Tribunal within two months, and again at least once a year until it ends. A "
            "copy goes to the Registrar and, for a government company, to the government that holds shares.\n\n"
            "A creditor or contributory can inspect the statement and take copies on paying a fee. Falsely "
            "claiming to be one is an offence. A liquidator who is an insolvency professional and defaults is "
            "treated as having broken the Insolvency and Bankruptcy Code."),
    '349': ("Every Official Liquidator pays the money received in that role into the public account of India in "
            "the Reserve Bank of India, as and when the rules require."),
    '350': ("A Company Liquidator deposits money received in that role into a special account in a scheduled "
            "bank, or another bank the Tribunal permits.\n\n"
            "A liquidator who keeps more than five thousand rupees (or the amount the Tribunal allows) for more "
            "than ten days, without a good explanation, pays interest at twelve per cent a year and a penalty, "
            "bears the costs of the default, and can lose some or all of their fee or be removed."),
    '351': ("Neither the Official Liquidator nor the Company Liquidator may put money received in that role into "
            "a private bank account."),
    '352': ("Dividends due to creditors that stay unpaid for six months, and money due to contributories that "
            "stays undistributed for six months, go into a special Company Liquidation Dividend and Undistributed"
            " Assets Account in a scheduled bank. Whatever is left on dissolution goes in too, with a statement "
            "to the Registrar of who is entitled to what.\n\n"
            "A person entitled can claim from the Registrar, who must settle the claim within sixty days. Money "
            "unclaimed for fifteen years passes to the Central Government, but can still be claimed. A liquidator"
            " who holds back money pays interest at twelve per cent a year and a penalty."),
    '353': ("If a Company Liquidator fails to file a return, account or notice the law requires, and does not put"
            " it right within fourteen days of being served a notice, the Tribunal can order them to do so on the"
            " application of a contributory, a creditor or the Registrar. The liquidator can be made to pay the "
            "costs of the application, on top of any other penalty."),
    '354': ("In any winding up matter, the Tribunal can take account of what the creditors or contributories "
            "want, and can order meetings to find out, with a chairperson who reports the result.\n\n"
            "Creditors' wishes are weighed by the value of each one's debt. Contributories' wishes are weighed by"
            " the number of votes each can cast."),
    '355': ("An affidavit needed under this chapter can be sworn in India before any court, tribunal, judge or "
            "person authorised to take affidavits. Abroad, it can be sworn before a court, judge or authorised "
            "person in that country, or before an Indian diplomatic or consular officer. Courts in India take "
            "judicial notice of their seals and signatures."),
    '356': ("Within two years of a company's dissolution, the Tribunal can declare the dissolution void, on the "
            "application of the liquidator or anyone else with an interest. Proceedings can then go on as if the "
            "company had never been dissolved.\n\n"
            "Within thirty days, the Tribunal sends a copy of the order to the Registrar, and the applicant files"
            " a certified copy too."),
    '357': ("A winding up by the Tribunal is treated as starting when the winding up petition is presented, not "
            "when the order is made."),
    '358': ("When working out the limitation period for a suit or application by a company being wound up by the "
            "Tribunal, the time from the start of the winding up until one year after the winding up order is "
            "left out. This applies despite the Limitation Act, 1963."),
    '359': ("This opens Part IV of the chapter, on Official Liquidators. The Central Government can appoint as "
            "many Official Liquidators, and Joint, Deputy and Assistant Official Liquidators, as it needs for "
            "winding up by the Tribunal.\n\n"
            "They are whole-time officers of the Central Government, which pays their salary and allowances."),
    '360': ("The Official Liquidator has the powers and duties the Central Government prescribes. They can also "
            "use any power a Company Liquidator has under the Act, and can conduct inquiries or investigations "
            "into matters arising in a winding up when the Tribunal or the Central Government directs."),
    '361': ("Summary liquidation. Where a company to be wound up has assets with a book value of up to one crore "
            "rupees and belongs to a prescribed class, the Central Government can order it wound up by summary "
            "procedure and appoint the Official Liquidator.\n\n"
            "The Official Liquidator takes custody of the assets and reports within thirty days, including on any"
            " fraud in forming or running the company. If fraud is found, the government can order a further "
            "investigation and then have the winding up continue under the normal procedure in Part I."),
    '362': ("In a summary liquidation, the Official Liquidator sells all the company's assets within sixty days "
            "of appointment. Within thirty days, they also give notice to the company's debtors and "
            "contributories to pay what they owe within thirty days.\n\n"
            "If a debtor does not pay, the Central Government can make orders on the Official Liquidator's "
            "application. Money recovered goes into the public account under section 349."),
    '363': ("In a summary liquidation, the Official Liquidator asks the creditors, within thirty days of "
            "appointment, to prove their claims within thirty days. They then prepare a list of claims and tell "
            "each creditor which claims were accepted or rejected, with written reasons."),
    '364': ("A creditor unhappy with the Official Liquidator's decision on their claim can appeal to the Central "
            "Government within thirty days. The government can dismiss the appeal or change the decision.\n\n"
            "The Official Liquidator pays the accepted claims. At any stage, the government can refer the matter "
            "to the Tribunal."),
    '365': ("Once satisfied that the company is fully wound up, the Official Liquidator sends a final report to "
            "the Central Government, and also to the Tribunal if the matter was referred to it. The government or"
            " the Tribunal then orders the company dissolved, and the Registrar strikes its name off and "
            "publishes a notice."),
    '366': ("Chapter XXI lets other kinds of business register as companies under this Act: partnership firms, "
            "LLPs, cooperative societies, societies and other entities formed under other laws, with two or more "
            "members. They can register as unlimited, limited by shares or limited by guarantee.\n\n"
            "Companies formed under the earlier Companies Acts cannot use this route. Registering needs the "
            "assent of a majority of members at a general meeting, or three-fourths where an entity without "
            "limited liability is becoming limited. A guarantee company needs a resolution fixing each member's "
            "contribution, and an entity with fewer than seven members registers as a private company."),
    '367': ("Once the entity has met the registration requirements and paid the fees, the Registrar certifies "
            "that it is incorporated as a company under this Act and, if it is limited, that it is limited. It "
            "becomes a company from then."),
    '368': ("On registration under this Part, all the entity's property, movable and immovable, including "
            "actionable claims, passes to the company as incorporated under this Act."),
    '369': ("Registration under this Part does not change the entity's rights or liabilities under any debt, "
            "obligation or contract it entered into before registering."),
    '370': ("Suits and legal proceedings pending by or against the entity when it registers can carry on as if "
            "nothing had changed.\n\n"
            "But a decree in such a case cannot be executed against the property or person of an individual "
            "member. If the company's own property is not enough to satisfy it, the creditor can seek its winding"
            " up under this Act or the Insolvency and Bankruptcy Code."),
    '371': ("Once an entity registers under this Part, its existing constitution is treated as its memorandum and"
            " articles, and the whole Act applies to it as if it had been formed under the Act.\n\n"
            "Table F does not apply unless it adopts it by special resolution, and the rules on numbering shares "
            "do not apply if its shares are not numbered. Anyone liable for debts from before registration is a "
            "contributory for them in a winding up. The company cannot alter provisions that would have to be in "
            "a memorandum unless the Act allows it."),
    '372': ("For a company registered under this Part, the power to stay or restrain suits against a company "
            "between a winding up petition and the order also covers suits against its contributories, where a "
            "creditor applies for the stay."),
    '373': ("Once a winding up order is made, or a provisional liquidator appointed, for a company registered "
            "under this Part, no suit for a debt of the company can be started or continued against the company "
            "or any contributory without the Tribunal's leave."),
    '374': ("Before registering under this Part, the entity must get its secured creditors' consent or no "
            "objection, advertise the proposed registration in an English and a local-language newspaper inviting"
            " objections, and file an affidavit from all members or partners that they will apply to dissolve the"
            " entity with the authority where it was registered before.\n\n"
            "An LLP that registers as a company under this Part is treated as dissolved under the LLP Act "
            "automatically."),
    '375': ("Part II of Chapter XXI covers winding up unregistered companies: partnership firms, LLPs, societies,"
            " cooperative societies and associations with more than seven members. Railway companies and "
            "companies registered under any companies law are excluded. An unregistered company cannot be wound "
            "up voluntarily.\n\n"
            "It can be wound up if it is dissolved or has stopped business, cannot pay its debts, or the Tribunal"
            " thinks it just and equitable. It is treated as unable to pay if it ignores a demand for more than "
            "one lakh rupees for three weeks, a decree against it goes unsatisfied, or a suit against a member "
            "for its debt is not dealt with within ten days."),
    '376': ("A foreign company that carried on business in India and has stopped can be wound up here as an "
            "unregistered company, even if it has been dissolved in its home country."),
    '377': ("The rules for unregistered companies add to the rest of the Act's provisions on winding up by the "
            "Tribunal; they do not replace them. The Tribunal and the Official Liquidator have the same powers as"
            " in any winding up. An unregistered company counts as a company under the Act only when it is being "
            "wound up."),
    '378': ("Other laws that provide for a firm, LLP, society, cooperative or association to be wound up under "
            "the Companies Act, 1956 still work. Their references to the 1956 Act are read as references to the "
            "matching provisions of this Act."),
    '378A': ("Chapter XXIA covers Producer Companies, owned by farmers and other primary producers. It moved into "
             "this Act from the 1956 Act in 2021. This section defines its terms.\n\n"
             "Primary produce means farm produce, including animal husbandry, horticulture, fisheries, forestry "
             "and bee-keeping, and the produce of handloom, handicraft and cottage industries, with by-products "
             "and related activities. A producer is anyone engaged in it. An active Member meets the patronage the"
             " articles require. Patronage is using the company's services, and a patronage bonus is surplus paid "
             "out in proportion to it. Withheld price is the part of a Member's payment for produce that the "
             "company pays later."),
    '378B': ("A Producer Company's objects must relate to its Members' produce: producing, harvesting, buying, "
             "grading, pooling, marketing, selling and exporting it, and processing it.\n\n"
             "They can also cover supplying machinery and inputs to Members, education on mutual assistance, "
             "technical and consultancy services, training and research, power generation, land and water "
             "resources, insurance of producers and their produce, welfare of Members, and credit and other "
             "financial services to Members. The company must deal mainly with its active Members' produce."),
    '378C': ("Ten or more individual producers, two or more Producer Institutions, or a mix of ten or more of "
             "both, can form a Producer Company. The Registrar registers it within thirty days of receiving the "
             "documents.\n\n"
             "It is limited by shares. It can repay its promoters the costs of setting it up, subject to approval "
             "at its first general meeting. It is treated as a private limited company, but with no cap on the "
             "number of Members, and it can never become a public company."),
    '378D': ("Where all Members are individuals, each has one vote, whatever their shareholding or patronage. "
             "Where all are Producer Institutions, votes follow their business with the company in the previous "
             "year (by shareholding in the first year). In a mix of the two, each Member has one vote.\n\n"
             "The articles can limit voting to active Members. A person with a business interest that conflicts "
             "with the company cannot be a Member, and a Member who acquires one must be removed."),
    '378E': ("A Member is first paid the value the Board fixes for the produce they supply. The withheld price can"
             " be paid later, in cash, in kind or in shares, in proportion to the produce supplied in the year.\n\n"
             "On share capital, Members get only a limited return, though they can be given bonus shares. Any "
             "surplus left after the limited return and reserves can be paid as a patronage bonus, in cash or "
             "shares, as the general meeting decides."),
    '378F': ("A Producer Company's memorandum states its name, ending with \"Producer Company Limited\"; the State "
             "of its registered office; its main objects from section 378B; the subscribers' names and addresses; "
             "its share capital; the producers who will be its first directors; that its Members' liability is "
             "limited; the shares each subscriber takes (at least one); and, if its objects reach beyond one "
             "State, which States."),
    '378G': ("The memorandum and the articles, signed by the subscribers, are filed with the Registrar of the "
             "State of the registered office. The articles must contain the mutual assistance principles: open "
             "voluntary membership, one Member one vote, a Board accountable to Members, a limited return on "
             "capital, fair sharing of surplus, education of Members, and cooperation with similar bodies.\n\n"
             "They must also cover membership and share transfers, patronage, the Board and the Chief Executive, "
             "withheld price, patronage bonus, reserves and bonus shares, borrowing, loans to Members, Members' "
             "right to information, distribution on dissolution, mergers and subsidiaries, and a special general "
             "meeting within ninety days of registration to lay the documents."),
    '378H': ("A Producer Company can change its memorandum only as the Act allows. It can alter its objects by "
             "special resolution, within the limits of section 378B, and files the amended memorandum and "
             "resolution, certified by two directors, with the Registrar within thirty days.\n\n"
             "Moving the registered office from one State to another also needs the Central Government's approval."),
    '378I': ("An amendment to the articles must be proposed by at least two-thirds of the elected directors or "
             "one-third of the Members, and adopted by special resolution. The amended articles and the "
             "resolution, certified by two directors, are filed with the Registrar within fifteen days."),
    '378J': ("An inter-State cooperative society whose objects reach beyond one State can apply to become a "
             "Producer Company. It needs a special resolution of at least two-thirds of all its members, lists of "
             "its directors and members, a statement that its objects fit section 378B, and a declaration by two "
             "directors.\n\n"
             "Its name must include \"Producer Company Limited\". The Registrar certifies registration within thirty"
             " days, the society becomes a Producer Company governed by this chapter, and the old registrar is "
             "told to strike it off."),
    '378K': ("Everyone who held shares in the inter-State cooperative society just before its conversion becomes a"
             " shareholder of the Producer Company to the extent of the face value of those shares."),
    '378L': ("On conversion, all the society's property, rights, debts, liabilities and contracts pass to the "
             "Producer Company, money owed to the society becomes owed to the company, and the society's capital "
             "becomes the company's.\n\n"
             "References to the society in other laws and documents are read as references to the company. Pending"
             " suits, arbitrations and appeals carry on by or against the company as if nothing had changed."),
    '378M': ("All tax and other concessions, licences, benefits and exemptions the inter-State cooperative society"
             " had are treated as granted to the Producer Company from the date of conversion."),
    '378N': ("On conversion, the society's directors stay in office for one year. Other officers and employees "
             "move to the Producer Company on the same terms, pay and benefits, including leave, provident fund "
             "and gratuity; anyone who opts out is treated as having resigned. Nobody gets compensation for the "
             "transfer.\n\n"
             "Retired staff keep their benefits, and the provident fund and gratuity trusts carry on with their "
             "tax exemptions. Directors, the Chairman and the Managing Director get no compensation for loss of "
             "office."),
    '378O': ("A Producer Company must have at least five and at most fifteen directors. A converted inter-State "
             "cooperative society can have more than fifteen for its first year as a Producer Company."),
    '378P': ("The subscribers can name a first Board of at least five directors in the articles, to act until "
             "elections, which must be held within ninety days of registration (a year, for some converted "
             "societies). After that, Members elect directors at the annual general meeting.\n\n"
             "A director holds office for one to five years, as the articles say, and can be reappointed. The "
             "Board can co-opt expert or additional directors up to one-fifth of its strength. Expert directors "
             "cannot vote to elect the Chairman, but can be elected to the post if the articles allow."),
    '378Q': ("A director's office falls vacant if they are convicted of an offence involving moral turpitude and "
             "jailed for six months or more, or default on a loan from the company.\n\n"
             "It also falls vacant if the company defaults on a loan for ninety days, fails to file accounts and "
             "annual returns for three years in a row, fails for a year to repay deposits, withheld price, "
             "patronage bonus or dividend, fails to hold director elections, or fails to call its general meetings"
             " except for a natural calamity. The same applies to directors of a member Producer Institution."),
    '378R': ("The Board exercises all the company's powers, subject to the Act and the articles. These include "
             "fixing dividends and the withheld price, recommending patronage bonus, admitting Members, setting "
             "policy and plans, appointing and supervising the Chief Executive, keeping accounts, dealing in "
             "property and investing funds in the ordinary course, and lending to Members other than directors and"
             " their relatives.\n\n"
             "These powers are exercised only by resolution at a Board meeting. A director or group of directors "
             "who are not the Board cannot use them."),
    '378S': ("Some decisions need a resolution at the annual general meeting: approving the budget and adopting "
             "the annual accounts, approving patronage bonus, issuing bonus shares, declaring the limited return, "
             "setting limits on loans to directors, and any transaction the articles reserve for Members."),
    '378T': ("Directors who vote for or approve anything that breaks the Act, another law or the articles are "
             "jointly and severally liable to make good the company's loss. The company can also recover from a "
             "director any profit they made from it. This is on top of any other liability."),
    '378U': ("The Board can set up committees to help it, but cannot hand them its own powers or the Chief "
             "Executive's. A committee can co-opt members with the Board's approval, and must include the Chief "
             "Executive or a director.\n\n"
             "Committees work under the Board's control, the Board sets their fees, and their minutes go to the "
             "next Board meeting."),
    '378V': ("The Board meets at least once every three months, and at least four times a year. The Chief "
             "Executive gives every director at least seven days' written notice, or faces a penalty of five "
             "thousand rupees, though a meeting can be called at shorter notice with reasons recorded.\n\n"
             "The quorum is one-third of the directors, with a minimum of three. The Members in general meeting "
             "decide directors' sitting fees."),
    '378W': ("Every Producer Company has a full-time Chief Executive, appointed by the Board from outside the "
             "membership. The Chief Executive is a director by virtue of the post and does not retire by rotation."
             "\n\n"
             "They run the day-to-day business with the powers the Board gives: operating bank accounts, keeping "
             "cash and assets safe, signing documents, keeping accounts and getting them audited, keeping Members "
             "informed, making appointments, and advising the Board on plans and legal matters. They work under "
             "the Board's control and answer for the company's performance."),
    '378X': ("A Producer Company with an average annual turnover above five crore rupees in each of three years in"
             " a row must have a whole-time company secretary who is a member of the Institute of Company "
             "Secretaries of India.\n\n"
             "Default draws a penalty of one hundred rupees a day, up to one lakh rupees, on the company and each "
             "officer in default. There is no penalty if the company made every reasonable effort, or could not "
             "afford one."),
    '378Y': ("The quorum for a general meeting of a Producer Company is one-fourth of its total membership, unless"
             " the articles require more."),
    '378Z': ("Subject to the voting rules in section 378D, every Member has one vote. On a tie, the Chairman or "
             "whoever presides has a casting vote, except when electing the Chairman."),
    '378ZA': ("A Producer Company holds an annual general meeting every year, with no more than fifteen months "
              "between one and the next; the Registrar can allow up to three months more. The first must be held "
              "within ninety days of incorporation. The Board must call an extraordinary general meeting when one-"
              "third of the voting Members ask in writing.\n\n"
              "The notice goes out at least fourteen days ahead with the agenda, last minutes, candidates, audited "
              "accounts and Board's report. The meeting is held during business hours, not on a public holiday, in "
              "the town of the registered office. The quorum is one-fourth of Members. The proceedings, accounts "
              "and annual return go to the Registrar within sixty days."),
    '378ZB': ("A Producer Company's share capital is made up of equity shares only. As far as possible, each "
              "Member's shareholding should match how much they use the company's services."),
    '378ZC': ("If the articles allow, active Members can be given special rights, such as supplying extra produce, "
              "with instruments issued for them. With the Board's approval, these instruments can be transferred to"
              " another active Member."),
    '378ZD': ("A Member's shares cannot be transferred, except to an active Member at par value with the Board's "
              "prior approval. Within three months of joining, each Member nominates someone to receive their "
              "shares on death; if the nominee is not a producer, the shares are surrendered to the company.\n\n"
              "The Board can make a Member surrender their shares if they stop being a primary producer or lose the"
              " qualifications for membership, but only after written notice and a hearing."),
    '378ZE': ("A Producer Company keeps proper books of account at its registered office: money received and spent,"
              " sales and purchases, liabilities, assets and liabilities generally, and, if it processes or "
              "manufactures, the use of materials and labour. Its financial statements follow section 129 as far as"
              " possible."),
    '378ZF': ("Every Producer Company has its accounts internally audited by a chartered accountant, at the "
              "intervals and in the way its articles set out."),
    '378ZG': ("On top of the normal audit report under section 143, a Producer Company's auditor reports on its "
              "debts and bad debts, cash and securities, assets and liabilities, transactions that break this "
              "chapter, loans to directors, donations, and anything else the auditor thinks necessary."),
    '378ZH': ("By special resolution, a Producer Company can donate to an institution or individual to promote the "
              "welfare of Members, producers or the public, or the mutual assistance principles. Total donations in"
              " a year cannot exceed three per cent of the previous year's net profit.\n\n"
              "It cannot contribute money, facilities, staff or material to any political party or political "
              "purpose."),
    '378ZI': ("Every Producer Company keeps a general reserve every year, besides any reserves its articles "
              "require. If it lacks the funds to keep the reserves up in a year, the shortfall is shared among "
              "Members in proportion to their business with the company that year."),
    '378ZJ': ("On the Board's recommendation and a resolution at the general meeting, a Producer Company can issue "
              "bonus shares out of its general reserves, in proportion to Members' shareholdings on the date of "
              "issue."),
    '378ZK': ("Subject to the articles, the Board can give Members credit linked to the company's business for up "
              "to six months, and loans or advances against security repayable in three months to seven years. A "
              "loan or advance to a director or a director's relative needs the Members' approval in general "
              "meeting."),
    '378ZL': ("General reserves are invested for the best return in approved securities, fixed deposits, units and "
              "government, cooperative or bank bonds. A Producer Company can buy shares in other Producer Companies"
              " and, by special resolution, form subsidiaries and joint ventures.\n\n"
              "Investment in other companies is capped at thirty per cent of paid-up capital and free reserves, "
              "unless a special resolution and Central Government approval allow more. Investments must fit the "
              "company's objects, and are recorded in a register at the registered office that Members can inspect."),
    '378ZM': ("Anyone other than a registered Producer Company who trades under a name containing \"Producer Company"
              " Limited\" faces a fine of up to ten thousand rupees for each day.\n\n"
              "A director or officer who wilfully refuses a Member information on the company's affairs faces up to"
              " six months in prison and a fine of five per cent of the previous year's turnover. One who fails to "
              "hand over books or property, or to call general meetings, faces a fine of up to one lakh rupees, "
              "plus up to ten thousand rupees a day while it continues."),
    '378ZN': ("By resolution at a general meeting, a Producer Company can transfer its assets and liabilities to "
              "another Producer Company, split into two or more, or amalgamate or merge with others. The resolution"
              " needs a majority of all Members, with at least two-thirds of those present and voting, and notice "
              "to Members and creditors first.\n\n"
              "Within a month, a dissenting Member can transfer their shares to an active Member and leave, and a "
              "dissenting creditor can withdraw their money. The resolution then takes effect and transfers the "
              "assets, and companies that disappear are struck off. Members, creditors and employees can appeal to "
              "the Tribunal within thirty days."),
    '378ZO': ("Disputes about a Producer Company's formation, management or business, between Members, former "
              "Members, nominees, the company, its Board, directors, officers or liquidator, are settled by "
              "conciliation or arbitration under the Arbitration and Conciliation Act, 1996, as if the parties had "
              "agreed to it in writing.\n\n"
              "Disputes include claims for debts, a Member's failure to supply produce, and the company's refusal "
              "to take produce. The arbitrator decides whether a dispute falls under this section."),
    '378ZP': ("The Registrar strikes off a Producer Company that does not start business within a year of "
              "registration, stops dealing with its Members, or no longer pursues its objects, after a show cause "
              "notice to the company and its directors. One that does not follow the mutual assistance principles "
              "is struck off under section 248.\n\n"
              "A Member can appeal to the Tribunal within sixty days, and the order does not take effect until the "
              "appeal is decided."),
    '378ZQ': ("This chapter overrides anything inconsistent in the rest of the Act or any other law. Other laws "
              "still apply to a Producer Company where this chapter does not change them."),
    '378ZR': ("All the rules of this Act for private companies apply to a Producer Company, as far as possible, as "
              "if it were a private limited company, unless they conflict with this chapter."),
    '378ZS': ("A Producer Company that was once an inter-State cooperative society can apply to the Tribunal to "
              "become one again, after a resolution of two-thirds of Members present and voting, or at the request "
              "of creditors holding three-fourths of its debts by value. The Tribunal orders meetings, and the "
              "change needs a majority in number holding three-fourths in value of those voting.\n\n"
              "The Tribunal must first be told all material facts. Its order takes effect when filed with the "
              "Registrar. The company must then apply to register as a cooperative society within six months, and "
              "report back to the Tribunal and both registrars."),
    '378ZT': ("By notification, the Central Government can direct that other provisions of the Act do not apply to "
              "Producer Companies, or apply with changes. Each draft notification is laid before Parliament for "
              "thirty days, and both Houses can stop or change it."),
    '378ZU': ("The Central Government can make rules to carry out this chapter on Producer Companies."),
    '379': ("Chapter XXII covers foreign companies. Sections 380 to 386, 392 and 393 apply to every foreign "
            "company.\n\n"
            "Where Indian citizens or Indian companies hold at least half of a foreign company's paid-up share "
            "capital, it must follow this chapter and other prescribed provisions for its business in India as if"
            " it were incorporated in India."),
    '380': ("Within thirty days of setting up a place of business in India, a foreign company files with the "
            "Registrar its charter or constitution (translated into English if needed), its registered office "
            "address, a list of its directors and secretary, the name and address of a person resident in India "
            "authorised to accept notices for it, its principal place of business in India, details of earlier "
            "offices in India, and a declaration that none of its directors or its authorised representative has "
            "been convicted or barred from forming or running companies.\n\n"
            "Any change is reported within thirty days."),
    '381': ("Every calendar year, a foreign company prepares a balance sheet and profit and loss account in the "
            "prescribed form and files a copy with the Registrar, translated into English if needed, with a list "
            "of its places of business in India. The Central Government can exempt or modify this for any foreign"
            " company or class."),
    '382': ("A foreign company displays its name and country of incorporation outside every office in India, in "
            "English and in a language of the locality, and states them on its letters, bill-heads, notices and "
            "other publications.\n\n"
            "If its members' liability is limited, it says so in the same places and on any prospectus."),
    '383': ("A notice or document is validly served on a foreign company if addressed to a person whose name and "
            "address it filed under section 380, and left at or posted or sent electronically to that address."),
    '384': ("Several rules for Indian companies apply to foreign companies too: section 71 on debentures, section"
            " 92 on annual returns, section 135 on CSR, the registration of charges under Chapter VI, and "
            "inspection and investigation under Chapter XIV for their Indian business.\n\n"
            "A foreign company keeps the books of account required by section 128 for its Indian business at its "
            "principal place of business in India."),
    '385': ("The Registrar charges the prescribed fee for registering any document under this chapter."),
    '386': ("For this chapter, certified means certified as a true copy or correct translation in the prescribed "
            "way. Director includes anyone whose directions the Board usually follows. Place of business includes"
            " a share transfer or registration office."),
    '387': ("Nobody can issue, circulate or distribute a prospectus in India for securities of a company "
            "incorporated outside India unless it is dated and signed and gives particulars of the company's "
            "constitution, the law it was incorporated under, where these can be inspected in India, its date and"
            " country of incorporation and its Indian office, as well as everything section 26 requires.\n\n"
            "A condition making an applicant waive these requirements is void. Application forms can be issued "
            "only with a compliant prospectus. Offers to existing members and debenture holders, and issues "
            "uniform with listed securities, are largely exempt."),
    '388': ("A foreign company's prospectus cannot be issued in India if it contains an expert's statement "
            "without the expert's written consent, and a statement in the prospectus that the consent was given "
            "and not withdrawn. Applications made on it must bind everyone to sections 33 and 40, as far as they "
            "apply."),
    '389': ("Before a foreign company's prospectus is issued in India, a copy certified by its chairperson and "
            "two other directors as approved by its managing body must be filed with the Registrar, with the "
            "experts' consents and prescribed documents. The prospectus must state on its face that this has been"
            " done."),
    '390': ("The Central Government can make rules on Indian Depository Receipts issued by foreign companies: how"
            " they are offered, what the prospectus or letter of offer discloses, how they are held through "
            "depositories, custodians and underwriters, and how they are sold and transferred."),
    '391': ("Sections 34 to 36, on liability for misleading prospectuses and fraudulently inducing investment, "
            "apply to a foreign company's prospectus and to Indian Depository Receipts.\n\n"
            "Where a foreign company has raised money through securities under this chapter and not repaid it, "
            "Chapter XX on winding up applies to closing its place of business in India, as if it were an Indian "
            "company."),
    '392': ("A foreign company that breaks this chapter faces a fine of one to three lakh rupees, plus up to "
            "fifty thousand rupees for each day the breach continues. Every officer in default faces a fine of "
            "twenty-five thousand to five lakh rupees."),
    '393': ("A foreign company's failure to follow this chapter does not make its contracts invalid, and it can "
            "still be sued on them. But it cannot itself sue, claim a set-off or bring a counter-claim on those "
            "contracts until it has complied."),
    '393A': ("By notification, the Central Government can exempt any class of foreign companies, or companies "
             "incorporated outside India, from any provision of this chapter. Each notification is laid before "
             "both Houses of Parliament."),

}


def get(number):
    """The summary for a section, or None. `act.py` treats None as 'do not
    publish this section yet' rather than falling back to the bare text."""
    return SUMMARIES.get(str(number))


def covered(numbers):
    """Which of these section numbers have a summary written. A chapter goes
    live only when every one of its sections is covered."""
    return [n for n in numbers if str(n) in SUMMARIES]
