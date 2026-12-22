# Guide pages: one deep question-and-answer page per subject, drawn from Steve's
# LinkedIn articles and videos. Imported by build.py.

# Guide 3 was a draft (built only with INCLUDE_DRAFTS=1) until Steve said go on 4 October 2026. The release date is the
# actual first-publication date and never moves.
WOL_GUIDE_DRAFT = False  # published 4 October 2026 on Steve's go
WOL_GUIDE_RELEASE = "2026-10-04"

GUIDES = [
    {
        "slug": "nominees-annuity/guide",
        "parent": "nominees-annuity",
        "title": "The nominees' annuity: every question answered",
        "short_title": "Nominees' annuity guide",
        "seo_title": "Nominees' annuity: UK rules and inheritance tax from 2027",
        "seo_description": "The nominees' annuity explained: who can have one, the inheritance tax exclusion from April 2027, income tax, real quotations, and whether buying one is a gift.",
        "meta_description": (
            "The nominees' annuity, explained by Steve Hunt ACII TEP: what it is, who can be a nominee, how the "
            "inheritance tax exclusion from 6 April 2027 works, how the income is taxed, real quotations, and "
            "the unsettled question of whether buying one is a lifetime gift. Every answer links to the law."
        ),
        "published": "2026-10-02",
        "modified": "2026-12-22",
        "reviewed": "2026-10-02",
        "intro": (
            "This guide answers the questions people ask about the nominees' annuity. In everyday terms, that is "
            "whether a pension annuity can keep paying a son, daughter or grandchild after the parent dies, and what "
            "that means for inheritance tax from April 2027. It draws on Steve's LinkedIn articles, his video, the "
            "Acts and HMRC's published guidance. Each answer stands on its own and ends with its sources. Where an "
            "answer is Steve's own reading of the law rather than settled law, it says so."
        ),
        "short_answer": [
            "A nominees' annuity is an annuity paid to someone a pension member nominates, such as an adult child or "
            "grandchild, who is not a dependant under the pension tax rules. Bought in the member's lifetime together "
            "with the member's own lifetime annuity, the income carries on to the nominee for the rest of their life "
            "when the member dies, and from 6 April 2027 it is excluded from the member's estate for inheritance tax.",
            "The nominee's income is taxable if the member dies at 75 or over, and free of income tax if the member "
            "dies under 75. In August 2026 two insurers were quoting, both for nominees aged 40 or over. Whether buying "
            "one counts as a lifetime gift for inheritance tax has not been settled.",
        ],
        "short_sources": ["fa2004p27AA", "fa2004p27A", "ihta150A", "itepa646B", "tn333", "ptm072200", "q_age40"],
        "qa": [
            ("What is a nominees' annuity?",
             "An annuity payable to a nominee of a pension member. The law gives it two routes: bought together with "
             "a lifetime annuity payable to the member, where the member becomes entitled to that annuity on or after "
             "6 April 2015; or bought after the member's death, where the member died on or after 3 December 2014. "
             "This guide is about the first route, because that is the one excluded from inheritance tax. In everyday "
             "terms it is a joint life annuity where the second life is a child, grandchild or anyone else the member "
             "chooses, rather than a spouse or civil partner.",
             ["fa2004p27AA", "ptm072200"]),
            ("Who can be a nominee?",
             "An individual who has been nominated, by the member or by the scheme administrator, and who is not a "
             "dependant under the pension tax rules. A member's child under 23 is a dependant. A child aged 23 or "
             "over can be a nominee even if the member supports them financially, unless they are dependent because "
             "of physical or mental impairment or an older scheme's rules keep them as a dependant. For people other "
             "than the member's children, financial dependence on the member, mutual financial dependence, or "
             "dependence because of impairment can make them a dependant rather than a nominee. A spouse or civil "
             "partner is a dependant, not a nominee. A nominee need not be related to the member. A scheme "
             "administrator's nomination only counts while there is no dependant and no individual or charity "
             "nominated by the member for the relevant benefits.",
             ["fa2004p27A", "fa2004p15", "ptm071200", "tn333"]),
            ("What is the difference between one bought in the member's lifetime and one bought after death?",
             "Only the lifetime version is excluded from inheritance tax. A nominees' annuity bought in the member's "
             "lifetime, together with the member's own lifetime annuity, is an excluded benefit under section "
             "150A(6)(c) of the Inheritance Tax Act 1984 for a death on or after 6 April 2027. A nominees' annuity "
             "bought after the member's death, with unused funds, is a different route and is not in that list. Age "
             "at death matters to the income tax position of both, but the conditions differ: for an after-death "
             "purchase using unused uncrystallised funds, tax-free treatment also requires the nominee to become "
             "entitled within two years of the day the scheme administrator first knew, or could reasonably have "
             "been expected to know, of the death.",
             ["fa2004p27AA", "ihta150A", "itepa646B", "ptm072210", "tn333"]),
            ("Does it have to be one joint life contract?",
             "No. The law says the nominees' annuity must be purchased together with the member's lifetime annuity, "
             "and that means related to it. HMRC's manual explains that as the same contract, written on a joint "
             "life basis, or a separate contract with the same insurer or another one, bought within 7 days before "
             "or after the member's own annuity. A separate contract bought outside that window is not the "
             "lifetime-purchased related annuity discussed here.",
             ["fa2004p27AA", "ptm072200"]),
            ("Is a nominees' annuity excluded from inheritance tax from 6 April 2027?",
             "Yes, if it was purchased together with a lifetime annuity payable to the member. Section 150A of the "
             "Inheritance Tax Act 1984, inserted by the Finance Act 2026 for deaths on or after 6 April 2027, brings "
             "most unused pension money into the estate. Subsection (6)(c) lists a dependants' annuity or a nominees' "
             "annuity purchased together with a lifetime annuity payable to the member as an excluded benefit, and "
             "HMRC's technical note confirms there is no requirement for the other party to be a dependant of the "
             "member.",
             ["ihta150A", "fa2026s66", "fa2026s71", "tn333"]),
            ("Why is it bought with no guarantee period and no value protection?",
             "Because those extras count for inheritance tax, even though the nominee's annuity itself does not. The "
             "exclusion covers the annuity that carries on to the nominee. A guarantee period that keeps paying "
             "after death is brought into scope by HMRC's note as a continuing payment, and value protection that "
             "returns unused capital as a lump sum is not among the excluded benefits, so each would need its own "
             "assessment, after any exemptions and allowances. Having neither is not a condition of the exclusion; "
             "it is the choice made in the quotations in the video, so that nothing was left in scope.",
             ["ihta150A", "tn322", "tn333"]),
            ("Is the nominee's income taxable?",
             "It depends on the member's age at death. If the member dies at 75 or over, the income is taxed as pension "
             "income in the nominee's hands. If the member dies under 75, and the annuity was bought together with the "
             "member's own annuity with no payment before 6 April 2015, the income is free of income tax. In the video "
             "example Mr Miggins is already 75, so Amy's income is taxable.",
             ["itepa646B", "ptm072210", "inherit"]),
            ("Can the nominee get the income tax back through salary sacrifice?",
             "Possibly some of it. An employed nominee can give up salary in exchange for employer pension "
             "contributions, which lowers the income that is taxed, so in effect the parent's pension income "
             "replaces the salary and the salary goes into the nominee's own pension. The annuity itself stays "
             "taxable, and any saving depends on the nominee's earnings, their pension allowances and their "
             "employer. From 6 April 2029, salary-sacrificed pension contributions above £2,000 a year are scheduled "
             "to attract National Insurance; income tax relief on pension contributions is unchanged by that "
             "measure.",
             ["nics2026", "salsac", "itrates", "steve_p2"]),
            ("What does a nominees' annuity pay? The real quotations",
             "On 11 August 2026 Just quoted £29,153.64 a year, £2,429.47 a month, a rate of 5.83%, on a £500,000 "
             "fund for a father of 75 and a daughter of 45: level, no guarantee, no value protection, paid monthly "
             "in arrears, with 100% continuing to the daughter for life. On 10 August 2026 Canada Life quoted "
             "£28,925.76 a year, 5.79%, on the same terms. Both were at standard rates with no adviser charge. These "
             "are dated illustrations held on file, not recommendations, and rates may have changed since.",
             ["q_nominees", "steve_p2"]),
            ("What happens when the member dies?",
             "If the nominee outlives the member, the agreed income continues to the nominee for the rest of the "
             "nominee's life. In the quoted example the continuation is 100% of the gross income. The "
             "lifetime-purchased related annuity is kept out of the member's notional pension property by the "
             "statutory exclusion in section 150A(6)(c), not simply because the insurer pays the nominee directly. "
             "Executors may still need to consider whether the purchase involved a lifetime transfer that has to be "
             "reported.",
             ["fa2004p27AA", "ihta150A", "tn333"]),
            ("What happens if the nominee dies first, or both die early?",
             "The annuity ends when the last surviving named life dies. If the nominee dies before the member, the "
             "member's income continues for his lifetime and then stops. If both die early, with no guarantee period "
             "and no value protection, nothing more is paid. That is a risk of the contract illustrated here, not a "
             "condition of the tax exclusion. One way to protect against it is life assurance on the nominee's own "
             "life, in trust: term cover protects only for its term, premiums must be kept up, and total premiums "
             "can exceed the payout. Whether that is worth doing depends on the family's circumstances.",
             ["q_nominees", "steve_p2"]),
            ("Can a widow buy a nominees' annuity with the pension she inherited?",
             "No. The excluded version must be purchased together with a lifetime annuity payable to the member, and "
             "she was not the member; her husband was. The opportunity to arrange it ended when he died. She can still "
             "buy an annuity on her own life with what she inherited, and she can buy a nominees' annuity with her own "
             "pension, because she is the member of that.",
             ["fa2004p27AA", "ihta150A", "steve_p2"]),
            ("Can a member set up nominees' annuities for more than one child?",
             "Yes. Nothing in the pension rules limits a member to one nominee. A member with two children can buy two "
             "nominees' annuities, one for each child, each with its own slice of the fund, bought in his lifetime "
             "alongside his own annuity. The insurers take one second life per contract, and in August 2026 wanted each "
             "nominee to be 40 or over, so each one is quoted separately. Each purchase raises the same unsettled gift "
             "question answered below.",
             ["fa2004p27AA", "ptm072200", "q_age40"]),
            ("Why do insurers want the nominee to be 40 or over?",
             "That is the insurers' own condition, not the law. In August 2026 the two insurers who quoted both drew "
             "their line at age 40. In law the nominee can be any age, although a member's own child under 23 is a "
             "dependant, not a nominee. The other insurers asked at the time said no, though some were reviewing. "
             "Steve's expectation in August 2026 was that the age condition would not move before April 2027; that "
             "is his forecast, and the market may have changed since.",
             ["fa2004p27A", "fa2004p15", "q_age40", "steve_p2"]),
            ("Can a nominees' annuity bring an estate back under the £2 million taper?",
             "On the arithmetic, yes, leaving aside the unsettled gift question below. Steve's example from July "
             "2026: a widower of 69 with a £1 million pension and a £2.5 million estate including it, everything to "
             "his son, aged 39. Die on 7 April 2027 and the pension counts, the estate is £500,000 over the £2 "
             "million taper threshold, the residence nil rate bands fall from £350,000 to £100,000, and the bill is "
             "£700,000. Use the whole £1 million to buy his own lifetime annuity with a nominees' annuity for his "
             "son, purchased together, and the estate falls to £1.5 million, the residence bands are fully restored, "
             "and the bill on the same death is £200,000. The son would get an income for life, tax free if his "
             "father died before 75. The example assumes the full transferred bands are available and claimed, that "
             "a home of enough value passes to the son, and that nothing else, such as other gifts, reliefs or death "
             "benefits, disturbs the sums; the annuity rate was an estimate. It is an illustration, not an available "
             "quotation: the son was 39, and the insurers quoting in August 2026 wanted the nominee to be 40 or "
             "over.",
             ["ihta150A", "ihta8D", "rnrb", "itepa646B", "steve_p1"]),
            ("Is buying a nominees' annuity a lifetime gift for inheritance tax?",
             "Nobody has settled it, and this guide does not settle it. What follows is Steve's analysis, not HMRC's "
             "published position. His reading: buying the continuation for another person out of a pension may be a "
             "transfer of value, because it can leave the member's estate smaller, and if the conditions for a "
             "potentially exempt transfer are met it may be a PET. The exclusion at death in section 150A does not "
             "answer that lifetime question. On his reading, before 6 April 2027 the answer may be yes, and after 6 "
             "April 2027 it turns on whether what the member holds over the pension is a right or a general power, "
             "explained in the next question. HMRC's technical note says the 2027 changes do not alter the existing "
             "position for lifetime transfers, but that passage is about money taken out of a pension and then given "
             "away; it does not expressly decide this purchase. HMRC's manual says lifetime charges from changes to "
             "pension rights generally arise only where the member was in ill health. Pension lifetime transfers "
             "have reached the Supreme Court, in HMRC v Parry in 2020, but that case concerned a different "
             "transaction and does not decide this one. Steve's first full argument is in Osborne's Get Out of Jail "
             "Card Under Attack. His reading since 14 December 2026 is on the page Is buying a nominees' annuity a "
             "lifetime gift?",
             ["ihta3", "ihta3A", "ihta150A", "tn1125", "ihtm17041", "parry", "steve_pet", "steve_rorp"]),
            ("Why does it matter whether a pension is a right or a power?",
             "Because the Act counts them differently, and this is the heart of Steve's analysis. Your estate is the "
             "property you are beneficially entitled to (section 5(1)). Section 5(2) adds property you do not own "
             "but have a general power to dispose of as you think fit, except settled property, meaning property in "
             "a trust; a general power is a specific test, and not every power, request or nomination over a pension "
             "meets it. Section 151(4) says that for pension schemes the words 'other than settled property' are "
             "treated as omitted, so until 6 April 2027 a pension trust over which the member holds a general power "
             "counts as his, and giving part of it away can be a gift. From 6 April 2027 the Finance Act 2026 omits "
             "section 151(4) and replaces section 151(3) with a rule that sections 49 to 53 do not apply to pension "
             "property. After that, on Steve's reading, a settlement power over the fund no longer counts, because "
             "section 272 says property does not include a settlement power. On 2 October 2026 Steve thought a right "
             "was the more likely answer. Since 14 December 2026 his reading is that the member's choice can be both "
             "a right and a settlement power, and that section 272 then takes the choice out of the member's estate. "
             "The strongest argument against his reading is that the member may also own a separate right to be paid "
             "from the pension. A separate right would still count under section 5(1), before and after April 2027. "
             "Rights and powers can exist side by side, and which a member holds depends on the scheme and the "
             "contract. Even "
             "if the pension counts, a gift still needs a loss to the estate and the PET conditions to be met. This "
             "is his reading of the words, not a ruling, and no court has decided this particular question.",
             ["ihta5", "ihta47A", "ihta151", "ihta151old", "fa2026s69", "ihta272", "ihta3A", "steve_pet",
              "steve_rorp"]),
            ("If it is a gift, how big would it be?",
             "The statutory starting point is the loss to the member's estate on the day. This guide does not "
             "establish an accepted valuation for this purchase, and what follows is Steve's illustrative "
             "income-ratio calculation, not an actuarial valuation or an HMRC-approved method. In round numbers: a "
             "pot that would buy a single life annuity of £10,000 a year buys £5,000 a year instead so that 100% "
             "continues to his son, so he has given up half the income, and half of a £100,000 pot is £50,000. On "
             "real quotations run on 19 September 2026, a pot of £99,368.63 bought £10,000 a year single life or "
             "£6,084.36 a year with a 45-year-old second life, a drop of 39.16% (39.1564% unrounded), which applied "
             "to the pot gives £38,909.18, and £15,563.67 of tax at 40% if death came within three years with no "
             "allowances left. HMRC's actuaries would value a real case on age and health, and the figure could be "
             "larger or smaller.",
             ["ihta3", "gifts", "q_sept", "steve_pet"]),
            ("If it is a gift, when does the seven-year clock start, and what happens on death within seven years?",
             "If the purchase is a potentially exempt transfer, the clock starts on the day the annuity is bought. A "
             "PET made seven years or more before death is exempt; any other becomes chargeable. A chargeable gift "
             "uses up the nil rate band before the estate does, so a gift within the band reduces what is left for "
             "the estate, and a gift above it may itself bear tax. Where the gift itself is taxed, taper relief "
             "reduces the tax if the gift was made more than three years before death: 80% of the full rate at three "
             "to four years, down to 20% at six to seven years. Taper reduces the tax, not the size of the gift.",
             ["ihta3A", "ihta7", "gifts"]),
            ("Where would it be reported after death?",
             "On both pension and gift forms, which work together. Form IHT409, pensions, asks whether the deceased "
             "transferred, nominated, assigned or changed pension benefits in the two years before death. HMRC's "
             "notes to the main form say that if you want to include your own value for pension benefits given away, "
             "you enter it on form IHT403, gifts and other transfers of value, and explain how you arrived at it. So "
             "if the purchase were a gift, its value would sit on IHT403 with the explanation on IHT409. That is one "
             "reason the point is easy to miss.",
             ["iht400notes", "iht403", "iht409", "steve_pet"]),
            ("Is there a two-year rule?",
             "Not a rule that settles it, and not a safe harbour. HMRC's manual says that where a transfer of "
             "pension rights was made more than two years before death, HMRC can generally assume the member was in "
             "normal health unless there is evidence otherwise, and that lifetime charges from changes to pension "
             "rights generally involve a loss to the estate only where the member was in ill health at the time. "
             "Form IHT409 asks about changes to pension benefits in the two years before death. That is HMRC's "
             "enquiry practice, not a statutory exemption after two years, and it is a different two-year period "
             "from the one that affects the income tax position of an annuity bought after death. Buying a nominees' "
             "annuity in good health, well before death, is a different thing from a change made on a deathbed.",
             ["ihtm17070", "ihtm17041", "iht409", "steve_p1"]),
            ("How can the seven-year risk be covered?",
             "For the possible failed-gift liability discussed here, the relevant cover is on the member's life. A "
             "policy held in a suitable trust can provide money to the trustees outside the member's estate following "
             "a covered death, subject to the conditions below. Cover for a fixed term and whole of life "
             "cover last for different periods: term cover ends when the term ends, while whole of life pays "
             "whenever death occurs, including after the seven years when a PET would no longer fail. So whole of "
             "life would pay in the seven-year window and beyond it; its payout is not confined to a failed gift. "
             "The tax position has its own conditions. An annuity and a life policy on the same life can be treated "
             "as associated operations under sections 263 and 268 of the Inheritance Tax Act 1984; HMRC's Statement "
             "of Practice E4 treats them as not associated where the policy was issued on full medical evidence, at "
             "minimum a private medical attendant's report used in normal underwriting, and would have been issued "
             "on the same terms if the annuity had not been bought. Premiums are only exempt as normal expenditure "
             "out of income if all three conditions in section 21 are met: part of the person's normal expenditure, "
             "made out of income taking one year with another, and leaving enough income to keep their usual "
             "standard of living; and section 21 has a special rule where an annuity has been bought on the same "
             "life. Whether cover suits a family, the amount, the exclusions and keeping up the premiums all need "
             "separate consideration. Whole of life assurance has its own page on this site.",
             ["ihta263", "ihta268", "ihta21", "ihtm20211", "ihtm20375", "steve_pet"]),
            ("Does a nominees' annuity lose value with inflation, and can it be undone?",
             "A level annuity pays the same amount for life, so its buying power falls with inflation; escalating "
             "versions start lower. Once the cancellation period has passed, an annuity purchase normally cannot be "
             "reversed, so the decision is for the member's life and the nominee's life after that. The quotations "
             "above were all level.",
             ["q_nominees", "steve_history"]),
            ("How does it compare with leaving the pension fund to the child?",
             "From 6 April 2027 an unused fund left at death counts in the estate. After the exemptions and "
             "allowances available, the exposure is 40%, with a marginal effect of 60% on the slice that tapers away "
             "the residence nil rate band, plus income tax on withdrawals if death is at 75 or over. The site's "
             "worked example on the pensions page, with all its assumptions, shows a £500,000 fund costing a family "
             "£516,000 in extra inheritance tax and income tax combined, across the family, not deducted from the "
             "pension itself. A nominees' annuity bought in the member's lifetime with his own annuity is excluded, "
             "so that inheritance tax does not arise on it, and the nominee pays income tax on the income only if "
             "the member died at 75 or over. The price is that the capital becomes an income for two lives, with no "
             "lump sum, and in the example no guarantee, no value protection and no inflation protection. The "
             "unsettled gift question sits on top.",
             ["ihta150A", "ihta8D", "rnrb", "itepa646B", "pensions_example"]),
            ("Where did the nominees' annuity come from?",
             "From George Osborne. In March 2014 he said no one would have to buy an annuity, and annuity sales fell "
             "sharply over the next two years. On 29 September 2014 he announced that anyone dying under 75 could "
             "pass an unused pension fund to anybody tax free, but not an annuity. On 3 December 2014 the government "
             "levelled that up: annuity income could pass to anyone too, on the same tax-free basis. The Taxation of "
             "Pensions Act 2014 added the definition of a nominee to the pension tax rules, and the Finance Act "
             "2015, which received Royal Assent on 26 March 2015, added paragraph 27AA, the nominees' annuity, from "
             "6 April 2015. In Steve's experience nothing then happened for more than a decade: he found no "
             "mainstream insurer marketing one, and the first quotations he obtained were in August 2026, from Just "
             "and Canada Life. When Parliament wrote the 2027 rules it named the nominees' annuity and excluded it.",
             ["tpa2014", "fa2015", "fa2004p27AA", "ihta150A", "steve_p1", "steve_history"]),
        ],
        "articles": [
            ("jail", "Part Four: is buying one a gift? The right or power argument in full, with the hedge."),
            ("oneword", "Part Two: the Mr Miggins and Amy figures, the insurers' answers, and the age 40 condition."),
            ("killed", "Part One: where the nominees' annuity came from, and the £2 million taper example."),
            ("husband", "Part Three: what happens to a pension left to a widow, the £516,000 example."),
        ],
        "keywords": ["nominees' annuity", "nominee annuity", "joint life annuity", "pension inheritance tax 2027",
                     "potentially exempt transfer", "Finance Act 2004 Schedule 28 paragraph 27AA",
                     "Inheritance Tax Act 1984 section 150A", "section 151(4)"],
    },
    {
        "slug": "pensions-and-inheritance-tax-from-april-2027/guide",
        "parent": "pensions-and-inheritance-tax-from-april-2027",
        "title": "Pensions and inheritance tax from April 2027: every question answered",
        "short_title": "Pensions and IHT 2027 guide",
        "seo_title": "Pensions and inheritance tax from April 2027: every question answered",
        "seo_description": "From 6 April 2027 unused pensions count for inheritance tax. What is caught, what is excluded, who pays, income tax on top, and the £516,000 example.",
        "meta_description": (
            "Pensions and inheritance tax from 6 April 2027, explained by Steve Hunt ACII TEP: what is caught, what "
            "is excluded, who pays and when, the Pensions Direct Payment Scheme, income tax on top, and the £516,000 "
            "worked example. Every answer links to the law."
        ),
        "published": "2026-10-03",
        "modified": "2026-10-03",
        "reviewed": "2026-10-03",
        "intro": (
            "This guide answers the questions people ask about pensions and inheritance tax from 6 April 2027, such "
            "as whether a family will pay inheritance tax on a parent's unspent pension, and who pays it. It draws "
            "on Steve's LinkedIn articles, his video, the Finance Act 2026 and HMRC's two technical notes of May and "
            "August 2026. Each answer stands on its own and ends with its sources. Where an answer is Steve's own "
            "reading rather than settled law, it says so. HMRC expects to publish a third technical note in the "
            "autumn and its detailed guidance by April 2027, and this guide will be reviewed against them."
        ),
        "short_answer": [
            "From 6 April 2027, most unused pension funds and pension death benefits count as part of the estate for "
            "inheritance tax, under section 150A of the Inheritance Tax Act 1984. Pensions left to a spouse, civil "
            "partner or charity are usually exempt, subject to the conditions of those exemptions, and four kinds of "
            "benefit are excluded altogether, including qualifying death in service benefits and joint life "
            "annuities bought together with the member's own annuity.",
            "The personal representatives report the pension and are liable for the tax, which is due by the end of "
            "the sixth month after the month of death and which the scheme can pay straight to HMRC on a valid "
            "request. If the member died at 75 or over, the beneficiary also pays income tax on what they draw, but "
            "not on the part that pays the inheritance tax on the pension. Where a pension takes an estate over £2 "
            "million the combined cost can be severe: in the site's worked example, on its stated assumptions, a "
            "£500,000 pension costs a family £516,000.",
        ],
        "short_sources": ["ihta150A", "fa2026s71", "ihta18", "ihta23", "tn22", "ihta226", "ihta226B", "itepa567B", "pensions_example"],
        "qa": [
            ("What changes for pensions and inheritance tax on 6 April 2027?",
             "For deaths on or after 6 April 2027, most unused pension funds and pension death benefits count as part "
             "of the estate for inheritance tax. Section 150A of the Inheritance Tax Act 1984, inserted by the "
             "Finance Act 2026, treats a member of a registered pension scheme (or of a qualifying non-UK or section "
             "615(3) scheme) as beneficially entitled, immediately before death, to what it calls notional pension "
             "property. Above the nil rate bands that can mean tax at 40%. Pensions left to a spouse or civil partner "
             "are usually exempt, subject to the conditions of the spouse exemption, and some benefits are excluded "
             "altogether.",
             ["ihta150A", "fa2026s66", "fa2026s71", "tn12", "ihta18"]),
            ("Why were most pensions outside inheritance tax before April 2027?",
             "Because most pension schemes pay death benefits at the discretion of the scheme's trustees or provider. "
             "Until they decide, nobody is entitled to the money, so in most cases it was not part of anyone's "
             "estate. It already counted where it was payable to the estate as of right, or where the member could "
             "make a binding nomination or otherwise had a general power over it. From 6 April 2027 trustee "
             "discretion no longer decides whether a pension is in scope, although it still matters for who receives "
             "it and when.",
             ["ihtm17051", "ihtm17052", "tn21"]),
            ("What is notional pension property?",
             "It is the Act's name for the pension value that section 150A treats the member as owning, immediately "
             "before death, for inheritance tax. For a money purchase pension it is broadly the fund that may or must "
             "be used to provide benefits on death; for a defined benefit scheme it is the lump sum death benefits "
             "and guaranteed continuing payments; excluded benefits are taken off. In Steve's analysis the word "
             "notional carries the whole change: the member is treated as owning the pension for the charge, yet "
             "HMRC's technical note says the member is not treated as owning the pension's assets when it rules out "
             "business property relief, agricultural property relief, loss on sale relief and payment by instalments.",
             ["ihta150A", "tn321", "tn322", "tn1121", "tn1123", "tn1124", "steve_p2"]),
            ("Does it apply if someone dies before 6 April 2027?",
             "No. The change applies to deaths on or after 6 April 2027. If the member dies before that date, the "
             "current rules apply, even if the benefits are paid to the beneficiaries after it.",
             ["fa2026s71", "tn12"]),
            ("Which pensions are caught?",
             "Unused money in personal pensions, SIPPs and money purchase workplace schemes, including drawdown "
             "funds, and lump sum death benefits and guaranteed continuing payments from defined benefit schemes. "
             "Qualifying non-UK pension schemes and section 615(3) schemes are caught too. For money purchase "
             "pensions the count also includes amounts not held in the member's own pot where they can reasonably be "
             "expected to be used to pay death benefits, such as cash balance benefits or an expected augmentation.",
             ["ihta150A", "tn321", "tn322", "tn26"]),
            ("Which pension benefits are excluded?",
             "Four kinds, listed in section 150A(6): a dependants' scheme pension, from any type of arrangement; a "
             "trivial commutation lump sum that replaces a dependants' scheme pension; a dependants' or nominees' "
             "annuity bought together with the member's own lifetime annuity; and death in service benefits, meaning "
             "benefits payable only because the member was in employment or other work immediately before death. The "
             "test is what the scheme allows, not only what is chosen after the death: a benefit is excluded only "
             "where it may only be paid in one of those forms. HMRC's August 2026 note says that if a dependant could "
             "have used the fund to buy a dependants' annuity but chooses a dependants' scheme pension, that pension "
             "is not excluded. Other benefits payable on death are counted, valued as section 150A sets out.",
             ["ihta150A", "tn331", "tn332", "tn333", "tn334", "tn2_dsp"]),
            ("Are annuity guarantee periods and value protection included?",
             "Yes. Where payments carry on to someone else after death under a guarantee period, they are brought "
             "into scope, and value protection, which returns unused capital as a lump sum death benefit, is not an "
             "excluded benefit either. A single life annuity with neither has no death benefit, so there is nothing "
             "left in it to count when the annuitant dies. HMRC's August 2026 note gives the example of an annuity "
             "that ceased on death, valued at nil.",
             ["ihta150A", "tn322", "tn2_ex1"]),
            ("Are death in service benefits included?",
             "Not if they qualify for the exclusion. It covers benefits payable because the member was employed, or "
             "in other work of a particular description, immediately before death, and that would not be payable "
             "otherwise. A refund of contributions that would have been paid anyway is not covered. Lump sums from "
             "the scheme of a previous job, where the member was a deferred member, normally are not covered either, "
             "although someone who left under a redundancy package may still count as employed under its terms or the "
             "scheme rules. Employers and schemes decide whether people on career breaks or long-term sickness "
             "absence count as in employment.",
             ["ihta150A", "tn334", "tn2_deferment"]),
            ("Is a pension left to a husband, wife or civil partner taxed?",
             "Usually there is no inheritance tax, subject to the spouse-exemption conditions. Benefits that go to a "
             "spouse or civil partner are exempt under section 18. The main exception: where the person who died was "
             "a long-term UK resident and their spouse or civil partner is not, the exemption is capped at the nil "
             "rate band limit, less any amount already used. Unmarried partners are not covered. The exemption defers "
             "the tax rather than removing it: if the survivor still holds the money when they die on or after 6 "
             "April 2027, it can count in their estate then, and unless they have remarried there is no spouse "
             "exemption to use. It is an inheritance tax exemption only, and does not make the pension income free of "
             "income tax.",
             ["ihta18", "tn34", "steve_p2"]),
            ("Does an inherited pension count in the estate of the person who inherited it?",
             "Yes, remaining inherited drawdown can count on the beneficiary's death on or after 6 April 2027. HMRC's "
             "August 2026 technical note expressly illustrates money inherited before April 2027 being included when "
             "the beneficiary later dies. In its example a mother dies in July 2026, her son puts his share into "
             "beneficiary drawdown, and when he dies in November 2030 what is left in that account counts as his "
             "notional pension property, alongside his own pensions. The site's worked example rests on the same "
             "point: Mrs Miggins inherits her husband's pension before April 2027 and dies in 2029 with it still in "
             "drawdown. Money already paid out of the scheme to the beneficiary is part of their ordinary estate "
             "instead.",
             ["ihta150A", "tn2_beneficiary", "pensions_example"]),
            ("Who is responsible for paying the inheritance tax on a pension?",
             "The personal representatives. They report the pension and are liable for the tax on it. Once the "
             "pension is vested in a beneficiary, meaning the trustees have decided who receives it (or, in a "
             "non-discretionary scheme, the beneficiary is identified under the scheme rules), that beneficiary "
             "becomes jointly and severally liable with them for the tax attributable to it. The pension scheme "
             "administrator is not normally liable, unless it fails to act on a valid withholding notice or payment "
             "notice.",
             ["fa2026s67", "tn21", "tn22"]),
            ("When must the tax be paid?",
             "By the end of the sixth month after the month of death, as for the rest of the estate. Interest runs on "
             "anything unpaid after that. The ten-year instalment option is not available for pension funds.",
             ["ihta226", "ihta233", "tn23", "tn1124"]),
            ("Does the tax on the pension have to be paid before probate?",
             "Normally, yes. HMRC's note says personal representatives must pay the inheritance tax due at that "
             "stage, including on pensions, and submit an account before they can apply for probate. In some cases "
             "HMRC will agree to postpone payment of some of the tax, with interest still running. The pension's "
             "share can be paid by the scheme under a payment notice, which can be used before probate is granted.",
             ["tn10", "ihtm05120", "tn7"]),
            ("Can the pension scheme pay the tax straight to HMRC?",
             "Yes, on a valid request. Under the Pensions Direct Payment Scheme, the personal representatives, or a "
             "beneficiary (including the trustees of a trust that benefits), can give the scheme administrator a "
             "payment notice for the tax they are liable for on the pension. The scheme must pay HMRC within 35 days "
             "of receiving a valid notice. The notice must be for at least £1,000, cannot exceed the tax and interest "
             "the person giving it is liable for on the pension in that scheme, and cannot exceed the benefits still "
             "unpaid, after deducting anything already paid out or already covered by an earlier payment notice. It "
             "is optional, a prospective personal representative cannot give one, and money already "
             "used to secure an annuity counts as paid out, so it is not available.",
             ["ihta226B", "fa2026s68", "tn7", "tn732", "tn2_validity", "tn74"]),
            ("Can the personal representatives hold back the pension until the tax is paid?",
             "Partly. A personal representative, or a prospective one, meaning someone with reason to believe they "
             "will become a personal representative, who knows or has reason to believe they may be liable for "
             "inheritance tax on the pension can give a withholding notice. While it has effect, the scheme cannot "
             "pay a beneficiary more than half of their entitlement, counting anything already paid. It lasts until "
             "the tax and interest are paid, the notice is withdrawn, or 15 months after the end of the month of "
             "death, whichever comes first. It does not change when the tax is due, and it does not apply to excluded "
             "benefits or to exempt beneficiaries such as a spouse.",
             ["ihta226A", "fa2026s68", "tn6", "tn2_amount"]),
            ("Does the pension pay the inheritance tax it causes?",
             "Not necessarily. The tax on an estate is shared across the parts that bear it, in proportion to their "
             "values, so the pension bears its proportionate share of the whole bill. That share is a different "
             "calculation from the extra tax that adding the pension caused, and the two need not match. A payment "
             "notice is limited to the tax on the pension. In the site's worked example the pension's share is "
             "£140,000 of a £300,000 increase in the estate's tax, so £160,000 falls on the rest of the estate.",
             ["ihta265", "ihta226B", "tn732", "pensions_example"]),
            ("How do personal representatives find the pensions and their values?",
             "They should take reasonable steps to identify every scheme, then ask each one for the basic "
             "information. Regulations made on 13 July 2026 (SI 2026/818) set the timetable from 6 April 2027. The "
             "value of the pension, or an estimate with an explanation of how it was reached, is due within 28 "
             "days of a valid request, and an estimate must be followed by the actual value within 14 days of it "
             "being known. Information dependent on deciding the beneficiaries is due by the later of the "
             "applicable 28-day deadline and the end of the 14-day period beginning when all beneficiaries are "
             "decided. Further information is required where an inheritance tax account must be filed, even if no "
             "tax is due. If a pension turns up after the account has gone in, a corrective account is needed.",
             ["si2026818", "tn25", "tn2_basic", "tn2_pexempt", "tn2_further", "tn4"]),
            ("Will the people who inherit also pay income tax?",
             "It depends on the type of benefit and on whose death it follows. As a general rule, if the person died "
             "at 75 or over, death benefits paid to people are taxable as the recipient's income. If they died under "
             "75, survivors' annuities and beneficiary drawdown are usually tax free, and many lump sums are tax free "
             "within the deceased's lump sum and death benefit allowance, some only if paid within two years. There "
             "are exceptions: a trivial commutation lump sum death benefit is taxable whatever the age, and "
             "dependants' scheme pensions are always taxable as pension income, even where they are excluded from "
             "inheritance tax. "
             "Where a pension passes on a second time, the successor's position depends on the age at death of the "
             "previous beneficiary, not the original saver. That is why Amy's withdrawals in the site's example are "
             "taxable after her mother dies at 75 or over, even though her father died under 75.",
             ["tn8", "inherit", "ptm072430", "ptm073700", "ptm073400"]),
            ("Is income tax charged on the part of the pension used to pay inheritance tax?",
             "No. Where the statutory conditions are met, pension income can be reduced by the inheritance tax and "
             "interest attributable to those pension death benefits and borne by the beneficiary. This is not a "
             "deduction for the extra inheritance tax attributable to other estate assets. If the scheme pays the "
             "tax under a payment notice, the benefits are reduced first, so income tax falls only on what is "
             "left. If the beneficiary bears the tax another way, they can reduce their taxable pension income by "
             "working with HMRC.",
             ["itepa567B", "fa2026s70", "tn82"]),
            ("Why do people say an inherited pension can be taxed at 87% or more?",
             "The 87% is a simplified illustration of the combined family tax, not a tax rate in law, and it is not "
             "all taken from the pension. It adds three layers for each pound of pension that takes an estate over £2 "
             "million: 40% inheritance tax; a further 20% because the residence nil rate band is withdrawn at £1 for "
             "every £2, a cost that can fall on the rest of the estate; and, if death was at 75 or over, income tax "
             "at 45% for an additional rate taxpayer on the 60% assumed to be left in the pension. So 40% + 20% + "
             "(45% × 60%) = 87%. In a real estate the pension's own share of the tax is worked out under section 265 "
             "and can be smaller, which leaves more in the fund to be taxed as income, and a beneficiary in the "
             "£100,000 to £125,140 band pays an effective 60% on it (rates outside Scotland). In Steve's analysis "
             "that is how the site's worked example reaches £516,000 on a £500,000 pension.",
             ["ihta8D", "ita35", "itrates", "ihta265", "steve_p3"]),
            ("Can the tax on a £500,000 pension really come to £516,000?",
             "In a specific case built on stated assumptions, yes, and the site's worked example shows every step. "
             "Mrs Miggins inherits a £500,000 pension from her husband, who died under 75 before April 2027, and "
             "dies in 2029, aged 75 or over, with an estate of £2 million before the pension, both their nil rate "
             "bands available in full and a home passing to her daughter. The pension raises her estate's "
             "inheritance tax from £400,000 to £700,000, an extra £300,000, of which the pension's own share is "
             "£140,000. Her daughter Amy, earning £100,000, draws the remaining £360,000 at £24,000 a year for 15 "
             "years and pays £216,000 of income tax at an effective 60%. That is £516,000 across the family. The "
             "example assumes the full transferable ordinary and residence nil rate bands before tapering, "
             "sufficient qualifying residential inheritance, no other material gifts or reliefs, and no investment "
             "growth or other changes. It holds today's tax rules and Amy's earnings constant for 15 years, so it "
             "is an illustration, not a forecast or a typical result.",
             ["pensions_example", "ihta8D", "ihta265", "ita35", "steve_p3"]),
            ("Can business property relief, agricultural property relief or instalments apply to a pension?",
             "No. HMRC's technical note says the member is not treated as owning the pension's assets, and on that "
             "basis rules out business property relief, agricultural property relief, loss on sale relief and payment "
             "by instalments for pension funds. Quick succession relief does apply where the same money is taxed "
             "again within five years.",
             ["tn1121", "tn1122", "tn1123", "tn1124", "ihta141"]),
            ("Does leaving pension money to charity reduce the tax?",
             "Yes. Pension death benefits paid to a UK charity are exempt, as other gifts to charity are. "
             "Separately, if at least 10% of the baseline amount of the relevant part of the estate goes to "
             "charity, that part is taxed at 36% instead of 40%. Broadly, the baseline allows for the available "
             "ordinary nil rate band and relevant reliefs and exemptions, but adds back the charitable gift and "
             "does not deduct the residence nil rate band. Pension money counts in the general part of the estate "
             "for this test, with charity lump sum death benefits counting towards the 10%. A charity lump sum "
             "death benefit is free of income tax even if the member was 75 or over, but it is only available from "
             "money purchase funds where there are no dependants when it is paid, and it must go to a charity "
             "nominated by the member or, for an inherited fund, by the deceased beneficiary.",
             ["ihta23", "ihtasch1A", "ihtm45009", "tn34", "tn111", "ptm073900"]),
            ("Are overseas pensions caught?",
             "Yes, for long-term UK residents: notional pension property in registered schemes, qualifying non-UK "
             "pension schemes and section 615(3) schemes counts, wherever the scheme is established. For someone who "
             "is not a long-term UK resident, only schemes established in the UK count. Withholding notices and "
             "payment notices cannot be given to qualifying non-UK pension schemes or section 615(3) schemes.",
             ["ihta150A", "tn26", "tn351"]),
            ("Will the nil rate bands go up?",
             "Not under the current law before April 2031. The nil rate band of £325,000, the residence nil rate band "
             "of £175,000 and the £2 million taper threshold are frozen, with no indexation, up to and including the "
             "2030-31 tax year. The Finance Act 2026 extended the freeze by a year.",
             ["fa2021s86", "fa2026s72", "ihtgov", "rnrb"]),
            ("Can money drawn from a pension be given away free of inheritance tax?",
             "It can, if the gift is exempt or, for an outright gift to another person, the giver survives seven "
             "years. HMRC's note confirms the April 2027 changes do not alter the existing rules for lifetime gifts. "
             "The exemption for normal expenditure out of income has three conditions, tested on the facts, taking "
             "one year with another: part of the giver's normal expenditure, made out of income, and leaving enough "
             "income to keep their usual standard of living. How the withdrawal was taxed does not by itself decide "
             "that. Money drawn from your own pension is normally taxed as income beyond any tax-free cash, while "
             "withdrawals from an inherited pension can be tax free where the person who died was under 75. An "
             "outright gift to an individual that is not exempt is normally a potentially exempt transfer, free of "
             "inheritance tax if the giver survives seven years and keeps no benefit from it. A gift into most trusts "
             "is a chargeable lifetime transfer instead, and surviving seven years does not simply make it exempt.",
             ["tn1125", "ihta21", "ihta3A", "ihta7", "fa1986s102", "inherit"]),
            ("What can people do about it in their lifetime?",
             "This guide does not recommend anything, and what suits one family can cost another. The routes most "
             "discussed are: keeping the pension to meet retirement needs; spending or drawing it, which brings "
             "income tax forward; giving away money drawn from it, under the normal gift rules; leaving it to a "
             "spouse, civil partner or charity; buying an annuity, where a single life annuity with no guarantee or "
             "value protection leaves nothing to count, as HMRC's August 2026 note illustrates, and a dependants' or "
             "nominees' annuity bought with the member's own is excluded; and life cover written in trust to provide "
             "money for the tax. Each has its own conditions and costs, some cannot be undone, and whether any is "
             "worth doing depends on the person's circumstances.",
             ["ihta3A", "ihta21", "ihta18", "ihta23", "ihta150A", "tn333", "tn2_ex1", "steve_p2"]),
            ("How much pension money comes within inheritance tax?",
             "The scale of UK defined contribution pension assets is over £1 trillion. The Pensions Policy "
             "Institute's DC Future Book 2025 reports aggregate assets of £1.2 trillion in 2024. Steve uses that "
             "published figure to illustrate the scale of the pension category affected by section 150A; it is not "
             "an official estimate of the precise value newly taxable in April 2027 or of tax to be collected. "
             "Amounts may be spent, pass to exempt recipients or fall within available allowances, so being within "
             "the rules does not mean every pound is taxed.",
             ["ppi2025", "pa1trn", "ihta150A", "ihta18", "ihta23", "steve_p2"]),
        ],
        "articles": [
            ("husband", "The £516,000 worked example, Mrs Miggins and her daughter Amy."),
            ("oneword", "The word \"notional\", and why the reliefs do not apply."),
        ],
        "keywords": ["pensions inheritance tax April 2027", "inheritance tax on pensions", "notional pension property", "Inheritance Tax Act 1984 section 150A", "Finance Act 2026", "Pensions Direct Payment Scheme", "pension death benefits income tax", "residence nil rate band taper"],
    },
    {
        "slug": "whole-of-life-assurance/guide",
        "parent": "whole-of-life-assurance",
        "draft": WOL_GUIDE_DRAFT,
        "title": "Whole of life assurance: every question answered",
        "short_title": "Whole of life guide",
        "seo_title": "Whole of life assurance: trusts, premiums and inheritance tax",
        "seo_description": "Whole of life assurance explained: guaranteed and reviewable premiums, whose life you can insure, trusts, premiums as gifts and tax on the payout.",
        "meta_description": (
            'Whole of life assurance, explained by Steve Hunt ACII TEP. It covers guaranteed and reviewable '
            'premiums, whose life you can insure, trusts, premiums as gifts, tax on the payout and a dated '
            'example quotation.'
        ),
        "published": WOL_GUIDE_RELEASE,
        "modified": "2026-10-08",  # question 10 updated 8 October 2026 (single life first)
        "reviewed": "2026-10-04",
        "intro": (
            'This guide answers the questions people ask about whole of life assurance:\n\n- what it is;\n- whose '
            'life can be insured;\n- how it works with trusts and inheritance tax;\n- how the premiums and the '
            "payout are taxed;\n- why a generation came to distrust it.\n\nIt draws on Steve's LinkedIn articles, "
            "his video, the Acts and HMRC's published guidance. Each answer stands on its own and ends with its "
            "sources. Where an answer is Steve's own reading or experience rather than settled law, it says so.\n\n"
            'The main example is an indicative, non-underwritten quotation for whole of life cover with a level '
            'sum assured and guaranteed level premiums; an actual application would require medical underwriting. '
            'Other whole of life products can have different premium periods, benefit terms or acceptance '
            'conditions. The tax discussion concerns UK inheritance tax; the insurable-interest and '
            'statutory-trust examples use England and Wales unless stated otherwise.'
        ),
        "short_answer": [
            (
                'Whole of life assurance provides a death benefit whenever the life assured dies, subject to the '
                'policy terms and payment of premiums when due. On the guaranteed level-cover policy illustrated '
                'here, both the premium and sum assured are fixed. Reviewable policies work differently: a review can '
                'result in higher premiums or lower cover. Insurable interest is required when a policy is taken out '
                'on another life; spouses and civil partners have a recognised interest, while other relationships '
                'usually need a recognised financial interest or a specific statutory basis. An unlimited legal '
                'interest in your own life does not mean an insurer must offer unlimited cover.'
            ),
            (
                "A suitable trust can keep the policy outside the life assured's estate and normally let trustees "
                "claim without waiting for the estate's grant. Premium gifts still need an exemption or the "
                'appropriate lifetime-transfer treatment, and the trust can have tax obligations of its own. An '
                'ordinary protection policy with no cash-in value normally produces no income-tax or '
                'capital-gains-tax charge on its death benefit. The main quotation uses non-underwritten standard '
                'rates for cover that would require medical underwriting, so age and health affect price and '
                'availability. Guaranteed-acceptance products have different terms and are not the same illustration.'
            ),
        ],
        "short_sources": ['laa1774', 'cpa253', 'mwpa11', 'ihta19', 'ihta21', 'ihta64', 'ittoia493', 'tcga210', 'iht410', 'fos', 'mh_life', 'mh_trust', 'lawcom_ii_7'],
        "qa": [
            # 1
            ('What is whole of life assurance?',
             (
                 "Whole of life assurance puts a monetary value on a person's life, for example £500,000, called the "
                 'sum assured. When that person dies, whenever that is, the insurer pays the sum assured, provided the '
                 'premiums have been paid. In its basic form there are three parts:\n\n- the policyholder, who owns the '
                 'policy;\n- the life assured, whose death triggers the payment;\n- the sum assured.\n\nIt has worked that '
                 'way since the eighteenth century.'
             ),
             ['laa1774', 'mh_life', 'steve_86']),
            # 2
            ('Why is it called assurance rather than insurance?',
             (
                 "In Steve's explanation, you insure against something that might happen, and you assure against "
                 'something that will happen. Term insurance covers a death that might happen within a set period. '
                 'Whole of life assurance covers a death that will happen; the only unknown is when. The law does not '
                 'turn on the label. The Life Assurance Act 1774 itself speaks of insurances on lives.'
             ),
             ['laa1774', 'steve_86']),
            # 3
            ('How is it different from term insurance?',
             (
                 "Term insurance pays only if death happens within a fixed term, such as 10 or 20 years. In Steve's "
                 'experience, most people with term cover outlive the term, so for them it is a cost, like car or '
                 'house insurance. Whole of life assurance has no end date. It pays on a death that is certain to '
                 'happen, provided the premiums are kept up. That does not mean the premiums come back. On a long '
                 'enough life, total premiums can exceed the payout.'
             ),
             ['mh_life', 'steve_history']),
            # 4
            ('What is the difference between guaranteed and reviewable premiums?',
             (
                 'On a policy with guaranteed level premiums and guaranteed level cover, neither is changed at a '
                 'routine policy review. An agreed increase in cover or other contractual change is a different '
                 'matter.\n\nOn a reviewable policy, the price rests on assumptions about the future. At each review, '
                 'often every five or ten years, the insurer can ask for a higher premium or offer a lower sum '
                 'assured.\n\nThe Financial Ombudsman Service says it receives very few complaints about non-reviewable '
                 'policies. The type of policy matters more than its name.'
             ),
             ['fos', 'mh_life']),
            # 5
            ('What happens if the premiums stop? Is there a cash-in value?',
             (
                 'Failing to pay a premium that is due can cause cover to end under the policy terms. That is '
                 'different from reaching an agreed age or date when no more premiums are due but cover continues. '
                 'Cancelling protection-only cover normally does not return the premiums already paid, as MoneyHelper '
                 "explains. In Steve's experience, guaranteed-premium policies bought for protection usually have no "
                 'cash-in value, so nothing is paid out when they stop. Some older policies and unit-linked policies '
                 'do have a surrender value.'
             ),
             ['mh_life', 'mh_o50', 'steve_history']),
            # 6
            ('Is whole of life assurance an investment?',
             (
                 'A protection-only whole of life policy with no investment fund or cash-in value is not a savings '
                 'investment. It remains a regulated insurance contract. For the no-surrender-value policies discussed '
                 "here, the FCA's pure protection definition requires benefits to be payable only on death or "
                 'incapacity due to injury, sickness or infirmity, and no ability to convert or extend the contract so '
                 'that it ceases to meet the definition.\n\nUnit-linked whole of life policies are different. They '
                 'invest the premiums in funds, so their pricing depends on how the fund performs. Using a protection '
                 'policy to pass money to the next generation does not make it an investment.'
             ),
             ['fca_ppc', 'fca_perg', 'fos']),
            # 7
            ('Whose life can be insured?',
             (
                 'Only a life in which the person taking out the policy has an insurable interest. The Life Assurance '
                 'Act 1774 does two things:\n\n- it makes a policy void without that interest;\n- it limits what can be '
                 'recovered to the value of the interest.\n\nThe courts recognise an unlimited insurable interest in '
                 "your own life and in your husband's or wife's life. Civil partners have the same interest in each "
                 'other by statute. For other relationships, a legally recognised financial interest or a specific '
                 'statutory rule is normally needed; affection or an expectation of inheritance alone is not enough. '
                 'The interest is tested when the policy is taken out, as question 9 explains. The insurer must also '
                 'be willing to accept the risk and amount of cover.'
             ),
             ['laa1774', 'cpa253', 'lawcom_ii_7']),
            # 8
            ("Can a child insure a parent's life?",
             (
                 "Not as of right. The Law Commission's account of the current law in England and Wales says there is "
                 "no general right for a child to insure a parent's life. That applies even to a child under 18. Nor "
                 "is there a general right for a parent to insure a child's life. In Halford v Kymer (1830), a father "
                 "was held to have no insurable interest in his son's life. Scots law differs.\n\nThe Law Commission "
                 "published a draft Bill in 2018 to reform insurable interest, but it has not become law.\n\nIn Steve's "
                 'experience, the usual arrangement is for the parent to insure their own life and write the policy in '
                 'trust for the children.'
             ),
             ['lawcom_ii_8', 'lawcom_proj', 'steve_history']),
            # 9
            ('Does the insurable interest have to last until death?',
             (
                 'No. Case law requires the interest when the policy is taken out, not when the claim arises: Dalby v '
                 'India and London Life Assurance Company (1854). So a policy that was valid when it started does not '
                 'become void, for this purpose, just because the interest ends later, for example after a divorce.'
             ),
             ['lawcom_ii_9']),
            # 10
            ('What is joint life second death cover, and why is it used for inheritance tax?',
             (
                 "A joint life second death policy covers two lives and pays only when the second of them dies. It is "
                 "the usual market choice for a couple's inheritance tax cover, for two reasons:\n\n- what passes to a "
                 "surviving spouse or civil partner is usually exempt;\n- an unused nil rate band can be transferred to "
                 "the survivor.\n\nSo the tax bill often arises only on the second death.\n\nSteve's view is that the "
                 "usual choice is often not the right one. His starting point is single life whole of life on the main "
                 "breadwinner, written in trust, with the surviving spouse or civil partner among the beneficiaries. In "
                 "his view:\n\n- it pays on the first death, when the family's position changes, not years later;\n- the "
                 "trustees hold the payout and, where the trust terms allow, can help the survivor if needed;\n- it "
                 "builds a pool of money in trust, ready for the inheritance tax if and when it arises on the second "
                 "death;\n- if good planning means the tax never arises, the money can go to the children instead.\n\n"
                 "Joint life second death gives up that first-death payout in exchange for a lower premium. Steve would "
                 "usually look at it only where the main breadwinner cannot get single life cover on acceptable terms. "
                 "Which suits a couple depends on their circumstances, their health and the insurer's terms."
             ),
             ['ihta18', 'ihta8A', 'steve_cert', 'steve_protect_article', 'steve_history']),
            # 11
            ('Is a whole of life payout subject to inheritance tax?',
             (
                 'It depends on who owns the policy.\n\n- **Not in trust:** if the person who died owned a policy on '
                 'their own life, and it was not in trust, HMRC says the proceeds form part of their estate.\n- '
                 "**Written in trust for other people:** the proceeds belong to the trust, not the estate. HMRC's form "
                 'IHT410 describes these as policies payable to the beneficiaries under a trust that do not form part '
                 'of the estate.\n\nRetained benefits can change the result. If the gifts-with-reservation rules apply, '
                 'the relevant policy interest or property representing it can be brought into account on death; the '
                 'issue is not confined to the amount of premiums paid. The actual trust terms, exemptions and any '
                 "separately retained benefits must be checked. Being outside the life assured's estate also does not "
                 "remove a trust's own possible inheritance tax charges."
             ),
             ['mwpa11', 'fa1986s102', 'ihta43', 'ihta58', 'ihtm20211', 'ihtm20045', 'iht410']),
            # 12
            ('What does writing the policy in trust do?',
             (
                 'With an effective trust, the trustees hold the policy for the beneficiaries under its terms. A valid '
                 'death claim is normally paid to the trustees without waiting for a grant of representation to the '
                 "life assured's estate. Payment still depends on the insurer's claim requirements and the proper "
                 "trustees being able to receive it.\n\nIn England and Wales, under the Married Women's Property Act "
                 '1882, a policy on your own life that is expressed to be for your spouse, civil partner or children '
                 "creates a trust. The money does not form part of your estate.\n\nIn Steve's experience, most insurers "
                 'provide their own trust forms. The choice of trust and trustees matters.'
             ),
             ['mwpa11', 'cpa70', 'mh_trust', 'steve_history']),
            # 13
            ('Which kind of trust is used?',
             (
                 'The two main kinds are bare trusts and discretionary trusts.\n\n- **Bare (absolute) trust:** the '
                 'beneficiaries are fixed and entitled outright. For inheritance tax purposes, a bare trust is not '
                 'treated as settled property.\n- **Discretionary trust:** the trustees decide who benefits. That gives '
                 'flexibility, but it brings the trust within the relevant property rules, with possible charges every '
                 'ten years and when property leaves the trust.\n\nThe two kinds treat the premiums differently, as the '
                 'next answer explains.'
             ),
             ['ihta43', 'ihta58', 'ihta64', 'ihta65', 'ihtm16030', 'govtrusts']),
            # 14
            ('Are the premiums gifts for inheritance tax?',
             (
                 'Yes, where the policy is held in trust for other people. HMRC treats setting up a policy for someone '
                 'else as a transfer of value, and each later premium as another one.\n\nA premium can be exempt where '
                 'the available annual exemption or normal expenditure out of income exemption covers it. The £3,000 '
                 "annual exemption is shared across the giver's gifts, not available afresh for each policy or trust; "
                 'unused exemption can be carried forward for one tax year. The £250 small-gifts exemption is not '
                 'available for a discretionary settlement. It can cover an outright gift, including an absolute gift '
                 'in trust for a minor, if the statutory conditions are met. It does not exempt the first £250 of a '
                 'larger gift.\n\nAny part that no exemption covers is treated in one of two ways:\n\n- **Bare trust:** it '
                 'is a potentially exempt transfer, free of inheritance tax if the giver survives seven years.\n- '
                 '**Discretionary trust:** a non-exempt premium is normally a chargeable lifetime transfer. The '
                 'available nil rate band depends on chargeable transfers in the preceding seven years. Above that '
                 'band, the lifetime rate is normally 20% where the tax is borne by the recipient. If the giver pays '
                 "the tax as well, the calculation must include that additional loss to the giver's estate. Further "
                 'tax can arise if the giver dies within seven years.\n\nGiving an existing policy to a trust is a '
                 "separate transfer of the policy's value, not simply a gift of its next premium. The special "
                 'policy-valuation rule in question 19 can matter.'
             ),
             ['ihta3', 'ihta3A', 'ihta5_4', 'ihta7', 'ihta19', 'ihta20', 'ihta21', 'ihta167', 'ihtm20251', 'ihtm20012', 'ihtm14180', 'ihtm20241', 'govtrusts', 'govtrusts2']),
            # 15
            ('Can the premiums be normal expenditure out of income?',
             (
                 'They can, if all three conditions in section 21 are met. The payments must:\n\n- be part of the '
                 "person's normal expenditure;\n- be made out of income, taking one year with another;\n- leave enough "
                 'income to keep their usual standard of living.\n\nHMRC says "normal" means normal for that person. '
                 "HMRC's manual reports that the court in Bennett v IRC (1995) described it as a settled pattern of "
                 'expenditure. A commitment to pay annual premiums on a policy for someone else can set that pattern.\n\n'
                 'HMRC works with income after income tax. Its guidance says accumulated income will normally become '
                 'capital after about two years unless the evidence shows otherwise; two years is not a statutory '
                 'cut-off. HMRC also takes a restrictive view where a policy can be made paid-up after the first '
                 'premium, because the evidence must establish normal expenditure rather than a one-off capital gift.\n\n'
                 'Section 21(3) expressly excludes from income the income-tax-exempt capital element of a purchased '
                 "life annuity, subject to the provision's historical exception. That is different from treating "
                 'regular pension income as income.\n\nThe exemption is not available only after death. HMRC can '
                 'consider a lifetime claim, sometimes provisionally, and executors may need to establish it after '
                 'death. Records of income, ordinary spending and premium gifts are therefore important.'
             ),
             ['ihta21_134', 'ihtm14235', 'ihtm14241', 'ihtm14242', 'ihtm14244', 'ihtm14250', 'ihtm14255', 'iht403']),
            # 16
            ('What is the special rule when an annuity has been bought on the same life?',
             (
                 'There are two separate inheritance tax rules, and they do different jobs.\n\n**Section 21(2)** can '
                 'prevent premiums, or gifts used directly or indirectly to pay them, from qualifying as normal '
                 "expenditure out of income where an annuity has been purchased on the giver's life. The annuity can "
                 'be bought before or after the insurance. The restriction does not apply if it is shown that the '
                 'relevant operations were not associated.\n\n**Section 263** can deem the annuity purchaser to make a '
                 'transfer when the benefit of the life policy becomes vested in somebody else, if its conditions are '
                 'met and the operations are associated. Its valuation rule can bring in the cost of the annuity, not '
                 'just the premiums. This is a different question from whether each ordinary premium is an exempt '
                 "gift.\n\nHMRC's Statement of Practice E4 treats the operations as not associated where the life policy "
                 'was issued on full medical evidence and would have been issued on the same terms without the '
                 "annuity. HMRC says the medical evidence must include, as a minimum, a private medical attendant's "
                 'report used in the normal underwriting process, with a medical examination where that process '
                 'requires one. Answering health questions alone does not establish that this test has been met.\n\nE4 '
                 "is HMRC's published practice, not wording in the Act and not the only possible evidence that "
                 'operations were not associated. Different insurers or different purchase dates do not, by '
                 'themselves, settle the question.'
             ),
             ['ihta21_2', 'ihta263', 'ihta268', 'ihtm20374', 'ihtm20375', 'ihtm20376']),
            # 17
            ('Can pension income pay the premiums?',
             (
                 'Regular pension income, including a defined benefit pension or pension annuity income, can fund the '
                 'premiums. Gifts can qualify under section 21 if the normal-expenditure, income and '
                 'standard-of-living conditions are met, subject to the same-life annuity restriction in question 16. '
                 'A pension withdrawal that is capital does not become income for this purpose merely because it came '
                 'from a pension.\n\nFor deaths on or after 6 April 2027, most unused pension funds are within the new '
                 "inheritance tax rules. An annuity that ends on the annuitant's death with no continuing death "
                 'benefits leaves no such benefit to include. That does not, by itself, settle any separate '
                 'lifetime-transfer question.\n\nSteve calls the combination Certainty³: "guaranteed income funding '
                 'guaranteed premiums to create a guaranteed outcome". The income and cover are contractual guarantees '
                 'subject to their terms. The tax treatment, continuing affordability and amount ultimately available '
                 'to the family are not guaranteed by that description.\n\nThe same-life provisions contain no express '
                 'exemption simply because pension money bought the annuity. The particular contracts, purchaser, '
                 'trust and associated operations must be checked. Do not assume that a pension-funded annuity escapes '
                 'the rules, or that ordinary underwriting automatically satisfies E4.'
             ),
             ['ihta21', 'ihta150A', 'ihta263', 'ihta268', 'tn2_ex1', 'ihtm20374', 'ihtm20375', 'ihtm20376', 'steve_cert']),
            # 18
            ('Is this the same as the back-to-back plans of the 1980s?',
             (
                 "In Steve's account, the engineering is the same, though the products differ. When he started in the "
                 'industry in 1980, a common plan used savings to buy a fixed-term annuity whose income paid the '
                 'premiums on an endowment. Those plans sold on the strength of life assurance premium relief. The '
                 'relief was withdrawn for policies made after 13 March 1984, removing the new-policy tax relief on '
                 'which this version of the arrangement depended. Certainty³ applies the same idea, with guaranteed '
                 'income meeting guaranteed whole of life premiums.'
             ),
             ['icta266', 'hansard1984', 'steve_cert_exp']),
            # 19
            ('Does a trust holding a policy pay the ten-year charge?',
             (
                 'A discretionary policy trust can fall within the relevant property regime, with possible ten-year '
                 "and exit charges. The amount depends on the trust's value and tax history, the available nil rate "
                 'band and the statutory calculation. The maximum rate is normally 6%; it is not automatically 6% of '
                 "every policy or payout.\n\nFor the policy's value, start with open-market value, but also check "
                 'section 167. Where that rule applies, it imposes a minimum broadly equal to premiums or other '
                 'consideration paid, less amounts already paid out under the policy, with statutory exceptions and '
                 'adjustments. Section 167(5) extends the rule to relevant-property charge events. A whole of life '
                 'policy is not outside that rule merely because it has no cash-in value.\n\nAge and health can make the '
                 'market value higher, especially after a serious diagnosis. After death, proceeds retained in the '
                 "trust are trust property. Being outside the life assured's estate does not make them exempt from the "
                 "trust's own charges.\n\nA bare trust is not settled property for inheritance tax purposes, so the "
                 'relevant-property ten-year and exit charges do not apply to it.'
             ),
             ['ihta58', 'ihta64', 'ihta65', 'ihta66', 'ihta67', 'ihta68', 'ihta69', 'ihta160', 'ihta167_15', 'ihtm20241', 'ihtm20029', 'ihtm42081', 'ihtm16030']),
            # 20
            ('Does the trust have to be registered with HMRC?',
             (
                 'A trust holding only qualifying insurance policies can be excluded from registration as a '
                 'non-taxable express trust. The permitted benefits include payments on death, terminal or critical '
                 'illness, disablement or to meet healthcare costs. A potential surrender value does not itself remove '
                 'the exclusion, although actually surrendering a policy and retaining the cash can change the '
                 'position.\n\nThis is not an exemption from the registration rules for taxable trusts. A relevant UK '
                 'tax liability can require registration even while a policy-related exclusion would otherwise apply.\n\n'
                 'The separate exclusion for holding qualifying death proceeds lasts for two years from the death, not '
                 "from the insurer's payment. A tax liability can require registration sooner. If proceeds are still "
                 'held after the two years, the trustees must check the registration requirement and whether any other '
                 'exclusion applies. Holding other assets can also change the answer.'
             ),
             ['mlr45', 'mlr45ZA', 'mlrsch3A', 'trsm23010', 'trsm23030']),
            # 21
            ('Is the payout taxed as income or as a capital gain?',
             (
                 'Normally not.\n\n**Income tax.** A death that gives rise to benefits under a life policy is a '
                 'chargeable event, but on a qualifying policy only in limited cases. Any gain is worked out from the '
                 "policy's surrender value immediately before death, not from the sum assured. HMRC says this confines "
                 'the gain to investment growth and leaves out the life cover. A protection policy with no surrender '
                 'value therefore produces no gain.\n\n**Capital gains tax.** No chargeable gain arises on a life policy '
                 'unless the rights were acquired for actual consideration. Paying the premiums does not count as '
                 'actual consideration.'
             ),
             ['ittoia484', 'ittoia485', 'ittoia493', 'tcga210', 'iptm3515']),
            # 22
            ('How much cover would pay the inheritance tax?',
             (
                 'That depends on the estate the policy is meant to cover. The main figures are:\n\n- **Rate:** the '
                 'ordinary nil rate band is £325,000 before any transferable amount. The normal death rate is 40% '
                 'after the available nil rate bands, exemptions and reliefs. Earlier gifts can affect the remaining '
                 'band, and a reduced 36% rate can apply where the charitable-giving conditions are met.\n- **Residence '
                 'nil rate band:** up to £175,000 more can apply where a home passes to direct descendants, such as '
                 'children or grandchildren. It is reduced by £1 for every £2 that the estate is over £2 million.\n- '
                 '**Freeze:** both bands are frozen up to and including the 2030-31 tax year.\n- **Pensions:** from 6 '
                 'April 2027, most unused pension funds also count.\n\nWhere the policy is validly held for others '
                 "outside the life assured's estate, as described in question 11, the payout does not itself enlarge "
                 'that estate. The required cover still depends on the actual estate calculation and any trust costs '
                 'or taxes.'
             ),
             ['ihta7', 'ihtasch1', 'ihtasch1A', 'ihta8D', 'ihta150A', 'fa2021s86', 'fa2026s72', 'ihtgov', 'rnrb']),
            # 23
            ('Can the payout help pay the inheritance tax before probate?',
             (
                 'It can. Inheritance tax on death is normally due six months after the end of the month in which the '
                 'death occurred. GOV.UK says you usually need to make a payment towards any inheritance tax due '
                 'before you can get probate. A policy in trust is paid to the trustees without waiting for probate, '
                 'so the money can be available sooner, although the trust does not guarantee that an insurer will '
                 "settle a claim by a particular date.\n\nHow the trustees use it depends on the trust's terms and their "
                 "powers. In Steve's experience, they might lend it to the executors or buy assets from the estate."
             ),
             ['ihta226', 'payiht', 'mh_trust', 'steve_history']),
            # 24
            ('How can whole of life assurance be used for generational wealth transfer?',
             (
                 "The site's illustration uses an indicative standard-rate quotation obtained on 10 August 2026 for a "
                 'man aged 75: £500,000 of level whole of life cover at £1,555.20 a month, or £18,662.40 a year. It '
                 'was a non-underwritten, nil-commission comparison, not a policy issued for Mr Miggins or a current '
                 'offer. A real application would require underwriting and could produce different terms or premiums. '
                 'The illustration assumes the quoted premium remains due and unchanged throughout each period shown '
                 'and a valid £500,000 death claim is paid to the trustees.\n\n| If he dies at | Premiums paid | Gross '
                 'policy payment to the trust |\n|---|---|---|\n| 80 | £93,312 | £500,000 |\n| 85 | £186,624 | £500,000 |\n'
                 '| 90 | £279,936 | £500,000 |\n| 95 | £373,248 | £500,000 |\n| 100 | £466,560 | £500,000 |\n\nThese are '
                 'gross policy proceeds, before any tax or costs of the trust. The table is not a promise that '
                 'beneficiaries receive £500,000 net.\n\nOn that continuing-premium assumption, total premiums pass the '
                 'sum assured only if he lives to nearly 102, after about 26 years and 10 months of premiums. If he '
                 'dies young, the gross payment to the trust is far more than he paid in. If he lives long enough, he '
                 'pays in more than that payment.'
             ),
             ['q_wol_aug']),
            # 25
            ('What happens if the premium money stays in the estate instead?',
             (
                 'For this comparison, assume the retained money falls wholly within a slice of the estate taxed at '
                 '40%. A 60% marginal effect can arise where every pound of that money also removes 50p of otherwise '
                 'available residence nil rate band and the normal 40% rate applies. That requires enough qualifying '
                 'residential inheritance and available band, and the whole amount being compared must fall within the '
                 'taper slice. An estate merely exceeding £2 million does not establish that result.\n\nSay he dies at '
                 '80, having kept the £93,312 instead of paying premiums. That money leaves his family £55,987 after '
                 '40% tax, or as little as £37,325 at 60%. Under the quotation assumptions in question 24, paying '
                 'those premiums instead produces a gross policy payment of £500,000 to the trustees on a valid death '
                 "claim, before the trust's own tax or costs.\n\nThis compares the amounts as paid, ignoring investment "
                 'returns and inflation, and assumes the premiums are exempt gifts.'
             ),
             ['ihta8D', 'ihta21', 'rnrb', 'q_wol_aug']),
            # 26
            ('Is whole of life assurance worth it?',
             (
                 'That depends on the person, and this guide does not recommend it. Three important considerations '
                 'are:\n\n- **How long the person lives.** In the age-75 quotation used here, total premiums pass the '
                 '£500,000 sum assured only after about 26 years and 10 months.\n- **Whether required premiums remain '
                 'affordable.** Missing a payment that remains due can end the cover under the policy terms. Some '
                 'contracts stop requiring premiums at a specified age while cover continues.\n- **What the money would '
                 'otherwise face.** The inheritance tax effect depends on the actual estate. The 40% and 60% examples '
                 'in question 25 apply only with their stated assumptions.\n\nFor the medically underwritten cover '
                 'illustrated here, age and health also affect whether cover is offered at all.'
             ),
             ['ihta8D', 'mh_life', 'mh_o50', 'q_wol_aug']),
            # 27
            ('Can anyone get whole of life assurance?',
             (
                 'Not every type. The medically underwritten cover illustrated here is not available to everyone. '
                 'There are two whens:\n\n- when the insurer will pay out, if you have a policy;\n- how long cover will '
                 'stay available to you.\n\nTo decide on whole of life assurance, the insurer looks at your age and your '
                 'health. It sets the premium, and decides whether to offer cover at all. Neither age nor health '
                 'stands still. A future scan that is not clear, or a blood test that needs follow-up, could mean this '
                 'type of cover is no longer available.\n\nGuaranteed-acceptance whole of life products also exist, '
                 'generally with restricted cover and an initial waiting period. They are a different type of cover '
                 'from the one illustrated here; the example premium was calculated before medical underwriting. This '
                 'discussion concerns obtaining new cover, not an automatic loss of an existing valid policy simply '
                 'because health later worsens.'
             ),
             ['mh_o50', 'steve_history']),
            # 28
            ('What if a health question is answered wrongly?',
             (
                 'The law expects reasonable care, not perfection. Under the Consumer Insurance (Disclosure and '
                 'Representations) Act 2012, a consumer buying insurance wholly or mainly for non-business purposes '
                 'must take reasonable care not to make a misrepresentation. The old duty to volunteer everything has '
                 'gone.\n\nAn inaccurate answer alone does not establish a right to reduce or refuse a claim. The '
                 'insurer must show a qualifying misrepresentation: a failure to take reasonable care which caused it '
                 'to enter the contract, or to do so on terms it would not otherwise have accepted. If the consumer '
                 "took reasonable care, the Act's misrepresentation remedies do not apply.\n\nWhat the insurer can do "
                 'depends on how the wrong answer was made:\n\n- **Deliberate or reckless:** the insurer can cancel the '
                 'policy and refuse all claims. It can keep the premiums, unless that would be unfair.\n- **Careless:** '
                 'the remedy is proportionate.\n  - If the insurer would never have offered cover, it can cancel and '
                 'return the premiums.\n  - If it would have offered different terms, it can treat the policy as on '
                 'those terms.\n  - If it would have charged more, it can pay a proportion of a claim.'
             ),
             ['cidra1to5', 'cidrasch1']),
            # 29
            ('What happens if the insurer fails?',
             (
                 'The Financial Services Compensation Scheme lists eligible whole of life assurance claims among those '
                 'it protects at 100%. To be eligible, the insurer that failed must have been regulated by the '
                 'Prudential Regulation Authority.'
             ),
             ['fscs_ins']),
            # 30
            ('Why does a whole generation distrust whole of life assurance?',
             (
                 "This is Steve's account, from working in the industry since 1980.\n\n- **The original job.** Whole of "
                 'life assurance has a long history of providing money on death, including for estate liabilities. '
                 'That basic purpose should be distinguished from the investment-linked designs discussed below.\n- '
                 '**The unit-linked era.** From the 1960s the unit-linked life companies sold whole of life as an '
                 'investment with a death benefit attached. Among them were Abbey Life, founded in 1961, and Hambro '
                 'Life, founded in 1970 and renamed Allied Dunbar in 1985.\n- **What went wrong.** Premiums were '
                 'reviewable and cover could be cut. Some policies lapsed with nothing to show for years of premiums.\n'
                 '- **When.** Many were sold before the Financial Services Act 1986 brought in new rules on selling '
                 "investments, from 29 April 1988.\n\nReview problems did not end with the initial sale. The FCA's "
                 'December 2022 letter and September 2023 life-insurance priorities described large increases in '
                 'reviewable whole of life premiums and the difficult choice between paying more and reducing cover.'
             ),
             ['fsa1986', 'si1988', 'ch_abbey', 'ch_ad', 'vdh2023', 'fca_dearceo22', 'fca_pri23', 'steve_history']),
            # 31
            ('What has changed?',
             (
                 'A whole of life policy with guaranteed level premiums and guaranteed level cover provides the '
                 'following contractual terms:\n\n- the premium is fixed from day one;\n- the cover is not cut;\n- the '
                 'policy pays whenever death occurs, subject to its terms and payment of premiums when due.\n\nThe '
                 'Financial Ombudsman Service says it receives very few complaints about non-reviewable policies. '
                 "Reviewable policies still exist, so the type matters.\n\nIn Steve's experience, genuine guaranteed "
                 'whole of life has slowly returned since the early 2000s, and sales have grown sharply in recent '
                 'years.'
             ),
             ['fos', 'steve_86_exp']),
            # 32
            ('Who was James Dodson?',
             (
                 'James Dodson was the mathematician who worked out the level premium system, the way whole of life '
                 'assurance is still priced today. The Amicable Society admitted no one over 45, and it refused him '
                 'admission. He died in 1757, before the Equitable Society he had planned opened its doors in 1762, '
                 'leaving three children unprovided for. Steve has written about him in his LinkedIn article The '
                 'Pastor Who Tried to Prove God and Accidentally Predicted Death.'
             ),
             ['dnb', 'actuary']),
        ],
        "articles": [
            ("certainties", "How whole of life was hijacked in the 1980s, and Certainty³: guaranteed income funding guaranteed premiums."),
            ("days86", "The history: Abbey Life, Hambro Life and the first era of mis-selling."),
            ("pastor", "James Dodson, the Amicable Society and the level premium."),
        ],
        "keywords": ["whole of life assurance", "whole of life insurance", "life insurance in trust", "insurable interest", "normal expenditure out of income", "joint life second death", "Statement of Practice E4", "section 167", "Trust Registration Service", "guaranteed premiums"],
    },
]

# Guide 4: equity release and inheritance tax, drawn from Steve's LinkedIn article of 14 October 2026 and his
# HIP 2.0 model (England and Wales life tables, ultra cautious basis). Built as a draft until Steve says go.
ER_GUIDE_DRAFT = False
ER_GUIDE_RELEASE = "2026-10-14"

GUIDES.append({
    "slug": "equity-release-and-inheritance-tax/guide",
    "parent": "equity-release-and-inheritance-tax",
    "image": "equity-release-and-inheritance-tax",
    "draft": ER_GUIDE_DRAFT,
    "title": "Equity release and inheritance tax: every question answered",
    "short_title": "Equity release guide",
    "seo_title": "Equity release and inheritance tax: can it really help?",
    "seo_description": "Can equity release help with inheritance tax? A lifetime mortgage that buys a purchased life annuity, the real numbers, care fees, the risks and the law.",
    "meta_description": (
        "Equity release and inheritance tax, explained by Steve Hunt ACII TEP: a lifetime mortgage that buys a "
        "purchased life annuity, the real numbers from a dated quotation, the £2 million taper, care fees, the "
        "risks and the protections. Every answer links to the law."
    ),
    "published": ER_GUIDE_RELEASE,
    "modified": "2026-10-29",  # 29 October 2026: April 2027 savings rate 24% after Budget 2026 (was 22%)
    "reviewed": "2026-10-14",
    "intro": (
        "This guide answers the questions people ask about using equity release to pay an income, and what it "
        "does to inheritance tax:\n\n- what the plan is, which Steve calls HIP 2.0, and how it differs from the home "
        "income plans of the 1980s;\n- the real numbers, from a dated annuity quotation;\n- how it changes the inheritance tax bill;\n- "
        "how it works with care fees;\n- the risks and the protections;\n- what happens if the interest is left to "
        "roll up.\n\nIt draws on Steve's LinkedIn article of 14 October 2026, his "
        "worked figures, the Acts and HMRC's published guidance. Each answer stands on its own and ends with its "
        "sources. Where an answer is Steve's own reading or arithmetic rather than settled law, it says so.\n\n"
        "The worked example is Mrs Miggins. She is fictitious. The arithmetic is not. She is 85, a widow in good "
        "health, living in England in a family home worth £2.5 million, with £100,000 of savings and little "
        "income. The annuity figures come from a real illustration dated 12 October 2026. The 6% mortgage rate is "
        "an assumption. The tax is today's tax, and real figures depend on the person and the day."
    ),
    "short_answer": [
        "It can, but only as a side effect, and it costs the family money. A lifetime mortgage, a loan secured on the "
        "home, buys a purchased life annuity, which pays an income for life. In Mrs Miggins's case, £500,000 borrowed buys "
        "£6,356.13 a month after tax. If she pays the £2,500 monthly interest out of the annuity, she has "
        "£3,856.13 a month left over, for life, and the debt stays at £500,000.",
        "The debt comes off her estate. With an estate of £2.6 million, that brings back most of the residence "
        "nil rate band she was losing above £2 million, and on today's rules her inheritance tax falls by about "
        "£300,000. But the £500,000 has gone to the annuity company, so her family still inherit about £200,000 "
        "less than if she had done nothing. Put simply, the family bear £200,000 and the taxman bears £300,000. "
        "It suits someone in good health who wants to stay at home and wants the income. It is not for everyone.",
    ],
    "short_sources": ["steve_er_article", "q_aviva_pla", "ihta8D", "ihtm46023", "ittoia717", "steve_er_example"],
    "qa": [
        # ---- The basics ----
        # 1
        ("Can equity release help with inheritance tax?",
         (
             "It can, in one particular way, but that is a side effect rather than the point. Equity release on "
             "its own does very little for inheritance tax: the money raised is still in the estate unless it is "
             "spent or given away, and gifts bring in the seven year clock. Steve's example uses the money to buy "
             "a purchased life annuity, which turns the capital into an income for life and leaves nothing behind "
             "when she dies.\n\nThe mortgage debt then comes off her estate. For Mrs Miggins, whose estate is above "
             "£2 million, that also brings back most of her residence nil rate band. On today's rules and Steve's "
             "assumptions, her inheritance tax falls by about £300,000. Her family still inherit about £200,000 "
             "less, because the £500,000 has gone to the annuity company in exchange for her income. The real "
             "point is the income: what is it worth to her not to worry about the heating bill?"
         ),
         ["steve_er_article", "ihta5_35", "ihta8D", "ihta3A", "steve_er_example"]),
        # 2
        ("What is a home income plan?",
         (
             "In its original form, a home income plan was very simple:\n\n- borrow against the home;\n- use the "
             "money to buy an annuity;\n- pay the interest out of the annuity;\n- live on what is left.\n\nOn 8 July "
             "1992 Anthony Nelson, the Economic Secretary to the Treasury, told the House of Commons that this "
             "kind of plan was \"the only sort of scheme to receive encouragement through the tax system\". New "
             "loans got tax relief on the interest, on the first £30,000, until March 1999. That relief has gone "
             "for new loans, but the rules on paying for care still recognise the plan today."
         ),
         ["hansard1992", "icta365", "fa1999s39", "is1987s9p17"]),
        # 3
        ("Didn't home income plans cause a scandal?",
         (
             "Yes, a different kind did. In the late 1980s people borrowed against their homes and the money went "
             "into investment bonds. Interest rates rose, the bonds did not deliver, and some people lost the roof "
             "over their heads. Those bond plans were banned around 1990, and in 1991 the industry set up Safe "
             "Home Income Plans, SHIP, which became the Equity Release Council in 2012.\n\nSteve's view is that the "
             "concept was not that bad; it was the application, and the circumstances, that made it a scandal. The "
             "plan in this guide is the original one, with today's protections: no investment bond and no stock "
             "market, just a lifetime mortgage and an annuity paying a fixed income for life."
         ),
         ["hansard1992", "erc", "steve_history"]),
        # 4
        ("What is a lifetime mortgage?",
         (
             "A lifetime mortgage is the main kind of equity release. It is a loan secured on your home, usually "
             "repaid when you die or move into care for good, normally from the sale of the house. You can pay the "
             "interest as you go, or let it roll up and be added to the loan.\n\nLifetime mortgages that meet the "
             "Equity Release Council's standards come with protections, including a rate fixed or capped for life, "
             "the right to stay in the home, and the no negative equity guarantee. Those are covered in question "
             "32."
         ),
         ["erc"]),
        # 5
        ("What is a purchased life annuity, and how is it different from a pension annuity?",
         (
             "A purchased life annuity is bought with your own money, not with a pension. You pay an insurer a lump "
             "sum, and it pays you an income for the rest of your life. Because the money was yours to start "
             "with, most of each payment is treated as your own capital coming back, and only a small interest "
             "slice is taxed.\n\nA pension annuity is bought with pension money, and all of its income is taxed. "
             "They are completely different products, under different tax rules, and should not be confused. Only "
             "two UK insurers offer purchased life annuities, in Steve's understanding as at October 2026."
         ),
         ["ittoia717", "ittoia422", "steve_market"]),
        # 6
        ("Who might this suit?",
         (
             "The people Steve has in mind are capital rich but income poor: older homeowners, typically in their "
             "80s, with a valuable home, little income and not much other capital, who want to stay in the family "
             "home. Mrs Miggins is the example: a house worth £2.5 million, £100,000 of savings, and a struggle "
             "every month to pay the heating bill.\n\nIt works best for someone in good health, because the annuity "
             "pays for as long as she lives. It is an option, not the option, and it suits some people and not "
             "others."
         ),
         ["steve_er_article"]),
        # 7
        ("Who does it not suit?",
         (
             "Steve lists four groups:\n\n- **Anyone who would be happy to downsize.** If downsizing is an option it "
             "should be considered first, although moving house in your 80s is a huge upheaval. She could also "
             "borrow less, or use a drawdown plan, which brings extra risk and conditions.\n- **Anyone in poor "
             "health.** Neither purchased life annuity provider gives better rates for poor health, so a short life "
             "means a poor result.\n- **Younger people.** The younger you are, the lower the annuity rate and the "
             "longer the interest has to be paid or rolled up.\n- **Anyone who would mind the risk of dying "
             "early.** The annuity stops when she dies, but the loan does not.\n\nThe questions on age, dying early "
             "and costs give the numbers."
         ),
         ["steve_er_article", "steve_market"]),
        # ---- The numbers ----
        # 8
        ("How much income would Mrs Miggins get?",
         (
             "On 12 October 2026 an insurer illustrated a purchased life annuity of £500,000 for a woman of 85, "
             "single life, level, paid monthly. It would pay:\n\n| | A year | A month |\n|---|---|---|\n| Income before "
             "tax | £76,747.44 | £6,395.62 |\n| Tax taken off | | £39.49 |\n| Income in her hand | | £6,356.13 |\n\nThe "
             "payments last for her lifetime, and for at least a year even if she dies sooner. They do not go up. "
             "Real rates depend on age and the day you buy."
         ),
         ["q_aviva_pla"]),
        # 9
        ("Why is most of the annuity income tax free?",
         (
             "Because most of each payment is treated as her own money coming back. The law splits each payment of "
             "a purchased life annuity into a capital part, which is exempt from income tax, and an interest part, "
             "which is taxed. On the insurer's figures, £6,198.17 of each £6,395.62 monthly payment is tax free and "
             "only £197.45 is taxed.\n\nThe insurer needs a form back from her (form PLA6) before it can pay the tax "
             "free part without tax. Until then it taxes the whole payment."
         ),
         ["ittoia717", "iptm4360", "pla6", "q_aviva_pla"]),
        # 10
        ("How is the rest taxed, and what changes in April 2027?",
         (
             "The taxed slice is savings income. The insurer must take 20% off it before paying her: 20% of "
             "£197.45 is £39.49 a month. If she pays no tax at all, she can ask to be paid gross on HMRC form R89. "
             "Depending on her other income and allowances, she may pay less tax, or none. The tax taken off is not "
             "necessarily her final bill.\n\nBudget 2026, on 28 October 2026, set the basic rate on savings income at 24% "
             "from 6 April 2027. On her £197.45 slice, that is about £8 a month more tax."
         ),
         ["ittoia422", "ita18", "ita901", "r89", "budget2026_annexA"]),
        # 11
        ("What does the lifetime mortgage cost?",
         (
             "The one number Steve had to assume is the rate. He used 6% a year to keep the sums simple; the "
             "lowest rates he could see on 12 October 2026 were a little higher, at around 6.25%. On £500,000, 6% "
             "is £30,000 a year, or £2,500 a month. Every quarter of one per cent on £500,000 is about £104 a "
             "month.\n\nThere are also set-up costs: valuation, legal, advice and arrangement fees. Some of these "
             "fees can be waived by the lender, and some can be added to the loan."
         ),
         ["steve_market", "steve_er_example"]),
        # 12
        ("How much is left if she pays the interest?",
         (
             "£6,356.13 comes in each month and £2,500 goes out, so she has £3,856.13 a month left over, for life. "
             "As long as she keeps paying the interest and no fees are added, the debt stays at £500,000.\n\nAt 85 "
             "there is plenty of room. The mortgage rate would have to be above about 15% before her annuity "
             "stopped covering the interest."
         ),
         ["q_aviva_pla", "steve_er_example"]),
        # 13
        ("What happens if she lets the interest roll up?",
         (
             "She keeps the whole £6,356.13 a month, but the debt grows, and the interest is charged on the "
             "interest. A lender's forecast at 6%, added monthly, puts the debt at:\n\n| After | Her age | Debt |\n"
             "|---|---|---|\n| 5 years | 90 | £674,425 |\n| 10 years | 95 | £909,698 |\n\nSteve's article used yearly "
             "compounding, which gives a little less: about £670,000 and £895,000.\n\nIn the wealth building years "
             "compound interest works for you; on a debt in later life it works against you. Take £100 at 6%: the "
             "interest is £6 in the first year, but £34.46 in year 31. The younger you are, the more paying the "
             "interest matters. Rolling up also loses the care fees rule in question 24. Questions 34 to 39 look "
             "at rolling up in detail."
         ),
         ["q_lender", "steve_er_example"]),
        # 14
        ("Does age make a difference?",
         (
             "A big one. The older you are, the higher the annuity rate and the less time the debt has to grow. "
             "Steve ran the same sums for a couple of 74 and 75 on a joint life annuity, using a quotation from the "
             "same insurer dated 9 October 2026, scaled to £500,000:\n\n| | Mrs Miggins, 85 | Couple, 74 and 75 |\n"
             "|---|---|---|\n| Left over after paying 6% interest | £3,856 a month | £736 a month |\n| Rate at which the "
             "annuity stops covering the interest | above 15% | below 8% |"
         ),
         ["q_aviva_pla", "q_couple", "steve_er_example"]),
        # ---- Inheritance tax ----
        # 15
        ("How does the plan reduce inheritance tax?",
         (
             "In two ways, both coming from the mortgage debt:\n\n- **The debt comes off her estate.** Inheritance "
             "tax is charged on what she owns less what she owes. The £500,000 she borrowed is still owed when she "
             "dies, and it is repaid from the house.\n- **The annuity leaves nothing behind.** It stops when she "
             "dies, so the £500,000 she paid for it is not in her estate either.\n\nFor most estates, that would "
             "save 40% of £500,000. For Mrs Miggins it saves more, because of the £2 million taper in the next "
             "question."
         ),
         ["ihta5_35", "ihta162", "ihta175A", "steve_er_example"]),
        # 16
        ("What is the £2 million taper, and why does it matter here?",
         (
             "The residence nil rate band is an extra allowance of up to £175,000 when a home goes to children or "
             "grandchildren. A widow can usually add her late husband's unused amount, making up to £350,000. But "
             "for every £2 the estate is over £2 million, £1 of it is taken away. The estate is measured after "
             "debts.\n\nSo between £2 million and £2.7 million, every extra £1 in the estate costs 40p in tax plus "
             "50p of lost allowance taxed at 40%: in effect 60p. Every £1 of debt in that zone saves the same 60p."
         ),
         ["ihta8D", "ihta8G", "ihta8K", "ihtm46023", "ihtm46040", "rnrb"]),
        # 17
        ("How much inheritance tax does Mrs Miggins save?",
         (
             "About £300,000, on today's rules and Steve's assumptions: her late husband left everything to her, so "
             "she has both his allowances and her own; the house goes to her children; she pays the interest and "
             "spends the income.\n\n| | Without the plan | With the plan |\n|---|---|---|\n| Estate (house plus "
             "savings, less the mortgage) | £2,600,000 | £2,100,000 |\n| Nil rate band | £650,000 | £650,000 |\n| "
             "Residence nil rate band left after the taper | £50,000 | £300,000 |\n| Taxed at 40% | £1,900,000 | "
             "£1,150,000 |\n| Inheritance tax | £760,000 | £460,000 |\n\nThe figures are at today's values, with no "
             "change in the house price."
         ),
         ["ihta8A", "ihta8D", "ihta8G", "steve_er_example"]),
        # 18
        ("Do the family end up with more or less?",
         (
             "Less. Without the plan they would inherit £1,840,000 (£2,600,000 less £760,000 tax). With it they "
             "inherit £1,640,000 (£2,100,000 less £460,000 tax). That is £200,000 less, because the £500,000 has "
             "gone to the annuity company in exchange for her income.\n\nPut simply, of that £500,000, the family "
             "bear £200,000 and the taxman bears £300,000. What the family get in return is a mother or grandmother "
             "with £3,856 a month to live on. Counting what she spends as well as what the family inherit, the plan "
             "can come out ahead if she lives long enough, as questions 35 to 37 show."
         ),
         ["steve_er_example"]),
        # 19
        ("Can the mortgage really come off her estate?",
         (
             "Yes, on these facts. The law allows a debt to be deducted when:\n\n- it was incurred for full value, "
             "which a commercial loan from a lender is;\n- it is charged on the property, which reduces that "
             "property's value first;\n- it is actually repaid out of the estate after death, which a lifetime "
             "mortgage is, from the sale of the house.\n\nA deduction is only as good as those conditions, so the "
             "loan must be a genuine commercial one, actually repaid."
         ),
         ["ihta5_35", "ihta162", "ihta175A"]),
        # 20
        ("Is buying the annuity a gift?",
         (
             "No, not on ordinary commercial terms. She pays an insurer the market price and gets an income for "
             "life in return, so her estate is not reduced when she buys it, and there is no intention to give "
             "anyone anything. When she dies the income stops, and there is nothing left to tax. Steve's reading is "
             "that this is a purchase, not a transfer of value."
         ),
         ["ihta3", "ihta10", "steve_er_example"]),
        # 21
        ("Can she give the spare income to her family?",
         (
             "Not easily. There is a trap. The tax free capital part of a purchased life annuity does not count as "
             "income for the \"normal expenditure out of income\" gift exemption, so that exemption only helps with "
             "the small taxed slice.\n\nApart from the usual exemptions (her £3,000 a year, small gifts of up to "
             "£250 a person, and wedding gifts), gifts to the children start the seven year clock. At 85 that clock "
             "may well not run out. The plan works because she spends the money on herself.\n\nGiving money away "
             "to avoid care fees is a different matter altogether. There is no seven year clock there. In fact there "
             "is no clock at all."
         ),
         ["ihta21_134", "ihta19", "ihta20", "ihta22", "ihta3A", "ihta7", "care2014r22"]),
        # ---- Care fees ----
        # 22
        ("How does the annuity count if she needs care?",
         (
             "When a council works out what someone must pay towards care, income from an annuity normally counts "
             "in full. Her savings, and later what is left from the house, are counted under separate capital "
             "rules. In England, until her capital falls below £23,250, she pays the full cost of her care anyway."
         ),
         ["care2014r16", "dhsc2627"]),
        # 23
        ("What is the home income plan care fees rule?",
         (
             "If the annuity was bought with a loan secured on the home, the slice of annuity income that pays the "
             "interest is ignored when a council works out what someone pays towards care. That rule has been in "
             "the Income Support regulations since 1987, and the 2014 care charging rules carry it across. The "
             "conditions are:\n\n- at least 90% of the loan went into the annuity;\n- the interest is actually "
             "paid;\n- the borrower was at least 65, or State Pension age if higher, when the loan was made;\n- the "
             "loan is secured on her own home;\n- she, or the other person on the annuity, still lives there.\n\nFor "
             "Mrs Miggins herself, it only bites for care at home, once her savings have run down."
         ),
         ["is1987s9p17", "care2014s1p20", "care2014r16"]),
        # 24
        ("Does rolling up the interest affect care fees?",
         (
             "Yes. The care fees rule only ignores interest that is actually paid. If the interest is left to roll "
             "up, nothing is ignored, and the whole annuity counts as income. That is one reason Steve says paying "
             "the interest matters for care fees, even at 85."
         ),
         ["is1987s9p17", "care2014s1p20"]),
        # 25
        ("What happens if she moves into a care home for good?",
         (
             "The house is no longer her home, so the care fees rule stops. The lender will want the loan repaid, "
             "so the house will usually be sold, unless the family repay the loan another way. Under the Equity "
             "Release Council's standards there is no early repayment charge when she moves into care for good, on "
             "a doctor's certificate. The annuity carries on paying, every month for the rest of her life, towards "
             "her fees."
         ),
         ["is1987s9p17", "erc", "steve_er_article"]),
        # 26
        ("What about a couple?",
         (
             "It is different. On a joint life annuity, if one of them moves into a care home and the other stays "
             "at home, the care fees rule carries on, because the other person on the annuity still lives there. "
             "But the numbers are tighter for younger couples, as question 14 shows, and a couple needs its own "
             "figures."
         ),
         ["is1987s9p17", "q_couple"]),
        # 27 (added 15 October 2026, after the pre-publication check)
        ("Does the income affect Pension Credit?",
         (
             "It can. Pension Credit counts income from an annuity, so the extra income can reduce Pension Credit "
             "or stop it.\n\nThe same rule as for care fees helps here. If she pays the interest, the slice of "
             "annuity income that pays the interest is ignored. The conditions are the same as for the care fees "
             "rule in question 23, with one difference: for Pension Credit she must have been at least 65, or State "
             "Pension age if that was higher, when the loan was made.\n\nThe Mrs Miggins figures leave means-tested "
             "benefits out. Anyone who gets them, or may soon need them, should have that checked before going ahead."
         ),
         ["spca2002s15", "spc2002s4p10", "is1987s9p17"]),
        # ---- Risks and protections ----
        # 28
        ("What if she dies early?",
         (
             "The annuity stops; the loan does not. The insurer pays for at least a year. But if Mrs Miggins died in "
             "year two, she would have had two years of income, and her family would still repay £500,000 from the "
             "house, more if the interest had been rolling up. Extra protection can be bought, but every pound of "
             "protection costs income.\n\nOn average, a woman of 85 lives about 6.9 more years, and that average "
             "includes people in poor health. Even so, it takes nearer eleven years of spare income to get the "
             "£500,000 back."
         ),
         ["q_aviva_pla", "ons_lt", "steve_er_example"]),
        # 29
        ("Can she change her mind?",
         (
             "Only at the start. There is a 30 day cooling off period on the annuity. After that it cannot be "
             "cashed in: the insurer's illustration says so in black and white. The £500,000 has gone for good, "
             "in exchange for the income.\n\nThe lifetime mortgage can be paid off early, but there may be an early "
             "repayment charge, and these charges can be expensive. Some plans have none, some charge only for a set "
             "number of years, and some charge for the life of the plan. Under the FCA's rules, the charge must be a "
             "reasonable estimate of what early repayment costs the lender, and the lender must show the most she "
             "could have to pay before she signs.\n\nCancelling the annuity does not cancel the mortgage. That is one "
             "reason Steve keeps her £100,000 of savings where it is, as her rainy day money."
         ),
         ["cobs152", "q_aviva_pla", "erc_repay", "mcob123"]),
        # 30
        ("Does the income keep up with prices?",
         (
             "No. The income is level, and prices will rise. At 2.5% a year, in ten years £3,856 will only buy what "
             "about £3,000 buys today."
         ),
         ["q_aviva_pla", "steve_er_example"]),
        # 31
        ("Is it safe to pay the interest from the annuity?",
         (
             "Steve would want the interest payments to be voluntary, not compulsory. Then if she ever needs to stop "
             "paying, the interest simply rolls up, and the house is not put at risk. On a lifetime mortgage that meets "
             "the Council's standards the rate is fixed, or capped, for life, so the interest cannot run away from "
             "her."
         ),
         ["erc", "steve_er_article"]),
        # 32
        ("What protections come with the lifetime mortgage?",
         (
             "Lifetime mortgages that meet the Equity Release Council's standards give these protections:\n\n- a rate "
             "fixed, or capped, for life;\n- the right to stay in the home for life, or until a move into care for "
             "good, as long as the loan terms are kept;\n- the right to move home, subject to the lender's "
             "criteria;\n- the no negative equity guarantee: if the house is sold properly and the loan terms are "
             "kept, the family can never owe more than the house is worth;\n- payments without penalty, within the "
             "lender's rules;\n- independent legal advice before she signs."
         ),
         ["erc"]),
        # 33
        ("What if the annuity company goes bust, and who can advise?",
         (
             "If the insurer failed, the Financial Services Compensation Scheme protects long-term insurance, which "
             "includes annuities, at 100%.\n\nEquity release advice can only be given by, or through, an FCA "
             "authorised firm, by an adviser who holds the equity release qualification. The annuity needs an "
             "adviser qualified for that as well."
         ),
         ["fscs", "fsma19"]),
        # ---- HIP 2.0 ----
        # 34
        ("What is HIP 2.0?",
         (
             "HIP 2.0 is Steve's name for the plan in this guide: the original home income plan, with today's "
             "protections. A lifetime mortgage buys a purchased life annuity, and in the main example Mrs Miggins "
             "pays the interest out of the annuity.\n\nThis part of the guide looks at a variation: HIP 2.0 with "
             "the interest rolled up. Instead of paying the interest, Mrs Miggins lets it roll up and spends the "
             "whole annuity, £6,356.13 a month. The debt grows, so her estate shrinks faster, and "
             "while her estate is in the £2 million taper zone each extra £1 of debt saves up to 60p of inheritance "
             "tax. Steve's idea is to review it every five years.\n\nIt is Steve's own analysis, not a product. It "
             "works only if she actually spends the money on herself: if she saves it, it stays in her estate. The "
             "next five questions give the figures, on what Steve calls an ultra cautious basis."
         ),
         ["steve_hip2"]),
        # 35
        ("Who gets what after five and ten years?",
         (
             "Steve's model splits the house plus savings between Granny's spending, the family, the taxman, the "
             "lender and the annuity company. It assumes the house grows 2.5% a year, savings stay at £100,000, "
             "6% interest added monthly, the bands frozen at today's levels, and that she dies at the end of the "
             "year shown. Figures are rounded to the nearest £1,000.\n\n| After 5 years (age 90) | Do nothing | Pay "
             "the interest | Roll up and spend |\n|---|---|---|---|\n| Granny spends | £0 | £231,000 | £381,000 |\n| "
             "Family inherit | £2,017,000 | £1,771,000 | £1,702,000 |\n| Granny plus family | £2,017,000 | £2,003,000 "
             "| £2,083,000 |\n| Taxman | £911,000 | £659,000 | £555,000 |\n\n| After 10 years (age 95) | Do nothing | Pay "
             "the interest | Roll up and spend |\n|---|---|---|---|\n| Granny spends | £0 | £463,000 | £763,000 |\n| "
             "Family inherit | £2,240,000 | £1,940,000 | £1,756,000 |\n| Granny plus family | £2,240,000 | £2,403,000 "
             "| £2,519,000 |\n| Taxman | £1,060,000 | £865,000 | £639,000 |\n\nThe rest goes to the lender as interest, "
             "and to or from the annuity company. After about six and a half years the annuity company has paid out "
             "more than it was paid."
         ),
         ["steve_hip2", "q_aviva_pla", "q_lender"]),
        # 36
        ("How long would she have to live for each choice to come out ahead?",
         (
             "On Granny's spending plus what the family inherit, and on Steve's assumptions:\n\n| If she dies at | "
             "Highest |\n|---|---|\n| 86 to 88 | Do nothing |\n| 89 to 102 | Roll up and spend |\n| 103 or older | Pay the "
             "interest |\n\nOn what the family inherit alone, doing nothing is always highest, at every age. The "
             "plans only come out ahead when Granny's own spending is counted, and that is the honest way to read "
             "these figures. They are not a recommendation."
         ),
         ["steve_hip2"]),
        # 37
        ("How likely is she to live that long?",
         (
             "Steve uses the ONS life tables for women in England and Wales, 2021 to 2023:\n\n| Age | Chance a woman of "
             "85 lives this long |\n|---|---|\n| 90 | 61% |\n| 95 | 24% |\n| 100 | 5% |\n| 102 or older | under 3.1% |"
             "\n\nThese cover everyone, including people in poor health. HIP 2.0 is only for people in good health, "
             "who can expect to live longer, so these odds are cautious.\n\nWeighting every age by these odds, and "
             "counting each death at the start of its year, Granny plus family averages about £2,085,000 if she "
             "does nothing, £2,122,000 if she pays the interest and £2,195,000 if she rolls up. On the family's "
             "inheritance alone, the averages are £2,085,000, £1,830,000 and £1,713,000."
         ),
         ["ons_lt", "steve_hip2"]),
        # 38
        ("Does rolling up change the care fees and the risks?",
         (
             "Yes:\n\n- the home income plan care fees rule is lost, because no interest is paid;\n- the debt grows "
             "with interest on interest, so the family's share of the house shrinks faster;\n- the no negative "
             "equity guarantee still applies, so the family can never owe more than the house is worth;\n- if she "
             "does not spend the extra income, there is no inheritance tax benefit, because it stays in her estate."
             "\n\nThat is why Steve's idea includes a review every five years."
         ),
         ["is1987s9p17", "erc", "steve_hip2"]),
        # 39
        ("Can the HIP 2.0 figures be used for someone else?",
         (
             "Not without new figures. The annuity rate depends on age, so a person of 75 needs a new quotation, "
             "and the interest may be harder to cover. A couple needs a joint life annuity and a two-life model, "
             "because the first death usually passes everything to the survivor free of inheritance tax. Steve's "
             "model is for one person, in good health, on these figures."
         ),
         ["steve_hip2", "q_couple", "ihta18"]),
    ],
    "articles": [
        ("taboo", "Mrs Miggins, 85: a lifetime mortgage that buys a purchased life annuity, the numbers, care fees, "
                  "the risks and the inheritance tax side."),
    ],
    "keywords": ["equity release inheritance tax", "lifetime mortgage", "purchased life annuity", "home income plan",
                 "residence nil rate band taper", "care fees home income plan", "Equity Release Council standards",
                 "HIP 2.0"],
})
