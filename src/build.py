#!/usr/bin/env python3
"""Builds the Inheritance Tax Explained static site (Steve Hunt ACII TEP).

Output goes to site/out/. Every page is self-contained HTML with inline CSS,
plain semantic markup and JSON-LD, so that search engines and AI crawlers can
read the whole thing without running any JavaScript.

House rules built into this script:
- Every answer carries a Sources line. Each source is labelled Law, HMRC,
  Provider evidence, Published source, Steve's analysis or Steve's experience.
- The visible answers and their JSON-LD copies come from the same data, so
  they always change together.
- Transcripts record what is said in the videos and are never edited. Dated
  notes sit beside any words that need correcting or qualifying.
"""
import html
import json
import os
import re
from datetime import date, datetime, time
from zoneinfo import ZoneInfo

from guides import GUIDES as ALL_GUIDES, WOL_GUIDE_RELEASE

# Draft guides are built only when INCLUDE_DRAFTS=1, so a publishable build never links to an unapproved page.
INCLUDE_DRAFTS = os.environ.get("INCLUDE_DRAFTS") == "1"
GUIDES = [g for g in ALL_GUIDES if INCLUDE_DRAFTS or not g.get("draft")]

SITE = "https://inheritancetaxexplained.co.uk"
SITE_NAME = "Inheritance Tax Explained"
AUTHOR = "Steve Hunt ACII TEP"
LINKEDIN = "https://www.linkedin.com/in/steve~hunt"
YOUTUBE_CHANNEL = "https://www.youtube.com/@SteveHuntACIITEP"
X_PROFILE = "https://x.com/SHunt_ACII_TEP"
ORCID_ID = "0009-0006-8024-7231"
ORCID_URL = f"https://orcid.org/{ORCID_ID}"
PAPER_DOI = "10.5281/zenodo.25504897"
PAPER_URL = f"https://doi.org/{PAPER_DOI}"
PAPER_TITLE = ("Certainty³ (Certainty cubed): using a joint life pension annuity to pay for whole of life assurance in "
               "trust, UK inheritance tax from April 2027 and the back-to-back rules")
PAPER2_DOI = "10.5281/zenodo.25534862"
PAPER2_URL = f"https://doi.org/{PAPER2_DOI}"
PAPER2_TITLE = "Nominees' annuities and UK inheritance tax from April 2027: is buying one a lifetime gift?"
PAPER2_LD = {
    "@type": "ScholarlyArticle", "@id": PAPER2_URL, "headline": PAPER2_TITLE, "name": PAPER2_TITLE, "url": PAPER2_URL,
    "datePublished": "2026-12-22", "author": {"@id": f"{SITE}/#steve-hunt"}, "inLanguage": "en-GB",
    "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": PAPER2_DOI, "url": PAPER2_URL},
    "publisher": {"@type": "Organization", "name": "Zenodo"},
    "license": "https://creativecommons.org/licenses/by-nc-nd/4.0/",
    "archivedAt": "https://web.archive.org/web/20261222162919/https://zenodo.org/records/25534862",
    "about": [{"@type": "Thing", "name": n} for n in ("Nominees' annuity", "Inheritance tax", "Lifetime gifts", "Settlement power")]}
PAPER3_DOI = "10.5281/zenodo.25542481"
PAPER3_URL = f"https://doi.org/{PAPER3_DOI}"
PAPER3_TITLE = "The sharing rule: how a £500,000 inherited pension can cost a UK family £516,000 in tax from April 2027"
PAPER3_LD = {
    "@type": "ScholarlyArticle", "@id": PAPER3_URL, "headline": PAPER3_TITLE, "name": PAPER3_TITLE, "url": PAPER3_URL,
    "datePublished": "2026-12-22", "author": {"@id": f"{SITE}/#steve-hunt"}, "inLanguage": "en-GB",
    "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": PAPER3_DOI, "url": PAPER3_URL},
    "publisher": {"@type": "Organization", "name": "Zenodo"},
    "license": "https://creativecommons.org/licenses/by-nc-nd/4.0/",
    "archivedAt": "https://web.archive.org/web/20261222201829/https://zenodo.org/records/25542481",
    "about": [{"@type": "Thing", "name": n} for n in ("The sharing rule", "Inheritance tax", "Inherited pensions",
                                                       "Inheritance Tax Act 1984, section 265", "Residence nil rate band taper")]}
PAPER4_DOI = "10.5281/zenodo.25545263"
PAPER4_URL = f"https://doi.org/{PAPER4_DOI}"
PAPER4_TITLE = ("Single life or joint life second death? Whole of life assurance for UK inheritance tax, "
                "tested with quotes and death rates")
PAPER4_LD = {
    "@type": "ScholarlyArticle", "@id": PAPER4_URL, "headline": PAPER4_TITLE, "name": PAPER4_TITLE, "url": PAPER4_URL,
    "datePublished": "2026-12-22", "author": {"@id": f"{SITE}/#steve-hunt"}, "inLanguage": "en-GB",
    "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": PAPER4_DOI, "url": PAPER4_URL},
    "publisher": {"@type": "Organization", "name": "Zenodo"},
    "license": "https://creativecommons.org/licenses/by-nc-nd/4.0/",
    "archivedAt": "https://web.archive.org/web/20261222221725/https://zenodo.org/records/25545263",
    "about": [{"@type": "Thing", "name": n} for n in ("Whole of life assurance", "Inheritance tax", "Joint life second death",
                                                       "Single life assurance", "Ten-year charge")]}
PAPER5_DOI = "10.5281/zenodo.25558286"
PAPER5_URL = f"https://doi.org/{PAPER5_DOI}"
PAPER5_TITLE = ("The smart home income plan and UK inheritance tax: can a lifetime mortgage and a purchased life annuity "
                "hold an estate under £2 million?")
PAPER5_LD = {
    "@type": "ScholarlyArticle", "@id": PAPER5_URL, "headline": PAPER5_TITLE, "name": PAPER5_TITLE, "url": PAPER5_URL,
    "datePublished": "2026-12-23", "author": {"@id": f"{SITE}/#steve-hunt"}, "inLanguage": "en-GB",
    "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": PAPER5_DOI, "url": PAPER5_URL},
    "publisher": {"@type": "Organization", "name": "Zenodo"},
    "license": "https://creativecommons.org/licenses/by-nc-nd/4.0/",
    "archivedAt": "https://web.archive.org/web/20261223082736/https://zenodo.org/records/25558286",
    "about": [{"@type": "Thing", "name": n} for n in ("Smart home income plan", "Inheritance tax", "Lifetime mortgage",
                                                       "Purchased life annuity", "Residence nil rate band taper")]}


def add_orcid(person):
    """Adds Steve's ORCID iD to a Person node (About page and ideas page only)."""
    person["sameAs"] = list(person["sameAs"]) + [ORCID_URL]
    person["identifier"] = {"@type": "PropertyValue", "propertyID": "ORCID", "value": ORCID_ID, "url": ORCID_URL}
    return person
PLAYLIST = "https://www.youtube.com/playlist?list=PLYeD4F-FZfOA"
ABOUT_SLUG = "about-steve-hunt"
ABOUT_PATH = f"/{ABOUT_SLUG}/"
ABOUT_URL = f"{SITE}{ABOUT_PATH}"
ABOUT_PUBLISHED = "2026-10-03"
CII_TITLES = "https://www.cii.co.uk/about-us/professional-standards/using-cii-designations-and-titles/"
CIRM_REGISTER = "https://www.regulated-professions.service.gov.uk/professions/chartered-insurance-risk-manager"
STEP_SITE = "https://www.step.org/"
# 27 Dec 2026: public register pages that prove who Steve is and who he works through
STEP_PROFILE = "https://www.step.org/directory/members/mr-stephen-hunt-0033c00002ktzhyaao"
FCA_PERSON = "https://register.fca.org.uk/s/individual?id=003b000000LUt9OAAT"
FCA_EADON = "https://register.fca.org.uk/s/search?q=816029&type=Companies"
FCA_TUTO = "https://register.fca.org.uk/s/search?q=492514&type=Companies"
CH_ARTHUR_RAYMOND = "https://find-and-update.company-information.service.gov.uk/company/15189672"
CH_ARTHUR_RAYMOND_OFFICERS = CH_ARTHUR_RAYMOND + "/officers"
CII_MEMBER_SEARCH = "https://www.cii.co.uk/membership/member-search/"
ABOUT_PHOTO = "steve-hunt-acii-tep.jpg"  # Steve's one standard photo, the same picture as on YouTube and LinkedIn
ABOUT_PHOTO_ALT = "Steve Hunt ACII TEP, Chartered Insurance Risk Manager and Trust and Estate Practitioner, the author of Inheritance Tax Explained"
TUTO_WOL_PAGE = "https://www.tuto.org.uk/whole-of-life-insurance-inheritance-tax/"  # Tuto's own page, which names Steve as its adviser (hidden data only)
TODAY = date(2026, 10, 3)


def london_datetime(d):
    """A date as an ISO 8601 date and time at 09:00 UK time, with its offset."""
    return datetime.combine(d, time(9, 0), ZoneInfo("Europe/London")).isoformat()
WOL_GUIDE_SLUG = "whole-of-life-assurance/guide"
WOL_GUIDE_IN_BUILD = any(g["slug"] == WOL_GUIDE_SLUG for g in GUIDES)
if WOL_GUIDE_IN_BUILD:
    TODAY = date.fromisoformat(WOL_GUIDE_RELEASE)  # the home, about and corrections pages list the new guide
REVIEWED = date(2026, 10, 1)
# Video 4, equity release and inheritance tax. Its page carries its own review date (reviewed_date).
ER_VIDEO_RELEASE = "2026-10-24"
ER_VIDEO_PUBLISHED_ISO = "2026-10-24T15:17:30+01:00"  # made Public on YouTube at this time
HIP3_VIDEO_RELEASE = "2026-10-29"
HIP3_VIDEO_PUBLISHED_ISO = "2026-10-29T06:27:00+00:00"  # made Public on YouTube at this time
AS_AT = "1 October 2026"
NOTE_DATE = "1 October 2026"
# Date of the consistency pass after Clara's release review (R01 to R08). New notes carry it;
# old notes keep NOTE_DATE and REVIEWED, which must not be moved on.
FIX_DATE = date(2026, 10, 3)
CORRECTIONS_SLUG = "sources-and-corrections"
CORRECTIONS_PATH = f"/{CORRECTIONS_SLUG}/"
CORRECTIONS_URL = f"{SITE}{CORRECTIONS_PATH}"
# Evidence extract for the nominees' annuity quotations. Draft until Clara has reviewed it and Steve says go:
# while EVIDENCE_DRAFT is True it is built only with INCLUDE_DRAFTS=1, and q_nominees stays "held on file".
EVIDENCE_SLUG = "nominees-annuity/quotations"
EVIDENCE_PATH = f"/{EVIDENCE_SLUG}/"
EVIDENCE_URL = f"{SITE}{EVIDENCE_PATH}"
EVIDENCE_DRAFT = False  # published 3 October 2026 on Steve's go
EVIDENCE_PUBLISHED = "2026-10-03"  # actual first publication date; never moves
INCLUDE_EVIDENCE = INCLUDE_DRAFTS or os.environ.get("INCLUDE_EVIDENCE") == "1" or not EVIDENCE_DRAFT
HOME_DESCRIPTION = ("Plain English videos and transcripts on UK inheritance tax, pensions from April 2027, "
                    "annuities and whole of life assurance. By Steve Hunt ACII TEP.")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

ARTICLES = {
    "husband": (
        "Your Husband Left You A £500,000 Pension. It Could Cost Your Family £516,000 In Tax.",
        "https://www.linkedin.com/pulse/your-husband-left-you-500000-pension-could-cost-tax-steve-hunt-mjiae",
    ),
    "oneword": (
        "One Word Dragged £1 Trillion Into Inheritance Tax. One Clause Lets You Take Yours Back Out.",
        "https://www.linkedin.com/pulse/one-word-dragged-1-trillion-inheritance-tax-clause-steve-hunt-pepee",
    ),
    "jail": (
        "Osborne's Get Out of Jail Card Under Attack",
        "https://www.linkedin.com/pulse/osbornes-get-out-jail-card-under-attack-steve-hunt-0ddqe",
    ),
    "killed": (
        "George Osborne Killed The Annuity Market With One Sentence. He May Have Just Saved It With Another.",
        "https://www.linkedin.com/pulse/george-osborne-killed-annuity-market-one-sentence-he-steve-hunt-vi1gc",
    ),
    "certainties": (
        "There are two certainties in life: death and taxes. After forty-six years in pensions, I think there's a third.",
        "https://www.linkedin.com/pulse/two-certainties-life-death-taxes-after-forty-six-i-steve-hunt-5yfjf",
    ),
    "days86": (
        "86 days, 10 hours, 5 minutes and 42 seconds",
        "https://www.linkedin.com/pulse/86-days-10-hours-5-minutes-42-seconds-steve-hunt-i2kze",
    ),
    "pastor": (
        "The Pastor Who Tried to Prove God and Accidentally Predicted Death",
        "https://www.linkedin.com/pulse/pastor-who-tried-prove-god-accidentally-predicted-steve-hunt-tzase",
    ),
    "taboo": (
        "Inheritance Tax... Can Equity Release Really Help? Taboo For Decades, But Is It Time?",
        "https://www.linkedin.com/pulse/inheritance-tax-can-equity-release-really-help-taboo-hunt-acii-tep-yympe/",
    ),
    "mansion": (
        "The government is about to launch its own equity release scheme. It's called the mansion tax.",
        "https://www.linkedin.com/pulse/government-launch-its-own-equity-release-scheme-tax-hunt-acii-tep-ywf9e/",
    ),
}

# ---------------------------------------------------------------------------
# Sources. Every link below was opened and checked on 1 October 2026.
# ---------------------------------------------------------------------------

LEG = "https://www.legislation.gov.uk"
TN = ("https://www.gov.uk/government/publications/inheritance-tax-on-pensions-technical-note/"
      "technical-note-inheritance-tax-on-pensions")
TN2 = ("https://www.gov.uk/government/publications/inheritance-tax-on-pensions-technical-note-2/"
       "technical-note-2-further-information-on-inheritance-tax-and-pensions")

LABEL_ORDER = ["Law", "Case law", "HMRC", "Provider evidence", "Published source", "Steve's analysis",
               "Steve's experience"]

LABEL_MEANING = {
    "Law": "the Act and section, linked to the official text on legislation.gov.uk",
    "Case law": "court judgments, linked to the published judgment",
    "HMRC": "HMRC's manuals, technical notes and GOV.UK guidance: HMRC's reading of the law, not the law itself",
    "Provider evidence": "real quotations and insurers' answers, dated and held on file, with no client information",
    "Published source": "figures and history credited to the publication that reported them",
    "Steve's analysis": "Steve's own reading or arithmetic, where it goes beyond settled law or HMRC's published view",
    "Steve's experience": "Steve's recollection of more than 45 years in UK financial services",
}

SOURCES = {
    # Law
    "ihta150A": ("Law", "Inheritance Tax Act 1984, s.150A", f"{LEG}/ukpga/1984/51/section/150A"),
    "fa2026s66": ("Law", "Finance Act 2026, s.66", f"{LEG}/ukpga/2026/11/section/66"),
    "fa2026s71": ("Law", "Finance Act 2026, s.71", f"{LEG}/ukpga/2026/11/section/71"),
    "ihta18": ("Law", "Inheritance Tax Act 1984, s.18", f"{LEG}/ukpga/1984/51/section/18"),
    "ihta8A": ("Law", "Inheritance Tax Act 1984, s.8A", f"{LEG}/ukpga/1984/51/section/8A"),
    "ihta8D": ("Law", "Inheritance Tax Act 1984, s.8D", f"{LEG}/ukpga/1984/51/section/8D"),
    "ihta3A": ("Law", "Inheritance Tax Act 1984, s.3A", f"{LEG}/ukpga/1984/51/section/3A"),
    "ihta7": ("Law", "Inheritance Tax Act 1984, s.7", f"{LEG}/ukpga/1984/51/section/7"),
    "ihta19": ("Law", "Inheritance Tax Act 1984, s.19", f"{LEG}/ukpga/1984/51/section/19"),
    "ihta21": ("Law", "Inheritance Tax Act 1984, s.21", f"{LEG}/ukpga/1984/51/section/21"),
    "ihta226": ("Law", "Inheritance Tax Act 1984, s.226", f"{LEG}/ukpga/1984/51/section/226"),
    "ihta233": ("Law", "Inheritance Tax Act 1984, s.233", f"{LEG}/ukpga/1984/51/section/233"),
    "ihta265": ("Law", "Inheritance Tax Act 1984, s.265", f"{LEG}/ukpga/1984/51/section/265"),
    "fa2004p27AA": ("Law", "Finance Act 2004, Sch. 28, para. 27AA", f"{LEG}/ukpga/2004/12/schedule/28/paragraph/27AA"),
    "fa2004p27A": ("Law", "Finance Act 2004, Sch. 28, para. 27A", f"{LEG}/ukpga/2004/12/schedule/28/paragraph/27A"),
    "fa2015": ("Law", "Finance Act 2015, Sch. 4, para. 3", f"{LEG}/ukpga/2015/11/schedule/4/paragraph/3"),
    "tpa2014": ("Law", "Taxation of Pensions Act 2014, Sch. 2, para. 3", f"{LEG}/ukpga/2014/30/schedule/2/paragraph/3"),
    "itepa646B": ("Law", "Income Tax (Earnings and Pensions) Act 2003, s.646B", f"{LEG}/ukpga/2003/1/section/646B"),
    "ita35": ("Law", "Income Tax Act 2007, s.35", f"{LEG}/ukpga/2007/3/section/35"),
    "nics2026": ("Law", "National Insurance Contributions (Employer Pensions Contributions) Act 2026, s.1",
                 f"{LEG}/ukpga/2026/15/section/1"),
    "laa1774": ("Law", "Life Assurance Act 1774", f"{LEG}/apgb/Geo3/14/48"),
    "cpa253": ("Law", "Civil Partnership Act 2004, s.253", f"{LEG}/ukpga/2004/33/section/253"),
    "fsa1986": ("Law", "Financial Services Act 1986 (since repealed)", f"{LEG}/ukpga/1986/60/contents"),
    "si1988": ("Law", "Financial Services Act 1986 (Commencement) (No. 8) Order 1988", f"{LEG}/uksi/1988/740/made"),
    # HMRC
    "tn": ("HMRC", "HMRC technical note: Inheritance Tax on pensions (updated 29 May 2026)", TN),
    "tn22": ("HMRC", "HMRC technical note, 2.2 Liability for Inheritance Tax", TN + "#liability-for-inheritance-tax"),
    "tn331": ("HMRC", "HMRC technical note, 3.3.1 Dependants' scheme pension", TN + "#dependants-scheme-pension"),
    "tn333": ("HMRC", "HMRC technical note, 3.3.3 Joint life annuities", TN + "#joint-life-annuities"),
    "tn334": ("HMRC", "HMRC technical note, 3.3.4 Death in service benefits", TN + "#death-in-service-benefits"),
    "tn34": ("HMRC", "HMRC technical note, 3.4 Exempt beneficiaries", TN + "#exempt-beneficiaries"),
    "tn7": ("HMRC", "HMRC technical note, 7 Pensions direct payment scheme", TN + "#pensions-direct-payment-scheme"),
    "tn1121": ("HMRC", "HMRC technical note, 11.2.1 Loss on sale", TN + "#loss-on-sale"),
    "tn1123": ("HMRC", "HMRC technical note, 11.2.3 Business and agricultural property relief",
               TN + "#business-property-relief-and-agricultural-property-relief"),
    "tn1124": ("HMRC", "HMRC technical note, 11.2.4 Instalments", TN + "#instalments"),
    "tn1125": ("HMRC", "HMRC technical note, 11.2.5 Lifetime transfers",
               TN + "#lifetime-transfers-and-normal-expenditure-out-of-income-exemption"),
    "ptm072210": ("HMRC", "HMRC Pensions Tax Manual, PTM072210",
                  "https://www.gov.uk/hmrc-internal-manuals/pensions-tax-manual/ptm072210"),
    "ptm072200": ("HMRC", "HMRC Pensions Tax Manual, PTM072200",
                  "https://www.gov.uk/hmrc-internal-manuals/pensions-tax-manual/ptm072200"),
    "rnrb": ("HMRC", "HMRC guidance: the residence nil rate band",
             "https://www.gov.uk/guidance/inheritance-tax-residence-nil-rate-band"),
    "inherit": ("HMRC", "GOV.UK: Tax on a private pension you inherit", "https://www.gov.uk/tax-on-pension-death-benefits"),
    "payiht": ("HMRC", "GOV.UK: Pay your Inheritance Tax bill", "https://www.gov.uk/paying-inheritance-tax"),
    "ihtgov": ("HMRC", "GOV.UK: How Inheritance Tax works", "https://www.gov.uk/inheritance-tax"),
    "itrates": ("HMRC", "GOV.UK: Income Tax rates and Personal Allowances", "https://www.gov.uk/income-tax-rates"),
    # Provider evidence (dated, held on file, not published)
    "q_nominees": ("Provider evidence", "Quotations from Just (11 August 2026) and Canada Life (10 August 2026), held on file", None),
    "q_age40": ("Provider evidence", "Insurers' answers on the nominee's age, August 2026, held on file", None),
    "q_wol": ("Provider evidence", "Whole of life quotation obtained in 2026, held on file", None),
    "q_just_doc": ("Provider evidence", "Just Retirement Limited, Pension Annuity Personal Quotation, 11 August 2026, "
                   "held on file", None),
    "q_cl_doc": ("Provider evidence", "Canada Life Limited, Your Lifetime Annuity Quotation, 10 August 2026, "
                 "held on file", None),
    "q_just_aug": ("Provider evidence", "Just correspondence, 8 and 11 August 2026: the request, the basis of the "
                   "figures and permission to publish them, held on file", None),
    "q_just_sep": ("Provider evidence", "Just correspondence, 14 September 2026: the dependant label and the "
                   "nomination, held on file", None),
    "q_cl_aug": ("Provider evidence", "Canada Life correspondence, 4 to 10 August 2026: the request, the basis of "
                 "the quotation and permission to name Canada Life, held on file", None),
    "q_cl_sep": ("Provider evidence", "Canada Life correspondence, 15 September 2026: the nominee age condition, "
                 "held on file", None),
    "just_terms": ("Provider evidence", "Just: Terms of the Pension Annuity, conditions 3.1 and 6.2.1 (published "
                   "conditions, retrieved 3 October 2026)",
                   "https://www.justadviser.com/globalassets/just-adviser/documents/"
                   "729-terms-of-the-just-retirement-pension-annuity.pdf"),
    # Published sources
    "pa1trn": ("Published source",
               "Pensions Age, 23 October 2025: DC pension assets quadruple to £1.2trn (Pensions Policy Institute, DC Future Book)",
               "https://www.pensionsage.com/pa/DC-pension-asets-quadruple-growth-remains-vulnerable.php"),
    "fos": ("Published source", "Financial Ombudsman Service: whole-of-life policies",
            "https://www.financial-ombudsman.org.uk/businesses/resolving-complaint/complaints-deal/investments/whole-life-policies"),
    "mg": ("Published source", "M&G Tech Matters: why life assurance policies require insurable interest",
           "https://www.mandg.com/wealth/adviser-services/tech-matters/investments-and-taxation/taxation-of-investment-bonds/life-assurance-insurable-interest"),
    "dnb": ("Published source", "Dictionary of National Biography (1885 to 1900): Dodson, James",
            "https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Dodson,_James"),
    "actuary": ("Published source", "The Actuary magazine, April 2024: The history of actuarial science",
                "https://www.theactuarymagazine.org/the-history-of-actuarial-science/"),
    # Steve
    "steve_pet": ("Steve's analysis", "Osborne's Get Out of Jail Card Under Attack (LinkedIn article)", ARTICLES["jail"][1]),
    "steve_rorp": ("Steve's analysis", "Is buying a nominees' annuity a lifetime gift for inheritance tax from April 2027? (14 December 2026)",
                   "https://inheritancetaxexplained.co.uk/is-buying-a-nominees-annuity-a-lifetime-gift/"),
    "ihta47A": ("Law", "Inheritance Tax Act 1984, s.47A", f"{LEG}/ukpga/1984/51/section/47A"),
    "ihta3": ("Law", "Inheritance Tax Act 1984, s.3", f"{LEG}/ukpga/1984/51/section/3"),
    "ihta5": ("Law", "Inheritance Tax Act 1984, s.5", f"{LEG}/ukpga/1984/51/section/5"),
    "ihta151": ("Law", "Inheritance Tax Act 1984, s.151 (showing the 2027 changes)", f"{LEG}/ukpga/1984/51/section/151"),
    "ihta151old": ("Law", "Inheritance Tax Act 1984, s.151 as in force until 5 April 2027", f"{LEG}/ukpga/1984/51/section/151/2011-07-19"),
    "ihta272": ("Law", "Inheritance Tax Act 1984, s.272", f"{LEG}/ukpga/1984/51/section/272"),
    "fa2026s69": ("Law", "Finance Act 2026, s.69", f"{LEG}/ukpga/2026/11/section/69"),
    "fa2004p15": ("Law", "Finance Act 2004, Sch. 28, para. 15", f"{LEG}/ukpga/2004/12/schedule/28/paragraph/15"),
    "tn322": ("HMRC", "HMRC technical note, 3.2.2 (guarantee payments)", TN + "#defined-benefit-arrangements"),
    "ihtm17041": ("HMRC", "HMRC Inheritance Tax Manual, IHTM17041",
                  "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm17041"),
    "ihtm17070": ("HMRC", "HMRC Inheritance Tax Manual, IHTM17070",
                  "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm17070"),
    "ihtm20375": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20375 (Statement of Practice E4)",
                  "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm20375"),
    "iht403": ("HMRC", "GOV.UK: form IHT403, gifts and other transfers of value",
               "https://www.gov.uk/government/publications/inheritance-tax-gifts-and-other-transfers-of-value-iht403"),
    "iht409": ("HMRC", "GOV.UK: form IHT409, pensions",
               "https://www.gov.uk/government/publications/inheritance-tax-pensions-iht409"),
    "q_sept": ("Provider evidence", "Annuity quotations run on 19 September 2026, held on file", None),
    "ptm071200": ("HMRC", "HMRC Pensions Tax Manual, PTM071200 (definition of dependant)",
                  "https://www.gov.uk/hmrc-internal-manuals/pensions-tax-manual/ptm071200"),
    "iht400notes": ("HMRC", "HMRC IHT400 Notes (April 2026), pages 30 to 31",
                    "https://assets.publishing.service.gov.uk/media/69cd0ecfb5210036050bc61f/IHT400_2022__Notes_04-26final.pdf"),
    "gifts": ("HMRC", "GOV.UK: Work out Inheritance Tax due on gifts", "https://www.gov.uk/guidance/work-out-inheritance-tax-due-on-gifts"),
    "salsac": ("HMRC", "GOV.UK: Salary sacrifice reform for pension contributions from 6 April 2029",
               "https://www.gov.uk/government/publications/salary-sacrifice-reform-for-pension-contributions-effective-from-6-april-2029/salary-sacrifice-reform-for-pension-contributions"),
    "parry": ("Case law", "HMRC v Parry and others [2020] UKSC 35 (Supreme Court)", "https://supremecourt.uk/cases/uksc-2018-0208"),
    "ihta263": ("Law", "Inheritance Tax Act 1984, s.263", f"{LEG}/ukpga/1984/51/section/263"),
    "ihta268": ("Law", "Inheritance Tax Act 1984, s.268", f"{LEG}/ukpga/1984/51/section/268"),
    "ihtm20211": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20211 (a policy on the deceased's own life, not in trust)",
                  "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm20211"),
    "pensions_example": ("Steve's analysis", "The worked example on the pensions page, with its assumptions",
                         f"{SITE}/pensions-and-inheritance-tax-from-april-2027/#key-facts"),
    # Added for the pensions guide (each opened and checked on 2 October 2026)
    "fa2026s67": ("Law", "Finance Act 2026, s.67", f"{LEG}/ukpga/2026/11/section/67"),
    "fa2026s68": ("Law", "Finance Act 2026, s.68", f"{LEG}/ukpga/2026/11/section/68"),
    "fa2026s70": ("Law", "Finance Act 2026, s.70", f"{LEG}/ukpga/2026/11/section/70"),
    "fa2026s72": ("Law", "Finance Act 2026, s.72", f"{LEG}/ukpga/2026/11/section/72"),
    "fa2021s86": ("Law", "Finance Act 2021, s.86", f"{LEG}/ukpga/2021/26/section/86"),
    "ihta23": ("Law", "Inheritance Tax Act 1984, s.23", f"{LEG}/ukpga/1984/51/section/23"),
    "ihta141": ("Law", "Inheritance Tax Act 1984, s.141", f"{LEG}/ukpga/1984/51/section/141"),
    "ihta226A": ("Law", "Inheritance Tax Act 1984, s.226A", f"{LEG}/ukpga/1984/51/section/226A"),
    "ihta226B": ("Law", "Inheritance Tax Act 1984, s.226B", f"{LEG}/ukpga/1984/51/section/226B"),
    "ihtasch1A": ("Law", "Inheritance Tax Act 1984, Sch. 1A", f"{LEG}/ukpga/1984/51/schedule/1A"),
    "itepa567B": ("Law", "Income Tax (Earnings and Pensions) Act 2003, s.567B", f"{LEG}/ukpga/2003/1/section/567B"),
    "fa2004s151": ("Law", "Finance Act 2004, s.151", f"{LEG}/ukpga/2004/12/section/151"),
    "ihtm17051": ("HMRC", "HMRC Inheritance Tax Manual, IHTM17051",
                  "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm17051"),
    "ihtm17052": ("HMRC", "HMRC Inheritance Tax Manual, IHTM17052",
                  "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm17052"),
    "tn12": ("HMRC", "HMRC technical note, 1.2 When does this change come into effect?",
             TN + "#when-does-this-change-come-into-effect"),
    "tn21": ("HMRC", "HMRC technical note, 2.1 When notional pension property is vested in a beneficiary",
             TN + "#when-notional-pension-property-is-vested-in-a-beneficiary"),
    "tn23": ("HMRC", "HMRC technical note, 2.3 Collection of Inheritance Tax", TN + "#collection-of-inheritance-tax"),
    "tn25": ("HMRC", "HMRC technical note, 2.5 Identifying pensions", TN + "#identifying-pensions"),
    "tn26": ("HMRC", "HMRC technical note, 2.6 Qualifying non-UK pension schemes and section 615(3) schemes",
             TN + "#qualifying-non-uk-pension-schemes-and-section-6153-schemes"),
    "tn321": ("HMRC", "HMRC technical note, 3.2.1 Money purchase arrangements", TN + "#money-purchase-arrangements"),
    "tn332": ("HMRC", "HMRC technical note, 3.3.2 Trivial commutation", TN + "#trivial-commutation"),
    "tn351": ("HMRC", "HMRC technical note, 3.5.1 Long-term and non-long-term UK residents",
              TN + "#long-term-and-non-long-term-uk-residents"),
    "tn4": ("HMRC", "HMRC technical note, 4 Valuations", TN + "#valuations"),
    "tn522": ("HMRC", "HMRC technical note, 5.2.2 Valuation information and timing",
              TN + "#valuation-information-and-timing"),
    "tn6": ("HMRC", "HMRC technical note, 6 Withholding", TN + "#withholding"),
    "tn732": ("HMRC", "HMRC technical note, 7.3.2 What should be included in a valid notice",
              TN + "#what-should-be-included-in-a-valid-notice-1"),
    "tn74": ("HMRC", "HMRC technical note, 7.4 Deducting Inheritance Tax from benefits",
             TN + "#deducting-inheritance-tax-from-benefits"),
    "tn8": ("HMRC", "HMRC technical note, 8 Income Tax on death benefits from pensions",
            TN + "#income-tax-on-death-benefits-from-pensions"),
    "tn82": ("HMRC", "HMRC technical note, 8.2 Reducing taxable pension income", TN + "#reducing-taxable-pension-income"),
    "tn10": ("HMRC", "HMRC technical note, 10 Probate and discharge certificates",
             TN + "#probate-and-discharge-certificates"),
    "tn111": ("HMRC", "HMRC technical note, 11.1 Charities and the general component",
              TN + "#charities-and-the-general-component"),
    "tn1122": ("HMRC", "HMRC technical note, 11.2.2 Quick succession relief", TN + "#quick-succession-relief"),
    "steve_p3": ("Steve's analysis", "Your Husband Left You A £500,000 Pension. It Could Cost Your Family £516,000 In Tax. (LinkedIn article)",
                 ARTICLES["husband"][1]),
    # Added after Clara's review of guide 2 (each opened and checked on 2 October 2026)
    "si2026818": ("Law", "SI 2026/818, the Registered Pension Schemes (Provision of Information) (Miscellaneous "
                  "Amendments) Regulations 2026", "https://www.legislation.gov.uk/uksi/2026/818/made"),
    "fa1986s102": ("Law", "Finance Act 1986, s.102", f"{LEG}/ukpga/1986/41/section/102"),
    "tn2_ex1": ("HMRC", "HMRC technical note 2 (27 August 2026), example 1: an annuity that ceased on death",
                TN2 + "#introduction"),
    "tn2_basic": ("HMRC", "HMRC technical note 2, 4.1 Basic information sharing requirements", TN2 + "#introduction-1"),
    "tn2_pexempt": ("HMRC", "HMRC technical note 2, 4.3 The basic information: reporting potentially exempt "
                    "beneficiaries", TN2 + "#the-basic-information--reporting-potentially-exempt-beneficiaries"),
    "tn2_further": ("HMRC", "HMRC technical note 2, 6 Further information: when an Inheritance Tax account is required",
                    TN2 + "#further-information--when-an-inheritance-tax-account-is-required"),
    "tn2_dsp": ("HMRC", "HMRC technical note 2, Dependants' scheme pensions", TN2 + "#dependants-scheme-pensions"),
    "tn2_deferment": ("HMRC", "HMRC technical note 2, Death in deferment", TN2 + "#death-in-deferment"),
    "tn2_beneficiary": ("HMRC", "HMRC technical note 2, Death of a beneficiary (example 8)", TN2 + "#death-of-a-beneficiary"),
    "tn2_amount": ("HMRC", "HMRC technical note 2, 7.6 Amount withheld", TN2 + "#amount-withheld"),
    "tn2_validity": ("HMRC", "HMRC technical note 2, 8.2 Validity of a payment notice", TN2 + "#validity-of-a-payment-notice"),
    "ihtm05120": ("HMRC", "HMRC Inheritance Tax Manual, IHTM05120 (postponing payment of tax)",
                  "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm05120"),
    "ihtm45009": ("HMRC", "HMRC Inheritance Tax Manual, IHTM45009 (the baseline amount for the 36% rate)",
                  "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm45009"),
    "ptm072430": ("HMRC", "HMRC Pensions Tax Manual, PTM072430 (beneficiaries' drawdown and income tax)",
                  "https://www.gov.uk/hmrc-internal-manuals/pensions-tax-manual/ptm072430"),
    "ptm073400": ("HMRC", "HMRC Pensions Tax Manual, PTM073400 (annuity protection lump sum death benefit)",
                  "https://www.gov.uk/hmrc-internal-manuals/pensions-tax-manual/ptm073400"),
    "ptm073700": ("HMRC", "HMRC Pensions Tax Manual, PTM073700 (trivial commutation lump sum death benefit)",
                  "https://www.gov.uk/hmrc-internal-manuals/pensions-tax-manual/ptm073700"),
    "ptm073900": ("HMRC", "HMRC Pensions Tax Manual, PTM073900 (charity lump sum death benefit)",
                  "https://www.gov.uk/hmrc-internal-manuals/pensions-tax-manual/ptm073900"),
    "ppi2025": ("Published source", "Pensions Policy Institute: The DC Future Book 2025",
                "https://www.pensionspolicyinstitute.org.uk/media/x3tjj4od/20251021-the-dc-future-book-final.pdf"),
    "steve_p1": ("Steve's analysis", "George Osborne Killed The Annuity Market With One Sentence (LinkedIn article)", ARTICLES["killed"][1]),
    "steve_p2": ("Steve's analysis", "One Word Dragged £1 Trillion Into Inheritance Tax (LinkedIn article)", ARTICLES["oneword"][1]),
    "steve_example": ("Steve's analysis", "The worked example: arithmetic on the stated assumptions", None),
    "steve_history": ("Steve's experience", "Steve Hunt, in UK financial services since 1980", None),
}


# Added for the whole of life guide (guide 3). Each link opened and checked on 4 October 2026.
IHTM = "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/"
LAWCOM_II = ("https://cdn.websitebuilder.service.justice.gov.uk/uploads/sites/54/2026/01/"
             "cp201_extract_insurable_interest.pdf")
LAWCOM_II_NAME = "Law Commission: Insurable interest, the current law (consultation paper 201, Part 11, reissued 2015)"
SOURCES.update({
    # Law
    "ihta5_4": ("Law", "Inheritance Tax Act 1984, s.5(4)", f"{LEG}/ukpga/1984/51/section/5"),
    "ihta20": ("Law", "Inheritance Tax Act 1984, s.20", f"{LEG}/ukpga/1984/51/section/20"),
    "ihta21_134": ("Law", "Inheritance Tax Act 1984, s.21(1), (3) and (4)", f"{LEG}/ukpga/1984/51/section/21"),
    "ihta21_2": ("Law", "Inheritance Tax Act 1984, s.21(2)", f"{LEG}/ukpga/1984/51/section/21"),
    "ihta43": ("Law", "Inheritance Tax Act 1984, s.43", f"{LEG}/ukpga/1984/51/section/43"),
    "ihta58": ("Law", "Inheritance Tax Act 1984, s.58", f"{LEG}/ukpga/1984/51/section/58"),
    "ihta64": ("Law", "Inheritance Tax Act 1984, s.64", f"{LEG}/ukpga/1984/51/section/64"),
    "ihta65": ("Law", "Inheritance Tax Act 1984, s.65", f"{LEG}/ukpga/1984/51/section/65"),
    "ihta66": ("Law", "Inheritance Tax Act 1984, s.66", f"{LEG}/ukpga/1984/51/section/66"),
    "ihta67": ("Law", "Inheritance Tax Act 1984, s.67", f"{LEG}/ukpga/1984/51/section/67"),
    "ihta68": ("Law", "Inheritance Tax Act 1984, s.68", f"{LEG}/ukpga/1984/51/section/68"),
    "ihta69": ("Law", "Inheritance Tax Act 1984, s.69", f"{LEG}/ukpga/1984/51/section/69"),
    "ihta160": ("Law", "Inheritance Tax Act 1984, s.160", f"{LEG}/ukpga/1984/51/section/160"),
    "ihta167": ("Law", "Inheritance Tax Act 1984, s.167", f"{LEG}/ukpga/1984/51/section/167"),
    "ihta167_15": ("Law", "Inheritance Tax Act 1984, s.167, particularly s.167(1) and (5)",
                   f"{LEG}/ukpga/1984/51/section/167"),
    "ihtasch1": ("Law", "Inheritance Tax Act 1984, Sch. 1", f"{LEG}/ukpga/1984/51/schedule/1"),
    "mwpa11": ("Law", "Married Women's Property Act 1882, s.11", f"{LEG}/ukpga/Vict/45-46/75/section/11"),
    "cpa70": ("Law", "Civil Partnership Act 2004, s.70", f"{LEG}/ukpga/2004/33/section/70"),
    "cidra1to5": ("Law", "Consumer Insurance (Disclosure and Representations) Act 2012, ss.1 to 5",
                  f"{LEG}/ukpga/2012/6/contents"),
    "cidrasch1": ("Law", "Consumer Insurance (Disclosure and Representations) Act 2012, Sch. 1",
                  f"{LEG}/ukpga/2012/6/schedule/1"),
    "ittoia484": ("Law", "Income Tax (Trading and Other Income) Act 2005, s.484", f"{LEG}/ukpga/2005/5/section/484"),
    "ittoia485": ("Law", "Income Tax (Trading and Other Income) Act 2005, s.485", f"{LEG}/ukpga/2005/5/section/485"),
    "ittoia493": ("Law", "Income Tax (Trading and Other Income) Act 2005, s.493", f"{LEG}/ukpga/2005/5/section/493"),
    "tcga210": ("Law", "Taxation of Chargeable Gains Act 1992, s.210", f"{LEG}/ukpga/1992/12/section/210"),
    "icta266": ("Law", "Income and Corporation Taxes Act 1988, s.266(3)(c)", f"{LEG}/ukpga/1988/1/section/266"),
    "mlr45": ("Law", "Money Laundering Regulations 2017, reg. 45", f"{LEG}/uksi/2017/692/regulation/45"),
    "mlr45ZA": ("Law", "Money Laundering Regulations 2017, reg. 45ZA", f"{LEG}/uksi/2017/692/regulation/45ZA"),
    "mlrsch3A": ("Law", "Money Laundering Regulations 2017, Sch. 3A, paras 4 and 8", f"{LEG}/uksi/2017/692/schedule/3A"),
    # HMRC
    "ihtm14180": ("HMRC", "HMRC Inheritance Tax Manual, IHTM14180 (small gifts)", IHTM + "ihtm14180"),
    "ihtm14235": ("HMRC", "HMRC Inheritance Tax Manual, IHTM14235 (normal expenditure: life policy linked with an annuity)",
                  IHTM + "ihtm14235"),
    "ihtm14241": ("HMRC", "HMRC Inheritance Tax Manual, IHTM14241 (the meaning of normal)", IHTM + "ihtm14241"),
    "ihtm14242": ("HMRC", "HMRC Inheritance Tax Manual, IHTM14242 (a pattern of expenditure)", IHTM + "ihtm14242"),
    "ihtm14244": ("HMRC", "HMRC Inheritance Tax Manual, IHTM14244 (HMRC's account of the case Bennett v IRC [1995])",
                  IHTM + "ihtm14244"),
    "ihtm14250": ("HMRC", "HMRC Inheritance Tax Manual, IHTM14250 (out of income)", IHTM + "ihtm14250"),
    "ihtm14255": ("HMRC", "HMRC Inheritance Tax Manual, IHTM14255 (standard of living)", IHTM + "ihtm14255"),
    "ihtm16030": ("HMRC", "HMRC Inheritance Tax Manual, IHTM16030 (what is a trust?)", IHTM + "ihtm16030"),
    "ihtm20012": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20012 (life policies and Inheritance Tax)", IHTM + "ihtm20012"),
    "ihtm20029": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20029 (form IHT410 enquiries: open market value)",
                  IHTM + "ihtm20029"),
    "ihtm20045": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20045 (premiums paid for someone else's benefit)",
                  IHTM + "ihtm20045"),
    "ihtm20241": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20241 (the section 167 special rule)", IHTM + "ihtm20241"),
    "ihtm20251": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20251 (a policy for someone else from the start)",
                  IHTM + "ihtm20251"),
    "ihtm20374": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20374 (life policy linked with an annuity: the statutory position)", IHTM + "ihtm20374"),
    "ihtm20376": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20376 (annuity and policy issued by different companies)", IHTM + "ihtm20376"),
    "ihtm42081": ("HMRC", "HMRC Inheritance Tax Manual, IHTM42081 (ten-year anniversary: introduction)", IHTM + "ihtm42081"),
    "iptm3515": ("HMRC", "HMRC Insurance Policyholder Taxation Manual, IPTM3515 (the value of a policy on death)",
                 "https://www.gov.uk/hmrc-internal-manuals/insurance-policyholder-taxation-manual/iptm3515"),
    "trsm23010": ("HMRC", "HMRC Trust Registration Service Manual, TRSM23010 (excluded express trusts: introduction)",
                  "https://www.gov.uk/hmrc-internal-manuals/trust-registration-service-manual/trsm23010"),
    "trsm23030": ("HMRC", "HMRC Trust Registration Service Manual, TRSM23030 (excluded express trusts: insurance policies)",
                  "https://www.gov.uk/hmrc-internal-manuals/trust-registration-service-manual/trsm23030"),
    "iht410": ("HMRC", "GOV.UK: form IHT410, life assurance and annuities",
               "https://www.gov.uk/government/publications/inheritance-tax-life-assurance-and-annuities-iht410"),
    "govtrusts": ("HMRC", "GOV.UK: Trusts and Inheritance Tax", "https://www.gov.uk/guidance/trusts-and-inheritance-tax"),
    "govtrusts2": ("HMRC", "GOV.UK: Trusts and taxes, Trusts and Inheritance Tax",
                   "https://www.gov.uk/trusts-taxes/trusts-and-inheritance-tax"),
    # Provider evidence (held on file, not published)
    "q_wol_aug": ("Provider evidence", "Indicative standard-rate whole of life comparison, 10 August 2026, "
                  "non-underwritten and nil commission, held on file (the calculations use the stated monthly "
                  "premium)", None),
    # Published sources
    "mh_life": ("Published source", "MoneyHelper: What is life insurance?",
                "https://www.moneyhelper.org.uk/en/everyday-money/insurance/what-is-life-insurance"),
    "mh_trust": ("Published source", "MoneyHelper: How to get your finances in order before you die",
                 "https://www.moneyhelper.org.uk/en/family-and-care/death-and-bereavement/"
                 "putting-your-financial-affairs-in-order-if-you-get-ill-or-die-making-a-will-and-more"),
    "lawcom_ii_7": ("Published source", LAWCOM_II_NAME + ", paras 11.72 to 11.75 (Reed v Royal Exchange "
                    "Assurance (1795) and Griffiths v Fleming [1909], cited at para 11.72)", LAWCOM_II),
    "lawcom_ii_8": ("Published source", LAWCOM_II_NAME + ", paras 11.73 to 11.76, citing Halford v Kymer (1830)",
                    LAWCOM_II),
    "lawcom_ii_9": ("Published source", LAWCOM_II_NAME + ", para 11.36, citing Dalby v India and London Life "
                    "Assurance Company (1854)", LAWCOM_II),
    "lawcom_proj": ("Published source", "Law Commission: Insurable interest project page",
                    "https://lawcom.gov.uk/project/insurance-contract-law-insurable-interest/"),
    "fca_ppc": ("Published source", "FCA Handbook Glossary: pure protection contract",
                "https://www.handbook.fca.org.uk/handbook/glossary/G935.html"),
    "fca_perg": ("Published source", "FCA Perimeter Guidance, PERG 2 Annex 2 (regulated activities and contracts of "
                 "insurance)", "https://www.handbook.fca.org.uk/handbook/PERG/2/Annex2.html"),
    "mh_o50": ("Published source", "MoneyHelper: Life insurance for over 50s",
               "https://www.moneyhelper.org.uk/en/family-and-care/death-and-bereavement/"
               "over-50s-life-insurance-is-it-worth-it"),
    "fscs_ins": ("Published source", "Financial Services Compensation Scheme: Insurance",
                 "https://www.fscs.org.uk/what-we-cover/insurance/"),
    "fca_dearceo22": ("Published source", "FCA: Dear CEO letter to life insurers, 14 December 2022",
                      "https://www.fca.org.uk/publication/correspondence/"
                      "dear-ceo-letter-expectations-life-insurers-cost-of-living.pdf"),
    "fca_pri23": ("Published source", "FCA: Insurance market priorities 2023 to 2025, 20 September 2023",
                  "https://www.fca.org.uk/publication/correspondence/life-insurance-market-priorities-2023.pdf"),
    "hansard1984": ("Published source", "Hansard, House of Commons, 13 March 1984: Budget statement, savings and "
                    "investment", "https://api.parliament.uk/historic-hansard/commons/1984/mar/13/savings-and-investment"),
    "ch_abbey": ("Published source", "Companies House: Abbey Life Assurance Company Limited (00710383)",
                 "https://find-and-update.company-information.service.gov.uk/company/00710383"),
    "ch_ad": ("Published source", "Companies House: Allied Dunbar Assurance plc (00865292)",
              "https://find-and-update.company-information.service.gov.uk/company/00865292"),
    "vdh2023": ("Published source", "Arjen van der Heide, Dealing in Uncertainty (Bristol University Press, 2023), "
                "chapter 3", "https://www.cambridge.org/core/books/dealing-in-uncertainty/"
                "shifting-boundaries-between-insurance-and-finance/358F5532AC6BB53FD7995A951D891746"),
    # Steve
    # Added 5 December 2026 so the source rebuilds the live whole of life guide (question 10, 8 October 2026).
    "steve_protect_article": ("Steve's analysis", "Protect Your Pension From Inheritance Tax After April 2027 (LinkedIn article, 7 October 2026)",
                              "https://www.linkedin.com/pulse/protect-your-pension-from-inheritance-tax-after-april-steve-hunt-y1tce/"),
    "steve_cert": ("Steve's analysis", "There are two certainties in life (LinkedIn article)",
                   ARTICLES["certainties"][1]),
    "steve_cert_exp": ("Steve's experience", "There are two certainties in life (LinkedIn article)",
                       ARTICLES["certainties"][1]),
    "steve_86": ("Steve's analysis", "86 days, 10 hours, 5 minutes and 42 seconds (LinkedIn article)",
                 ARTICLES["days86"][1]),
    "steve_86_exp": ("Steve's experience", "86 days, 10 hours, 5 minutes and 42 seconds (LinkedIn article)",
                     ARTICLES["days86"][1]),
})

if INCLUDE_EVIDENCE:
    SOURCES["q_nominees"] = ("Provider evidence",
                             "Quotations from Just (11 August 2026) and Canada Life (10 August 2026): evidence extract",
                             EVIDENCE_URL)

# ---------------------------------------------------------------------------
# Video data
# ---------------------------------------------------------------------------

# R02 (Clara, 3 October 2026): the exclusions and their condition, used word for word wherever the
# pensions page summarises them.
EXCLUSIONS_TEXT = (
    "The excluded categories are dependants' scheme pensions; trivial commutation lump sum death benefits "
    "replacing those pensions; dependants' or nominees' annuities bought together with the member's own "
    "lifetime annuity; and qualifying death in service benefits. The benefit must be payable only in one or "
    "more of those excluded forms. Having a choice of a non-excluded benefit can prevent the exclusion, even "
    "if an excluded form is chosen after death. Annuity guarantee payments and value protection need their "
    "own inheritance tax assessment."
)
EXCLUSIONS_SOURCES = ["ihta150A", "tn331", "tn332", "tn333", "tn334", "tn2_dsp"]

# R05 (Clara, 3 October 2026): the pension asset figure, carrying C05's distinction to the video page.
TRILLION_TEXT = (
    "The Pensions Policy Institute's DC Future Book 2025 reports UK defined contribution pension assets of "
    "£1.2 trillion in 2024. This shows the scale of the pension category affected, not the precise value "
    "newly taxable from April 2027 or the amount of tax to be collected. Being within the rules does not "
    "mean every pound is taxed."
)

VIDEOS = [
    {
        "slug": "pensions-and-inheritance-tax-from-april-2027",
        "id": "z5OJGXxvEF4",
        "number": 1,
        "title": "How will your pension be taxed when you die after April 2027?",
        "short_title": "Pensions and inheritance tax from April 2027",
        "seo_title": "How will your pension be taxed when you die after April 2027?",
        "seo_description": "From 6 April 2027 unused pensions come into inheritance tax. What changes, what is excluded, and how, in a severe case, £500,000 could cost £516,000.",
        "meta_description": (
            "From 6 April 2027, most unused pension funds and pension death benefits count as part of "
            "the estate for UK inheritance tax. What changes, which pensions are excluded, and how a £500,000 "
            "pension could cost a family £516,000 in tax. Video, key facts and full transcript "
            "by Steve Hunt ACII TEP."
        ),
        "published": "2026-09-29",
        "modified": "2026-10-03",
        "modified_without_guide": "2026-10-03",
        "as_at": "3 October 2026",
        "guide": ("pensions-and-inheritance-tax-from-april-2027/guide",
                  "Pensions and inheritance tax from April 2027: every question answered"),
        "published_iso": "2026-09-29T16:38:32+01:00",
        "seconds": 647,
        "duration_iso": "PT10M47S",
        "duration_text": "10 min 47 sec",
        "short_answer": [
            "From 6 April 2027, most unused pension funds and pension death benefits count as part of "
            "your estate for inheritance tax, and can be taxed at 40% on death. Pensions left to a "
            "spouse or civil partner are usually exempt, subject to the conditions of the spouse "
            "exemption. Unmarried partners are not covered.",
            EXCLUSIONS_TEXT,
            "If your estate with the pension is under the nil rate bands, there is no inheritance tax at "
            "all. In a severe case, with a large estate and a beneficiary who is a higher earner, a "
            "£500,000 pension could cost a family £516,000 in inheritance tax and income tax combined. "
            "The result depends on the stated assumptions and is not a typical pension tax rate.",
        ],
        "short_sources": ["ihta150A", "fa2026s71", "ihta18", "tn331", "tn332", "tn333", "tn334", "tn2_dsp",
                          "steve_example"],
        "chapters": [
            (0, "How will your pension be taxed after April 2027?"),
            (35, "What changes on 6 April 2027"),
            (67, "Worked example: £516,000 of tax on a £500,000 pension"),
            (138, "One word: \"notional\""),
            (207, "Which pensions are excluded"),
            (249, "How the £516,000 adds up"),
            (493, "No business or farm reliefs, and a six-month deadline"),
            (537, "The answer in three lines"),
            (611, "What's next, and Roy Jenkins"),
        ],
        "key_facts": [
            ("From 6 April 2027, most unused pension funds and pension death benefits count as part of the "
             "estate for inheritance tax: Inheritance Tax Act 1984, s.150A, inserted by Finance Act 2026, "
             "s.66, for deaths on or after 6 April 2027 (Finance Act 2026, s.71).",
             ["ihta150A", "fa2026s66", "fa2026s71", "tn"]),
            ("Pensions left to a spouse or civil partner are usually exempt, subject to the conditions in "
             "section 18 of the Inheritance Tax Act 1984. Unmarried partners are not covered.",
             ["ihta18", "tn34"]),
            (EXCLUSIONS_TEXT,
             EXCLUSIONS_SOURCES),
            ("The residence nil rate band reduces by £1 for every £2 that an estate is over £2 million "
             "(Inheritance Tax Act 1984, s.8D).",
             ["ihta8D", "rnrb"]),
            ("If death is at 75 or over, the person who inherits the pension also pays income tax on what "
             "they draw.",
             ["inherit"]),
            ("Business property relief, agricultural property relief and the ten-year instalment option do "
             "not apply to pension funds. The tax is due by the end of the sixth month after the month of "
             "death, with interest after that (Inheritance Tax Act 1984, ss.226 and 233).",
             ["ihta226", "ihta233", "tn1123", "tn1124", "payiht"]),
            (TRILLION_TEXT,
             ["ppi2025", "pa1trn"]),
            ("This is a severe, assumption-dependent illustration, not a typical pension tax rate. Other families "
             "may pay less or no tax.",
             ["steve_example"]),
        ],
        "assumptions": (
            "Assumptions in the worked example: Mr Miggins died under 75 and before 6 April 2027, leaving his "
            "pension to Mrs Miggins; she dies in 2029, aged over 75; her estate without the pension is "
            "£2 million; his unused nil rate band and residence nil rate band are both transferred in full and "
            "claimed; a home worth at least £350,000 passes to direct descendants; there are no other gifts, "
            "reliefs or deductions; the inheritance tax on the pension is paid straight from the pension, which "
            "is an option, not a rule; Amy earns £100,000 a year and draws £24,000 a year from the pension for "
            "15 years; 2026/27 rates and allowances, frozen; no fund growth; English income tax rates. This is "
            "a constant-rules illustration, not a forecast of future tax rates. Mr and Mrs Miggins are "
            "fictitious. The arithmetic is not."
        ),
        "faq": [
            ("What changes to pensions and inheritance tax on 6 April 2027?",
             "From 6 April 2027, unused pension money from personal pensions, SIPPs and money purchase "
             "company pension schemes becomes part of your estate for inheritance tax, and can be taxed at "
             "40% on your death. The change is made by section 150A of the Inheritance Tax Act 1984, "
             "inserted by section 66 of the Finance Act 2026, and it applies to deaths on or after 6 April "
             "2027. Spouse and civil partner exemptions still apply. Common law partners are not covered.",
             ["ihta150A", "fa2026s66", "fa2026s71", "ihta18", "tn"]),
            ("Which pensions are excluded from inheritance tax from April 2027?",
             EXCLUSIONS_TEXT,
             EXCLUSIONS_SOURCES),
            ("Can the combined family tax cost of a £500,000 pension be more than the pension itself?",
             "In a severe case, yes. In the worked example, Mrs Miggins inherited a £500,000 pension from "
             "her husband, who died before 75, so it could all have been paid out tax free. Because her own "
             "estate was already £2 million, adding the pension increased the inheritance tax on her estate "
             "by £300,000, an effective 60%. Because she died over 75, her daughter Amy then paid income tax "
             "on what she drew, also at an effective 60% because of the personal allowance taper, adding "
             "£216,000 over 15 years. Total extra tax across the family: £516,000, which is £16,000 more "
             "than the pension was worth. The £516,000 is not all taken out of the pension: the pension pays "
             "£140,000 of the inheritance tax, the rest of the estate pays the other £160,000 of the increase, "
             "and the £216,000 is income tax on Amy's withdrawals. The result depends on the assumptions "
             "listed with the example.",
             ["ihta150A", "ihta8D", "ihta265", "ita35", "itrates", "inherit", "steve_example"]),
            ("Why is the pension taxed at 60% in the example rather than 40%?",
             "The residence nil rate band is reduced by £1 for every £2 that an estate is over £2 million "
             "(Inheritance Tax Act 1984, s.8D). Adding a £500,000 pension to a £2 million estate takes away "
             "£250,000 of the residence nil rate band, which costs another £100,000 at 40%, on top of the "
             "£200,000 charged on the pension itself. That is an additional £300,000 of tax on the £500,000 "
             "pension, an effective rate of 60%. It assumes the full residence nil rate band of £350,000, "
             "including the band transferred from Mr Miggins, would otherwise have been available.",
             ["ihta8D", "rnrb", "steve_example"]),
            ("Does the pension fund pay the inheritance tax it causes?",
             "Not in the example. The tax on an estate is shared out in proportion to the value of each part "
             "(Inheritance Tax Act 1984, s.265), so the pension bears its proportionate share of the whole "
             "estate's bill, not the extra tax it triggers. In the example the pension is one fifth of a "
             "£2.5 million estate. The total tax is £700,000, so the pension's share is £140,000, leaving "
             "£360,000 in the pension, which Amy then draws as taxable income. Paying that share straight "
             "from the pension, under the Pensions Direct Payment Scheme, is an option that the example "
             "assumes is used, not a rule. The personal representatives are responsible for reporting and "
             "paying the tax, and a beneficiary who receives pension property becomes jointly liable for the "
             "tax on it.",
             ["ihta265", "tn22", "tn7", "steve_example"]),
            ("Can business property relief, agricultural property relief or the ten-year instalment option apply to pension funds?",
             "No. HMRC's technical note says that you are not treated as owning the pension's assets, and "
             "uses that sentence to refuse business property relief, agricultural property relief, loss on "
             "sale relief and the ten-year instalment option. The tax on the pension must be settled by the "
             "end of the sixth month after the month of death, with interest running after that.",
             ["tn1123", "tn1124", "tn1121", "ihta226", "ihta233", "payiht"]),
            ("How will your pension be taxed when you die after April 2027?",
             "Your pension fund will form part of your estate on death, unless it goes to a spouse or civil "
             "partner or is one of the excluded types. If your estate with the pension is under the nil rate "
             "bands, £325,000 plus up to £175,000 for a home passing to direct descendants, each, so up to "
             "£1 million for a married couple, it pays no inheritance tax at all. Above that, the rate is 40%, "
             "rising to an effective 60% where the residence nil rate band tapers away, plus income tax for "
             "the person who inherits if you die at 75 or over.",
             ["ihta150A", "ihta8D", "ihta8A", "ihtgov", "inherit"]),
        ],
        "articles": [
            ("husband", "The worked example, Mrs Miggins and her daughter Amy."),
            ("oneword", "The word \"notional\", and the one clause that takes a pension back out of the net."),
        ],
        "related": [("Next video", "nominees-annuity",
                     "Nominees' annuity: what is it, how does it work, and what's the catch?")],
        "legislation": "Inheritance Tax Act 1984, s.8D, s.18, s.150A(1) and (6), s.226 and s.265; s.150A was "
                       "inserted by Finance Act 2026, s.66, for deaths on or after 6 April 2027 (s.71). Income Tax "
                       "Act 2007, s.35.",
        "notes": [
            {"phrase": "an estimated £1 trillion",
             "kind": "Source note",
             "text": "The £1 trillion is an estimate of the defined contribution pension money that comes within "
                     "the scope of inheritance tax. Pensions Age reported on 23 October 2025 that UK defined "
                     "contribution pension assets had reached £1.2 trillion (Pensions Policy Institute, DC Future "
                     "Book). Coming within scope does not mean it will all be taxed.",
             "sources": ["pa1trn"]},
            {"phrase": "an estimated £1 trillion",
             "kind": "Source clarification",
             "id": "pension-assets-note",
             "date": FIX_DATE,
             "text": TRILLION_TEXT + " The guide answers this in full: [How much pension money comes within "
                     "inheritance tax?](/pensions-and-inheritance-tax-from-april-2027/guide/"
                     "#how-much-pension-money-comes-within-inheritance-tax)",
             "sources": ["ppi2025", "pa1trn"]},
            {"phrase": "dependants' pensions from a defined benefit scheme",
             "kind": "Clarification",
             "text": "The exclusion covers dependants' scheme pensions from any type of pension arrangement, not "
                     "only defined benefit schemes. A widow's pension from a final salary scheme is the common "
                     "example.",
             "sources": ["ihta150A", "tn331"]},
            {"phrase": "dependants' pensions from a defined benefit scheme",
             "kind": "Clarification",
             "date": FIX_DATE,
             "text": EXCLUSIONS_TEXT,
             "sources": EXCLUSIONS_SOURCES},
            {"phrase": "The pension does not pay the tax that it's responsible for.",
             "kind": "Clarification",
             "text": "In the example the pension's share of the tax is paid straight from the pension, under the "
                     "Pensions Direct Payment Scheme. That is an option, not a rule. The personal representatives "
                     "are responsible for reporting and paying the tax, and a beneficiary who receives pension "
                     "property becomes jointly liable for the tax on it.",
             "sources": ["ihta265", "tn22", "tn7"]},
            {"phrase": "joint life annuities, including nominees' annuities.",
             "kind": "Clarification",
             "date": FIX_DATE,
             "text": "The exclusions and their conditions are set out in the updated [key facts](#key-facts) "
                     "and the [note at 3:27](#t207). The pension-asset figure is explained in the "
                     "[source clarification at 0:00](#pension-assets-note).",
             "sources": []},
        ],
        "transcript_file": "v1_transcript.tsv",
        "keywords": ["pension inheritance tax 2027", "pensions and inheritance tax", "inheritance tax on pensions",
                     "unused pension funds", "residence nil rate band taper", "notional estate", "Finance Act 2026",
                     "Inheritance Tax Act 1984 section 150A"],
    },
    {
        "slug": "nominees-annuity",
        "id": "YkoXcpnujEA",
        "number": 2,
        "title": "Nominees' annuity: what is it, how does it work, and what's the catch?",
        "short_title": "The nominees' annuity",
        "seo_title": "What is a nominees' annuity, and what's the catch?",
        "seo_description": "A joint life annuity for a child or grandchild, bought with your own annuity and outside inheritance tax from April 2027. Real quotes, and the catches.",
        "meta_description": (
            "A nominees' annuity pays an income to someone the pension member nominates, such as an adult "
            "child, after the member dies. How the version bought in the member's lifetime works, with two "
            "real quotations, and the catches, including whether buying one is a gift. Video, key facts and "
            "full transcript by Steve Hunt ACII TEP."
        ),
        "published": "2026-09-29",
        "modified": "2026-10-03",
        "guide": ("nominees-annuity/guide", "The nominees' annuity: every question answered"),
        "published_iso": "2026-09-29T18:27:44+01:00",
        "seconds": 919,
        "duration_iso": "PT15M19S",
        "duration_text": "15 min 19 sec",
        "short_answer": [
            "A nominees' annuity is an annuity paid to a nominee of a pension member: someone the member "
            "nominates, such as an adult child or grandchild, who is not a dependant under the pension tax "
            "rules. This page is about the version bought in the member's lifetime, together with the "
            "member's own lifetime annuity, either as one joint life annuity or as a related separate "
            "contract. When the member dies, the income carries on to the nominee for the rest of their "
            "life. Nominees' annuities can also be bought after the member's death, but that is a different "
            "route, and not the one excluded from inheritance tax.",
            "Bought in the member's lifetime with the member's own annuity, it is excluded from the member's "
            "estate for inheritance tax from 6 April 2027. On a real quotation from August 2026, a £500,000 "
            "pension fund was offered a joint life annuity of £29,153.64 a year for a father of 75, with 100% "
            "continuation to his daughter of 45.",
            "The catches: this route can only be set up by the member, while alive; the quotations illustrated "
            "have no guarantee period and no value protection; the two insurers who quoted in August 2026 wanted the "
            "nominee to be aged 40 or over; the nominee's income is taxable when the member dies at 75 or over; "
            "and whether the purchase counts as a lifetime gift for inheritance tax is not settled.",
        ],
        "short_sources": ["fa2004p27AA", "fa2004p27A", "ihta150A", "itepa646B", "tn333", "ptm072200", "q_nominees",
                          "q_age40"],
        "chapters": [
            (0, "Today's question"),
            (24, "What is a nominees' annuity?"),
            (90, "The legal definition"),
            (165, "Why is it in the 2004 Act?"),
            (216, "How it works: two real quotations"),
            (366, "What's the catch?"),
            (440, "Is buying one a gift?"),
            (483, "Bill's example: how a PET could arise"),
            (622, "The hedge"),
            (711, "When both lives end early"),
            (772, "The answer in brief"),
            (879, "Next video, and Roy Jenkins"),
        ],
        "key_facts": [
            ("Legal definition: Finance Act 2004, Schedule 28, paragraph 27AA(1), inserted by the Finance Act "
             "2015, Schedule 4, paragraph 3(2). A nominee must not be a dependant under the pension tax rules: "
             "paragraph 27A, inserted by the Taxation of Pensions Act 2014, Schedule 2, paragraph 3.",
             ["fa2004p27AA", "fa2015", "fa2004p27A", "tpa2014"]),
            ("Bought together with the member's own lifetime annuity means related to it: one joint life "
             "contract, or a separate contract with the same or another insurer bought within 7 days before or "
             "after the member's annuity (paragraph 27AA(2); HMRC PTM072200).",
             ["fa2004p27AA", "ptm072200"]),
            ("From 6 April 2027, a nominees' annuity bought together with the member's own lifetime annuity is "
             "excluded from the estate for inheritance tax: Inheritance Tax Act 1984, s.150A(6)(c), inserted "
             "by Finance Act 2026, for deaths on or after 6 April 2027. Nominees' annuities bought after the "
             "member's death are also allowed, but that is not the route that qualifies for this exclusion.",
             ["ihta150A", "fa2026s66", "fa2026s71", "tn333"]),
            ("Remaining guarantee payments and value protection death benefits come within inheritance tax "
             "from 6 April 2027. The example in the video leaves both out.",
             ["ihta150A"]),
            ("The quotations: Just, 11 August 2026, 5.83%, £29,153.64 a year. Canada Life, 10 August 2026, "
             "5.79%, £28,925.76 a year. Both on £500,000, parent 75, nominee 45, level, no guarantee, no value "
             "protection, monthly in arrears, 100% continuation, standard rates, no adviser charge. Naming the "
             "insurers records where the quotations came from. It is not a recommendation.",
             ["q_nominees"]),
            ("Age 40 or over, including age 40, is a provider condition (Just and Canada Life, August 2026), "
             "not a legal minimum. The other insurers asked in August 2026 said no at that time, though some "
             "were reviewing. The market may have changed since.",
             ["q_age40", "fa2004p27AA"]),
            ("Whether buying one is a gift for inheritance tax is not settled. That it may be is Steve's "
             "analysis, not HMRC's published position. The £50,000 in Bill's example is an assumed value for "
             "illustration: halving the income does not by itself set the tax value. The £20,000 assumes death "
             "within 3 years and no nil rate band or exemptions available. Taper relief reduces the tax after "
             "3 years.",
             ["ihta3A", "ihta7", "tn1125", "steve_pet"]),
            ("Whole of life cover continues beyond 7 years, and term cover protects only for its term. Premiums "
             "must be maintained and claim conditions met, and total premiums can exceed the payout.",
             []),
            ("In this example the annuity income is taxable, because Mr Miggins is 75 or over when he dies. If "
             "the member dies under 75, a nominees' annuity bought together with the member's own annuity is "
             "paid free of income tax (Income Tax (Earnings and Pensions) Act 2003, s.646B(3)). Salary sacrifice "
             "means Amy gives up salary in return for employer pension contributions; the annuity itself stays "
             "taxable, and any saving depends on her circumstances and pension limits. From 6 April 2029, the "
             "National Insurance exemption is limited to £2,000 a year of pension salary sacrifice.",
             ["itepa646B", "ptm072210", "nics2026"]),
            ("A level income loses buying power with inflation, and the purchase normally cannot be reversed "
             "after the cancellation period.",
             []),
        ],
        "assumptions": (
            "Mr Miggins, his brother Bill, and Amy are fictitious. The quotations are real, obtained in "
            "August 2026 for a LinkedIn article. Their guarantees have expired; they are not current offers. "
            "The original quotations and the insurers' answers are held on file. No client information is used."
        ),
        "faq": [
            ("What is a nominees' annuity?",
             "A nominees' annuity is an annuity paid to a nominee of a pension member: an individual nominated "
             "by the member, or by the scheme administrator, who is not a dependant under the pension tax rules, "
             "often an adult child or grandchild. The version on this page is bought in the member's lifetime "
             "together with the member's own lifetime annuity, so that when the member dies the income carries "
             "on to the nominee for the rest of their life. Nominees' annuities can also be bought after the "
             "member's death, but that is a different route, and not the one excluded from inheritance tax. The "
             "nominees' annuity came in with George Osborne's 2015 pension freedoms and has been possible since "
             "6 April 2015, but insurers have only recently started to write the lifetime version.",
             ["fa2004p27AA", "fa2004p27A", "fa2015", "ihta150A", "q_age40"]),
            ("What is the legal definition of a nominees' annuity?",
             "Finance Act 2004, Schedule 28, paragraph 27AA(1), inserted by the Finance Act 2015. An annuity "
             "payable to a nominee is a nominees' annuity if either it is purchased together with a lifetime "
             "annuity payable to the member, and the member becomes entitled to that lifetime annuity on or "
             "after 6 April 2015; or it is purchased after the member's death, the member dies on or after "
             "3 December 2014, and the nominee becomes entitled to the annuity on or after 6 April 2015. Under "
             "paragraph 27AA(2), it is purchased together with the member's lifetime annuity if it is related "
             "to it. Only the first route, bought together with the member's own annuity, is excluded from "
             "inheritance tax under section 150A(6)(c) of the Inheritance Tax Act 1984. A nominee is defined in "
             "paragraph 27A, inserted by the Taxation of Pensions Act 2014, and must not be a dependant.",
             ["fa2004p27AA", "fa2015", "fa2004p27A", "tpa2014", "ihta150A"]),
            ("Why is the nominees' annuity in the Finance Act 2004 if it came from the 2015 pension freedoms?",
             "Because the Finance Act 2015 inserted the new wording into the Finance Act 2004, which is the "
             "Act that holds the pension tax rules. So it appears in the 2004 Act, but it did not exist until "
             "the 2015 Act put it there. The definition of a nominee, in paragraph 27A, had been inserted a few "
             "months earlier by the Taxation of Pensions Act 2014.",
             ["fa2015", "tpa2014", "fa2004p27AA"]),
            ("How does a nominees' annuity work in practice?",
             "Take a father of 75 with a £500,000 pension fund and a daughter of 45. On real quotations from "
             "August 2026, Just offered £29,153.64 a year (£2,429.47 a month) at 5.83%, and Canada Life "
             "£28,925.76 a year at 5.79%. Both were level, with no guarantee period, no value protection, "
             "paid monthly in arrears, with 100% continuation to the daughter for the rest of her life. When "
             "the father dies, the same monthly income carries on to her. Bought together with his own "
             "annuity, it is excluded from his estate for inheritance tax from 6 April 2027. These are dated "
             "examples, not recommendations or current offers. A fresh quotation could give a different rate.",
             ["q_nominees", "ihta150A", "tn333"]),
            ("What is the catch with a nominees' annuity?",
             "The version excluded from inheritance tax can only be set up by the pension member, while alive, "
             "because it must be purchased together with a lifetime annuity payable to the member. So the "
             "opportunity to arrange this lifetime-purchased related annuity ends when the member dies. A widow "
             "who inherits her husband's pension cannot use that inherited pension to buy one, although she can "
             "use her own pension. The quotations illustrated have no guarantee period or value protection. "
             "Having neither is not a condition of the survivor-annuity exclusion; any such additional benefits "
             "need their own inheritance tax assessment. The insurers who quoted in August 2026 wanted the "
             "nominee to be aged 40 or over, which is a provider condition rather than a legal one. If the "
             "member dies at 75 or over, the nominee pays income tax on the income. And whether buying one is a "
             "lifetime gift for inheritance tax has not been settled.",
             ["fa2004p27AA", "ihta150A", "tn333", "itepa646B", "q_age40"]),
            ("Is buying a nominees' annuity a gift for inheritance tax?",
             "Nobody has settled it. What follows is Steve's analysis, not HMRC's published position. The "
             "argument: if a £100,000 pot would buy a single life annuity of £10,000 a year, and the member "
             "takes £5,000 a year instead so that 100% continues to his son, he has given up half his pension "
             "income. Applying the same proportion to the pot is one way to illustrate a value, £50,000; it is "
             "not the statutory valuation method, and the real figure would depend on the facts. If the "
             "purchase met the conditions for a potentially exempt transfer: nothing to pay if he lives seven "
             "years, and if "
             "he dies within seven years, up to £20,000 of tax at 40% on that illustrative figure in the worst "
             "case, with no nil rate band or exemptions available. Steve's reading of the law as written: buy "
             "one before 6 April 2027 and it may be a gift; buy one after 6 April 2027 out of a pension trust "
             "and it may not be a gift at all. Read alongside it HMRC's technical note, which says in its "
             "section on lifetime transfers that the pension changes 'do not alter the existing position for "
             "lifetime transfers'. The full argument is in his article Osborne's Get Out of Jail Card Under "
             "Attack.",
             ["ihta3A", "ihta7", "tn1125", "steve_pet"]),
            ("How can the seven-year gift risk be covered?",
             "One way is life assurance on the member's life, written in trust. A whole of life plan pays out "
             "whenever death happens, so it would pay if the gift failed through death within seven years; "
             "seven-year term cover would protect only that period. There is one more risk, both lives ending "
             "early. If the nominee were to die soon after the member, the continuation ends with them, so the "
             "nominee could take out a term policy on their own life, in trust, which protects only for its "
             "term, for example ten years. Premiums must be kept up and claim conditions met, and total "
             "premiums can exceed the payout. Whether any of this is worth doing depends on the person's "
             "circumstances.",
             []),
            ("Is the income from a nominees' annuity taxable?",
             "It depends on the member's age at death and the applicable conditions. In this example, Mr "
             "Miggins is already 75, so Amy's annuity income is taxable. Where the member dies under 75, a "
             "qualifying related nominees' annuity can instead be paid free of income tax. A nominee who pays "
             "tax on the income and is employed may be able to get some or all of that tax back by paying more "
             "into their own pension through salary sacrifice, but the annuity itself stays taxable, and any "
             "saving depends on their circumstances and pension limits. From 6 April 2029, the National "
             "Insurance exemption is limited to £2,000 a year of pension salary sacrifice.",
             ["itepa646B", "ptm072210", "nics2026"]),
        ],
        "articles": [
            ("oneword", "The Mr Miggins and Amy nominees' annuity figures."),
            ("jail", "Is buying one a gift? The full detail."),
            ("killed", "Background: where the nominees' annuity came from."),
        ],
        "related": [("Previous video", "pensions-and-inheritance-tax-from-april-2027",
                     "How will your pension be taxed when you die after April 2027?"),
                    ("Next video", "whole-of-life-assurance",
                     "Whole of life assurance: what is it, why does a whole generation distrust it, and what has changed?")],
        "legislation": "Finance Act 2004, Schedule 28, paragraph 27A (inserted by the Taxation of Pensions Act 2014, "
                       "Schedule 2, paragraph 3) and paragraph 27AA (inserted by the Finance Act 2015, Schedule 4, "
                       "paragraph 3(2)); Income Tax (Earnings and Pensions) Act 2003, s.646B(3); Inheritance Tax Act "
                       "1984, s.3A, s.7(4) and s.150A(6)(c), the last inserted by Finance Act 2026, s.66.",
        "notes": [
            {"phrase": "A nominees' annuity is a joint life annuity",
             "kind": "Clarification",
             "text": "This describes the version bought in the member's lifetime with the member's own annuity, "
                     "which is the one this video is about. In law a nominees' annuity is an annuity paid to a "
                     "nominee who is not a dependant of the member, and it can also be bought after the member's "
                     "death, but that route is not excluded from inheritance tax.",
             "sources": ["fa2004p27AA", "fa2004p27A", "ihta150A"]},
            {"phrase": "currently needs to be over the age of 40.",
             "kind": "Correction",
             "text": "The insurers' rule is age 40 or over. As the video goes on to say, they would not accept a "
                     "nominee under 40. This was a provider condition in August 2026, not the law.",
             "sources": ["q_age40"]},
            {"phrase": "The rest of the market is, at the time of writing,",
             "kind": "Note",
             "text": "At the time of writing means August 2026, when the insurers were asked. The market may have "
                     "changed since.",
             "sources": ["q_age40"]},
            {"phrase": "as one joint life annuity.",
             "kind": "Clarification",
             "text": "It can be one joint life contract, or a separate contract with the same or another insurer "
                     "bought within 7 days before or after the member's own annuity. Either way it counts as "
                     "related, which is what purchased together means in the law.",
             "sources": ["fa2004p27AA", "ptm072200"]},
            {"phrase": "The nominees' annuity option dies with the member.",
             "kind": "Clarification",
             "text": "This means the opportunity to arrange this lifetime-purchased, related nominees' annuity, the "
                     "route that is excluded from inheritance tax, ends when the member dies. Nominees' annuities "
                     "can also be bought after the member's death, but that route is not excluded. The widow in the "
                     "example cannot use her inherited pension to buy one, but she can use her own pension.",
             "sources": ["fa2004p27AA", "ihta150A"]},
            {"phrase": "The income to Amy is taxable, yes,",
             "kind": "Clarification",
             "text": "Taxable in this example because Mr Miggins is 75. If the member dies under 75, a nominees' "
                     "annuity bought together with the member's own annuity is paid free of income tax.",
             "sources": ["itepa646B", "ptm072210"]},
        ],
        "transcript_file": "v2_transcript.tsv",
        "keywords": ["nominees' annuity", "nominee annuity", "joint life annuity", "pension inheritance tax 2027",
                     "potentially exempt transfer", "whole of life assurance", "Finance Act 2004 Schedule 28",
                     "paragraph 27AA"],
    },
    {
        "slug": "whole-of-life-assurance",
        "id": "gA2AwqiSg2I",
        "number": 3,
        "title": "Whole of life assurance: what is it, why does a whole generation distrust it, and what has changed?",
        "short_title": "Whole of life assurance",
        "seo_title": "Whole of life assurance: what is it, and what has changed?",
        "seo_description": "Whole of life assurance pays out whenever death occurs, if the premiums are paid. Why a generation distrusts it, and what has changed since the 1980s.",
        "meta_description": (
            "Whole of life assurance pays a fixed sum when you die, whenever that is, provided the premiums are "
            "paid. What it is, why the unit-linked plans of the 1980s made a generation distrust it, and what "
            "has changed: guaranteed premiums, and a real quotation showing how it can be used for "
            "generational wealth transfer. Video, key facts and full transcript by Steve Hunt ACII TEP."
        ),
        "published": "2026-10-01",
        "modified": WOL_GUIDE_RELEASE,
        "modified_without_guide": "2026-10-03",
        "guide": (WOL_GUIDE_SLUG, "Whole of life assurance: every question answered"),
        "published_iso": "2026-10-01T07:06:59+01:00",
        "seconds": 783,
        "duration_iso": "PT13M3S",
        "duration_text": "13 min 3 sec",
        "short_answer": [
            "Whole of life assurance puts a monetary value on a person's life, the sum assured, and pays it out "
            "when that person dies, whenever that is, provided the premiums are paid. Under the Life Assurance "
            "Act 1774 you can only insure a life in which you have an insurable interest. An individual has an "
            "unlimited insurable interest in their own life and in the life of their spouse or civil partner.",
            "In Steve's experience, a generation distrusts it because of the unit-linked whole of life plans of "
            "the 1980s, sold by the hundreds of thousands by companies like Abbey Life and Allied Dunbar: "
            "reviewable premiums, cover that could be cut, policies that lapsed with nothing to show for years "
            "of premiums, and payouts that sometimes fell short of the premiums paid in.",
            "What has changed: a conventional whole of life policy with guaranteed, non-reviewable premiums is "
            "whole of life again, with the premium fixed from day one. Reviewable policies also exist. On a real "
            "quotation, a man of 75 pays £1,555.20 a month for £500,000 written in trust. Die at 80 and the "
            "trust receives £500,000 for £93,312 of premiums. The same £93,312 left in his estate would leave "
            "his family £55,987 after 40% inheritance tax, or as little as £37,325 at an effective 60%, "
            "ignoring investment returns and inflation. In this quotation, total premiums only pass the sum "
            "assured if he lives to nearly 102. The catch is that age and health decide the premium, and "
            "whether cover is offered at all.",
        ],
        "short_sources": ["laa1774", "cpa253", "mg", "fos", "ihta8D", "q_wol", "steve_history"],
        "chapters": [
            (0, "Today's question"),
            (26, "What is whole of life assurance?"),
            (57, "Before 1774: life assurance as gambling"),
            (86, "Insurable interest and the 1774 Act"),
            (145, "Why does a whole generation distrust it?"),
            (179, "The unit-linked companies"),
            (267, "The wild west before 1988"),
            (323, "What has changed?"),
            (346, "Generational wealth transfer: Mr Miggins at 75"),
            (441, "Keep the money instead: 40% or 60%"),
            (553, "Car insurance, term insurance, whole of life"),
            (624, "The answer in three lines"),
            (644, "The two whens: age and health"),
            (701, "James Dodson and the Amicable Society"),
            (737, "What's next, and Roy Jenkins"),
        ],
        "key_facts": [
            ("Whole of life assurance puts a monetary value on a life, the sum assured, and pays it when that "
             "person dies, whenever that is, provided the premiums are paid. On a conventional guaranteed-premium "
             "plan the premium is fixed from day one and is never reviewed. Reviewable whole of life policies "
             "also exist, and on those the premium or the cover can change at a review.",
             ["fos"]),
            ("Life Assurance Act 1774, also known as the Gambling Act: a policy on someone's life is void unless "
             "the person taking it out has an insurable interest in that life (section 1), and the amount "
             "recoverable is limited to the value of that interest (section 3). An individual has an unlimited "
             "insurable interest in their own life and in the life of their spouse, and civil partners have one "
             "in each other by statute (Civil Partnership Act 2004, s.253). Beyond that the only limits are the "
             "insurer accepting the risk and the premiums being affordable.",
             ["laa1774", "cpa253", "mg"]),
            ("In Steve's experience, the unit-linked whole of life plans of the 1980s were investment policies "
             "with a death benefit attached. Premiums were reviewable: to keep the same cover the premium could "
             "go up, or the cover could be cut, and some policies lapsed with nothing to show for years of "
             "premiums. The new rules on selling investments came in under the Financial Services Act 1986, "
             "with the main provisions in force from 29 April 1988.",
             ["fsa1986", "si1988", "fos", "steve_history"]),
            ("The quotation in the video: a man of 75, £500,000 of conventional whole of life assurance with "
             "guaranteed premiums, written in trust, premium £1,555.20 a month, £18,662.40 a year.",
             ["q_wol"]),
            ("Premiums paid against the £500,000 paid to the trust: death at 80, £93,312; at 85, £186,624; at 90, "
             "£279,936; at 95, £373,248; at 100, £466,560. In this quotation, total premiums pass the sum assured "
             "only after about 26 years and 10 months, when he would be nearly 102. A different age or premium "
             "gives a different answer, and total premiums can exceed the payout.",
             ["q_wol"]),
            ("Keep that money in the estate instead and the £93,312 he would have paid by 80 is taxed at 40%, "
             "leaving £55,987. Where it falls within the residence nil rate band taper, because the estate is "
             "over £2 million and enough residence nil rate band is still there to be lost, the band is reduced "
             "by £1 for every £2 over (Inheritance Tax Act 1984, s.8D), an effective 60%, leaving £37,325. These "
             "figures ignore investment returns and inflation.",
             ["ihta8D", "rnrb"]),
            ("Written in trust, the sum assured is paid to the trustees and does not form part of the estate. "
             "Premiums paid for a policy held in trust are gifts, exempt only where an exemption applies. The "
             "£3,000 annual exemption (s.19) covers only £3,000 a year, far less than this £18,662.40 premium. "
             "Normal expenditure out of income (s.21) applies only if the payments are part of the person's "
             "normal expenditure, are made out of income, and leave enough income to keep their usual standard "
             "of living, and section 21 has a special rule where an annuity has been bought on the same life. "
             "The example assumes the premiums qualify in full, which has to be shown on the facts.",
             ["ihta19", "ihta21"]),
            ("Term insurance, like car or house insurance, is a cost if it does not pay out. Whole of life "
             "assurance pays out on an event that is certain to happen, provided the premiums are kept up; the "
             "only unknown is when. That does not mean the premiums are refunded. The premiums must be paid for "
             "life: stop the premiums and the cover stops.",
             []),
            ("Age and health decide the premium, and whether cover is offered at all, and neither stays still. "
             "Cover available today may not be available after a scan or a blood test tomorrow.",
             []),
            ("James Dodson, who worked out the level premium system still used to price whole of life assurance, "
             "was refused admission by the Amicable Society, which admitted no one over 45. He died in 1757, "
             "before the Equitable Society he had planned opened in 1762, leaving three children unprovided for.",
             ["dnb", "actuary"]),
        ],
        "assumptions": (
            "Mr Miggins is fictitious. The quotation is real, obtained in 2026 and held on file; premiums depend "
            "on age, health and the insurer, and could differ on the day. The comparisons use the amounts as "
            "paid, with no investment returns or inflation, and assume the premiums are exempt gifts in full. "
            "The 60% figure assumes the extra money falls entirely within the residence nil rate band taper: "
            "the estate is over £2 million and enough residence nil rate band, up to £350,000 with a full "
            "transferred band, is still there to be lost. The whole band has gone once an estate reaches "
            "£2.7 million. Figures are rounded to the pound."
        ),
        "faq": [
            ("What is whole of life assurance?",
             "Whole of life assurance puts a monetary value on a person's life, for example £500,000, which is "
             "called the sum assured. When that person dies, the insurance company pays the sum assured, "
             "whenever death occurs, provided the premiums have been paid. In its basic, traditional form it "
             "is as simple as that, and it has worked that way since the Life Assurance Act 1774.",
             ["laa1774"]),
            ("What is insurable interest?",
             "Before 1774 it was common for the rich to take out life assurance on complete strangers, and even "
             "on kings and queens, in the coffee houses of London. It was a form of gambling: the preamble to the "
             "Life Assurance Act 1774, also known as the Gambling Act, says such insurances had introduced 'a "
             "mischievous kind of gaming'. The Act says you cannot take out a life assurance policy on someone "
             "unless you have an insurable interest in that person, meaning you would suffer a financial loss if "
             "they died. An individual has an unlimited insurable interest in their own life and in the life of "
             "their spouse or civil partner, so a husband could insure his wife for £10 million or £100 million. "
             "The only limits are an insurer accepting the risk and the premiums being paid.",
             ["laa1774", "cpa253", "mg"]),
            ("Why does a whole generation distrust whole of life assurance?",
             "This is Steve's account, from working in the industry since 1980. For 200 years whole of life "
             "assurance did exactly what it was designed to do: pay a lump sum on death, often used to cover "
             "death duties. Then the unit-linked companies of the 1960s to 1980s, Abbey Life, Hambro Life and "
             "later Allied Dunbar among them, brought in the unit-linked whole of life policy, an investment with "
             "a death benefit attached. Premiums could be reviewed, cover could be cut, some policies lapsed with "
             "nothing to show for years of premiums, and on death the sum assured sometimes fell short of the "
             "premiums paid in. They were sold by the hundreds of thousands in the wild west before the new rules "
             "on selling investments arrived in 1988. Boomers watched the foot-in-the-door salesman and the "
             "mis-selling in real time, and many vowed never to be caught again.",
             ["steve_history", "fos", "fsa1986", "si1988"]),
            ("What has changed with whole of life assurance?",
             "Today, a conventional whole of life policy with guaranteed, non-reviewable premiums is whole of life "
             "again: a premium fixed from day one, and a payout whenever death occurs, provided the premiums are "
             "paid. That type of policy has no premium reviews and the cover is not cut. Reviewable whole of life "
             "policies also exist, so the type matters. That is why a guaranteed-premium policy can be used for "
             "generational wealth transfer. Using it that way does not make it an investment: it is an insurance "
             "contract that pays the sum assured on death, subject to its terms.",
             ["fos", "q_wol"]),
            ("How can whole of life assurance be used for generational wealth transfer?",
             "Take a real quotation for a man of 75: £500,000 of whole of life assurance with guaranteed premiums, "
             "written in trust, at £1,555.20 a month, £18,662.40 a year. If he dies at 80 he has paid £93,312 in "
             "premiums and the trust receives £500,000. At 85, £186,624 paid, £500,000 received. At 90, £279,936. "
             "At 95, £373,248. At 100, £466,560. In every case the trust receives £500,000. In this quotation, "
             "total premiums pass the sum assured only if he lives to nearly 102, after about 26 years and "
             "10 months of premiums. The premiums he pays today buy £500,000 for the next generation, provided "
             "they are kept up, and if he dies young the trust gets considerably more than he paid in. If he "
             "lives long enough, he pays in more than the trust receives.",
             ["q_wol"]),
            ("What happens if the premium money stays in the estate instead?",
             "Left in his estate, the money is taxed at 40% inheritance tax, or an effective 60% where it falls "
             "within the residence nil rate band taper, which needs an estate over £2 million with enough "
             "residence nil rate band still there to be lost. Die at 80 and the £93,312 he would have paid in "
             "premiums leaves his family £55,987 after 40% tax, or as little as £37,325 at 60%. Use the same "
             "money for premiums on a whole of life plan in trust and, if he dies at 80, the family trust "
             "receives £500,000. This compares the amounts as paid, ignoring investment returns and inflation, "
             "and assumes the premiums are exempt gifts.",
             ["ihta8D", "rnrb", "ihta21", "q_wol"]),
            ("Is whole of life assurance just a cost, like car insurance?",
             "Not in the same way. Car insurance, house insurance and term insurance are a cost if they do not "
             "pay out, and most people with term insurance do not die during the term. Whole of life assurance "
             "pays out on an event that is certain to happen, provided the premiums are kept up, so the policy "
             "will pay its sum assured. That does not mean the premiums are refunded. In the particular age-75 "
             "quotation used here, total premiums would exceed the £500,000 sum assured only after about 26 years "
             "and 10 months. Different premiums and starting ages produce different results, and total premiums "
             "can exceed the payout. The premiums must be paid for life, though: stop the premiums and the cover "
             "stops.",
             ["q_wol"]),
            ("Can anyone get whole of life assurance?",
             "No. There are two whens: when the insurer will pay out if you have a policy, and how long cover "
             "will remain available to you. To get whole of life assurance the insurer looks at your age and "
             "your health, decides the premium, and decides whether to offer cover at all. Neither age nor "
             "health stands still, and a future scan that is not clear, or a blood test that needs follow-up, "
             "could mean this type of cover is no longer available.",
             []),
            ("Who was James Dodson?",
             "James Dodson was the mathematician who worked out the level premium system, the way whole of "
             "life assurance is still priced today. He was refused admission by the Amicable Society, which "
             "admitted no one over 45, and he died in 1757, before the Equitable Society he had planned opened "
             "its doors in 1762, leaving three children unprovided for. Steve has written about him, and the "
             "pastor whose mortality tables started it all, in his LinkedIn article The Pastor Who Tried to "
             "Prove God and Accidentally Predicted Death.",
             ["dnb", "actuary"]),
        ],
        "articles": [
            ("certainties", "How whole of life was hijacked in the 1980s, and Certainty³: guaranteed income funding guaranteed premiums."),
            ("days86", "The history: Abbey Life, Hambro Life and the first era of mis-selling."),
            ("pastor", "James Dodson, the Amicable Society and the level premium."),
        ],
        "related": [("Previous video", "nominees-annuity",
                     "Nominees' annuity: what is it, how does it work, and what's the catch?")],
        "legislation": "Life Assurance Act 1774, ss.1 to 3; Civil Partnership Act 2004, s.253; Inheritance Tax Act "
                       "1984, s.8D, s.19 and s.21; Financial Services Act 1986, since repealed.",
        "notes": [
            {"phrase": "Today, whole of life assurance is whole of life again:",
             "kind": "Clarification",
             "text": "This describes conventional whole of life policies with guaranteed, non-reviewable premiums, "
                     "the type in this video. Reviewable whole of life policies also exist, and on those the "
                     "premium or the cover can change at a review.",
             "sources": ["fos"]},
            {"phrase": "then the net amount to the family could be as little as £37,325.",
             "kind": "Clarification",
             "text": "The 60% case assumes the extra money falls entirely within the residence nil rate band "
                     "taper, with enough of the band, including a full transferred band, still there to be lost. "
                     "These comparisons use the amounts as paid and ignore investment returns and inflation.",
             "sources": ["ihta8D", "rnrb"]},
            {"phrase": "The premiums are not lost.",
             "kind": "Clarification",
             "text": "This means the policy pays its sum assured on death, whenever that is, provided the premiums "
                     "have been kept up. It does not mean the premiums are refunded. In this quotation, total "
                     "premiums would pass the £500,000 sum assured after about 26 years and 10 months, and total "
                     "premiums can exceed the payout.",
             "sources": ["q_wol"]},
        ],
        "transcript_file": "v3_transcript.tsv",
        "keywords": ["whole of life assurance", "whole of life insurance", "whole of life policy",
                     "generational wealth transfer", "life assurance in trust", "unit-linked whole of life",
                     "Life Assurance Act 1774", "insurable interest", "guaranteed premiums", "inheritance tax"],
    },
    {
        "slug": "equity-release-and-inheritance-tax",
        "id": "rPDi8nepT-w",
        "number": 4,
        "title": "Can equity release reduce inheritance tax? UK worked example",
        "short_title": "Equity release and inheritance tax",
        "seo_title": "Can equity release reduce inheritance tax? UK worked example",
        "seo_description": "A lifetime mortgage that buys a purchased life annuity: £300,000 less inheritance tax, "
                           "but about £200,000 less for the family. A UK worked example.",
        "meta_description": (
            "Can equity release reduce UK inheritance tax? A worked example: a £500,000 lifetime mortgage buys a "
            "purchased life annuity for a widow of 85. Inheritance tax falls by £300,000, but the family inherit "
            "about £200,000 less. The income, the tax, care fees in England, the risks and the protections. "
            "Video, key facts and full transcript by Steve Hunt ACII TEP."
        ),
        "published": ER_VIDEO_RELEASE,
        "modified": ER_VIDEO_RELEASE,
        "guide": ("equity-release-and-inheritance-tax/guide",
                  "Equity release and inheritance tax: every question answered"),
        "published_iso": ER_VIDEO_PUBLISHED_ISO,
        "seconds": 960,
        "duration_iso": "PT16M0S",
        "duration_text": "16 min",
        "as_at": "24 October 2026",
        "reviewed_date": date(2026, 10, 24),
        "short_answer": [
            "On its own, equity release does little for inheritance tax. If you borrow money and leave it in the "
            "bank, your estate stays the same size. But if the money buys a purchased life annuity, the sums "
            "change. In Steve's UK worked example, Mrs Miggins, 85, takes a £500,000 lifetime mortgage on her "
            "£2.5 million home, and the money buys a purchased life annuity of £76,747.44 a year. Steve calls "
            "this HIP 2.0: the original home income plan, with today's protections.",
            "On the assumptions in the video, her inheritance tax falls from £760,000 to £460,000, which is "
            "£300,000 less. But her family still inherit about £200,000 less, because the £500,000 has gone to "
            "the annuity provider. The tax saving is a side effect. The main point is the income: if she pays "
            "the 6% interest out of the annuity, she has £3,856.13 a month left to live on, to start with, and "
            "the debt stays at £500,000.",
        ],
        "short_sources": ["steve_er_article", "q_aviva_pla", "ihta8D", "ittoia717", "steve_er_example"],
        "chapters": [
            (0, "Can equity release reduce inheritance tax?"),
            (29, "The short answer, and what I call HIP 2.0"),
            (81, "What is a lifetime mortgage, and how can it buy an annuity?"),
            (130, "How is HIP 2.0 different from the 1980s home income plans?"),
            (224, "What could £500,000 pay an 85-year-old?"),
            (307, "How is purchased life annuity income taxed?"),
            (384, "Pay the lifetime mortgage interest, or let it roll up?"),
            (458, "Who might HIP 2.0 not suit?"),
            (523, "What are the risks and costs?"),
            (572, "How do care fees work with an annuity in England?"),
            (683, "What protections apply?"),
            (736, "How could inheritance tax fall by £300,000?"),
            (849, "Does less inheritance tax mean more for the family?"),
            (920, "Roy Jenkins on inheritance tax"),
        ],
        "key_facts": [
            ("A lifetime mortgage is the most common kind of equity release in the UK. You borrow against your "
             "home without having to move, and the loan is usually repaid when the last borrower dies, or moves "
             "into long-term care for good. In HIP 2.0 the money buys a purchased life annuity: a guaranteed "
             "income for life, bought with your own capital. That makes it a different thing from a pension "
             "annuity, which is bought with pension money.",
             ["erc"]),
            ("The home income plans mis-sold in the late 1980s put the borrowed money into investment bonds. "
             "HIP 2.0 has no investment bond, and its income does not depend on the stock market. In December "
             "1991 the industry set up Safe Home Income Plans, SHIP, which became the Equity Release Council in "
             "2012. On 8 July 1992 the Treasury minister Anthony Nelson told the House of Commons the original "
             "home income plan was \"the only sort of scheme to receive encouragement through the tax system\". "
             "The old tax relief on the interest is not available for new loans today.",
             ["hansard1992", "erc", "icta365", "fa1999s39"]),
            ("The illustration in the video, dated 12 October 2026: £500,000 bought a woman aged 85 a purchased "
             "life annuity of £76,747.44 a year, £6,395.62 a month, level, single life, paid monthly, with "
             "payments guaranteed for at least one year. It is an illustration, not a personal quote.",
             ["q_aviva_pla"]),
            ("Of each £6,395.62 payment, £6,198.17 is tax-free capital under the Income Tax (Trading and Other "
             "Income) Act 2005, sections 717 to 724, and £197.45 is taxed as savings income. The provider deducts "
             "20%, £39.49, and pays £6,356.13 a month. That is the tax deducted, which may not be her final tax "
             "bill. From 6 April 2027 the basic rate on savings income goes up to 22%, about £4 a month more if "
             "all of the taxable slice is taxed at that rate.",
             ["ittoia717", "pla6", "q_aviva_pla", "fa2026s5"]),
            ("At an assumed fixed lifetime mortgage rate of 6% a year, the interest on £500,000 is £2,500 a month. "
             "Paid out of the annuity, that leaves £3,856.13 a month to start with, and the debt stays at "
             "£500,000. Left to roll up, with the interest added yearly, the debt is about £670,000 after five "
             "years and about £895,000 after ten.",
             ["steve_er_example"]),
            ("Four groups should think hard before going near HIP 2.0: anyone who would rather downsize; anyone "
             "in poor health, because purchased life annuities are not offered on impaired life terms (the one "
             "niche exception is a care fees annuity); younger people, because the annuity pays less; and anyone "
             "worried about dying early, because the annuity stops but the loan still has to be repaid from the "
             "house. Extra income can also reduce means-tested benefits, such as Pension Credit.",
             ["steve_market", "spca2002s15"]),
            ("After the 30 day cancellation period the annuity cannot be cashed in, and cancelling the annuity "
             "does not cancel the mortgage. The income is level: at 2.5% inflation a year, in ten years £3,856 a "
             "month will only buy what about £3,000 buys today. Set-up costs include valuation, legal, advice "
             "and arrangement fees, and every quarter of one percent on the mortgage rate is about £104 a month "
             "on £500,000.",
             ["cobs152", "q_aviva_pla", "steve_er_example"]),
            ("In England, annuity income usually counts in full when the council works out what you pay towards "
             "care. Where the annuity was bought with a loan secured on the home and the interest is paid, the "
             "part of the annuity income that pays the interest can be ignored: Income Support (General) "
             "Regulations 1987, Schedule 9, paragraph 17, carried across by the Care and Support (Charging and "
             "Assessment of Resources) Regulations 2014, Schedule 1, paragraph 20. At least 90% of the loan must "
             "buy an annuity for life, the interest must actually be paid, the annuitants must have been at least "
             "65, or State Pension age if that was higher, when the loan was made, and an annuitant must still "
             "live in the home. England's upper capital limit for 2026 to 2027 is £23,250.",
             ["care2014r16", "is1987s9p17", "care2014s1p20", "dhsc2627"]),
            ("Lifetime mortgages that meet the Equity Release Council's standards come with four key protections: "
             "a fixed or capped rate for the life of the loan; the right to live in your home for life, as long "
             "as it stays your main home and you keep to the loan terms; the right to move to another suitable "
             "home; and a no negative equity guarantee. Independent legal advice is required before signing. If "
             "an eligible insurer fails, the Financial Services Compensation Scheme protects 100% of an annuity, "
             "with no upper limit.",
             ["erc", "fscs"]),
            ("The inheritance tax arithmetic. Without the plan: an estate of £2.6 million, £600,000 over the "
             "£2 million taper line, so £300,000 of her £350,000 residence nil rate band is lost (Inheritance Tax "
             "Act 1984, s.8D). £2.6 million less the £650,000 nil rate band and £50,000 of residence nil rate "
             "band leaves £1.9 million, taxed at 40%: £760,000. With the plan: the £500,000 debt brings the estate "
             "down to £2.1 million, she loses only £50,000 of the band, and £2.1 million less £650,000 and "
             "£300,000 leaves £1.15 million, taxed at 40%: £460,000. That is £300,000 less: £200,000 from the "
             "smaller estate and £100,000 from the band she gets back.",
             ["ihta8D", "ihtm46023", "ihta8A", "ihtm46040", "steve_er_example"]),
            ("The family inherit about £200,000 less: £1.84 million without the plan, against £1.64 million with "
             "it. Of the £500,000 that went to the annuity provider, the family bear £200,000 and the estate pays "
             "£300,000 less tax. The tax-free capital part of a purchased life annuity is not income for the "
             "normal expenditure out of income gift exemption (Inheritance Tax Act 1984, s.21(3)).",
             ["steve_er_example", "ihta21_134"]),
        ],
        "assumptions": (
            "Mrs Miggins is fictitious, but her numbers are real. She is 85, a widow in good health, living in "
            "England in a family home worth £2.5 million, with £100,000 of savings and very little income. The "
            "annuity figures come from a UK annuity provider's illustration dated 12 October 2026, not a personal "
            "quote, and rates change. The 6% fixed lifetime mortgage rate is an assumption. The inheritance tax "
            "figures use the rules for 2026/27 and assume she can claim her late husband's full unused nil rate "
            "band and residence nil rate band, the home goes to her children, she pays the interest and spends "
            "the annuity income, and the one-year guarantee has run out, so nothing is left to pay to her estate. "
            "If she saves the income instead, her estate grows again. The care fees section covers England only: "
            "Wales, Scotland and Northern Ireland have their own care charging rules."
        ),
        "faq": [
            ("Can equity release reduce inheritance tax?",
             "On its own, equity release does little for inheritance tax. If you borrow money and leave it in the "
             "bank, your estate stays the same size. But if the money buys a purchased life annuity, the sums "
             "change. In Steve's UK worked example, Mrs Miggins, 85, takes a £500,000 lifetime mortgage on her "
             "£2.5 million home and the money buys a purchased life annuity. On the assumptions in the video, her "
             "inheritance tax falls by £300,000, and her family still inherit about £200,000 less. Steve calls "
             "this HIP 2.0: the original home income plan, with today's protections.",
             ["steve_er_article", "steve_er_example", "ihta8D"]),
            ("What is a lifetime mortgage, and how can it buy an annuity?",
             "Equity release lets you take money out of your home without having to move. The most common kind "
             "in the UK is a lifetime mortgage: you borrow against your home, and the loan is usually repaid when "
             "the last borrower dies, or moves into long-term care for good. In HIP 2.0, the money from the "
             "lifetime mortgage buys a purchased life annuity, which turns a lump sum into a guaranteed income, "
             "for life. It is bought with your own capital, so it is a different thing from a pension annuity, "
             "which is bought with pension money.",
             ["erc"]),
            ("How is HIP 2.0 different from the home income plans mis-sold in the 1980s?",
             "HIP 2.0 has no investment bond, and its income does not depend on the stock market. In the late "
             "1980s, people borrowed against their homes and the money went into investment bonds. Interest rates "
             "rose, the bonds did not deliver, and some people lost the roof over their heads. In the early 1990s "
             "the regulators effectively stopped the sale of those bond plans, and in December 1991 the industry "
             "set up Safe Home Income Plans, SHIP, which became the Equity Release Council in 2012. The original "
             "home income plan was much simpler: borrow against the home, buy an annuity, pay the interest out of "
             "the annuity, and live on what is left. On 8 July 1992 the Treasury minister Anthony Nelson told the "
             "House of Commons it was \"the only sort of scheme to receive encouragement through the tax "
             "system\". That was the tax position in 1992. The old tax relief on the interest is not available "
             "for new loans today.",
             ["hansard1992", "erc", "icta365", "fa1999s39", "steve_history"]),
            ("What could £500,000 pay an 85-year-old?",
             "In an illustration from a UK annuity provider, dated 12 October 2026, £500,000 bought a woman aged "
             "85 a purchased life annuity of £76,747.44 a year. That is £6,395.62 a month, level, single life, "
             "paid monthly, with payments guaranteed for at least one year. Most of each payment is her own money "
             "coming back to her, plus the insurer's promise to keep paying for as long as she lives. Rates "
             "change, and this is an illustration, not a personal quote.",
             ["q_aviva_pla"]),
            ("How is purchased life annuity income taxed?",
             "Only a small part of each payment is taxed. Most of it counts as her own capital coming back, which "
             "is tax free under sections 717 to 724 of the Income Tax (Trading and Other Income) Act 2005. On the "
             "illustration, £6,198.17 of each monthly payment is tax-free capital, and £197.45 is taxed as "
             "savings income. The provider deducts 20% from that taxable slice, which is £39.49, and pays her "
             "£6,356.13 a month. That is the tax deducted, which may not be her final tax bill. With very little "
             "other income, she may be able to claim some or all of it back. From 6 April 2027, the basic rate on "
             "savings income goes up to 22%. If all of the taxable slice is taxed at that rate, that is about £4 "
             "a month more.",
             ["ittoia717", "pla6", "q_aviva_pla", "r89", "fa2026s5"]),
            ("Should she pay the lifetime mortgage interest, or let it roll up?",
             "Paying the interest keeps the debt where it is. Letting it roll up gives her more to spend now, but "
             "the debt grows. At an assumed fixed rate of 6% a year, the interest on £500,000 is £2,500 a month. "
             "If she pays it every month out of the annuity, she has £3,856.13 a month left to start with, and "
             "the debt stays at £500,000. The mortgage must allow her to pay the interest this way. If she lets "
             "it roll up, she keeps the whole £6,356.13 a month, but the debt grows: with the interest added "
             "yearly, it is about £670,000 after five years, and about £895,000 after ten. Compound interest "
             "works against you here. The younger you are, the longer it has to grow, and the more paying the "
             "interest matters.",
             ["steve_er_example"]),
            ("Who might HIP 2.0 not suit?",
             "HIP 2.0 is a niche plan, and four groups of people should think hard before going near it. First, "
             "anyone who would rather downsize: if downsizing is an option, it should be considered first. "
             "Second, anyone in poor health: purchased life annuities are not offered on impaired life terms, so "
             "they do not pay more for poor health. The one niche exception is a care fees annuity, which is "
             "bought to pay for care. Third, younger people: the younger you are, the less the annuity pays, so "
             "there is far less left once the interest is paid. Fourth, anyone worried about dying early: the "
             "annuity stops, apart from anything left of the guarantee, but the loan still has to be repaid from "
             "the house. Extra income can also reduce means-tested benefits, such as Pension Credit.",
             ["steve_market", "spca2002s15"]),
            ("What are the risks and costs of HIP 2.0?",
             "The plan cannot be undone. After the 30 day cancellation period, the annuity cannot be cashed in. "
             "The mortgage and the annuity are two separate contracts, so cancelling the annuity does not cancel "
             "the mortgage. The income is level, and prices will rise: at 2.5% inflation a year, in ten years, "
             "£3,856 a month will only buy what about £3,000 buys today. It costs money to set up: valuation, "
             "legal, advice and arrangement fees. And the mortgage rate matters: every quarter of one percent on "
             "£500,000 is about £104 a month.",
             ["cobs152", "q_aviva_pla", "steve_er_example"]),
            ("How do care fees work with a purchased life annuity in England?",
             "In England, when the council works out what you pay towards your care, annuity income usually "
             "counts in full. But if the annuity was bought with a loan secured on your home, and you pay the "
             "interest, the part of the annuity income that pays the interest can be ignored. The rule is in the "
             "Income Support (General) Regulations 1987, and England's care charging regulations of 2014 carry "
             "it across. The conditions are strict. At least 90% of the loan must buy an annuity for life. The "
             "interest must actually be paid, so interest that rolls up does not count. When the loan was made, "
             "you, and any joint annuitant, must have been at least 65, or State Pension age if that was higher. "
             "And you, or another annuitant, must still live in the home. Whether a plan qualifies depends on the "
             "exact terms of the mortgage and the annuity. Mrs Miggins's £100,000 of savings is over England's "
             "£23,250 upper capital limit, so she would pay her own care fees at first anyway. If she moves into "
             "a care home for good, the rule stops, and the loan is usually repaid from the sale of the house. "
             "The annuity carries on paying, towards her fees.",
             ["care2014r16", "is1987s9p17", "care2014s1p20", "dhsc2627"]),
            ("What protections apply to the lifetime mortgage and the annuity?",
             "Lifetime mortgages that meet the Equity Release Council's standards come with four key protections: "
             "a fixed rate, or a capped rate, for the life of the loan; the right to live in your home for life, "
             "as long as it stays your main home and you keep to the loan terms; the right to move to another "
             "suitable home; and a no negative equity guarantee, so when the house is sold properly, the estate "
             "can never owe more than the sale proceeds. Independent legal advice is required before signing. "
             "For the annuity, if an eligible insurer fails, the Financial Services Compensation Scheme protects "
             "100% of the annuity, with no upper limit.",
             ["erc", "fscs"]),
            ("How could HIP 2.0 reduce inheritance tax by £300,000?",
             "On the assumptions in the video, inheritance tax falls from £760,000 to £460,000. That is £300,000 "
             "less: £200,000 comes from the smaller estate, and £100,000 from getting back part of the residence "
             "nil rate band. Without the plan, her estate is £2.6 million, which is £600,000 over the £2 million "
             "line. Above that line, the residence nil rate band is reduced by £1 for every £2, under section 8D "
             "of the Inheritance Tax Act 1984, so she loses £300,000 of her £350,000. With the plan, the £500,000 "
             "debt brings her estate down to £2.1 million, and she loses only £50,000. This assumes she can claim "
             "her late husband's full unused nil rate band and residence nil rate band, the home goes to her "
             "children, she pays the interest and spends the annuity income, and the one-year guarantee has run "
             "out. If she saves the income instead, her estate grows again. One trap: the tax-free capital part "
             "of a purchased life annuity is not income for the normal expenditure out of income gift exemption, "
             "under section 21(3) of the Inheritance Tax Act 1984.",
             ["ihta8D", "ihtm46023", "ihta8A", "ihtm46040", "ihta21_134", "steve_er_example"]),
            ("Does paying less inheritance tax mean more for the family?",
             "No. In this example the family inherit about £200,000 less, because the £500,000 has gone to the "
             "annuity provider. Of that £500,000, the family bear £200,000, and the estate pays £300,000 less "
             "inheritance tax. The tax saving is a side effect of HIP 2.0. Its main job is to give Mrs Miggins, "
             "85 and in good health, £3,856 a month more to live on, to start with. Equity release on its own "
             "does little for inheritance tax: borrowing and keeping the cash leaves the estate the same size. "
             "That changes if the money is spent or given away, and most gifts to people come under the seven "
             "year rule.",
             ["steve_er_example", "ihta3A"]),
            ("Who called inheritance tax a voluntary levy paid by those who distrust their heirs?",
             "Roy Jenkins, in the House of Commons on 19 March 1986, in the debate on the 1986 Budget. That "
             "Budget took most lifetime gifts out of capital transfer tax, which he saw as a return to death "
             "duties. Of that tax he said: \"If people die old, it is, broadly speaking, a voluntary levy paid by "
             "those who distrust their heirs more than they dislike the Inland Revenue.\" The words are in "
             "Hansard, volume 94, column 325. The Finance Act 1986 renamed capital transfer tax as inheritance "
             "tax.",
             ["hansard1986", "fa1986s100", "ihta3A"]),
        ],
        "articles": [
            ("taboo", "Mrs Miggins, 85: a lifetime mortgage that buys a purchased life annuity, the numbers, care "
                      "fees, the risks and the inheritance tax side."),
        ],
        "related": [("Previous video", "whole-of-life-assurance",
                     "Whole of life assurance: what is it, why does a whole generation distrust it, and what has changed?")],
        "legislation": "Income Tax (Trading and Other Income) Act 2005, ss.717 to 724; Inheritance Tax Act 1984, s.8A, "
                       "s.8D and s.21(3); Finance Act 2026, s.5; Income Support (General) Regulations 1987, Sch. 9, "
                       "para. 17; Care and Support (Charging and Assessment of Resources) Regulations 2014, Sch. 1, "
                       "para. 20.",
        "notes": [
            {"phrase": "when he was talking about inheritance tax,",
             "kind": "Source note",
             "date": date(2026, 10, 24),
             "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325, in the debate on the 1986 "
                     "Budget. That Budget took most lifetime gifts out of capital transfer tax, which Roy Jenkins "
                     "saw as a return to death duties, and the Finance Act 1986 renamed the tax inheritance tax. "
                     "His words: \"If people die old, it is, broadly speaking, a voluntary levy paid by those who "
                     "distrust their heirs more than they dislike the Inland Revenue.\"",
             "sources": ["hansard1986", "fa1986s100"]},
        ],
        "transcript_file": "v4_transcript.tsv",
        "keywords": ["equity release inheritance tax", "lifetime mortgage", "purchased life annuity",
                     "home income plan", "HIP 2.0", "residence nil rate band taper", "care fees home income plan",
                     "Equity Release Council standards", "inheritance tax", "Roy Jenkins voluntary levy"],
    },
    {
        "slug": "smart-home-income-plan",
        "id": "bcnDKvDHad0",
        "number": 5,
        "title": "What is a smart home income plan? UK inheritance tax explained",
        "short_title": "Smart home income plan (HIP 3.0)",
        "seo_title": "What is a smart home income plan? UK inheritance tax explained",
        "seo_description": "A home income plan with a dial: a lifetime mortgage buys a purchased life annuity, and the "
                           "interest is paid or rolled up to hold a UK estate just under £2 million.",
        "meta_description": (
            "What is a smart home income plan (HIP 3.0)? A lifetime mortgage buys a purchased life annuity, and each "
            "year the interest is paid or rolled up to hold a UK estate just under £2 million, where the residence nil "
            "rate band starts to taper. The dial, the £1.95 million target, the mansion tax and its deferral scheme, "
            "the risks. Video, key facts and full transcript by Steve Hunt ACII TEP."
        ),
        "published": HIP3_VIDEO_RELEASE,
        "modified": HIP3_VIDEO_RELEASE,
        "published_iso": HIP3_VIDEO_PUBLISHED_ISO,
        "seconds": 1074,
        "duration_iso": "PT17M54S",
        "duration_text": "18 min",
        "as_at": "29 October 2026",
        "reviewed_date": date(2026, 10, 29),
        "short_answer": [
            "A smart home income plan is a home income plan with a dial. A lifetime mortgage buys a purchased life "
            "annuity, and each year the interest is either paid or left to roll up, to hold the estate just under "
            "£2 million. In the UK, £2 million is the line where the residence nil rate band starts to be taken away. "
            "Steve Hunt calls it HIP 3.0. Smart home income plan is his own name for the idea: it uses products you "
            "can buy today, but it is not a product in its own right.",
            "Between £2 million and £2.7 million, every extra £1 in a widow's estate costs 60p in tax on 2026/27 "
            "rules, so every £1 the plan brings the estate down saves 60p. But the family still inherits less, "
            "because the money has been spent. In Steve's UK worked example, Mrs Miggins, 85, sets her dial at "
            "£1.95 million. The mansion tax part covers England only: the High Value Council Tax Surcharge and its "
            "deferral scheme were confirmed on 28 October 2026.",
        ],
        "short_sources": ["steve_hip3_article", "ihta8D", "ihtm46023", "steve_hip3_example", "hvcts2026"],
        "chapters": [
            (0, "What is a smart home income plan?"),
            (28, "The short answer"),
            (87, "What were HIP 1.0 and HIP 2.0, and what does HIP 3.0 add?"),
            (172, "Why does £2 million matter for inheritance tax?"),
            (269, "How does the smart home income plan dial work?"),
            (386, "Why set the dial at £1.95 million, not £2 million?"),
            (448, "How much can rolling up the interest cool the estate?"),
            (524, "Does a smart home income plan work for a smaller house?"),
            (568, "What is the mansion tax, and can it be deferred?"),
            (679, "Is deferring the mansion tax better than a smart home income plan?"),
            (735, "How could an 85-year-old spend the income?"),
            (891, "What are the risks, and who does it not suit?"),
            (977, "So, can a smart home income plan cut inheritance tax?"),
            (1029, "Roy Jenkins on inheritance tax"),
        ],
        "key_facts": [
            ("A smart home income plan, which Steve calls HIP 3.0, adds a dial to a plan that is more than 50 years "
             "old. The first home income plans, in the 1970s, used a mortgage to buy an annuity, and the annuity paid "
             "the interest: HIP 1.0. In the late 1980s the money went into investment bonds instead, and many older "
             "people were badly hurt. HIP 2.0, the subject of Steve's last video, is a lifetime mortgage that buys a "
             "purchased life annuity, with today's Equity Release Council protections.",
             ["steve_history", "erc", "steve_hip3_article"]),
            ("Above £2 million, the residence nil rate band is reduced by £1 for every £2 (Inheritance Tax Act 1984, "
             "s.8D). The band is £175,000 each, and a widow can also claim her late husband's unused band, so she can "
             "have up to £350,000. With the ordinary nil rate band of £325,000 each, a widow can leave up to £1 million "
             "free of inheritance tax. These bands are frozen until April 2031.",
             ["ihta8D", "ihtm46023", "ihta8A", "ihtm46040", "fa2021s86", "fa2026s72", "budget2026_annexA"]),
            ("From 6 April 2027, most unused pension funds count as part of the estate for inheritance tax under the "
             "Finance Act 2026, so they also count towards the £2 million line.",
             ["fa2026s66", "fa2026s71", "ihtm46023"]),
            ("While the band is being taken away, every extra £1 in the estate costs 60p: 40p of inheritance tax, plus "
             "20p for the lost band. With the full £350,000 band, it is all gone once the estate reaches £2.7 million.",
             ["ihta8D", "steve_hip3_example"]),
            ("The dial. Mrs Miggins sets it at £1.95 million. Her estate is her house, plus her savings, minus her "
             "lifetime mortgage: after the £500,000 lifetime mortgage in Steve's last video, about £2.1 million, so "
             "she starts about £150,000 too hot. When house prices rise, she lets the interest roll up. When they "
             "fall, she pays the interest, and perhaps some of the loan, out of her annuity income, by spending less "
             "that year. Paying from her savings would not help, because her savings and her debt would go down "
             "together. Once a year, with a fresh valuation, she and her adviser check the dial.",
             ["steve_hip3_example"]),
            ("The plan needs a lifetime mortgage that lets her pay in some years and not in others. Since March 2022, "
             "the Equity Release Council's standards have given new lifetime mortgages the right to make penalty-free "
             "payments, subject to the lender's rules.",
             ["erc_repay", "erc"]),
            ("Why £1.95 million and not £2 million: the tax is not fair in both directions. £100,000 too cold, below "
             "£2 million, and the family loses £60,000, because £40,000 of it would have gone in inheritance tax "
             "anyway. £100,000 too hot, above £2 million, and the family keeps only £40,000: inheritance tax takes "
             "£40,000 and the lost band another £20,000. So the dial is set on the cool side, with £50,000 of room "
             "for a surveyor's rounding.",
             ["ihta8D", "steve_hip3_example"]),
            ("Rolling up the interest only cools the estate by the interest added. On £500,000 at an assumed fixed "
             "rate of 6% a year, that is about £30,000 of debt in the first year, while a £2.5 million house rising "
             "by 2.5% gains £62,500. A further advance can buy a second annuity: money spent on an annuity that stops "
             "when she dies leaves her estate the day it is spent, but any guaranteed payments still due after her "
             "death count in her estate. The lender has to agree, there are fees, and the extra income has to be spent.",
             ["steve_hip3_example", "ihtm20634"]),
            ("For a £1.5 million house, the dial can be set at £950,000, just under the £1 million a widow can leave "
             "free of inheritance tax with both sets of allowances, so no inheritance tax is due. Below £1 million "
             "there is no tax to share a fall in house prices, so a cold snap costs the family the full amount, and "
             "paying the interest matters more. The £50,000 gap is a margin of safety in case the valuation is out, and the "
             "margin costs the family £50,000, because below £1 million there is no inheritance tax left to save.",
             ["ihta8A", "ihtm46040", "steve_hip3_example", "steve_paper5"]),
            ("The mansion tax is the High Value Council Tax Surcharge. From April 2028, owners of homes in England "
             "worth £2 million or more, valued at April 2026, pay a yearly charge on top of their council tax: £2,500 "
             "from £2 million, £3,500 from £2.5 million, £5,000 from £3.5 million and £7,500 from £5 million, going "
             "up each year with inflation from 2029-30. It is charged on the value of the house, with nothing taken "
             "off for a mortgage.",
             ["hvcts2026", "budget2026_ootlar"]),
            ("On 28 October 2026 the government confirmed that an owner can defer the surcharge if household income "
             "is £35,000 or less, or savings are £16,000 or less, or someone in the household meets the disability "
             "rules. Interest is added, and the bill is paid when the house changes hands. The law will be in the "
             "Finance Bill 2026-27, and the rate of interest has not been set.",
             ["hvcts2026", "budget2026_ootlar"]),
            ("The income. In Steve's last video, £500,000 bought Mrs Miggins a purchased life annuity of £76,747.44 a "
             "year (an illustration dated 12 October 2026): £6,356.13 a month after the tax deducted, on 2026/27 "
             "rules. Budget 2026 set the basic rate on savings income at 24% from 6 April 2027, so the tax on the "
             "taxable part goes up by about £8 a month. Most of each payment is her own capital coming back, which is "
             "not income for the normal expenditure out of income exemption (Inheritance Tax Act 1984, s.21(3)), so "
             "gifts of it come under the seven year rule.",
             ["q_aviva_pla", "ittoia717", "budget2026_annexA", "ihta21_134", "ihtm14250", "ihta3A"]),
            ("Paying family to care. Pay for real care at the going rate is not a gift for inheritance tax "
             "(Inheritance Tax Act 1984, s.10), but it is taxable income for the carer. It has to be real work, "
             "written down, at the going rate, and paid by bank transfer: pay far above the going rate is a gift. "
             "Paying family carers can make her an employer, with payroll, National Insurance and pension duties. "
             "Pension money is locked away until 57 from 6 April 2028. Agency live-in care costs about £1,200 to "
             "£1,750 a week in 2026.",
             ["ihta10", "govuk_employ_home", "fa2022s10", "trustontap2026"]),
            ("The risks. Not every lifetime mortgage lets you pay in some years and not others. After the 30 day "
             "cancellation period the annuity cannot be cashed in. The income is level, and prices will rise. In roll-up "
             "years the debt grows, with interest on interest, and in England the home income plan rule for care fees "
             "only ignores interest that is actually paid. It needs an adviser, a fresh valuation and an honest look "
             "at the dial every year. It does not suit anyone in poor health, because purchased life annuities are not "
             "offered on impaired life terms, younger people, or anyone who would rather downsize. The lifetime "
             "mortgage's no negative equity guarantee means the estate can never owe more than the house sells for.",
             ["erc_repay", "cobs152", "is1987s9p17", "care2014s1p20", "steve_market", "erc"]),
        ],
        "assumptions": (
            "Mrs Miggins is made up, but her numbers are real. She is 85, a widow in good health, in the family home "
            "in England, worth £2.5 million. Her estate is her house, plus her savings, minus the £500,000 lifetime "
            "mortgage from Steve's last video: about £2.1 million. The annuity figures come from a UK annuity "
            "provider's illustration dated 12 October 2026, not a personal quote, and rates change. The 6% fixed "
            "lifetime mortgage rate and the 2.5% rise in house prices are assumptions. The tax figures use UK rules "
            "for 2026/27, and assume she can claim her late husband's full unused nil rate band and residence nil "
            "rate band, and the home goes to her children or grandchildren. The mansion tax covers England only, and "
            "so does the care fees rule: Wales, Scotland and Northern Ireland have their own rules."
        ),
        "faq": [
            ("What is a smart home income plan?",
             "A smart home income plan is a home income plan with a dial. A lifetime mortgage buys a purchased life "
             "annuity. Each year the interest is either paid or left to roll up, to hold the estate just under "
             "£2 million. In the UK, £2 million is the line where the residence nil rate band starts to be taken "
             "away. Steve Hunt calls it HIP 3.0. Smart home income plan is his own name for the idea: it uses "
             "products you can buy today, but it is not a product in its own right. The example uses UK tax rules "
             "for 2026/27.",
             ["steve_hip3_article", "ihta8D", "steve_hip3_example"]),
            ("What were HIP 1.0 and HIP 2.0, and what does HIP 3.0 add?",
             "HIP 3.0 adds a dial to a plan that is more than 50 years old. The first home income plans were sold in "
             "the 1970s: you took a mortgage on your house and bought an annuity with the money, the annuity paid the "
             "interest, and the rest was yours to spend. Call that HIP 1.0. In the late 1980s the money went into "
             "investment bonds instead of annuities. The bonds fell, the interest rolled up, and many older people "
             "were badly hurt. HIP 2.0, the subject of Steve's last video, is a lifetime mortgage that buys a "
             "purchased life annuity: a guaranteed income for life, bought with your own money, with no investment "
             "bonds and today's Equity Release Council protections. HIP 3.0, the smart home income plan, adds the dial.",
             ["steve_history", "erc", "steve_hip3_article"]),
            ("Why does £2 million matter for inheritance tax?",
             "Above £2 million, the residence nil rate band is taken away at £1 for every £2, under section 8D of the "
             "Inheritance Tax Act 1984. The residence nil rate band is the extra tax-free amount for a home left to "
             "children or grandchildren: £175,000 each, and a widow can also claim her late husband's unused band, so "
             "up to £350,000. With the ordinary nil rate band of £325,000 each, a widow can leave up to £1 million free "
             "of inheritance tax. These bands are frozen until April 2031. From 6 April 2027, most unused pension "
             "funds also count towards the £2 million, under the Finance Act 2026. While the band is being taken "
             "away, every extra £1 in the estate costs 60p in tax: 40p of inheritance tax, plus 20p for the lost "
             "band. With the full £350,000 band, it is all gone once the estate reaches £2.7 million.",
             ["ihta8D", "ihtm46023", "ihta8A", "ihtm46040", "fa2021s86", "fa2026s72", "budget2026_annexA", "fa2026s66", "fa2026s71"]),
            ("How does the smart home income plan dial work?",
             "Mrs Miggins sets her dial to £1.95 million, just under the £2 million line, like the dial on a "
             "thermostat. Her estate is her house, plus her savings, minus her lifetime mortgage. After the £500,000 "
             "lifetime mortgage in Steve's last video, that came to about £2.1 million, so she starts about £150,000 "
             "too hot. When house prices go up, her estate runs hot, so she lets the interest roll up: the debt "
             "grows, and her estate cools down. When house prices fall, her estate runs cold, so she pays the "
             "interest, and perhaps some of the loan, out of her annuity income, by spending less that year. Paying it "
             "from her savings would not help, because her savings and her debt would go down together. Once a year, "
             "with a fresh valuation, she and her adviser check the dial. It needs a lifetime mortgage that lets her "
             "pay in some years and not in others: since March 2022 the Equity Release Council's standards have given "
             "new lifetime mortgages the right to make penalty-free payments, subject to the lender's rules.",
             ["steve_hip3_example", "erc_repay"]),
            ("Why set the dial at £1.95 million and not £2 million?",
             "Because the tax is not fair in both directions. If her estate runs £100,000 too cold, below £2 million, "
             "her family loses £60,000, not the full £100,000, because £40,000 of it would have gone in inheritance "
             "tax anyway. If her estate runs £100,000 too hot, above £2 million, her family keeps only £40,000: "
             "inheritance tax takes £40,000 and the lost residence nil rate band takes another £20,000. So the dial is "
             "set on the cool side, with £50,000 of room for a surveyor's rounding.",
             ["ihta8D", "steve_hip3_example"]),
            ("How much can rolling up the interest cool the estate?",
             "Only by the amount of interest added, so the size of the mortgage matters. On a £500,000 lifetime "
             "mortgage at an assumed fixed rate of 6% a year, rolling up adds about £30,000 of debt in the first year. "
             "If a £2.5 million house goes up by 2.5% that year, it gains £62,500, so the dial on its own cannot keep "
             "up. She can then take a further advance on her lifetime mortgage and buy a second annuity. Money spent "
             "on an annuity that stops when she dies leaves her estate the day it is spent. If the annuity has a "
             "guarantee period, any payments still due after she dies do count in her estate. The lender has to "
             "agree, there are fees, and she has to spend the extra income: if it sits in the bank, the estate warms "
             "up again.",
             ["steve_hip3_example", "ihtm20634"]),
            ("Does a smart home income plan work for a smaller house?",
             "Yes, and it can work even better. Take a £1.5 million house and set the dial at £950,000, just under the "
             "£1 million a widow can leave free of inheritance tax with both sets of allowances. Keep the estate "
             "there, and the family pays no inheritance tax at all. The catch: below £1 million there is no tax to "
             "share a fall in house prices, so a cold snap costs the family the full amount, and paying the interest "
             "matters more. The £50,000 gap is a margin of safety in case the valuation is out, and the "
             "margin costs the family £50,000, because below £1 million there is no inheritance tax left to save.",
             ["ihta8A", "ihtm46040", "steve_hip3_example", "steve_paper5"]),
            ("What is the mansion tax, and can it be deferred?",
             "The mansion tax is the government's High Value Council Tax Surcharge. From April 2028, owners of homes in "
             "England worth £2 million or more, valued at April 2026, will pay a yearly charge on top of their council "
             "tax: £2,500 from £2 million, £3,500 from £2.5 million, £5,000 from £3.5 million and £7,500 from "
             "£5 million, going up each year with inflation from 2029-30. It is charged on the value of the house, "
             "with nothing taken off for a mortgage, so a smart home income plan can bring her estate under £2 million "
             "for inheritance tax and she still pays the surcharge on her £2.5 million house. On 28 October 2026 the "
             "government confirmed that an owner can defer it if household income is £35,000 or less, or savings are "
             "£16,000 or less, or someone in the household meets the disability rules. Interest is added, and the "
             "bill is paid when the house changes hands. The law will be in the Finance Bill 2026-27, and the rate of "
             "interest has not been set yet.",
             ["hvcts2026", "budget2026_ootlar"]),
            ("Is deferring the mansion tax better than a smart home income plan?",
             "Deferring the mansion tax only puts the bill off, with interest. Ten years at £3,500 is £35,000 before "
             "interest and inflation, taken out of the house when she dies, and to qualify she has to keep her income "
             "or her savings low. With a smart home income plan, her annuity income is well over £35,000 and her "
             "savings are over £16,000, so she would not qualify to defer: she pays the surcharge out of her income "
             "instead, and spends the rest. Both plans build up a debt against her house. Only one gives her an "
             "income to live on now.",
             ["hvcts2026", "steve_hip3_example"]),
            ("How could an 85-year-old spend the income?",
             "The income has to be spent, or given away, for the plan to work: if she saves it, it goes back into her "
             "estate. In Steve's last video, £500,000 bought Mrs Miggins a purchased life annuity of £76,747.44 a year, "
             "in an illustration dated 12 October 2026: £6,356.13 a month after the tax deducted, on 2026/27 rules. "
             "Budget 2026 set the basic rate on savings income at 24% from 6 April 2027, so the tax on the taxable "
             "part goes up by about £8 a month. Be careful with giving it away: most of each payment is her own "
             "capital coming back, and under section 21(3) of the Inheritance Tax Act 1984 that part is not income for "
             "the normal expenditure out of income exemption, so gifts of it come under the seven year rule. At 85, "
             "living alone in a big house, many people need some live-in care, which costs about £1,200 to £1,750 a "
             "week through an agency in 2026. The care can come from the family: pay for real care at the going rate "
             "is not a gift for inheritance tax, under section 10 of the Inheritance Tax Act 1984. It is taxable "
             "income for the carers, and they can pay some of it into a pension. It has to be real work, written "
             "down, at the going rate, and paid by bank transfer. Paying family carers can make her an employer, with "
             "payroll, National Insurance and pension duties, and pension money is locked away until 57 from April 2028.",
             ["q_aviva_pla", "budget2026_annexA", "ihta21_134", "ihtm14250", "ihta3A", "trustontap2026", "ihta10",
              "govuk_employ_home", "fa2022s10"]),
            ("What are the risks, and who does a smart home income plan not suit?",
             "Not every lifetime mortgage lets you pay in some years and not others, and the plan only works with one "
             "that does. After the 30 day cancellation period, the annuity cannot be cashed in. The income is level, "
             "and prices will rise. In a year when the interest rolls up, the debt grows, with interest on interest, "
             "and in England the home income plan rule for care fees only ignores interest that is actually paid: "
             "the Income Support (General) Regulations 1987, Schedule 9, paragraph 17, carried across by England's "
             "care charging regulations of 2014. It needs an adviser, a fresh valuation and an honest look at the "
             "dial every year: set and forget will not do. It does not suit anyone in poor health, because purchased "
             "life annuities are not offered on impaired life terms; younger people, because the annuity pays less; "
             "or anyone who would rather downsize. The lifetime mortgage's no negative equity guarantee means the "
             "estate can never owe more than the house sells for.",
             ["erc_repay", "cobs152", "is1987s9p17", "care2014s1p20", "steve_market", "erc"]),
            ("So, can a smart home income plan cut inheritance tax?",
             "Yes. For an estate a little over £2 million, every £1 it brings the estate down saves 60p in tax, on "
             "2026/27 rules. But the family still inherits less, because the money has been spent. With the mansion "
             "tax deferral, she qualifies by staying poor, the government sets the interest rate, and the bill lands "
             "when the house changes hands. With a smart home income plan, she sets the temperature, she checks it "
             "once a year with her adviser, and she spends the income now. Tax rules can change, and how they apply "
             "depends on your own circumstances. This is education only. It is not advice.",
             ["ihta8D", "steve_hip3_example", "hvcts2026"]),
            ("Who called inheritance tax a voluntary levy paid by those who distrust their heirs?",
             "Roy Jenkins, in the House of Commons on 19 March 1986, in the debate on the 1986 Budget. That "
             "Budget took most lifetime gifts out of capital transfer tax, which he saw as a return to death "
             "duties. Of that tax he said: \"If people die old, it is, broadly speaking, a voluntary levy paid by "
             "those who distrust their heirs more than they dislike the Inland Revenue.\" The words are in "
             "Hansard, volume 94, column 325. The Finance Act 1986 renamed capital transfer tax as inheritance "
             "tax.",
             ["hansard1986", "fa1986s100", "ihta3A"]),
        ],
        "articles": [
            ("mansion", "The mansion tax deferral scheme against a smart home income plan: who holds the dial, and "
                        "who pays the interest."),
            ("taboo", "HIP 2.0: Mrs Miggins, 85, a lifetime mortgage that buys a purchased life annuity."),
        ],
        "related": [("Previous video", "equity-release-and-inheritance-tax",
                     "Can equity release reduce inheritance tax? UK worked example")],
        "legislation": "Inheritance Tax Act 1984, s.3A, s.8A, s.8D, s.10 and s.21(3); Finance Act 2026, ss.66 to 71; "
                       "Finance Act 2022, s.10; Income Tax (Trading and Other Income) Act 2005, ss.717 to 724; Income "
                       "Support (General) Regulations 1987, Sch. 9, para. 17; Care and Support (Charging and Assessment "
                       "of Resources) Regulations 2014, Sch. 1, para. 20.",
        "notes": [
            {"phrase": "when talking about inheritance tax,",
             "kind": "Source note",
             "date": date(2026, 10, 29),
             "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325, in the debate on the 1986 "
                     "Budget. That Budget took most lifetime gifts out of capital transfer tax, which Roy Jenkins "
                     "saw as a return to death duties, and the Finance Act 1986 renamed the tax inheritance tax. "
                     "His words: \"If people die old, it is, broadly speaking, a voluntary levy paid by those who "
                     "distrust their heirs more than they dislike the Inland Revenue.\"",
             "sources": ["hansard1986", "fa1986s100"]},
        ],
        "transcript_file": "v5_transcript.tsv",
        "keywords": ["smart home income plan", "HIP 3.0", "home income plan", "equity release inheritance tax",
                     "residence nil rate band taper", "£2 million inheritance tax", "mansion tax",
                     "High Value Council Tax Surcharge deferral", "purchased life annuity", "lifetime mortgage"],
    },
]

# The equity release video replaces the home page's last-updated date, and the whole of life page gains a
# "Next video" link.
TODAY = max(TODAY, date.fromisoformat(ER_VIDEO_RELEASE))
for _v in VIDEOS:
    if _v["slug"] == "whole-of-life-assurance":
        _v["related"] = _v["related"] + [("Next video", "equity-release-and-inheritance-tax",
                                          "Can equity release reduce inheritance tax? UK worked example")]
        _v["modified"] = ER_VIDEO_RELEASE


# The smart home income plan video (video 5) moves the home page date on, the equity release page gains a "Next video"
# link, and Budget 2026 (28 October 2026) changed the April 2027 savings basic rate from 22% to 24%.
TODAY = max(TODAY, date.fromisoformat(HIP3_VIDEO_RELEASE))
for _v in VIDEOS:
    if _v["slug"] == "equity-release-and-inheritance-tax":
        _v["related"] = _v["related"] + [("Next video", "smart-home-income-plan",
                                          "What is a smart home income plan? UK inheritance tax explained")]
        _v["modified"] = HIP3_VIDEO_RELEASE
        _old_kf = ("bill. From 6 April 2027 the basic rate on savings income goes up to 22%, about £4 a month more if "
                   "all of the taxable slice is taxed at that rate.")
        _new_kf = ("bill. Budget 2026, on 28 October 2026, set the basic rate on savings income at 24% from 6 April "
                   "2027, about £8 a month more if all of the taxable slice is taxed at that rate.")
        _kf = []
        for _t, _src in _v["key_facts"]:
            if _old_kf in _t:
                _t = _t.replace(_old_kf, _new_kf)
                _src = [x for x in _src if x != "fa2026s5"] + ["budget2026_annexA"]
            _kf.append((_t, _src))
        assert _kf != _v["key_facts"], "savings rate key fact not found"
        _v["key_facts"] = _kf
        _old_fq = ("From 6 April 2027, the basic rate on savings income goes up to 22%. If all of the taxable slice is "
                   "taxed at that rate, that is about £4 a month more.")
        _new_fq = ("Budget 2026, on 28 October 2026, set the basic rate on savings income at 24% from 6 April 2027. "
                   "If all of the taxable slice is taxed at that rate, that is about £8 a month more.")
        _fq = []
        for _q, _t, _src in _v["faq"]:
            if _old_fq in _t:
                _t = _t.replace(_old_fq, _new_fq)
                _src = [x for x in _src if x != "fa2026s5"] + ["budget2026_annexA"]
            _fq.append((_q, _t, _src))
        assert _fq != _v["faq"], "savings rate answer not found"
        _v["faq"] = _fq
        _v["notes"] = _v["notes"] + [
            {"phrase": "From 6 April 2027, the basic rate on savings income goes up to 22%.",
             "kind": "Correction",
             "date": date(2026, 10, 29),
             "text": "Recorded on 24 October 2026, when the planned rate was 22% (Finance Act 2026, s.5). Budget 2026, "
                     "on 28 October 2026, set the basic rate on savings income at 24% from 6 April 2027. On the "
                     "illustration, that is about £8 a month more tax, not about £4, if all of the taxable slice is "
                     "taxed at that rate.",
             "sources": ["budget2026_annexA", "fa2026s5"]},
        ]

# Drop links to guides that are not in this build (drafts), and keep those pages' dates as they were.
_LIVE_GUIDE_SLUGS = {g["slug"] for g in GUIDES}
for _v in VIDEOS:
    if _v.get("guide") and _v["guide"][0] not in _LIVE_GUIDE_SLUGS:
        del _v["guide"]
        if "modified_without_guide" in _v:
            _v["modified"] = _v["modified_without_guide"]

# What changed on each page at the 1 October 2026 review, shown on the corrections page.
CORRECTIONS_LOG = [
    ("3 October 2026", "A new evidence page was published, and the nominees' pages now link to it. No answers "
                       "changed.", [
        ("nominees-annuity/quotations", [
            "Published: an evidence extract for the two nominees' annuity quotations used on this site. It sets out "
            "the figures and terms each insurer quoted, what each was asked for, how long the second life's income "
            "lasts and what was withheld. The quotations have expired and are not current offers.",
        ]),
        ("nominees-annuity", [
            "The Provider evidence source for the two quotations now links to the evidence page, in the source "
            "lists and the structured data. Nothing else changed.",
        ]),
        ("nominees-annuity/guide", [
            "The Provider evidence source for the two quotations now links to the evidence page, in the source "
            "lists and the structured data. No answers changed.",
        ]),
    ]),
    ("3 October 2026", "Further corrections: fixed the sources page's original publication date at 1 October "
                       "2026; aligned the pensions video-page and description summaries with the guide's "
                       "exclusion conditions, spouse-exemption conditions and worked-example assumptions; "
                       "clarified the pension-asset estimate and dated quotation wording; retained the nominees' "
                       "guide's contractual and lifetime-transfer qualifications in the shorter video-page "
                       "answers; and added the nominees' guide link to the video's description. The guides' "
                       "existing answers and the recorded transcript text were not changed. New dated transcript "
                       "annotations identify the clarifications. In the same release, the pensions page and its "
                       "video description now describe the worked example as a severe, assumption-dependent "
                       "illustration rather than saying most families will pay far less; the home page "
                       "introduction and the pensions page description no longer say pensions come into "
                       "inheritance tax for the first time; and the nominees' video description now says when "
                       "the annuity income is taxable.", []),
    ("3 October 2026", "Two new pages were published, and the existing pages gained links to them. No answers on "
                       "the existing pages were changed.", [
        ("pensions-and-inheritance-tax-from-april-2027/guide", [
            "Published: Pensions and inheritance tax from April 2027: every question answered. A guide of 28 "
            "questions drawn from Steve's LinkedIn articles and the video, each answer with its sources, checked "
            "against the Finance Act 2026, the information regulations made in July 2026 (SI 2026/818) and HMRC's "
            "technical notes of May and August 2026.",
        ]),
        ("pensions-and-inheritance-tax-from-april-2027", [
            "Guide links were added near the top, below the questions and under the related articles. Apart from "
            "the site-wide navigation and author updates listed below, the existing answers and transcript were "
            "unchanged.",
        ]),
        ("nominees-annuity", [
            "The guide link was also added near the top, after the short answer. Apart from the site-wide "
            "navigation and author updates listed below, the existing answers and transcript were unchanged.",
        ]),
        ("nominees-annuity/guide", [
            "The introduction now also gives the question in everyday terms: whether a pension annuity can keep "
            "paying a son, daughter or grandchild after the parent dies. The page's HTML title is now "
            "'Nominees' annuity: UK rules and inheritance tax from 2027'. No answers changed.",
        ]),
        ("", [
            "An About page was added, linked from the menu, the footer and the author box on every page.",
        ]),
    ]),
    ("2 October 2026", "A new page was published. Later the same day, after a further review, the published page "
                       "was corrected. The corrections are listed below. No answers on the video pages were changed.", [
        ("nominees-annuity/guide", [
            "Published: The nominees' annuity: every question answered. A guide of 25 questions drawn from Steve's "
            "four LinkedIn articles on the subject and the video, each answer with its sources. Steve's reading of the "
            "gift question is labelled as his analysis, with HMRC's published position beside it.",
            "Corrected the same day: the answer to 'Who can be a nominee?' used to say that a scheme administrator "
            "can only nominate where the member has left no dependant and made no nomination of their own. It now "
            "follows the Act: a scheme administrator's nomination only counts while there is no dependant and no "
            "individual or charity nominated by the member for the relevant benefits (Finance Act 2004, Sch. 28, "
            "para. 27A(2)).",
            "Corrected the same day: the answer to 'How can the seven-year risk be covered?' used to begin 'Life "
            "assurance can provide money following a covered death.' It now says that the relevant cover is on the "
            "member's life, and that a policy held in a suitable trust can provide money to the trustees outside the "
            "member's estate. Sections 263 and 268 of the Inheritance Tax Act 1984 and HMRC's manual at IHTM20211 "
            "were added to its sources.",
            "Corrected the same day: the Supreme Court judgment in HMRC v Parry was labelled Law and is now labelled "
            "Case law, and the worked example behind the £516,000 figure is now linked from the answer that uses it.",
        ]),
        ("nominees-annuity", [
            "A link to the full guide was added below the questions. Nothing else changed.",
        ]),
    ]),
    ("1 October 2026", "All three video pages were reviewed against the law and HMRC's published guidance. These are the changes.", [
        ("nominees-annuity", [
            "The answer to 'Is the income from a nominees' annuity taxable?' used to begin 'Yes'. It now explains "
            "that the income is taxable where the member dies at 75 or over, as in the example, and can be paid "
            "free of income tax where the member dies under 75 (Income Tax (Earnings and Pensions) Act 2003, "
            "s.646B(3)).",
            "The page now makes clear that it is about the nominees' annuity bought in the member's lifetime, which "
            "is the version excluded from inheritance tax, and that nominees' annuities can also be bought after "
            "the member's death by a different route. It also explains that the related annuity can be a separate "
            "contract bought within 7 days of the member's own annuity.",
            "Paragraph 27A of Schedule 28 to the Finance Act 2004, which defines a nominee, was said to have been "
            "inserted by the Finance Act 2015. It was inserted by the Taxation of Pensions Act 2014. The Finance "
            "Act 2015 inserted paragraph 27AA.",
            "The question whether buying one is a gift is labelled as Steve's analysis, with HMRC's technical note "
            "quoted alongside, and the £50,000 figure is described as an illustration, not the statutory valuation.",
            "The nominee's minimum age is stated as 40 or over throughout, tied to the insurers' answers in August "
            "2026.",
            "Dated notes were added to the transcript on the definition, the nominee's age, the separate-contract "
            "route, the after-death route and income tax.",
        ]),
        ("pensions-and-inheritance-tax-from-april-2027", [
            "The worked example now lists all of its assumptions, including the transferred nil rate bands, the "
            "home passing to direct descendants, and Amy drawing £24,000 a year for 15 years.",
            "The question 'Can inheritance tax on a £500,000 pension really cost more than the pension itself?' is "
            "now 'Can the combined family tax cost of a £500,000 pension be more than the pension itself?', because "
            "the £516,000 includes income tax and is not all taken from the pension.",
            "The exclusion for dependants' scheme pensions is now described the same way everywhere: it is not "
            "limited to defined benefit schemes.",
            "Paying the inheritance tax straight from the pension is shown as an option that the example uses, not "
            "a rule.",
            "The source of the £1 trillion estimate is given, and dated notes were added to the transcript on the "
            "same points.",
        ]),
        ("whole-of-life-assurance", [
            "'The trust gets back more than is paid in unless the life assured lives to nearly 102' is now tied to "
            "the particular age-75 quotation, with the warning that total premiums can exceed the payout.",
            "The page now names the type of policy it describes, a conventional policy with guaranteed, "
            "non-reviewable premiums, and says that 'the premiums are not lost' does not mean they are refunded.",
            "Premiums paid into a trust are now explained as gifts that are exempt only where an exemption "
            "applies, and the example's assumption that they qualify is stated.",
            "The 60% comparison now carries its assumptions, and the history of the 1980s is labelled as Steve's "
            "experience.",
            "Dated notes were added to the transcript on the same points.",
        ]),
        ("", [
            "Every answer now has a Sources line linking to the law on legislation.gov.uk and to HMRC's guidance "
            "on GOV.UK, with each source labelled.",
            "This page was added.",
        ]),
    ]),
]

if WOL_GUIDE_IN_BUILD:
    CORRECTIONS_LOG.insert(0, (f"{date.fromisoformat(WOL_GUIDE_RELEASE).day} "
                               f"{date.fromisoformat(WOL_GUIDE_RELEASE):%B %Y}",
                               "A new guide was published, and the whole of life video page gained links to it. "
                               "No answers on the existing pages were changed.", [
        (WOL_GUIDE_SLUG, [
            "Published: Whole of life assurance: every question answered. A guide of 32 questions drawn from Steve's "
            "LinkedIn articles and the video, each answer with its sources: premiums, insurable interest, trusts and "
            "inheritance tax, the tax on the payout, a dated example quotation and the history.",
        ]),
        ("whole-of-life-assurance", [
            "Guide links were added near the top, below the questions and under the related articles. The existing "
            "answers, key facts and transcript were unchanged.",
        ]),
    ]))

CORRECTIONS_LOG.insert(0, ("24 October 2026",
                           "A new video page was published, and the equity release guide and the whole of life video "
                           "page gained links to it. One answer in the equity release guide was reworded to match "
                           "the video. No figures changed.", [
    ("equity-release-and-inheritance-tax", [
        "Published: Can equity release reduce inheritance tax? UK worked example. The page has the short answer, key "
        "facts, 13 questions with their sources and the full transcript. A dated source note beside Roy Jenkins's "
        "words gives the Hansard reference.",
    ]),
    ("equity-release-and-inheritance-tax/guide", [
        "A link to the new video was added near the top. The guide now uses the name HIP 2.0 the way the video "
        "does: HIP 2.0 is the plan itself, the original home income plan with today's protections, and the version "
        "where the interest rolls up is HIP 2.0 with the interest rolled up. This changed the list at the top and "
        "the answer to What is HIP 2.0? No figures changed, and the other answers were unchanged.",
    ]),
    ("whole-of-life-assurance", [
        "A Next video link was added. The answers, key facts and transcript were unchanged.",
    ]),
]))

CORRECTIONS_LOG.insert(0, ("29 October 2026",
                           "A new video page was published, and the equity release video page gained a link to it. "
                           "Budget 2026 changed the April 2027 savings basic rate from 22% to 24%, so one key fact and "
                           "one answer on the equity release video page, and one answer in the equity release guide, "
                           "were updated. No other figures changed.", [
    ("smart-home-income-plan", [
        "Published: What is a smart home income plan? UK inheritance tax explained. The page has the short answer, key "
        "facts, 13 questions with their sources and the full transcript. A dated source note beside Roy Jenkins's "
        "words gives the Hansard reference.",
    ]),
    ("equity-release-and-inheritance-tax", [
        "A Next video link was added. Budget 2026, on 28 October 2026, set the basic rate on savings income at 24% "
        "from 6 April 2027, not 22%, so the key fact and the answer on how purchased life annuity income is taxed now "
        "say 24% and about £8 a month, not about £4. The video and its transcript were recorded on 24 October 2026 "
        "and still say 22%: a dated correction note sits beside those words.",
    ]),
    ("equity-release-and-inheritance-tax/guide", [
        "The answer on what changes in April 2027 now says 24% and about £8 a month more tax, not 22% and about £4, "
        "after Budget 2026. The other answers were unchanged.",
    ]),
]))

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


# ---- Video 6 ----
SOURCES.update({
    "itepa579CZA": ("Law", "Income Tax (Earnings and Pensions) Act 2003, s.579CZA", f"{LEG}/ukpga/2003/1/section/579CZA"),
    "ihtm17071": ("HMRC", "HMRC Inheritance Tax Manual, IHTM17071",
                  "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm17071"),
    "hmrc_policy2025": ("HMRC", "HMRC policy paper: Inheritance Tax on unused pension funds and death benefits, 26 November 2025",
                        "https://www.gov.uk/government/publications/inheritance-tax-unused-pension-funds-and-death-benefits/"
                        "inheritance-tax-unused-pension-funds-and-death-benefits"),
    "v6_example": ("Steve's analysis", "The Miggins worked example in video 6: arithmetic on the stated assumptions", None),
})

V6_VIDEO_RELEASE = "2026-11-03"
V6_VIDEO_PUBLISHED_ISO = "2026-11-03T17:34:51+00:00"  # went Public on YouTube 3 November 2026, 17:34:51 UK
V6_VIDEO_ID = "VIgCxPcDMRk"

V6_ENTRY = {
        "slug": "how-much-of-my-pension-will-be-taxed-when-i-die",
        "id": V6_VIDEO_ID,
        "number": 6,
        "title": "How much of my pension will be taxed when I die? A 103% UK example",
        "short_title": "How much of my pension will be taxed when I die?",
        "seo_title": "How much of my pension will be taxed when I die? A 103% UK example",
        "seo_description": "From 6 April 2027 most unused UK pensions count for inheritance tax. In one made-up family a "
                           "£500,000 pension costs £516,000 in tax: 103%.",
        "meta_description": (
            "How much of your pension will be taxed when you die? From 6 April 2027 most unused UK pensions count for "
            "inheritance tax, and at 75 or over your family pays income tax too. A worked example where a £500,000 "
            "pension costs £516,000 in tax (103%), the sharing rule, and how one name on the expression of wish form "
            "could have made it nought. Video, key facts and full transcript by Steve Hunt ACII TEP."
        ),
        "published": V6_VIDEO_RELEASE,
        "modified": V6_VIDEO_RELEASE,
        "published_iso": V6_VIDEO_PUBLISHED_ISO,
        "seconds": 1030,
        "duration_iso": "PT17M10S",
        "duration_text": "17 min",
        "as_at": "2 November 2026",
        "reviewed_date": date(2026, 11, 3),
        "short_answer": [
            "How much of your pension is taxed when you die depends on two things: when you die, and how old you are. "
            "From 6 April 2027, in the UK, most pensions you have not spent count as part of your estate for "
            "inheritance tax. If you die at 75 or over, your family also pays income tax on what they draw out.",
            "In Steve's made-up example, with real numbers for the 2026/27 tax year, a £500,000 pension ends up costing "
            "one family £516,000 in tax: 103% of the pension. One name on the expression of wish form, added before "
            "6 April 2027, could have made it nought.",
        ],
        "short_sources": ["ihta150A", "fa2026s66", "fa2026s71", "itepa579CZA", "ihta265", "v6_example"],
        "chapters": [
            (0, "How much of my pension will be taxed when I die?"),
            (46, "The short answer"),
            (106, "Will my pension count for inheritance tax when I die?"),
            (212, "How much inheritance tax will my pension pay?"),
            (278, "Will my family pay income tax on my pension as well?"),
            (340, "How can the tax on a pension come to more than 100%?"),
            (442, "What does the Miggins family actually pay?"),
            (655, "Why is it 103% and not the 67% in the papers?"),
            (743, "Can one name on my expression of wish form change this?"),
            (842, "What's the catch?"),
            (929, "What can I check today?"),
            (980, "Roy Jenkins, and the next question: nominees' annuities"),
        ],
        "key_facts": [
            ("From 6 April 2027, most unused pension funds and pension death benefits count as part of the estate for "
             "inheritance tax. The Finance Act 2026 added section 150A to the Inheritance Tax Act 1984, which calls them "
             "notional pension property. Death in service lump sums and some pensions paid to dependants are excluded.",
             ["ihta150A", "fa2026s66", "fa2026s71", "tn"]),
            ("A pension that goes to a husband, wife, civil partner or charity is normally free of inheritance tax "
             "(sections 18 and 23). Tax may then be due when the second of the couple dies.",
             ["ihta18", "ihta23"]),
            ("The pension pays its share of the whole estate's tax bill, in proportion to its value (section 265). "
             "Steve calls this the sharing rule. The executors, or the family, can ask the provider to pay the "
             "pension's share with a payment notice under section 226B: within 35 days, and only if the share is "
             "£1,000 or more.",
             ["ihta265", "ihta226B", "tn2_amount"]),
            ("If the person dies at 75 or over, the family pays income tax at their own rate on what they draw "
             "(Income Tax (Earnings and Pensions) Act 2003, section 579CZA covers the under 75 exemption). The "
             "inheritance tax paid out of the pension is not taxed again as income (section 567B).",
             ["itepa579CZA", "ptm072430", "itepa567B"]),
            ("HMRC estimates that in 2027/28 about 10,500 estates will pay inheritance tax that would not have before, "
             "and about 38,500 will pay more: 49,000 estates in the first year.",
             ["hmrc_policy2025"]),
            ("While Mum is alive, the trustees can only pay a grown-up child a pension in their own name if the child "
             "is named on the form (Finance Act 2004, Schedule 28, paragraph 27A). Changing a form that does not bind "
             "the trustees is not a gift for inheritance tax (IHTM17052 and IHTM17071).",
             ["fa2004p27A", "ihtm17052", "ihtm17071"]),
        ],
        "assumptions": (
            "The Miggins family are made up, but their numbers are real. Mr Miggins is 70, seriously ill, with a "
            "£500,000 personal pension he has never touched. He dies in January 2027 aged 71; his form says \"Wife\". "
            "Mrs Miggins leaves the money in the pension and dies in 2029 aged 76. Her other estate is £2 million, most "
            "of it the house, which goes to their daughter Amy. She has her own and her husband's full nil rate bands "
            "and residence nil rate bands. Amy is 45, lives in England, earns £100,000 and draws £24,000 a year for 15 "
            "years. The tax figures use UK rules and bands for 2026/27, with no growth. Scottish income tax rates are "
            "different."
        ),
        "faq": [
            ("How much of my pension will be taxed when I die?",
             "It depends on when you die and how old you are. From 6 April 2027 most unused UK pensions count for "
             "inheritance tax, and if you die at 75 or over your family also pays income tax on what they draw. In "
             "Steve's made-up example, with real 2026/27 numbers, a £500,000 pension costs one family £516,000 in tax, "
             "or 103%.",
             ["ihta150A", "fa2026s71", "itepa579CZA", "v6_example"]),
            ("Will my pension count for inheritance tax when I die?",
             "Yes, if you die on or after 6 April 2027. Most pensions you have not spent count in your estate, "
             "including money in drawdown you have not taken out. Before that date most pensions where the trustees "
             "decide who is paid sit outside your estate. This is about personal and workplace pension pots; the State "
             "Pension works differently. A pension that goes to a husband, wife, civil partner or charity is normally "
             "free of inheritance tax.",
             ["ihta150A", "fa2026s66", "fa2026s71", "ihta18", "ihta23", "tn"]),
            ("How much inheritance tax will my pension pay?",
             "Your pension pays its share of the whole estate's tax bill, in proportion to its value, under section 265 "
             "of the Inheritance Tax Act 1984. If your pension is one fifth of your estate, it pays one fifth of the "
             "bill. HMRC's Technical Note 2 (27 August 2026) says the same. The provider pays the pension's share "
             "within 35 days of a payment notice, if it is £1,000 or more.",
             ["ihta265", "ihta226B", "tn2_amount"]),
            ("Will my family pay income tax on my pension as well?",
             "Yes, if you die at 75 or over. Money drawn from an inherited pension is tax free if the person it came "
             "from died under 75; if they died at 75 or over, every pound drawn counts as the family member's own "
             "taxable income. At the Budget on 28 October 2026 the government said it is removing the old two-year "
             "time limit for payments from that date; the law is still to come.",
             ["itepa579CZA", "ptm072430", "itepa567B", "budget2026_ootlar"]),
            ("How can the tax on a pension come to more than 100%?",
             "In Steve's example Mr Miggins dies in January 2027 at 71, with \"Wife\" on his form, so there is no tax "
             "then. Mrs Miggins leaves the money in the pension and dies in 2029 at 76. Now her inherited pension "
             "counts in her estate, which HMRC's Technical Note 2 confirms, and because she died over 75 their "
             "daughter Amy pays income tax on every pound she draws.",
             ["tn2_beneficiary", "ihta150A", "itepa579CZA", "v6_example"]),
            ("What does the Miggins family actually pay?",
             "£516,000 on a £500,000 pension: £300,000 of extra inheritance tax and £216,000 of income tax. With the "
             "pension her estate is £2.5 million, so £250,000 of residence nil rate band is lost (section 8D) and the "
             "tax rises from £400,000 to £700,000. The pension pays one fifth, £140,000, leaving £360,000 for Amy. "
             "Drawing £24,000 a year on top of £100,000, she pays an effective 60% (Income Tax Act 2007, section 35): "
             "£216,000.",
             ["ihta8D", "ihta265", "ita35", "itrates", "v6_example"]),
            ("Why is it 103% and not the 67% in the papers?",
             "Most headlines take 40% inheritance tax off the pension, then 45% income tax off what is left: 67%. Here "
             "three things work together: the £2 million taper, Amy's 60% rate and the sharing rule. The pension added "
             "£300,000 to the bill but paid only £140,000, so £160,000 more was left in it, and Amy pays 60% on that "
             "too. If the pension had paid the full £300,000, the total would be £420,000, or 84%.",
             ["ihta8D", "ihta265", "ita35", "v6_example"]),
            ("Can one name on my expression of wish form change this?",
             "Yes, if you die before 6 April 2027 and under 75. While your wife is alive, the trustees can only pay a "
             "grown-up child a pension in their own name if you named them on the form. With \"Amy, daughter, 10%\" "
             "added, the trustees could pay Amy directly: no inheritance tax, no income tax, and nothing in Mum's "
             "estate. Changing a form that does not bind the trustees is not a gift for inheritance tax.",
             ["fa2004p27A", "ihtm17052", "ihtm17071", "v6_example"]),
            ("What's the catch?",
             "There are six. The nought needs death before 6 April 2027 and under 75. The trustees decide. Not every "
             "pension offers a pension to a named child. If the children are paid, the husband or wife may get less. "
             "Whatever Amy still has in the pension when she dies counts in her own estate. And the 103% depends on "
             "the numbers; Scottish income tax rates are different.",
             ["fa2004p27A", "ihta150A", "fa2026s71", "v6_example"]),
            ("What can I check today?",
             "Check who is named on your expression of wish form for every pension you have. Ask your provider for a "
             "copy, ask whether they can pay your children a pension in their own name, not just a lump sum, and "
             "follow your provider's form.",
             ["fa2004p27A", "v6_example"]),
        ],
        "articles": [],
        "related": [("Previous video", "smart-home-income-plan",
                     "What is a smart home income plan? UK inheritance tax explained"),
                    ("Earlier video", "pensions-and-inheritance-tax-from-april-2027",
                     "How will your pension be taxed when you die after April 2027?"),
                    ("Next question", "nominees-annuity",
                     "Nominees' annuity: what is it, how does it work, and what's the catch?")],
        "legislation": "Inheritance Tax Act 1984, s.8D, s.18, s.23, s.150A, s.226B and s.265; Finance Act 2026, ss.66 to "
                       "71; Income Tax (Earnings and Pensions) Act 2003, ss.567B, 579A and 579CZA; Income Tax Act 2007, "
                       "s.35; Finance Act 2004, Sch. 28, para. 27A.",
        "notes": [
            {"phrase": "will die before April 2027.",
             "kind": "Note",
             "date": date(2026, 11, 3),
             "text": "The time limit is for the nought in this video: it needs the person to die before 6 April 2027 "
                     "and under 75. From 6 April 2027, most unused pensions count in the estate for inheritance tax.",
             "sources": ["ihta150A", "fa2026s71"]},
            {"phrase": "when he was talking about inheritance tax,",
             "kind": "Source note",
             "date": date(2026, 11, 3),
             "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325, in the debate on the 1986 "
                     "Budget. His words: \"If people die old, it is, broadly speaking, a voluntary levy paid by those "
                     "who distrust their heirs more than they dislike the Inland Revenue.\"",
             "sources": ["hansard1986", "fa1986s100"]},
        ],
        "transcript_file": "v6_transcript.tsv",
        "keywords": ["pensions and inheritance tax", "inheritance tax on pensions 2027", "pension death benefits tax",
                     "expression of wish form", "pension age 75 rule", "sharing rule section 265",
                     "residence nil rate band taper", "103% tax on a pension", "notional pension property"],
}
VIDEOS.append(V6_ENTRY)

# Video 6 (pensions, the 103% example) moves the home page date on, and the smart home income plan page gains a
# "Next video" link.
TODAY = max(TODAY, date.fromisoformat(V6_VIDEO_RELEASE))
for _v in VIDEOS:
    if _v["slug"] == "smart-home-income-plan":
        _v["related"] = _v["related"] + [("Next video", "how-much-of-my-pension-will-be-taxed-when-i-die",
                                          "How much of my pension will be taxed when I die? A 103% UK example")]
        _v["modified"] = V6_VIDEO_RELEASE


# ---- Video 7 ----
SOURCES.update({
    "fa2004s278B": ("Law", "Finance Act 2004, s.278B", f"{LEG}/ukpga/2004/12/section/278B"),
    "itepa579A": ("Law", "Income Tax (Earnings and Pensions) Act 2003, s.579A", f"{LEG}/ukpga/2003/1/section/579A"),
    "itepa579D": ("Law", "Income Tax (Earnings and Pensions) Act 2003, s.579D", f"{LEG}/ukpga/2003/1/section/579D"),
    "ihta12": ("Law", "Inheritance Tax Act 1984, s.12", f"{LEG}/ukpga/1984/51/section/12"),
    "v7_example": ("Steve's analysis", "The Mr Miggins worked example in video 7: arithmetic on the stated assumptions", None),
})

V7_VIDEO_RELEASE = "2026-11-18"
V7_VIDEO_PUBLISHED_ISO = "2026-11-18T19:07:00+00:00"  # went Public on YouTube 18 November 2026, 19:07 UK
V7_VIDEO_ID = "IBs2DcZ0LQ8"
V7_TITLE = "What is a nominees' annuity? Inheritance tax from April 2027"

V7_ENTRY = {
        "slug": "what-is-a-nominees-annuity",
        "id": V7_VIDEO_ID,
        "number": 7,
        "title": V7_TITLE,
        "short_title": "What is a nominees' annuity?",
        "seo_title": V7_TITLE,
        "seo_description": "A nominees' annuity is an income for life paid to someone you choose after you die. Bought "
                           "with your own annuity, it is left out of pension inheritance tax.",
        "meta_description": (
            "What is a nominees' annuity? A pension income for life paid to someone you choose after you die, also "
            "called a non-dependent annuity. From 6 April 2027 a nominees' annuity bought together with your own "
            "lifetime annuity is left out of the UK inheritance tax charge on pensions. The income tax rules, a worked "
            "example, the six catches and the open question of whether buying one is a gift. Video, key facts and "
            "full transcript by Steve Hunt ACII TEP."
        ),
        "published": V7_VIDEO_RELEASE,
        "modified": V7_VIDEO_RELEASE,
        "published_iso": V7_VIDEO_PUBLISHED_ISO,
        "seconds": 894,
        "duration_iso": "PT14M54S",
        "duration_text": "15 min",
        "as_at": "18 November 2026",
        "reviewed_date": date(2026, 11, 18),
        "guide": ("nominees-annuity/guide", "The nominees' annuity: every question answered"),
        "short_answer": [
            "A nominees' annuity is a pension income for life, paid by an insurance company to someone you choose "
            "after you die, such as a grown-up son or daughter. Some insurers call it a non-dependent annuity, also "
            "spelt non-dependant annuity.",
            "In the UK, from 6 April 2027, a nominees' annuity bought together with your own lifetime annuity is left "
            "out of the new inheritance tax charge on pensions. Your son or daughter still pays income tax on it, "
            "unless you die before 75.",
        ],
        "short_sources": ["fa2004p27AA", "ihta150A", "fa2026s66", "fa2026s71", "itepa579A", "itepa646B"],
        "chapters": [
            (0, "Can a nominees' annuity cut your inheritance tax bill?"),
            (26, "The short answer"),
            (63, "What is a nominees' annuity?"),
            (146, "Is a non-dependent annuity the same as a nominees' annuity?"),
            (191, "What changes for pensions and inheritance tax on 6 April 2027?"),
            (311, "Is a nominees' annuity free of inheritance tax from April 2027?"),
            (388, "What does bought together mean?"),
            (429, "Does my son or daughter pay income tax on a nominees' annuity?"),
            (504, "What do the numbers look like?"),
            (617, "What are the catches?"),
            (680, "Is buying a nominees' annuity a gift for inheritance tax?"),
            (773, "What are the three questions to keep apart?"),
            (849, "Roy Jenkins, and the next question: whole of life assurance"),
        ],
        "key_facts": [
            ("A nominees' annuity is an annuity paid to a nominee of a pension member: someone the member chooses who "
             "is not a dependant. It is defined in the Finance Act 2004, Schedule 28, paragraph 27AA. In pension law "
             "the dependants are a husband, wife or civil partner, a child under 23, or someone who depended on the "
             "member for money (paragraph 15).",
             ["fa2004p27AA", "fa2004p15"]),
            ("Paragraph 27AA allows two ways of buying one: together with the member's own lifetime annuity, while "
             "the member is alive, or after the member's death, with pension money that is left over.",
             ["fa2004p27AA"]),
            ("From 6 April 2027, most unused pension money and most pension death benefits count as part of the "
             "estate for inheritance tax. The Finance Act 2026, section 66, added section 150A to the Inheritance Tax "
             "Act 1984, and section 71 applies it to deaths on or after 6 April 2027.",
             ["ihta150A", "fa2026s66", "fa2026s71"]),
            ("Section 150A(6)(c) leaves out \"a dependants' annuity, or a nominees' annuity, that was purchased "
             "together with a lifetime annuity payable to the member\". A nominees' annuity bought after the member's "
             "death, with leftover pension money, does not get this exclusion.",
             ["ihta150A", "fa2026s66"]),
            ("Bought together means linked when the member's own annuity is bought: one joint life annuity, or two "
             "separate annuities bought no more than seven days apart (Finance Act 2004, section 278B).",
             ["fa2004s278B"]),
            ("If the member dies at 75 or over, the nominee pays income tax on each payment at their own rate (Income "
             "Tax (Earnings and Pensions) Act 2003, sections 579A and 579D). If the member dies before 75, the "
             "payments from a nominees' annuity bought together with the member's own annuity can be free of income "
             "tax (section 646B(3)), subject to conditions.",
             ["itepa579A", "itepa579D", "itepa646B"]),
            ("Whether buying a nominees' annuity is a gift for inheritance tax has no definitive legal answer yet. "
             "The rules that matter are sections 3, 10 and 12(2ZA) of the Inheritance Tax Act 1984. The Supreme Court "
             "case HMRC v Parry [2020] UKSC 35 did not decide the point.",
             ["ihta3", "ihta10", "ihta12", "parry"]),
        ],
        "assumptions": (
            "Mr Miggins and his daughter Amy are made up. The tax rates in their story are real. Mr Miggins is 80 and "
            "a widower, and his estate is already well over his inheritance tax allowances. He wants to leave "
            "£100,000 of pension money to Amy, who pays income tax at 40% on all of it. He dies after 6 April 2027. "
            "The example has no investment growth. How much income a nominees' annuity pays depends on the insurer's "
            "terms on the day the annuity is bought. Income tax rates in Scotland are different."
        ),
        "faq": [
            ("What is a nominees' annuity?",
             "A nominees' annuity is an income for life that is paid to your nominee after you die. It is a pension "
             "death benefit, and it is paid by an insurance company. A nominee is a person you choose who is not "
             "your dependant, most often a grown-up son or daughter. The law that defines a nominees' annuity is the "
             "Finance Act 2004, Schedule 28, paragraph 27AA. It can be bought together with your own lifetime "
             "annuity, or after you die with pension money that is left over.",
             ["fa2004p27AA", "fa2004p15"]),
            ("Is a non-dependent annuity the same as a nominees' annuity?",
             "Yes. A non-dependent annuity is the name some insurers use for a nominees' annuity. It is the same "
             "thing. In pension law, your dependants are your husband, wife or civil partner, a child under 23, or "
             "someone who depended on you for money (Finance Act 2004, Schedule 28, paragraph 15). A nominee is "
             "someone who is not on that list, so an annuity for a nominee is an annuity for a non-dependant.",
             ["fa2004p15", "fa2004p27AA"]),
            ("What changes for pensions and inheritance tax on 6 April 2027?",
             "From 6 April 2027, most unused pension money and most pension death benefits count as part of your "
             "estate for inheritance tax. The Finance Act 2026, section 66, puts a new section 150A into the "
             "Inheritance Tax Act 1984, and section 71 applies the change to deaths on or after 6 April 2027. If your "
             "estate is big enough to pay inheritance tax, the rate on the taxable part is 40%. If you die aged 75 or "
             "over, your son or daughter also pays income tax on the pension money they receive.",
             ["fa2026s66", "ihta150A", "fa2026s71", "ihtasch1", "itepa579A", "itepa567B", "fa2026s70"]),
            ("Is a nominees' annuity free of inheritance tax from April 2027?",
             "A nominees' annuity bought together with your own lifetime annuity is left out of the new pension "
             "inheritance tax charge when you die. A nominees' annuity bought any other way is not. Section "
             "150A(6)(c) of the Inheritance Tax Act 1984 lists \"a dependants' annuity, or a nominees' annuity, that "
             "was purchased together with a lifetime annuity payable to the member\". A nominees' annuity bought "
             "after you die, with your leftover pension money, does not get this exclusion.",
             ["ihta150A", "fa2026s66"]),
            ("What does bought together mean?",
             "Bought together means the nominees' annuity is linked to your own lifetime annuity when you buy it. It "
             "cannot be added years later. The two can be one joint life annuity, or two separate annuities bought no "
             "more than seven days apart (Finance Act 2004, section 278B).",
             ["fa2004s278B", "ihta150A"]),
            ("Does my son or daughter pay income tax on a nominees' annuity?",
             "It depends on your age when you die. If you die aged 75 or over, your son or daughter pays income tax "
             "on each payment, at their own rate, as the payments arrive (Income Tax (Earnings and Pensions) Act "
             "2003, sections 579A and 579D). If you die before 75, the payments from a nominees' annuity bought "
             "together with your own annuity can be free of income tax (section 646B(3)). There are conditions.",
             ["itepa579A", "itepa579D", "itepa646B"]),
            ("What do the numbers look like?",
             "In Steve's made-up example, Mr Miggins is 80 and dies after 6 April 2027 with £100,000 still in his "
             "pension pot. Inheritance tax at 40% takes £40,000 and leaves £60,000. His daughter Amy then pays 40% "
             "income tax on the £60,000, which is £24,000, so she is left with about £36,000. If Mr Miggins had "
             "bought a nominees' annuity for Amy together with his own lifetime annuity, there would be no pension "
             "pot left to tax, and Amy would pay income tax on each payment as it arrives.",
             ["ihta150A", "ihtasch1", "itepa579A", "v7_example"]),
            ("What are the catches?",
             "There are six. The nominees' annuity has to be bought together with your own lifetime annuity. Once "
             "the cooling off period has passed, an annuity usually cannot be changed, cancelled or cashed in. Your "
             "own income is lower. If your son or daughter dies before you, the nominee's part usually just stops, "
             "depending on the contract. Not every annuity provider offers a nominees' annuity, and some insurers "
             "set a minimum age for the nominee. And there is an open legal question about gifts.",
             ["fa2004s278B", "q_age40", "steve_history"]),
            ("Is buying a nominees' annuity a gift for inheritance tax?",
             "There is no definitive legal answer yet. Section 150A deals with what happens when you die. It does "
             "not settle whether buying the nominees' annuity in the first place was a gift, which the Inheritance "
             "Tax Act 1984 calls a transfer of value (section 3(1)). Sections 10 and 12(2ZA) also matter, and the "
             "Supreme Court case HMRC v Parry [2020] UKSC 35 did not decide the point. If buying one were treated as "
             "a gift, the usual seven year rule for gifts would apply (section 3A).",
             ["ihta3", "ihta10", "ihta12", "parry", "ihta3A"]),
            ("What are the three questions to keep apart?",
             "One: is the nominees' annuity counted for inheritance tax when you die? For one bought together with "
             "your own lifetime annuity, the law says no, from 6 April 2027. Two: does your son or daughter pay "
             "income tax on it? Yes if you die at 75 or over, and it can be tax free if you die before 75. Three: "
             "was buying it a gift? The law has not settled that yet.",
             ["ihta150A", "itepa579A", "itepa646B", "ihta3"]),
        ],
        "articles": [
            ("oneword", "The Mr Miggins and Amy nominees' annuity figures."),
            ("jail", "Is buying one a gift? The full detail."),
        ],
        "related": [("Previous video", "how-much-of-my-pension-will-be-taxed-when-i-die",
                     "How much of my pension will be taxed when I die? A 103% UK example"),
                    ("Earlier video", "nominees-annuity",
                     "Nominees' annuity: what is it, how does it work, and what's the catch?"),
                    ("Next question", "whole-of-life-assurance",
                     "Whole of life assurance: what is it, why does a whole generation distrust it, and what has changed?")],
        "legislation": "Finance Act 2004, Sch. 28, paras 15 and 27AA, and s.278B; Inheritance Tax Act 1984, ss.3, 3A, "
                       "10, 12(2ZA) and 150A; Finance Act 2026, ss.66, 70 and 71; Income Tax (Earnings and Pensions) "
                       "Act 2003, ss.567B, 579A, 579D and 646B.",
        "notes": [
            {"phrase": "when he was talking about inheritance tax,",
             "kind": "Source note",
             "date": date(2026, 11, 18),
             "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325, in the debate on the 1986 "
                     "Budget. His words: \"If people die old, it is, broadly speaking, a voluntary levy paid by those "
                     "who distrust their heirs more than they dislike the Inland Revenue.\"",
             "sources": ["hansard1986", "fa1986s100"]},
        ],
        "transcript_file": "v7_transcript.tsv",
        "keywords": ["nominees' annuity", "non-dependent annuity", "non-dependant annuity",
                     "inheritance tax on pensions 2027", "section 150A", "joint life annuity",
                     "pension death benefits", "annuity for a son or daughter"],
}
VIDEOS.append(V7_ENTRY)

# Video 7 (what is a nominees' annuity) moves the home page date on. The video 6 page gains a "Next video" link and
# the first nominees' annuity video page gains a "Newer video" link.
TODAY = max(TODAY, date.fromisoformat(V7_VIDEO_RELEASE))
for _v in VIDEOS:
    if _v["slug"] == "how-much-of-my-pension-will-be-taxed-when-i-die":
        _v["related"] = _v["related"] + [("Next video", "what-is-a-nominees-annuity", V7_TITLE)]
        _v["modified"] = "2026-12-22"  # link to research paper 2026/03 added; no answers changed
        _v["paper_ld"] = PAPER3_LD
        _v["paper_note"] = (f"(Paper 2026/03, Zenodo, 22 December 2026, DOI {PAPER3_DOI}). The paper sets out the sums "
                            "behind the example on this page, and the case against, in more detail.")
    if _v["slug"] == "nominees-annuity":
        _v["related"] = _v["related"] + [("Newer video", "what-is-a-nominees-annuity", V7_TITLE)]
        _v["modified"] = V7_VIDEO_RELEASE

CORRECTIONS_LOG.insert(0, ("18 November 2026",
                           "A new video page was published, and two earlier video pages gained a link to it. No "
                           "answers changed.", [
    ("what-is-a-nominees-annuity", [
        "Published: What is a nominees' annuity? Inheritance tax from April 2027. The page has the short answer, key "
        "facts, 10 questions with their sources and the full transcript. A dated source note beside Roy Jenkins's "
        "words gives the Hansard reference.",
    ]),
    ("how-much-of-my-pension-will-be-taxed-when-i-die", [
        "A Next video link was added. The answers, key facts and transcript were unchanged.",
    ]),
    ("nominees-annuity", [
        "A Newer video link was added. The answers, key facts and transcript were unchanged.",
    ]),
]))

# 19 November 2026: a dated note on the nominee's minimum age (age 40), beside the catch in the video 7 transcript.
V7_AGE_NOTE_DATE = "2026-11-19"
SOURCES.update({
    "v7_age40": ("Provider evidence", "Insurers' written answers on the nominee's minimum age and their reinsurance "
                 "terms, July to October 2026, held on file", None),
})
for _v in VIDEOS:
    if _v["slug"] == "what-is-a-nominees-annuity":
        _v["notes"] = _v["notes"] + [
            {"phrase": "Some insurers also set a minimum age for the nominee.",
             "kind": "Note",
             "date": date(2026, 11, 19),
             "text": "At the time of writing, no annuity provider Steve has checked will take a nominee under age "
                     "40. The law sets no minimum age for a nominee. Steve understands from the insurers that the "
                     "age 40 limit comes from their reinsurance terms, so the limit could change.",
             "sources": ["v7_age40", "fa2004p27A", "fa2004p27AA"]},
        ]
        _v["modified"] = V7_AGE_NOTE_DATE
TODAY = max(TODAY, date.fromisoformat(V7_AGE_NOTE_DATE))
CORRECTIONS_LOG.insert(0, ("19 November 2026",
                           "A dated note on the nominee's minimum age was added to one video page. No answers "
                           "changed.", [
    ("what-is-a-nominees-annuity", [
        "A dated note was added to the transcript, beside the words \"Some insurers also set a minimum age for the "
        "nominee\". The note says that, at the time of writing, no annuity provider Steve has checked will take a "
        "nominee under age 40, that the law sets no minimum age, and that the limit could change. The answers, key "
        "facts and the words of the transcript were unchanged.",
    ]),
]))




# ---- Video 8 ----
SOURCES.update({
    "ihta8L": ("Law", "Inheritance Tax Act 1984, s.8L", f"{LEG}/ukpga/1984/51/section/8L"),
    "mwpsa1880": ("Law", "Married Women's Policies of Assurance (Scotland) Act 1880", f"{LEG}/ukpga/Vict/43-44/26"),
    "ons_cohort2024": ("Published source", "ONS: Past and projected period and cohort life tables, 2024-based, UK, "
                       "1981 to 2074 (15 May 2026): males aged 65 in 2024 can expect a further 20.0 years (cohort "
                       "life expectancy)",
                       "https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/lifeexpectancies/"
                       "bulletins/pastandprojecteddatafromtheperiodandcohortlifetables/2024baseduk1981to2074"),
    "q_wol_nov": ("Provider evidence", "Whole of life illustration, 13 November 2026: £200,000, guaranteed premiums, "
                  "single life, man aged 65 who has never smoked, before underwriting, £400.16 a month; no insurer "
                  "named; held on file", None),
    "v8_example": ("Steve's analysis", "The Mr Miggins worked example in video 8: arithmetic on the stated "
                   "assumptions", None),
})

ARTICLES["wolassurance"] = (
    "Can life insurance pay my inheritance tax bill? Whole of life 'Assurance' in trust, UK",
    "https://www.linkedin.com/pulse/can-life-insurance-pay-my-inheritance-tax-bill-whole-uk-steve-hvmpe/",
)

V8_VIDEO_RELEASE = "2026-12-02"
V8_VIDEO_PUBLISHED_ISO = "2026-12-02T07:27:00+00:00"  # time the video went Public on YouTube
V8_VIDEO_ID = "t9E0G-kjtFk"
V8_SLUG = "can-life-insurance-pay-my-inheritance-tax-bill"
V8_TITLE = "Can life insurance pay my inheritance tax bill? UK whole of life"

V8_ENTRY = {
        "slug": V8_SLUG,
        "id": V8_VIDEO_ID,
        "number": 8,
        "title": V8_TITLE,
        "short_title": "Can life insurance pay my inheritance tax bill?",
        "seo_title": V8_TITLE,
        "seo_description": "Yes, if it is whole of life assurance in a suitable trust. How it pays the bill, how much "
                           "cover, the trust, the premiums as gifts and the catches.",
        "meta_description": (
            "Can life insurance pay my inheritance tax bill? Yes: whole of life assurance (sometimes referred to as "
            "whole of life insurance) written in a suitable trust can pay a UK inheritance tax bill, normally without "
            "waiting for probate. How much cover, why the trust matters, whether the premiums are gifts, a real "
            "£400 a month illustration and the catches. Video, key facts and full transcript by Steve Hunt ACII TEP."
        ),
        "published": V8_VIDEO_RELEASE,
        "modified": V8_VIDEO_RELEASE,
        "published_iso": V8_VIDEO_PUBLISHED_ISO,
        "seconds": 1614,
        "duration_iso": "PT26M54S",
        "duration_text": "27 min",
        "as_at": "1 December 2026",
        "reviewed_date": date(2026, 12, 1),
        "guide": (WOL_GUIDE_SLUG, "Whole of life assurance: every question answered"),
        "short_answer": [
            "Yes. In the UK, whole of life assurance (sometimes referred to as whole of life insurance) written in a "
            "suitable trust can pay an inheritance tax bill. Whole of life assurance is the kind normally used, "
            "because it pays out whenever you die. Writing it in a suitable trust keeps the payout outside your "
            "estate, and the payout gives your family the money to pay the bill, normally without waiting for "
            "probate.",
            "In a real illustration dated 13 November 2026, £200,000 of whole of life assurance with guaranteed "
            "premiums, for a 65 year old man who has never smoked, cost £400 a month before any health checks. Your "
            "own price would depend on your age and health. On a simple cash count, he would have to live past 106 "
            "before his premiums added up to more than the payout.",
        ],
        "short_sources": ["ihtasch1", "ihta226", "mwpa11", "ihtm20211", "q_wol_nov", "v8_example"],
        "chapters": [
            (0, "Introduction: Steve Hunt ACII TEP"),
            (27, "The short answer"),
            (114, "Can life insurance pay my inheritance tax bill?"),
            (272, "What kind of life assurance pays inheritance tax?"),
            (373, "How much life assurance do I need for inheritance tax?"),
            (509, "Should life assurance be written in trust for inheritance tax?"),
            (658, "Can the payout be used before probate?"),
            (702, "Is whole of life assurance a waste of money?"),
            (963, "What if I saved the premiums instead?"),
            (1074, "Are life assurance premiums gifts for inheritance tax?"),
            (1195, "Is a life assurance payout in trust taxed?"),
            (1272, "Single life or joint life second death for inheritance tax?"),
            (1364, "What are the catches with whole of life assurance?"),
            (1461, "Who does whole of life assurance not suit?"),
            (1549, "Roy Jenkins, and the next question: gifts out of surplus income (normal expenditure out of income)"),
        ],
        "key_facts": [
            ("Inheritance tax is charged at 40% on an estate above the tax-free bands. For the 2026 to 2027 tax year "
             "the nil rate band is £325,000 (Inheritance Tax Act 1984, Schedule 1). The residence nil rate band adds "
             "up to £175,000 when a home goes to children, grandchildren or other direct descendants, and is cut by "
             "£1 for every £2 an estate is worth over £2 million (section 8D).",
             ["ihtasch1", "ihta8D"]),
            ("From 6 April 2027, most unused pension funds and pension death benefits count towards the estate for "
             "inheritance tax (Finance Act 2026, sections 66 and 71). Death in service benefits are left out.",
             ["fa2026s66", "fa2026s71", "ihta150A"]),
            ("Inheritance tax on a death is normally due six months after the end of the month of death (section "
             "226). The executors usually have to pay some of the tax before they can get probate.",
             ["ihta226", "payiht"]),
            ("Where you own a policy on your own life that is not in trust, the payout forms part of your estate "
             "(HMRC Inheritance Tax Manual, IHTM20211). In a suitable trust, the payout goes to the trustees and does "
             "not form part of your estate. Section 11 of the Married Women's Property Act 1882 does this for a "
             "policy written for a husband, wife or children in England, Wales and Northern Ireland, and covers civil "
             "partners (Civil Partnership Act 2004, section 70). In Scotland, the Married Women's Policies of "
             "Assurance (Scotland) Act 1880 does the same job. If you keep a benefit for yourself, the gift with "
             "reservation rules (Finance Act 1986, section 102) can bring it back into your estate.",
             ["ihtm20211", "mwpa11", "cpa70", "mwpsa1880", "fa1986s102"]),
            ("A trust that holds only a life assurance policy does not usually need registering with HMRC while the "
             "person assured is alive, and stays excluded for two years from the date of death (HMRC Trust "
             "Registration Service Manual, TRSM23030).",
             ["trsm23030", "mlrsch3A"]),
            ("Premiums on a policy in trust for other people are gifts for inheritance tax. They can often be free of "
             "tax as normal expenditure out of income (section 21; HMRC accepts regular premiums can form a pattern, "
             "IHTM14242) or under the £3,000 annual exemption (section 19).",
             ["ihta21", "ihtm14242", "ihta19"]),
            ("A protection policy with no cash-in value normally has no income tax or capital gains tax on the payout, "
             "as long as it was not bought second-hand (Taxation of Chargeable Gains Act 1992, section 210; Income "
             "Tax (Trading and Other Income) Act 2005, section 493). A discretionary trust can have a charge of up to "
             "6% every ten years, and when money leaves the trust (sections 64 and 65).",
             ["tcga210", "ittoia493", "ihta64", "ihta65"]),
            ("The nil rate band and the residence nil rate band are frozen until 5 April 2031 (Finance Act 2021, "
             "section 86, as changed by Finance Act 2026, section 72).",
             ["fa2021s86", "fa2026s72"]),
        ],
        "assumptions": (
            "Mr Miggins is made up, but the whole of life illustration is real: 13 November 2026, £200,000 of whole of "
            "life assurance with guaranteed premiums, on his life alone, for a man aged 65 who has never smoked, level "
            "cover and a fixed premium, before any health checks: £400.16 a month, rounded to £400. No insurer is "
            "named. The example assumes he pays the premiums for the rest of his life. The sums are simple cash sums "
            "that ignore interest and inflation, except where a growth rate of 4% a year is stated, which is only an "
            "example, not a forecast. The savings comparison assumes all the money he kept would be taxed at 40%, and "
            "that his premiums are free of inheritance tax as gifts. UK rules as at 1 December 2026."
        ),
        "faq": [
            ("Can life insurance pay my inheritance tax bill?",
             "Yes. Life assurance can pay a UK inheritance tax bill, because it puts cash in your family's hands when "
             "the bill arrives. Inheritance tax is charged at 40% on an estate above the tax-free bands: the nil rate "
             "band of £325,000 and, when a home goes to direct descendants, the residence nil rate band of up to "
             "£175,000. The tax is normally due six months after the end of the month of death, and executors usually "
             "have to pay some of it before they can get probate.",
             ["ihtasch1", "ihta8D", "ihta226", "payiht"]),
            ("What kind of life assurance pays inheritance tax?",
             "Whole of life assurance is the kind normally used. It pays out whenever you die, as long as the "
             "premiums are paid. Term life insurance only pays if you die within a set time, such as 10 or 20 years, "
             "and pays nothing if you outlive the term. With guaranteed premiums, the premium and the payout are "
             "fixed for life. With reviewable premiums, the insurer looks again at set times and can ask for more "
             "money or cut the payout.",
             ["ihtm20012", "steve_history"]),
            ("How much life assurance do I need for inheritance tax?",
             "The usual starting point is enough whole of life cover to pay the bill your family will face. For a "
             "single person with a £1,000,000 estate who leaves a home worth at least £175,000 to their children, the "
             "tax-free bands are £500,000 and the tax is 40% of the other £500,000: £200,000. For a married couple or "
             "civil partners, unused bands can pass to the second to die (sections 8A, 8G and 8L), so on an estate of "
             "£1,800,000 the tax can be 40% of £800,000: £320,000. If your family will already have cash to pay part "
             "of the bill, you may need less cover.",
             ["ihtasch1", "ihta8D", "ihta8A", "ihta8G", "ihta8L", "v8_example"]),
            ("Should life assurance be written in trust for inheritance tax?",
             "Yes, in most cases. Without a trust, a policy you own on your own life pays into your estate (IHTM20211), "
             "so a £200,000 payout could add £80,000 to the very tax bill it was meant to pay. In a suitable trust, "
             "the payout goes to the trustees and does not form part of your estate. You must not keep any benefit "
             "for yourself, or the gift with reservation rules can bring it back (Finance Act 1986, section 102). A "
             "trust holding only a life policy does not usually need registering while you are alive (TRSM23030).",
             ["ihtm20211", "fa1986s102", "mwpa11", "mwpsa1880", "trsm23030"]),
            ("Can the payout be used before probate?",
             "Yes. Whole of life assurance in a suitable trust can normally be paid to the trustees without waiting "
             "for probate. The insurer still needs its claim papers, so the money is not guaranteed to arrive by the "
             "tax deadline. How the trustees use it depends on the trust wording. Where the trust gives them the "
             "power, they often lend the money to the executors, or buy something from the estate at a proper price, "
             "so the tax can be paid and probate can go ahead.",
             ["ihta226", "payiht", "steve_history"]),
            ("Is whole of life assurance a waste of money?",
             "In Steve's view, whole of life assurance in trust is not a waste of money, as long as the premiums are "
             "kept up for life, because the payout goes to your family whenever you die. In the worked example, Mr "
             "Miggins pays £400 a month for £200,000 of cover. £200,000 divided by £400 is 500 months, or 41 years "
             "and 8 months, so on a simple cash count he would have to live past 106 years and 8 months before he had "
             "paid in more than the payout. The ONS says a man aged 65 in 2024 can expect about 20 more years. If you "
             "stop paying, the cover ends, and with a policy like this nothing comes back.",
             ["q_wol_nov", "v8_example", "ons_cohort2024"]),
            ("What if I saved the premiums instead?",
             "Money you save stays in your estate. If your estate is over the tax-free bands, 40% of it goes in "
             "inheritance tax, so every £400 kept is worth £240 to your family. If £400 a month grew at 4% a year "
             "after charges and tax (an example, not a forecast), it would be worth about £146,000 by age 85, or "
             "about £87,600 after 40% tax, against a £200,000 payout. Even at 4%, Mr Miggins would have to live to "
             "about 98 and a half before the savings, after tax, beat the payout. Savings have one big plus: he can "
             "still use them while he is alive.",
             ["ihtasch1", "v8_example"]),
            ("Are life assurance premiums gifts for inheritance tax?",
             "Yes. Premiums on a policy written in trust for other people are gifts. Regular premiums can often be "
             "free of inheritance tax as normal expenditure out of income (section 21), which has three tests: part "
             "of your normal spending, out of income, and leaving you enough to keep up your usual standard of "
             "living. HMRC accepts regular premiums can form a pattern (IHTM14242). The other exemption is £3,000 a "
             "year (section 19). If neither covers a premium, a gift into a discretionary trust can use up the nil "
             "rate band, and any amount over it can be taxed at 20% at once (sections 3A and 7).",
             ["ihta21", "ihtm14242", "ihta19", "ihta3A", "ihta7"]),
            ("Is a life assurance payout in trust taxed?",
             "A payout from a policy in a suitable trust is not part of your estate, so no inheritance tax is due on "
             "it when you die. A protection policy with no cash-in value normally has no income tax or capital gains "
             "tax on the payout, as long as it was not bought second-hand (Taxation of Chargeable Gains Act 1992, "
             "section 210; Income Tax (Trading and Other Income) Act 2005, section 493). A discretionary trust can "
             "have a charge of up to 6% every ten years, and when money leaves the trust (sections 64 and 65).",
             ["tcga210", "ittoia493", "ihta64", "ihta65"]),
            ("Single life or joint life second death for inheritance tax?",
             "Steve's own view is single life whole of life assurance on the main breadwinner, written in trust. "
             "Joint life second death pays when the second of two people dies, which is when the tax bill usually "
             "comes, because gifts between spouses and civil partners are normally exempt (section 18), and its "
             "premiums are usually lower at the start. Single life cover pays when the breadwinner dies, first or "
             "second, and the money goes into the trust ready for the tax. In Steve's experience it is more flexible "
             "and can help stop a family falling out. The right choice depends on the family.",
             ["ihta18", "steve_history"]),
            ("What are the catches with whole of life assurance?",
             "There are five. You have to keep paying, and with a policy like the one in the example nothing comes "
             "back if you stop. Your health and age set the price, and some people are charged more or turned down. "
             "On a long enough life the premiums can add up to more than the payout. Reviewable premiums can go up. "
             "And the payout is fixed while your estate may grow: the bands are frozen until 5 April 2031, and most "
             "unused pension funds count from 6 April 2027.",
             ["fa2021s86", "fa2026s72", "fa2026s71", "v8_example"]),
            ("Who does whole of life assurance not suit?",
             "It may not suit you if your estate is below the tax-free bands, so there is no bill to pay; if you "
             "cannot be sure of paying the premiums for the rest of your life; or if your health makes the cover too "
             "dear, or you cannot get it at all.",
             ["ihtasch1", "ihta8D"]),
        ],
        "articles": [
            ("wolassurance", "The same question as a LinkedIn article, 2 December 2026, with the cost at 55, 65 and 75 "
                             "and the savings comparison."),
            ("certainties", "Certainty³: guaranteed income funding guaranteed whole of life premiums."),
        ],
        "related": [("Previous video", "what-is-a-nominees-annuity", V7_TITLE),
                    ("Earlier video", "whole-of-life-assurance",
                     "Whole of life assurance: what is it, why does a whole generation distrust it, and what has changed?")],
        "legislation": "Inheritance Tax Act 1984, ss.3A, 7, 8A, 8D, 8G, 8L, 18, 19, 21, 64, 65 and 226, and Sch. 1; "
                       "Finance Act 2026, ss.66, 71 and 72; Finance Act 2021, s.86; Finance Act 1986, s.102; Married "
                       "Women's Property Act 1882, s.11; Married Women's Policies of Assurance (Scotland) Act 1880; "
                       "Taxation of Chargeable Gains Act 1992, s.210; Income Tax (Trading and Other Income) Act 2005, "
                       "s.493.",
        "notes": [
            {"phrase": "The bill itself stays the same.",
             "kind": "Note",
             "date": date(2026, 12, 1),
             "text": "Whole of life assurance pays the inheritance tax bill; it does not remove it. For some families, "
                     "the payout on an early death also buys time to plan, and planning can bring the bill down.",
             "sources": ["steve_history"]},
            {"phrase": "a levy on the rich who die young and unexpectedly",
             "kind": "Source note",
             "date": date(2026, 12, 1),
             "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325, in the debate on the 1986 "
                     "Budget. The full sentence starts: \"If people die old, it is, broadly speaking, a voluntary levy "
                     "paid by those who distrust their heirs more than they dislike the Inland Revenue.\"",
             "sources": ["hansard1986", "fa1986s100"]},
            {"phrase": "where he described it as a voluntary levy",
             "kind": "Source note",
             "date": date(2026, 12, 1),
             "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325. His words: \"If people die old, "
                     "it is, broadly speaking, a voluntary levy paid by those who distrust their heirs more than they "
                     "dislike the Inland Revenue.\"",
             "sources": ["hansard1986", "fa1986s100"]},
        ],
        "transcript_file": "v8_transcript.tsv",
        "keywords": ["can life insurance pay inheritance tax", "whole of life assurance", "whole of life insurance",
                     "life insurance in trust", "inheritance tax bill", "joint life second death",
                     "life assurance premiums gifts", "IHT life cover"],
}
VIDEOS.append(V8_ENTRY)

# Video 8 moves the home page date on. The video 7 page gains a "Next video" link and the first whole of life video
# page gains a "Newer video" link.
TODAY = max(TODAY, date.fromisoformat(V8_VIDEO_RELEASE))
for _v in VIDEOS:
    if _v["slug"] == "what-is-a-nominees-annuity":
        _v["related"] = _v["related"] + [("Next video", V8_SLUG, V8_TITLE)]
        _v["modified"] = V8_VIDEO_RELEASE
    if _v["slug"] == "whole-of-life-assurance":
        _v["related"] = _v["related"] + [("Newer video", V8_SLUG, V8_TITLE)]
        _v["modified"] = V8_VIDEO_RELEASE

CORRECTIONS_LOG.insert(0, ("2 December 2026",
                           "A new video page was published, and two earlier video pages gained a link to it. No "
                           "answers changed.", [
    (V8_SLUG, [
        "Published: Can life insurance pay my inheritance tax bill? UK whole of life. The page has the short answer, "
        "key facts, 12 questions with their sources and the full transcript. A dated note sits beside the words "
        "\"The bill itself stays the same\", and dated source notes beside Roy Jenkins's words give the Hansard "
        "reference.",
    ]),
    ("what-is-a-nominees-annuity", [
        "A Next video link was added. The answers, key facts and transcript were unchanged.",
    ]),
    ("whole-of-life-assurance", [
        "A Newer video link was added. The answers, key facts and transcript were unchanged.",
    ]),
]))


def esc(s):
    # Escape &, <, > and double quotes only; apostrophes stay readable.
    return html.escape(s, quote=False).replace('"', "&quot;")


def mmss(seconds):
    return f"{seconds // 60}:{seconds % 60:02d}"


def yt_watch(vid, t=None):
    u = f"https://www.youtube.com/watch?v={vid}"
    if t:
        u += f"&t={t}s"
    return u


def nice_date(d):
    return d.strftime("%-d %B %Y")


def load_transcript(name):
    rows = []
    with open(os.path.join(HERE, "data", name), encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            ts, text = line.split("\t", 1)
            m, s = ts.split(":")
            rows.append((int(m) * 60 + int(s), re.sub(r"\s+", " ", text).strip()))
    return rows


def paragraphs_from(cues, max_words=75):
    """Join cue fragments into readable paragraphs, breaking at sentence ends."""
    text = " ".join(t for _, t in cues)
    text = re.sub(r"\s+", " ", text).strip()
    sentences = re.split(r"(?<=[.?!])\s+(?=[A-Z£\"'(])", text)
    paras, current, count = [], [], 0
    for s in sentences:
        w = len(s.split())
        if current and count + w > max_words:
            paras.append(" ".join(current))
            current, count = [], 0
        current.append(s)
        count += w
    if current:
        paras.append(" ".join(current))
    return paras


def transcript_sections(video):
    cues = load_transcript(video["transcript_file"])
    chapters = video["chapters"]
    sections = []
    for i, (start, name) in enumerate(chapters):
        end = chapters[i + 1][0] if i + 1 < len(chapters) else 10 ** 9
        part = [c for c in cues if start <= c[0] < end]
        sections.append((start, name, paragraphs_from(part)))
    return sections


def plain_transcript(video):
    cues = load_transcript(video["transcript_file"])
    return re.sub(r"\s+", " ", " ".join(t for _, t in cues)).strip()


def unique(seq):
    out = []
    for x in seq:
        if x not in out:
            out.append(x)
    return out


def page_source_keys(v):
    keys = list(v["short_sources"])
    for _, ks in v.get("key_facts", []):
        keys += ks
    for _, _, ks in v.get("faq", []) + v.get("qa", []):
        keys += ks
    for n in v.get("notes", []):
        keys += n["sources"]
    return unique(keys)


def source_link(key):
    label, name, url = SOURCES[key]
    if url and url.startswith(SITE + "/"):
        return f'<a href="{esc(url[len(SITE):])}">{esc(name)}</a>'
    if url:
        return f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(name)}</a>'
    return esc(name)


def sources_html(keys, tag="p"):
    """One compact line: Sources, grouped by label, in a fixed order."""
    keys = unique(keys)
    if not keys:
        return ""
    groups = {}
    for k in keys:
        groups.setdefault(SOURCES[k][0], []).append(k)
    parts = []
    for label in LABEL_ORDER:
        if label in groups:
            parts.append(f'<span class="lbl">{esc(label)}:</span> ' + "; ".join(source_link(k) for k in groups[label]))
    return f'<{tag} class="src"><span class="lead">Sources</span> ' + " &middot; ".join(parts) + f"</{tag}>"


def source_ld(key):
    label, name, url = SOURCES[key]
    if label == "Law":
        d = {"@type": "Legislation", "name": name}
    elif label == "Case law":
        d = {"@type": "CreativeWork", "genre": "Court judgment", "name": name}
    elif label == "HMRC":
        d = {"@type": "WebPage", "name": name,
             "publisher": {"@type": "GovernmentOrganization", "name": "HM Revenue and Customs"}}
    elif label.startswith("Steve's"):
        d = {"@type": "CreativeWork", "name": name, "author": {"@id": f"{SITE}/#steve-hunt"}}
    else:
        d = {"@type": "CreativeWork", "name": name}
    if url:
        d["url"] = url
    else:
        d["description"] = f"{label}, held on file by the author and not published."
    return d


NOTE_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def note_plain(text):
    """Note text without link markup, for structured data."""
    return NOTE_LINK.sub(r"\1", text)


def note_rich(text):
    """Note text with [words](href) turned into links, everything else escaped."""
    out, pos = [], 0
    for m in NOTE_LINK.finditer(text):
        out.append(esc(text[pos:m.start()]))
        out.append(f'<a href="{esc(m.group(2))}">{esc(m.group(1))}</a>')
        pos = m.end()
    out.append(esc(text[pos:]))
    return "".join(out)


def note_html(n):
    # Notes added after 1 October 2026 carry their own date; the older notes keep NOTE_DATE.
    when = nice_date(n["date"]) if "date" in n else NOTE_DATE
    anchor = f' id="{esc(n["id"])}"' if n.get("id") else ""
    return (f'<div class="correction" role="note"{anchor}><p><strong>{esc(n["kind"])}, {when}:</strong> '
            f'{note_rich(n["text"])}</p>{sources_html(n["sources"])}</div>')


# ---------------------------------------------------------------------------
# CSS (shared, inlined into every page)
# ---------------------------------------------------------------------------

CSS = """
:root{--navy:#0C192B;--navy2:#182C46;--gold:#C8A564;--ivory:#F3EBDA;--paper:#FFFDF8;--ink:#1B2433;--muted:#5A6577;--rule:#E3DCCB;--link:#0F4C81;--note:#FFF6E3}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:var(--link)}
a:hover{text-decoration-thickness:2px}
h1,h2,h3{font-family:Caladea,Cambria,Georgia,"Times New Roman",serif;line-height:1.2;color:var(--navy);margin:0 0 .5em}
h1{font-size:2rem}
h2{font-size:1.5rem;margin-top:2.2em;padding-top:.6em;border-top:1px solid var(--rule)}
h3{font-size:1.15rem;margin-top:1.6em}
p,li{max-width:70ch}
.wrap{max-width:860px;margin:0 auto;padding:0 16px}
header.site{background:var(--navy);color:var(--ivory);padding:14px 0}
header.site .wrap{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:8px 20px}
header.site a{color:var(--ivory);text-decoration:none}
header.site .brand{font-family:Caladea,Georgia,serif;font-size:1.25rem;letter-spacing:.01em}
header.site .brand span{color:var(--gold)}
header.site nav{display:flex;flex-wrap:wrap;gap:4px 18px}
header.site nav a{font-size:.95rem;opacity:.92}
header.site nav a:hover{text-decoration:underline}
main{padding:28px 0 40px}
.kicker{color:var(--gold);font-weight:600;letter-spacing:.08em;text-transform:uppercase;font-size:.8rem;margin:0 0 .6em}
.byline{color:var(--muted);font-size:.95rem;margin:0 0 1.4em}
.answer{background:var(--ivory);border-left:4px solid var(--gold);padding:16px 20px;margin:1.4em 0}
.answer h2{margin:0 0 .5em;border:0;padding:0;font-size:1.2rem}
.answer p{margin:.5em 0}
.video{position:relative;padding-top:56.25%;background:var(--navy);margin:1.4em 0 .6em;border-radius:4px;overflow:hidden}
.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.watch{font-size:.95rem;color:var(--muted);margin:0 0 1.5em}
ol.chapters{padding-left:0;list-style:none;margin:0}
ol.chapters li{margin:.35em 0}
ol.chapters .t{display:inline-block;min-width:3.6em;font-variant-numeric:tabular-nums;color:var(--muted)}
ul.facts li{margin:.7em 0}
.faq h3{margin-top:1.4em}
.src{display:block;color:var(--muted);font-size:.86rem;line-height:1.5;margin:.35em 0 1em;max-width:70ch;overflow-wrap:anywhere}
.src .lead{font-weight:700;color:var(--navy);margin-right:.35em;text-transform:uppercase;font-size:.75rem;letter-spacing:.06em}
.src .lbl{font-weight:600;color:var(--ink)}
ul.facts .src{margin:.2em 0 0}
.correction{background:var(--note);border-left:3px solid var(--gold);padding:10px 14px;margin:.6em 0 1.1em;max-width:70ch}
.correction p{margin:0 0 .3em;font-size:.95rem}
.correction .src{margin:.2em 0 0}
.srclist h3{font-size:1.05rem;margin:1.2em 0 .3em}
.srclist p.meaning{margin:0 0 .4em;color:var(--muted);font-size:.93rem}
.srclist ul{margin:.2em 0 .8em;padding-left:1.2em}
.srclist li{margin:.25em 0;overflow-wrap:anywhere}
.transcript h3{margin-top:1.8em}
.transcript h3 .t{font-family:inherit;font-weight:400;color:var(--muted);font-size:.9em;margin-right:.5em;font-variant-numeric:tabular-nums}
.note{color:var(--muted);font-size:.95rem}
.author{display:flex;gap:18px;align-items:flex-start;background:var(--ivory);padding:18px 20px;border-radius:4px;margin-top:2.5em}
.author h2{margin:0 0 .3em;border:0;padding:0;font-size:1.2rem}
.author p{margin:.4em 0;font-size:.97rem}
.disclaimer{border-top:1px solid var(--rule);margin-top:2em;padding-top:1em;color:var(--muted);font-size:.93rem}
.cards{display:grid;grid-template-columns:1fr;gap:22px;margin:1.5em 0}
@media(min-width:640px){.cards{grid-template-columns:1fr 1fr}}
.card{border:1px solid var(--rule);border-radius:6px;overflow:hidden;background:#fff}
.card img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
.card .body{padding:14px 16px 16px}
.card h2{border:0;padding:0;margin:0 0 .4em;font-size:1.15rem}
.card p{margin:.4em 0;font-size:.96rem}
footer.site{background:var(--navy);color:var(--ivory);padding:22px 0;font-size:.9rem}
footer.site a{color:var(--ivory)}
footer.site p{margin:.3em 0;max-width:none}
.related{margin-top:1.5em;padding:12px 16px;border:1px solid var(--rule);border-radius:4px}
.related p{margin:.2em 0}
.log li{margin:.5em 0}
"""

HEAD_BASE = """<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Caladea:wght@400;700&display=swap" rel="stylesheet">
"""
ROBOTS_INDEX = '<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1">\n'
HEAD_COMMON = HEAD_BASE + ROBOTS_INDEX


# Added for the equity release guide (guide 4). Each link opened and checked on 14 October 2026.
FCAH = "https://www.handbook.fca.org.uk/handbook/"
SOURCES.update({
    # Law
    "ihta3": ("Law", "Inheritance Tax Act 1984, s.3", f"{LEG}/ukpga/1984/51/section/3"),
    "ihta5_35": ("Law", "Inheritance Tax Act 1984, s.5(3) and (5)", f"{LEG}/ukpga/1984/51/section/5"),
    "ihta8E": ("Law", "Inheritance Tax Act 1984, s.8E", f"{LEG}/ukpga/1984/51/section/8E"),
    "ihta8G": ("Law", "Inheritance Tax Act 1984, s.8G", f"{LEG}/ukpga/1984/51/section/8G"),
    "ihta8K": ("Law", "Inheritance Tax Act 1984, s.8K", f"{LEG}/ukpga/1984/51/section/8K"),
    "ihta10": ("Law", "Inheritance Tax Act 1984, s.10", f"{LEG}/ukpga/1984/51/section/10"),
    "ihta22": ("Law", "Inheritance Tax Act 1984, s.22", f"{LEG}/ukpga/1984/51/section/22"),
    "ihta162": ("Law", "Inheritance Tax Act 1984, s.162", f"{LEG}/ukpga/1984/51/section/162"),
    "ihta175A": ("Law", "Inheritance Tax Act 1984, s.175A", f"{LEG}/ukpga/1984/51/section/175A"),
    "ittoia717": ("Law", "Income Tax (Trading and Other Income) Act 2005, s.717", f"{LEG}/ukpga/2005/5/section/717"),
    "ittoia422": ("Law", "Income Tax (Trading and Other Income) Act 2005, s.422", f"{LEG}/ukpga/2005/5/section/422"),
    "ita18": ("Law", "Income Tax Act 2007, s.18", f"{LEG}/ukpga/2007/3/section/18"),
    "ita901": ("Law", "Income Tax Act 2007, s.901", f"{LEG}/ukpga/2007/3/section/901"),
    "fa2026s5": ("Law", "Finance Act 2026, s.5", f"{LEG}/ukpga/2026/11/section/5"),
    "fsma19": ("Law", "Financial Services and Markets Act 2000, s.19", f"{LEG}/ukpga/2000/8/section/19"),
    "icta365": ("Law", "Income and Corporation Taxes Act 1988, s.365 (home income plan interest relief)",
                f"{LEG}/ukpga/1988/1/section/365"),
    "fa1999s39": ("Law", "Finance Act 1999, s.39 (no relief for new loans from 9 March 1999)",
                  f"{LEG}/ukpga/1999/16/section/39"),
    "is1987s9p17": ("Law", "Income Support (General) Regulations 1987, Sch. 9, para. 17",
                    f"{LEG}/uksi/1987/1967/schedule/9/paragraph/17"),
    "spca2002s15": ("Law", "State Pension Credit Act 2002, s.15(1)(d) (income from annuity contracts counts as income)",
                    f"{LEG}/ukpga/2002/16/section/15"),
    "spc2002s4p10": ("Law", "State Pension Credit Regulations 2002, Sch. IV, para. 10 (annuity bought with a loan secured on "
                     "the home: the interest is ignored)",
                     f"{LEG}/uksi/2002/1792/schedule/IV/paragraph/10"),
    "care2014r16": ("Law", "Care and Support (Charging and Assessment of Resources) Regulations 2014, reg. 16",
                    f"{LEG}/uksi/2014/2672/regulation/16"),
    "care2014s1p20": ("Law", "Care and Support (Charging and Assessment of Resources) Regulations 2014, Sch. 1, para. 20",
                      f"{LEG}/uksi/2014/2672/schedule/1/paragraph/20"),
    "care2014r22": ("Law", "Care and Support (Charging and Assessment of Resources) Regulations 2014, regs. 17 and 22",
                    f"{LEG}/uksi/2014/2672/regulation/22"),
    # HMRC
    "ihtm46023": ("HMRC", "HMRC Inheritance Tax Manual, IHTM46023 (the taper)", IHTM + "ihtm46023"),
    "ihtm46040": ("HMRC", "HMRC Inheritance Tax Manual, IHTM46040 (the brought-forward allowance)", IHTM + "ihtm46040"),
    "iptm4360": ("HMRC", "HMRC Insurance Policyholder Taxation Manual, IPTM4360 (form PLA6)",
                 "https://www.gov.uk/hmrc-internal-manuals/insurance-policyholder-taxation-manual/iptm4360"),
    "pla6": ("HMRC", "HMRC form PLA6: exemption from income tax on the capital element of a purchased life annuity",
             "https://www.gov.uk/government/publications/income-tax-exemption-from-income-tax-on-the-capital-element-of-a-purchased-life-annuity-pla6"),
    "r89": ("HMRC", "HMRC form R89: application to receive an annuity without tax taken off",
            "https://www.gov.uk/government/publications/income-tax-application-to-receive-an-annuity-without-tax-taken-off-r892009"),
    # Provider evidence (dated, held on file, not published)
    "q_aviva_pla": ("Provider evidence", "Aviva Immediate Life Annuity illustration, 12 October 2026: £500,000, woman aged 85, "
                    "single life, level, monthly in arrears, payments for at least a year, guaranteed to 21 November 2026", None),
    "q_couple": ("Provider evidence", "Aviva quotation, 9 October 2026: £1 million, joint life, man aged 75 and woman aged 74, "
                 "100% to the survivor, scaled to £500,000", None),
    "q_lender": ("Provider evidence", "Lifetime mortgage roll-up forecast at 6%, interest added monthly, October 2026, "
                 "from an equity release adviser", None),
    # Published sources
    "hansard1992": ("Published source", "Hansard, House of Commons, 8 July 1992, vol. 211, cols. 359 to 371: Home income plans "
                    "(column 367, Anthony Nelson, Economic Secretary to the Treasury)",
                    "https://api.parliament.uk/historic-hansard/commons/1992/jul/08/home-income-plans-investment-bond-schemes"),
    "erc": ("Published source", "Equity Release Council: professional standards and guarantees",
            "https://www.equityreleasecouncil.com/about/standards/"),
    "fscs": ("Published source", "Financial Services Compensation Scheme: what we cover (long-term insurance 100% protected)",
             "https://www.fscs.org.uk/what-we-cover/compensation-limits/"),
    "erc_repay": ("Published source", "Equity Release Council: what happens if I want to repay the loan early?",
                  "https://www.equityreleasecouncil.com/what-is-equity-release/faq/what-happens-if-i-want-to-repay-the-loan-early/"),
    "mcob123": ("Published source", "FCA Handbook, MCOB 12.3 (early repayment charges: a reasonable pre-estimate of costs, "
                "and the maximum shown before the contract)",
                FCAH + "MCOB/12/3.html"),
    "cobs152": ("Published source", "FCA Handbook, COBS 15.2 (the right to cancel, 30 days for a life policy)",
                FCAH + "COBS/15/2.html"),
    "ons_lt": ("Published source", "ONS: National life tables, life expectancy in England and Wales, 2021 to 2023 "
               "(a woman of 85: 6.86 years)",
               "https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/lifeexpectancies/bulletins/nationallifetablesunitedkingdom/2021to2023"),
    "dhsc2627": ("Published source", "Department of Health and Social Care: social care charging for care and support 2026 to 2027, "
                 "local authority circular (upper capital limit £23,250)",
                 "https://www.gov.uk/government/publications/social-care-charging-for-local-authorities-2026-to-2027/social-care-charging-for-care-and-support-2026-to-2027-local-authority-circular"),
    # Steve
    "steve_er_article": ("Steve's analysis", "Inheritance Tax... Can Equity Release Really Help? (LinkedIn article, 14 October 2026)",
                         ARTICLES["taboo"][1]),
    "steve_er_example": ("Steve's analysis", "The Mrs Miggins example: arithmetic on the stated assumptions", None),
    "steve_hip2": ("Steve's analysis", "HIP 2.0: Steve's year by year model of paying or rolling up the interest "
                   "(ultra cautious basis, October 2026)", None),
    "steve_market": ("Steve's experience", "Steve's market knowledge as at 12 October 2026", None),
})

# Added for the equity release video (video 4). Each link opened and checked on 24 October 2026.
SOURCES.update({
    "fa1986s100": ("Law", "Finance Act 1986, s.100 (capital transfer tax to be known as inheritance tax)",
                   f"{LEG}/ukpga/1986/41/section/100"),
    "hansard1986": ("Published source", "Hansard, House of Commons, 19 March 1986, vol. 94, col. 325: Budget debate "
                    "(Roy Jenkins, the \"voluntary levy\")",
                    "https://api.parliament.uk/historic-hansard/commons/1986/mar/19/budget-resolutions-and-economic-situation"),
})

# Added for the smart home income plan video (video 5). Each link opened and checked on 28 and 29 October 2026.
SOURCES.update({
    "fa2022s10": ("Law", "Finance Act 2022, s.10 (normal minimum pension age 57 from 6 April 2028)",
                  f"{LEG}/ukpga/2022/3/section/10"),
    "ihtm20634": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20634 (annuities which continue after the death)",
                  IHTM + "ihtm20634"),
    "govuk_employ_home": ("HMRC", "GOV.UK: Employing someone to work in your home",
                          "https://www.gov.uk/au-pairs-employment-law"),
    "budget2026_ootlar": ("Published source", "HM Treasury: Budget 2026, Overview of Tax Legislation and Rates, 28 October "
                          "2026, paragraph 1.22 (High Value Council Tax Surcharge, Finance Bill 2026-27, from April 2028)",
                          "https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/"
                          "budget-2026-overview-of-tax-legislation-and-rates-ootlar"),
    "budget2026_annexA": ("Published source", "HM Treasury: Budget 2026, Overview of Tax Legislation and Rates, Annex A, rates "
                          "and allowances, 28 October 2026 (savings basic rate 24% from 6 April 2027; nil rate band "
                          "£325,000; residence nil rate band £175,000)",
                          "https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/"
                          "annex-a-rates-and-allowances"),
    "hvcts2026": ("Published source", "GOV.UK: High Value Council Tax Surcharge, updated 28 October 2026 (bands, April 2026 "
                  "valuation, inflation uprating from 2029-30, deferral)",
                  "https://www.gov.uk/government/publications/high-value-council-tax-surcharge/high-value-council-tax-surcharge"),
    "trustontap2026": ("Published source", "TrustonTap: How much does live-in care cost in 2026? (24 August 2026): typically "
                       "£1,200 to £1,750 a week",
                       "https://www.trustontap.com/home-care-planning/how-much-does-live-in-care-cost/"),
    "steve_hip3_article": ("Steve's analysis", "The government is about to launch its own equity release scheme. It's called "
                           "the mansion tax. (LinkedIn article, 28 October 2026)", ARTICLES["mansion"][1]),
    "steve_hip3_example": ("Steve's analysis", "The smart home income plan dial: Steve's arithmetic on the stated assumptions",
                           None),
})


def header_html():
    return f"""<header class="site"><div class="wrap">
<a class="brand" href="/">{esc(SITE_NAME)} <span>by Steve Hunt ACII TEP</span></a>
<nav><a href="/">Home</a><a href="/pensions-and-inheritance-tax-from-april-2027/">Pensions and IHT 2027</a><a href="/nominees-annuity/">Nominees' annuity</a><a href="/whole-of-life-assurance/">Whole of life</a><a href="/pensions-and-inheritance-tax-from-april-2027/for-accountants/">For accountants</a><a href="{ABOUT_PATH}">About Steve</a></nav>
</div></header>"""


def footer_html():
    return f"""<footer class="site"><div class="wrap">
<p>{esc(SITE_NAME)}. Plain English explanations of UK inheritance tax by Steve Hunt ACII TEP.</p>
<p>Education only. Not advice, not a personal recommendation, and not an invitation to do business. Tax rules change; check the date on each page.</p>
<p><a href="{ABOUT_PATH}">About Steve Hunt</a> &middot; <a href="{CORRECTIONS_PATH}">Sources, method and corrections</a> &middot; <a href="{LINKEDIN}" rel="me">Steve Hunt on LinkedIn</a> &middot; <a href="{YOUTUBE_CHANNEL}" rel="me">YouTube channel</a> &middot; <a href="{X_PROFILE}" rel="me">X</a> &middot; &copy; 2026 Stephen Hunt</p>
</div></footer>"""


def author_box(slug=""):
    return f"""<section class="author" id="about-the-author">
<div>
<h2>About Steve Hunt ACII TEP</h2>
<p>Steve Hunt is a Chartered Insurance Risk Manager, an Associate of the Chartered Insurance Institute (ACII), and a Trust and Estate Practitioner (TEP), a full member of STEP. He has worked in UK financial services since 1980, in pensions, protection and estate planning. He writes about inheritance tax, the April 2027 pension changes, annuities, whole of life assurance and trusts.</p>
<p><a href="{ABOUT_PATH}">More about Steve</a> &middot; <a href="{LINKEDIN}" rel="me">LinkedIn profile and articles</a> &middot; <a href="{YOUTUBE_CHANNEL}" rel="me">YouTube channel</a> &middot; <a href="{X_PROFILE}" rel="me">X</a> &middot; <a href="{CORRECTIONS_PATH}">How these answers are sourced</a></p>
{pp_mention_html(slug)}</div>
</section>"""


DISCLAIMER = """<p class="disclaimer">This page and the video are education only. They are not advice, not a personal recommendation, and not an invitation to do business. They describe the law and HMRC's published position as at {asat}, which can change. Nothing here takes account of your circumstances. The narration in the video uses a digital clone of Steve Hunt's voice. The words are his own.</p>"""


# ---------------------------------------------------------------------------
# JSON-LD
# ---------------------------------------------------------------------------

def person_ld():
    return {
        "@type": "Person",
        "@id": f"{SITE}/#steve-hunt",
        "name": "Steve Hunt",
        "alternateName": ["Steve Hunt ACII TEP", "Stephen Hunt"],
        "honorificSuffix": "ACII TEP",
        "jobTitle": "Chartered Insurance Risk Manager and Trust and Estate Practitioner",
        "description": "UK financial services professional since 1980. Chartered Insurance Risk Manager, Associate of the Chartered Insurance Institute (ACII) and Trust and Estate Practitioner (TEP). Writes and presents plain English explanations of inheritance tax, the April 2027 pension changes, annuities, whole of life assurance and trusts.",
        "url": ABOUT_URL,
        "mainEntityOfPage": ABOUT_URL,
        "sameAs": [LINKEDIN, YOUTUBE_CHANNEL, X_PROFILE],
        "knowsAbout": ["Inheritance tax", "Pensions and inheritance tax from April 2027", "Nominees' annuities",
                       "Joint life annuities", "Whole of life assurance", "Trusts and estate planning"],
        "memberOf": [
            {"@type": "Organization", "name": "The Chartered Insurance Institute", "url": "https://www.cii.co.uk/"},
            {"@type": "Organization", "name": "STEP, the Society of Trust and Estate Practitioners", "url": STEP_SITE},
        ],
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "name": "ACII, Associate of the Chartered Insurance Institute",
             "credentialCategory": "Professional membership",
             "recognizedBy": {"@type": "Organization", "name": "The Chartered Insurance Institute",
                              "url": "https://www.cii.co.uk/"}},
            {"@type": "EducationalOccupationalCredential", "name": "Chartered Insurance Risk Manager",
             "credentialCategory": "Chartered title",
             "recognizedBy": {"@type": "Organization", "name": "The Chartered Insurance Institute",
                              "url": "https://www.cii.co.uk/"}},
            {"@type": "EducationalOccupationalCredential", "name": "TEP, Trust and Estate Practitioner (STEP)",
             "credentialCategory": "Professional membership",
             "recognizedBy": {"@type": "Organization", "name": "STEP, the Society of Trust and Estate Practitioners",
                              "url": STEP_SITE}},
        ],
    }


def website_ld():
    return {
        "@type": "WebSite",
        "@id": f"{SITE}/#website",
        "url": SITE + "/",
        "name": SITE_NAME,
        "description": "Plain English explanations of UK inheritance tax, the April 2027 pension changes, annuities, whole of life assurance and trusts, with videos, key facts and full transcripts. Every answer links to the law and HMRC guidance it relies on. By Steve Hunt ACII TEP. Education only.",
        "inLanguage": "en-GB",
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "publishingPrinciples": CORRECTIONS_URL,
    }


def video_object_ld(v):
    url = f"{SITE}/{v['slug']}/"
    clips = []
    for i, (start, name) in enumerate(v["chapters"]):
        end = v["chapters"][i + 1][0] if i + 1 < len(v["chapters"]) else v["seconds"]
        clips.append({
            "@type": "Clip",
            "name": name,
            "startOffset": start,
            "endOffset": end,
            "url": yt_watch(v["id"], start),
        })
    return {
        "@type": "VideoObject",
        "@id": f"{url}#video",
        "name": v["title"],
        "description": v["meta_description"],
        "thumbnailUrl": [f"{SITE}/images/{v['slug']}.jpg", f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg"],
        "uploadDate": v["published_iso"],
        "datePublished": v["published_iso"],
        "duration": v["duration_iso"],
        "embedUrl": f"https://www.youtube-nocookie.com/embed/{v['id']}",
        "url": yt_watch(v["id"]),
        "inLanguage": "en-GB",
        "isFamilyFriendly": True,
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "creator": {"@id": f"{SITE}/#steve-hunt"},
        "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "keywords": ", ".join(v["keywords"]),
        "learningResourceType": "Concept overview",
        "educationalUse": "self-study",
        "hasPart": clips,
        "transcript": plain_transcript(v),
        "correction": [
            {"@type": "CorrectionComment", "text": f"{n['kind']}: {note_plain(n['text'])}",
             "datePublished": n.get("date", REVIEWED).isoformat()}
            for n in v["notes"]
        ],
    }


def video_ld(v):
    url = f"{SITE}/{v['slug']}/"
    video = video_object_ld(v)
    faq = {
        "@type": "FAQPage",
        "@id": f"{url}#faq",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": dict({"@type": "Answer", "text": a},
                                    **({"citation": [source_ld(k) for k in unique(ks)]} if ks else {}))}
            for q, a, ks in v["faq"]
        ],
    }
    citations = [{"@type": "CreativeWork", "name": ARTICLES[k][0], "url": ARTICLES[k][1],
                  "author": {"@id": f"{SITE}/#steve-hunt"}} for k, _ in v["articles"]]
    citations += [source_ld(k) for k in page_source_keys(v)]
    page = {
        "@type": ["WebPage", "LearningResource"],
        "@id": url,
        "url": url,
        "name": v["title"],
        "description": v["meta_description"],
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": v["published"],
        "dateModified": v["modified"],
        "lastReviewed": v.get("reviewed_date", REVIEWED).isoformat(),
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"},
        "publishingPrinciples": CORRECTIONS_URL,
        "video": {"@id": f"{url}#video"},
        "mainEntity": {"@id": f"{url}#video"},
        "learningResourceType": "Concept overview",
        "about": [{"@type": "Thing", "name": k} for k in v["keywords"][:4]],
        "citation": citations,
    }
    graph = [website_ld(), person_ld(), page, video, faq]
    if v.get("paper_ld"):
        page["relatedLink"] = [v["paper_ld"]["url"]]
        graph.append(v["paper_ld"])
    return {"@context": "https://schema.org", "@graph": graph}


def home_ld():
    items = [{
        "@type": "ListItem", "position": v["number"], "url": f"{SITE}/{v['slug']}/", "name": v["title"],
    } for v in VIDEOS]
    items.append({"@type": "ListItem", "position": NEOIA_VIDEO["number"], "url": NEOIA_URL, "name": NEOIA_TITLE})
    page = {
        "@type": "CollectionPage",
        "@id": SITE + "/",
        "url": SITE + "/",
        "name": f"{SITE_NAME} by Steve Hunt ACII TEP",
        "description": website_ld()["description"],
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "dateModified": TODAY.isoformat(),
        "publishingPrinciples": CORRECTIONS_URL,
        "mainEntity": {"@type": "ItemList", "itemListElement": items},
    }
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page]}


def ld_script(obj):
    txt = json.dumps(obj, ensure_ascii=False, indent=1)
    txt = txt.replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{txt}\n</script>'


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

def page_sources_section(v):
    keys = page_source_keys(v)
    groups = {}
    for k in keys:
        groups.setdefault(SOURCES[k][0], []).append(k)
    out = ['<section class="srclist" id="sources">', "<h2>Sources and evidence</h2>",
           f'<p class="note">Every source behind this page, grouped by the kind of authority it carries. '
           f'<a href="{CORRECTIONS_PATH}">How the sources are labelled, and what has been corrected</a>.</p>']
    for label in LABEL_ORDER:
        if label not in groups:
            continue
        out.append(f"<h3>{esc(label)}</h3>")
        out.append(f'<p class="meaning">{esc(LABEL_MEANING[label][0].upper() + LABEL_MEANING[label][1:])}.</p>')
        out.append("<ul>" + "".join(f"<li>{source_link(k)}</li>" for k in groups[label]) + "</ul>")
    out.append("</section>")
    return "\n".join(out)


def transcript_html_for(v):
    sections = transcript_sections(v)
    placed = set()
    parts = []
    for start, name, paras in sections:
        link = yt_watch(v["id"], start) if start else yt_watch(v["id"])
        parts.append(
            f'<h3 id="t{start}"><a class="t" href="{link}" target="_blank" rel="noopener">{mmss(start)}</a>{esc(name)}</h3>'
        )
        for p in paras:
            parts.append(f"<p>{esc(p)}</p>")
            for i, n in enumerate(v["notes"]):
                if i not in placed and n["phrase"] in p:
                    parts.append(note_html(n))
                    placed.add(i)
    missing = [v["notes"][i]["phrase"] for i in range(len(v["notes"])) if i not in placed]
    assert not missing, f"transcript note phrases not found in {v['slug']}: {missing}"
    return "\n".join(parts)


def video_page(v):
    url = f"{SITE}/{v['slug']}/"
    thumb = f"{SITE}/images/{v['slug']}.jpg"
    pub_text = nice_date(date.fromisoformat(v["published"]))

    chapters_html = "\n".join(
        f'<li><a class="t" href="{yt_watch(v["id"], s) if s else yt_watch(v["id"])}" target="_blank" rel="noopener">{mmss(s)}</a> '
        f'<a href="#t{s}">{esc(n)}</a></li>'
        for s, n in v["chapters"]
    )
    facts_html = "\n".join(
        f"<li>{esc(f)}{sources_html(ks, tag='span')}</li>" for f, ks in v["key_facts"]
    )
    faq_html = "\n".join(
        f"<h3>{esc(q)}</h3>\n<p>{esc(a)}</p>\n{sources_html(ks)}" for q, a, ks in v["faq"]
    )
    articles_html = "\n".join(
        f'<li><a href="{ARTICLES[k][1]}" target="_blank" rel="noopener">{esc(ARTICLES[k][0])}</a> {esc(note)}</li>'
        for k, note in v["articles"]
    )
    articles_heading = "Steve's LinkedIn articles behind this video"
    if v.get("paper_note"):  # a research paper on the same question, on a page with no LinkedIn article behind it
        assert not v["articles"], v["slug"]
        articles_heading = "Steve's research paper on this question"
        articles_html = (f'<li><a href="{v["paper_ld"]["url"]}" target="_blank" rel="noopener">{esc(v["paper_ld"]["name"])}</a> '
                         f'{esc(v["paper_note"])}</li>')
    related_html = "".join(
        f'<p><strong>{esc(label)}:</strong> <a href="/{slug}/">{esc(title)}</a></p>'
        for label, slug, title in v["related"]
    )
    guide_note = ""
    guide_top = ""
    if v.get("guide"):
        gslug, gtitle = v["guide"]
        guide_note = (f'\n<p class="note"><strong>More questions are answered in the full guide:</strong> '
                      f'<a href="/{gslug}/">{esc(gtitle)}</a>.</p>')
        guide_top = (f'\n<div class="related"><p><strong>Read the full guide:</strong> '
                     f'<a href="/{gslug}/">{esc(gtitle)}</a>, each answer with its sources.</p></div>\n')
        related_html = f'<p><strong>Full guide:</strong> <a href="/{gslug}/">{esc(gtitle)}</a></p>' + related_html
    paper_top = ""
    if v.get("paper_top"):  # a research paper on the same question, on a page that has LinkedIn articles behind it
        paper_top = f'\n<div class="related"><p>{v["paper_top"]}</p></div>\n'
    transcript_html = transcript_html_for(v)
    ld = ld_script(video_ld(v))

    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(v['seo_title'])}</title>
<meta name="description" content="{esc(v['seo_description'])}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="video.other">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(v['title'])}">
<meta property="og:description" content="{esc(v['seo_description'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{thumb}">
<meta property="og:video:url" content="https://www.youtube-nocookie.com/embed/{v['id']}">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(v['title'])}">
<meta name="twitter:description" content="{esc(v['seo_description'])}">
<meta name="twitter:image" content="{thumb}">
<style>{CSS}</style>
{ld}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Video {v['number']} &middot; Inheritance tax explained</p>
<h1>{esc(v['title'])}</h1>
<p class="byline">By <a href="#about-the-author">Steve Hunt ACII TEP</a> &middot; Published {pub_text} &middot; <a href="{CORRECTIONS_PATH}">Last reviewed {nice_date(v.get('reviewed_date', REVIEWED))}</a> &middot; Video {v['duration_text']} &middot; Full transcript below</p>

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{v['id']}?rel=0" title="{esc(v['title'])}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<p class="watch"><a href="{yt_watch(v['id'])}" target="_blank" rel="noopener">Watch on YouTube</a> &middot; <a href="{PLAYLIST}" target="_blank" rel="noopener">All videos in the series</a> &middot; <a href="{watch_path(v)}">This video on its own page</a></p>

<section class="answer" id="short-answer">
<h2>The short answer</h2>
{''.join(f'<p>{esc(p)}</p>' for p in v['short_answer'])}
{sources_html(v['short_sources'])}
</section>{chr(10) + nar_latest_html() if v['slug'] in NAR_LATEST_VIDEO_SLUGS else ''}{chr(10) + rt_latest_html('wol') if (INCLUDE_RT and v['slug'] in RT_LATEST_WOL_VIDEO_SLUGS) else ''}
{guide_top}{paper_top}

<h2 id="chapters">In this video</h2>
<ol class="chapters">
{chapters_html}
</ol>

<h2 id="key-facts">Key facts (as at {v.get('as_at', AS_AT)})</h2>
<ul class="facts">
{facts_html}
</ul>
<p class="note">{esc(v['assumptions'])}</p>
<p class="note">Legislation referred to: {esc(v['legislation'])}</p>

<section class="faq" id="questions">
<h2>Questions this video answers</h2>
{faq_html}{guide_note}
</section>

{page_sources_section(v)}

<h2 id="articles">{articles_heading}</h2>
<ul>
{articles_html}
</ul>

<div class="related">{related_html}</div>

<section class="transcript" id="transcript">
<h2>Full transcript</h2>
<p class="note">This is what is said in the video, with the figures written as numbers. Timestamps open the video at that point. The words are not changed after publication: where something said needs correcting or qualifying, a dated note sits beside it. The narration uses a digital clone of Steve Hunt's voice. The words are his own.</p>
{transcript_html}
</section>

{author_box(v['slug'])}
{DISCLAIMER.format(asat=v.get('as_at', AS_AT))}
</article>
</main>
{footer_html()}
</body>
</html>
"""


def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:70].rstrip("-")


# Guide answers can hold more than one paragraph, simple lists and a table. Plain one-paragraph answers render
# exactly as before.
BOLD = re.compile(r"\*\*(.+?)\*\*")
GUIDE_TABLE_CSS = """
.tablewrap{overflow-x:auto;margin:1em 0 .4em}
table.figures{border-collapse:collapse;width:100%;font-size:.95rem}
table.figures th,table.figures td{border-bottom:1px solid var(--rule);padding:8px 10px;text-align:left;vertical-align:top}
table.figures thead th{border-bottom:2px solid var(--gold)}
"""


def rich_inline(s):
    out, pos = [], 0
    for m in BOLD.finditer(s):
        out.append(esc(s[pos:m.start()]))
        out.append(f"<strong>{esc(m.group(1))}</strong>")
        pos = m.end()
    out.append(esc(s[pos:]))
    return "".join(out)


def rich_blocks(text):
    """Split rich text into ('p', text), ('ul', [(item, [subitems])]) and ('table', [rows]) blocks."""
    blocks = []
    for raw in text.split("\n\n"):
        lines = raw.split("\n")
        if all(ln.startswith("|") for ln in lines):
            rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in lines]
            assert set(rows[1][0]) <= set("-:"), raw
            blocks.append(("table", [rows[0]] + rows[2:]))
        elif all(ln.startswith("- ") or ln.startswith("  - ") for ln in lines):
            items = []
            for ln in lines:
                if ln.startswith("  - "):
                    items[-1][1].append(ln[4:])
                else:
                    items.append((ln[2:], []))
            blocks.append(("ul", items))
        else:
            assert "\n" not in raw, raw
            blocks.append(("p", raw))
    return blocks


def rich_html(text):
    out = []
    for kind, val in rich_blocks(text):
        if kind == "p":
            out.append(f"<p>{rich_inline(val)}</p>")
        elif kind == "ul":
            lis = []
            for item, subs in val:
                sub = ("<ul>" + "".join(f"<li>{rich_inline(s)}</li>" for s in subs) + "</ul>") if subs else ""
                lis.append(f"<li>{rich_inline(item)}{sub}</li>")
            out.append("<ul>" + "".join(lis) + "</ul>")
        else:
            head, rows = val[0], val[1:]
            out.append('<div class="tablewrap"><table class="figures"><thead><tr>'
                       + "".join(f'<th scope="col">{rich_inline(c)}</th>' for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{rich_inline(c)}</td>" for c in r) + "</tr>" for r in rows)
                       + "</tbody></table></div>")
    return "\n".join(out)


def rich_plain(text):
    """The same words as plain text, for structured data. A table row reads 'Heading: value; ...'."""
    parts = []
    for kind, val in rich_blocks(text):
        if kind == "p":
            parts.append(BOLD.sub(r"\1", val))
        elif kind == "ul":
            for item, subs in val:
                parts.append(BOLD.sub(r"\1", item))
                parts += [BOLD.sub(r"\1", s) for s in subs]
        else:
            head, rows = val[0], val[1:]
            parts += ["; ".join(f"{h}: {c}" for h, c in zip(head, r)) + "." for r in rows]
    return " ".join(parts)


def guide_has_table(g):
    return any(kind == "table" for _, a, _ in g["qa"] for kind, _ in rich_blocks(a))


def guide_ld(g):
    url = f"{SITE}/{g['slug']}/"
    parent = next((v for v in VIDEOS if v["slug"] == g["parent"]), None)
    faq = {
        "@type": "FAQPage",
        "@id": f"{url}#faq",
        "mainEntity": [
            {"@type": "Question", "name": q, "url": f"{url}#{slugify(q)}",
             "acceptedAnswer": dict({"@type": "Answer", "text": rich_plain(a)},
                                    **({"citation": [source_ld(k) for k in unique(ks)]} if ks else {}))}
            for q, a, ks in g["qa"]
        ],
    }
    citations = [{"@type": "CreativeWork", "name": ARTICLES[k][0], "url": ARTICLES[k][1],
                  "author": {"@id": f"{SITE}/#steve-hunt"}} for k, _ in g["articles"]]
    citations += [source_ld(k) for k in page_source_keys(g)]
    page = {
        "@type": ["WebPage", "LearningResource", "Article"],
        "@id": url,
        "url": url,
        "name": g["title"],
        "headline": g["title"],
        "description": g["meta_description"],
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": g["published"],
        "dateModified": g["modified"],
        "lastReviewed": g["reviewed"],
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"},
        "publishingPrinciples": CORRECTIONS_URL,
        "mainEntity": {"@id": f"{url}#faq"},
        "learningResourceType": "Reference guide",
        "about": [{"@type": "Thing", "name": k} for k in g["keywords"][:4]],
        "keywords": ", ".join(g["keywords"]),
        "video": {"@id": f"{SITE}/{parent['slug']}/#video"} if parent else None,
        "citation": citations,
    }
    if not parent:
        del page["video"]
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, faq]}


def guide_page(g):
    url = f"{SITE}/{g['slug']}/"
    parent = next((v for v in VIDEOS if v["slug"] == g["parent"]), None)
    thumb = f"{SITE}/images/{parent['slug'] if parent else g['image']}.jpg"
    video_html = (f'<div class="related"><p><strong>The video:</strong> <a href="/{parent["slug"]}/">{esc(parent["title"])}</a>, '
                  f'with key facts and the full transcript.</p></div>') if parent else ""
    pub_text = nice_date(date.fromisoformat(g["published"]))
    contents_html = "\n".join(
        f'<li><a href="#{slugify(q)}">{esc(q)}</a></li>' for q, _, _ in g["qa"]
    )
    qa_html = "\n".join(
        f'<h3 id="{slugify(q)}">{esc(q)}</h3>\n{rich_html(a)}\n{sources_html(ks)}' for q, a, ks in g["qa"]
    )
    articles_html = "\n".join(
        f'<li><a href="{ARTICLES[k][1]}" target="_blank" rel="noopener">{esc(ARTICLES[k][0])}</a> {esc(note)}</li>'
        for k, note in g["articles"]
    )
    ld = ld_script(guide_ld(g))
    css = CSS + (GUIDE_TABLE_CSS if guide_has_table(g) else "")
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(g['seo_title'])}</title>
<meta name="description" content="{esc(g['seo_description'])}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(g['title'])}">
<meta property="og:description" content="{esc(g['seo_description'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{thumb}">
<meta property="og:locale" content="en_GB">
<meta property="article:published_time" content="{g['published']}">
<meta property="article:modified_time" content="{g['modified']}">
<meta property="article:author" content="{LINKEDIN}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(g['title'])}">
<meta name="twitter:description" content="{esc(g['seo_description'])}">
<meta name="twitter:image" content="{thumb}">
<style>{css}</style>
{ld}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Guide &middot; Inheritance tax explained</p>
<h1>{esc(g['title'])}</h1>
<p class="byline">By <a href="#about-the-author">Steve Hunt ACII TEP</a> &middot; Published {pub_text} &middot; <a href="{CORRECTIONS_PATH}">Last reviewed {nice_date(date.fromisoformat(g['reviewed']))}</a> &middot; {len(g['qa'])} questions</p>
{rich_html(g['intro'])}

<section class="answer" id="short-answer">
<h2>The short answer</h2>
{''.join(f'<p>{esc(p)}</p>' for p in g['short_answer'])}
{sources_html(g['short_sources'])}
</section>{chr(10) + nar_latest_html() if g['slug'] == NAR_LATEST_GUIDE_SLUG else ''}{chr(10) + rt_latest_html('wol') if (INCLUDE_RT and g['slug'] == RT_LATEST_WOL_GUIDE_SLUG) else ''}

{video_html}

<h2 id="contents">The questions</h2>
<ol class="chapters">
{contents_html}
</ol>

<section class="faq" id="questions">
<h2>The answers</h2>
{qa_html}
</section>

{page_sources_section(g)}

<h2 id="articles">Steve's LinkedIn articles behind this guide</h2>
<ul>
{articles_html}
</ul>

{author_box(g['slug'])}
<p class="disclaimer">This guide is education only. It is not advice, not a personal recommendation, and not an invitation to do business. It describes the law and HMRC's published position as at {esc(nice_date(date.fromisoformat(g['reviewed'])))}, which can change, and it says where an answer is Steve's own reading rather than settled law. Nothing here takes account of your circumstances.</p>
</article>
</main>
{footer_html()}
</body>
</html>
"""


def home_page():
    cards = []
    for v in VIDEOS:
        cards.append(f"""<article class="card">
<a href="/{v['slug']}/"><img src="/images/{v['slug']}.jpg" alt="{esc(v['title'])}" width="1280" height="720" loading="lazy"></a>
<div class="body">
<h2><a href="/{v['slug']}/">{esc(v['title'])}</a></h2>
<p>{esc(v['short_answer'][0])}</p>
<p><a href="/{v['slug']}/">Video, key facts, sources and full transcript</a> &middot; {v['duration_text']}</p>
{(f'<p><a href="/{v["guide"][0]}/">Full guide: {esc(v["guide"][1])}</a></p>' if v.get("guide") else "")}
</div>
</article>""")
    cards.append(neoia_home_card())
    cards_html = "\n".join(cards)
    solo = [g for g in GUIDES if not any(v["slug"] == g.get("parent") for v in VIDEOS)]
    guides_only_html = ("" if not solo else
        '<h2 id="guides" style="border:0;margin-top:1.6em">More guides</h2>\n<ul>\n'
        + "\n".join(f'<li><a href="/{g["slug"]}/">{esc(g["title"])}</a>: {esc(g["short_answer"][0])}</li>' for g in solo)
        + "\n</ul>\n")
    ld = ld_script(home_ld())
    desc = HOME_DESCRIPTION
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(SITE_NAME)} by Steve Hunt ACII TEP</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(SITE_NAME)} by Steve Hunt ACII TEP">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITE}/">
<meta property="og:image" content="{SITE}/images/{VIDEOS[0]['slug']}.jpg">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style>
{ld}
</head>
<body>
{header_html()}
<main class="wrap">
<p class="kicker">Steve Hunt ACII TEP</p>
<h1>Inheritance tax, explained in plain English</h1>
<p>Short videos that answer the questions families actually ask about UK inheritance tax: what the rules say, what things cost, and how the pieces fit together. The big one right now is the April 2027 change that brings most unused pension funds and pension death benefits into inheritance tax.</p>
<p>Every video on this site comes with its key facts, the questions it answers and a full transcript, so you can read it as well as watch it. Every answer links to the law and the HMRC guidance it relies on, so you can check it for yourself. <a href="{CORRECTIONS_PATH}">How the sources are labelled, and what has been corrected</a>.</p>

<h2 id="videos" style="border:0;margin-top:1.6em">The videos</h2>
<div class="cards">
{cards_html}
</div>
<p><a href="{PLAYLIST}" target="_blank" rel="noopener">The series playlist on YouTube</a> &middot; <a href="{LINKEDIN}" target="_blank" rel="noopener">Steve's LinkedIn articles</a></p>
{guides_only_html}
{accountants_home_html()}
{neoi_home_html()}
{nar_home_html()}{rt_home_html()}{nalg_home_html()}{author_box()}
<p class="disclaimer">Everything on this site is education only. It is not advice, not a personal recommendation, and not an invitation to do business. Tax rules change, and nothing here takes account of your circumstances.</p>
</main>
{footer_html()}
</body>
</html>
"""


def corrections_page():
    url = CORRECTIONS_URL
    title = "Sources, method and corrections"
    seo_title = f"{title} | {SITE_NAME}"
    desc = ("How each answer on this site is backed up: the law first, then HMRC's published view, dated "
            "evidence and clearly labelled analysis. Plus a corrections log.")
    labels_html = "\n".join(
        f"<li><strong>{esc(label)}:</strong> {esc(LABEL_MEANING[label])}.</li>" for label in LABEL_ORDER
    )
    titles = {v["slug"]: v["short_title"] for v in VIDEOS}
    log_html = []
    titles.update({g["slug"]: g["short_title"] for g in GUIDES})
    titles[ACC_SLUG] = ACC_SHORT_TITLE
    titles[TOOL_SLUG] = TOOL_SHORT_TITLE
    titles[NEOI_SLUG] = NEOI_SHORT_TITLE
    titles[NEOIA_SLUG] = NEOIA_SHORT_TITLE
    titles[NALG_SLUG] = NALG_SHORT_TITLE
    titles[CMCI_SLUG] = CMCI_SHORT_TITLE
    titles[SVJ_SLUG] = SVJ_SHORT_TITLE
    titles[PLA_SLUG] = PLA_SHORT_TITLE
    titles[HST_SLUG] = HST_SHORT_TITLE
    if INCLUDE_NAR:
        titles[NAR_SLUG] = "Nominees' annuity rates"
    if INCLUDE_RT:
        titles[RT_HUB_SLUG] = "UK Rates Monitor"
        titles[PAR_SLUG] = "Pension annuity rates"
        titles[PLR_SLUG] = "Purchased life annuity rates"
        titles[WLR_SLUG] = "Whole of life assurance rates"
    if INCLUDE_EVIDENCE:
        titles[EVIDENCE_SLUG] = "Nominees' annuity quotations"
    for when, intro, groups in CORRECTIONS_LOG:
        log_html.append(f"<h3>{esc(when)}</h3>")
        log_html.append(f"<p>{esc(intro)}</p>")
        for slug, items in groups:
            heading = (f'<a href="/{slug}/">{esc(titles[slug])}</a>' if slug else "All pages")
            log_html.append(f"<p><strong>{heading}</strong></p>")
            log_html.append('<ul class="log">' + "".join(f"<li>{esc(i)}</li>" for i in items) + "</ul>")
    log_html = "\n".join(log_html)
    ld = {
        "@context": "https://schema.org",
        "@graph": [website_ld(), person_ld(), {
            "@type": "WebPage",
            "@id": url,
            "url": url,
            "name": title,
            "description": desc,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE}/#website"},
            "author": {"@id": f"{SITE}/#steve-hunt"},
            "about": {"@id": f"{SITE}/#website"},
            "datePublished": "2026-10-01",  # first published 1 October 2026; never moves (R01)
            "dateModified": TODAY.isoformat(),
            "lastReviewed": REVIEWED.isoformat(),
        }],
    }
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(seo_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_GB">
<style>{CSS}</style>
{ld_script(ld)}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">About this site</p>
<h1>{esc(title)}</h1>
<p class="byline">By <a href="#about-the-author">Steve Hunt ACII TEP</a> &middot; Last updated {nice_date(TODAY)}</p>
<p>Every answer on this site is written by Steve Hunt ACII TEP, a Chartered Insurance Risk Manager and Trust and Estate Practitioner who has worked in UK financial services since 1980. This page explains where the answers come from, how they are backed up, and what has been corrected.</p>

<h2 id="how">How each answer is backed up</h2>
<p>Beside each answer is a Sources line, and each page ends with a full list of its sources. Every source carries one of these labels, so you can see what kind of authority stands behind each statement:</p>
<ul>
{labels_html}
</ul>
<p>Where the law is clear, it comes first, linked to the official text. Where HMRC's published view and Steve's reading differ, both are shown and labelled.</p>

<h2 id="transcripts">Videos and transcripts</h2>
<p>Each video page carries the full transcript of its video. The transcript records what is said in the video, and its words are not changed after publication. If something said in a video needs correcting or qualifying, a dated note is added beside the words it relates to.</p>

<h2 id="dates">Dates</h2>
<p>Each page shows when it was published and when it was last reviewed. The review date changes only when the page has actually been reviewed, not to make it look fresh. Tax rules change, so always check the date.</p>

<h2 id="corrections">Corrections and updates</h2>
{log_html}

<h2 id="errors">Spotted an error?</h2>
<p>Comment on the video on <a href="{YOUTUBE_CHANNEL}" rel="me">YouTube</a> or on the article on <a href="{LINKEDIN}" rel="me">LinkedIn</a>. Comments are read, and anything wrong will be put right and logged here.</p>

{author_box()}
<p class="disclaimer">Everything on this site is education only. It is not advice, not a personal recommendation, and not an invitation to do business. Tax rules change, and nothing here takes account of your circumstances.</p>
</article>
</main>
{footer_html()}
</body>
</html>
"""


PP_MENTION_URL = "https://professionalparaplanner.co.uk/iht-and-pensions-webinar-your-question-answered/"
PP_MENTION_TITLE = "IHT and pensions webinar: your question answered"
# 16 December 2026: a quiet line on the five nominees' annuity pages, under About Steve Hunt
PP_MENTION_SLUGS = {"nominees-annuity", "nominees-annuity/guide", "what-is-a-nominees-annuity",
                    "nominees-annuity-rates", "is-buying-a-nominees-annuity-a-lifetime-gift"}


def pp_mention_html(slug):
    if slug not in PP_MENTION_SLUGS:
        return ""
    return (f'<p>Standard Life referred to Steve Hunt\'s work on nominees\' annuities in '
            f'<a href="{PP_MENTION_URL}" target="_blank" rel="noopener">Professional Paraplanner, '
            f'10 December 2026</a>.</p>\n')
ABOUT_MODIFIED = max(TODAY, date(2026, 12, 30))  # 30 Dec: five article pages added to the list; 29 Dec: house in trust article added to the list; 10 Dec: Professional Paraplanner mention; 21 Dec: link to the dated ideas record; 27 Dec: where to check, and who Steve works through


def about_page():
    url = ABOUT_URL
    title = "About Steve Hunt ACII TEP"
    seo_title = f"{title} | {SITE_NAME}"
    desc = ("Steve Hunt ACII TEP is a Chartered Insurance Risk Manager and Trust and Estate Practitioner, in UK "
            "financial services since 1980. What he writes about here.")
    bio = ("Steve Hunt is a Chartered Insurance Risk Manager, an Associate of the Chartered Insurance Institute "
           "(ACII), and a Trust and Estate Practitioner (TEP), a full member of STEP. He has worked in UK financial "
           "services since 1980, in pensions, protection and estate planning. He writes about inheritance tax, the "
           "April 2027 pension changes, annuities, whole of life assurance and trusts.")
    pages = [f'<li><a href="/{g["slug"]}/">{esc(g["title"])}</a>: a guide, every question answered with its sources</li>'
             for g in GUIDES]
    pages += [f'<li><a href="/{v["slug"]}/">{esc(v["title"])}</a>: the video, its key facts and the full transcript</li>'
              for v in VIDEOS]
    pages.append(f'<li><a href="{NEOIA_PATH}">{esc(NEOIA_TITLE)}</a>: the article, the video and the full transcript</li>')
    # 30 Dec 2026: the later article pages, which were missing from this list
    for path, heading, kind in (
        ("/is-buying-a-nominees-annuity-a-lifetime-gift/",
         "Is buying a nominees' annuity a lifetime gift for inheritance tax from April 2027?", "the article"),
        ("/can-my-children-inherit-my-annuity/",
         "Can my children inherit my annuity? Inheritance tax from April 2027",
         "the article, the video and the full transcript"),
        ("/single-life-or-joint-life-second-death/",
         "Single life or joint life second death? Whole of life assurance and inheritance tax",
         "the article, the video and the full transcript"),
        ("/purchased-life-annuity/",
         "What is a purchased life annuity, how is it taxed, and can it reduce inheritance tax?", "explained, with its sources"),
        ("/putting-your-house-in-trust/",
         "Putting your house in trust in the UK: a good idea, yes or no?",
         "the article, the video and the full transcript"),
    ):
        pages.append(f'<li><a href="{path}">{esc(heading)}</a>: {kind}</li>')
    articles = [f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in ARTICLES.values()]
    page = {
        "@type": "ProfilePage",
        "@id": url,
        "url": url,
        "name": title,
        "description": desc,
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "mainEntity": {"@id": f"{SITE}/#steve-hunt"},
        "about": {"@id": f"{SITE}/#steve-hunt"},
        # Google wants a full date and time here (ProfilePage dateCreated and dateModified)
        "dateCreated": london_datetime(date.fromisoformat(ABOUT_PUBLISHED)),
        "datePublished": ABOUT_PUBLISHED,
        "dateModified": london_datetime(ABOUT_MODIFIED),
        "publishingPrinciples": CORRECTIONS_URL,
    }
    person = add_orcid(person_ld())
    person["subjectOf"] = [{
        "@type": "Article",
        "headline": PP_MENTION_TITLE,
        "url": PP_MENTION_URL,
        "datePublished": "2026-12-10",
        "author": {"@type": "Person", "name": "Neil Jones", "jobTitle": "Senior Technical Engagement Manager, Standard Life"},
        "publisher": {"@type": "Organization", "name": "Professional Paraplanner"},
    }]
    # 28 Dec 2026: Steve's photo, and where he is based
    person["image"] = {"@type": "ImageObject", "url": f"{SITE}/images/{ABOUT_PHOTO}", "caption": ABOUT_PHOTO_ALT,
                       "width": 480, "height": 480}
    person["homeLocation"] = {"@type": "Place", "name": "South Witham, near Grantham, Lincolnshire, United Kingdom"}
    # 27 Dec 2026: the same person on the public registers, and the firms he works through
    person["sameAs"] = list(person["sameAs"]) + [STEP_PROFILE, FCA_PERSON]
    person["affiliation"] = [
        {"@type": "Organization", "name": "Raven Wealth", "url": "https://www.ravenwealth.co.uk/",
         "description": "A trading style of Eadon & Co Ltd, which is authorised and regulated by the Financial Conduct Authority (FCA number 816029).",
         "parentOrganization": {"@type": "Organization", "name": "Eadon & Co Ltd",
                                "identifier": {"@type": "PropertyValue", "propertyID": "FCA firm reference number",
                                               "value": "816029", "url": FCA_EADON}}},
        {"@type": "Organization", "name": "Tuto Money Limited", "url": "https://www.tuto.org.uk/",
         "description": "Authorised and regulated by the Financial Conduct Authority (FCA number 492514).",
         "identifier": {"@type": "PropertyValue", "propertyID": "FCA firm reference number",
                        "value": "492514", "url": FCA_TUTO}},
        {"@type": "Organization", "name": "Arthur Raymond & Co Limited", "url": "https://arthur-raymond.co.uk/",
         "description": "Trust and estate planning. Companies House lists Stephen Hunt as its director. Not regulated by the Financial Conduct Authority. Supervised by HMRC for anti-money laundering.",
         "identifier": {"@type": "PropertyValue", "propertyID": "Companies House company number",
                        "value": "15189672", "url": CH_ARTHUR_RAYMOND}},
    ]
    # 27 Dec 2026: Tuto's own page names Steve as its adviser. Hidden data only: the page is a sales page.
    person["subjectOf"] = list(person["subjectOf"]) + [{
        "@type": "WebPage",
        "name": "Whole of life insurance for inheritance tax | Tuto Money",
        "url": TUTO_WOL_PAGE,
        "publisher": {"@type": "Organization", "name": "Tuto Money Limited"},
    }]
    ld = {"@context": "https://schema.org", "@graph": [website_ld(), person, page]}
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(seo_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_GB">
<meta property="profile:first_name" content="Steve">
<meta property="profile:last_name" content="Hunt">
<style>{CSS}</style>
{ld_script(ld)}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">About the author</p>
<h1>Steve Hunt ACII TEP</h1>
<p class="byline">Chartered Insurance Risk Manager and Trust and Estate Practitioner &middot; Last updated {nice_date(ABOUT_MODIFIED)}</p>
<img src="/images/{ABOUT_PHOTO}" alt="{esc(ABOUT_PHOTO_ALT)}" width="160" height="160" style="float:right;width:160px;height:160px;border-radius:50%;margin:0 0 12px 20px">
<p>Steve Hunt built this website to answer the questions people ask about inheritance tax, in plain English. His aim, in his own words: &ldquo;for you to make your own informed decisions&rdquo;.</p>
<p>{esc(bio)}</p>

<h2 id="qualifications">Qualifications</h2>
<ul>
<li><strong>ACII:</strong> Associate of the Chartered Insurance Institute, the professional body for the insurance and financial planning profession. Steve was elected an Associate on 18 November 2015. <a href="{CII_TITLES}" target="_blank" rel="noopener">The Institute's designations and titles</a>.</li>
<li><strong>Chartered Insurance Risk Manager:</strong> a chartered title awarded by the Chartered Insurance Institute to qualified members. The Institute awarded Steve the title on 12 April 2016. <a href="{CIRM_REGISTER}" target="_blank" rel="noopener">The title on the GOV.UK register of regulated professions</a>.</li>
<li><strong>TEP:</strong> Trust and Estate Practitioner. Only full members of STEP, the Society of Trust and Estate Practitioners, can use these letters. Steve has been a full member of STEP since 18 March 2026. <a href="{STEP_SITE}" target="_blank" rel="noopener">STEP</a>.</li>
</ul>

<h2 id="check">Where to check these facts</h2>
<p>Steve's full name is Stephen Hunt. The registers below list him under that name.</p>
<ul>
<li><strong>STEP:</strong> the STEP Directory lists Mr Stephen Hunt as a full member (TEP), with Raven Wealth as his firm. <a href="{STEP_PROFILE}" target="_blank" rel="noopener me">Stephen Hunt in the STEP Directory</a>.</li>
<li><strong>The Financial Conduct Authority:</strong> the Financial Services Register lists Stephen Hunt, known as Steve, at Eadon &amp; Co Ltd, the firm that trades as Raven Wealth, and records his membership of the Chartered Insurance Institute. <a href="{esc(FCA_PERSON)}" target="_blank" rel="noopener me">Stephen Hunt on the Financial Services Register</a>.</li>
<li><strong>The Chartered Insurance Institute:</strong> the Institute's member search lists Mr Stephen Hunt as a Chartered Insurance Risk Manager, with the designation ACII, in the Insurance Institute of Peterborough. Type in Stephen Hunt: <a href="{CII_MEMBER_SEARCH}" target="_blank" rel="noopener">the Chartered Insurance Institute's member search</a>.</li>
</ul>

<h2 id="firms">Who Steve works through</h2>
<p>This website is Steve's own. It is not the website of any firm. Steve earns his living as an adviser. These are the firms he works through.</p>
<ul>
<li>Investment, pension, annuity and drawdown advice is given through Raven Wealth, a trading style of <a href="{esc(FCA_EADON)}" target="_blank" rel="noopener">Eadon &amp; Co Ltd</a>, which is authorised and regulated by the Financial Conduct Authority (FCA number 816029).</li>
<li>Protection advice is given through <a href="{esc(FCA_TUTO)}" target="_blank" rel="noopener">Tuto Money Limited</a>, which is authorised and regulated by the Financial Conduct Authority (FCA number 492514).</li>
<li>Trust and estate planning is provided through <a href="{CH_ARTHUR_RAYMOND}" target="_blank" rel="noopener">Arthur Raymond &amp; Co Limited</a> (company number 15189672). <a href="{CH_ARTHUR_RAYMOND_OFFICERS}" target="_blank" rel="noopener">Companies House lists Stephen Hunt as its director</a>. Arthur Raymond is not regulated by the Financial Conduct Authority. It is supervised by HMRC for anti-money laundering.</li>
</ul>

<h2 id="experience">Experience</h2>
<p>Steve started at MGM Assurance in 1980. He went on to senior pensions roles at William M Mercer, Reed International, Varity Holdings, P&amp;G Bland and Pearl Assurance. He has served as a pension scheme trustee. Steve then moved into advising on annuities, drawdown, pension transfers and retirement income. He joined Raven Wealth in January 2022. He is based in South Witham, near Grantham in Lincolnshire.</p>
<p>Where an answer on this site draws on that experience rather than on the law or HMRC's published guidance, its source is labelled Steve's experience.</p>

<h2 id="writing">What he writes about here</h2>
<p>Plain English explanations of UK inheritance tax: the April 2027 change that brings unused pension funds into the estate, the nominees' annuity, whole of life assurance and trusts. Each subject has a page built around a video, with its key facts, the questions it answers and a full transcript. The biggest subjects also have a guide that answers every question, each answer with its sources.</p>
<ul>
{chr(10).join(pages)}
</ul>

<h2 id="ideas">Steve's ideas, with dates</h2>
<p>Steve keeps a dated record of the inheritance tax ideas and names he has published, with links to each original and to a copy kept by the Internet Archive's Wayback Machine: <a href="/steve-hunt-inheritance-tax-ideas/">Steve Hunt's inheritance tax ideas and names: a dated record</a>.</p>

<h2 id="articles">LinkedIn articles behind these pages</h2>
<p>The pages draw on Steve's LinkedIn articles, which set out his reasoning at greater length.</p>
<ul>
{chr(10).join(articles)}
</ul>
<p><a href="{LINKEDIN}" rel="me">All of Steve's articles on LinkedIn</a></p>

<h2 id="method">How the answers are backed up</h2>
<p>Every answer gives its sources, each labelled by the kind of authority it carries: the law, case law, HMRC's published view, dated provider evidence, published sources, or Steve's own analysis or experience. Where his reading goes beyond settled law, it is labelled as his analysis, with HMRC's published position beside it. Corrections are dated and logged. <a href="{CORRECTIONS_PATH}">Sources, method and corrections</a>.</p>

<h2 id="press">In the professional press</h2>
<p><a href="{PP_MENTION_URL}" target="_blank" rel="noopener">{esc(PP_MENTION_TITLE)}</a> (Professional Paraplanner, 10 December 2026). Neil Jones, Senior Technical Engagement Manager at Standard Life, answered a question on nominees' annuities and inheritance tax, and wrote that Standard Life is "aware of Stephen Hunt's media content on the subject".</p>

<h2 id="research">Research papers</h2>
<ul>
<li><a href="{PAPER5_URL}" target="_blank" rel="noopener">{esc(PAPER5_TITLE)}</a> (Paper 2026/05, Zenodo, 23 December 2026, DOI {PAPER5_DOI}).</li>
<li><a href="{PAPER4_URL}" target="_blank" rel="noopener">{esc(PAPER4_TITLE)}</a> (Paper 2026/04, Zenodo, 22 December 2026, DOI {PAPER4_DOI}).</li>
<li><a href="{PAPER3_URL}" target="_blank" rel="noopener">{esc(PAPER3_TITLE)}</a> (Paper 2026/03, Zenodo, 22 December 2026, DOI {PAPER3_DOI}).</li>
<li><a href="{PAPER2_URL}" target="_blank" rel="noopener">{esc(PAPER2_TITLE)}</a> (Paper 2026/02, Zenodo, 22 December 2026, DOI {PAPER2_DOI}).</li>
<li><a href="{PAPER_URL}" target="_blank" rel="noopener">{esc(PAPER_TITLE)}</a> (Paper 2026/01, Zenodo, 21 December 2026, DOI {PAPER_DOI}).</li>
</ul>

<h2 id="elsewhere">Elsewhere</h2>
<ul>
<li><a href="{LINKEDIN}" rel="me">Steve Hunt on LinkedIn</a></li>
<li><a href="{YOUTUBE_CHANNEL}" rel="me">Steve Hunt ACII TEP on YouTube</a></li>
<li><a href="{X_PROFILE}" rel="me">Steve Hunt ACII TEP on X</a></li>
<li><a href="{ORCID_URL}" rel="me">Steve Hunt's ORCID record ({ORCID_ID})</a></li>
</ul>

<p class="disclaimer">Everything on this site is education only. It is not advice, not a personal recommendation, and not an invitation to do business. Tax rules change, and nothing here takes account of your circumstances.</p>
</article>
</main>
{footer_html()}
</body>
</html>
"""


EVIDENCE_CSS = """
.tablewrap{overflow-x:auto;margin:1em 0 .4em}
table.ev{border-collapse:collapse;width:100%;font-size:.95rem}
table.ev th,table.ev td{border-bottom:1px solid var(--rule);padding:8px 10px;text-align:left;vertical-align:top}
table.ev thead th{border-bottom:2px solid var(--gold)}
table.ev tbody th{font-weight:600;width:36%}
table.ev caption{caption-side:top;text-align:left;color:var(--muted);font-size:.9rem;padding:0 0 .4em}
"""


def evidence_page():
    url = EVIDENCE_URL
    guide = next(g for g in ALL_GUIDES if g["slug"] == "nominees-annuity/guide")
    video = next(v for v in VIDEOS if v["slug"] == "nominees-annuity")
    pay_q = next(q for q, _, _ in guide["qa"] if q.startswith("What does a nominees' annuity pay?"))
    who_q = next(q for q, _, _ in guide["qa"] if q == "Who can be a nominee?")
    guide_live = guide["slug"] in _LIVE_GUIDE_SLUGS
    title = "The nominees' annuity example: what two insurers quoted in August 2026"
    seo_title = f"Nominees' annuity example: the quotations | {SITE_NAME}"
    desc = ("What Just and Canada Life quoted in August 2026 for the nominees' annuity example: £500,000, "
            "lives aged 75 and 45. Expired rates, not a recommendation.")
    doc_sources = ["q_just_doc", "q_cl_doc"]
    further_sources = ["q_just_aug", "just_terms", "q_cl_doc", "q_cl_aug"]
    nominee_sources = ["q_age40", "q_just_sep", "q_cl_sep", "fa2004p15", "fa2004p27A", "fa2004p27AA", "ptm071200"]
    duration_sources = ["q_just_doc", "q_just_aug", "just_terms", "q_cl_doc", "q_cl_aug", "fa2004p27AA", "ptm072200"]
    pub = nice_date(date.fromisoformat(EVIDENCE_PUBLISHED))
    rows = [
        ("Purchase price", "£500,000.00", "£500,000.00"),
        ("Income a year, before tax", "£29,153.64", "£28,925.76"),
        ("Income a month (the yearly income divided by 12)", "£2,429.47", "£2,410.48"),
        ("Annuity rate (the yearly income divided by the price)", "5.83%", "5.79%"),
        ("Income to the second life if the first life dies first", "100%: £29,153.64 a year",
         "100%: £28,925.76 a year"),
        ("Rate guaranteed", "Until 24 August 2026, extended to 24 September 2026 if Just received the "
         "application by 24 August", "If Canada Life received the completed application by 24 August 2026 "
         "and the money by 24 September 2026"),
    ]
    rows_html = "\n".join(f'<tr><th scope="row">{esc(a)}</th><td>{esc(b)}</td><td>{esc(c)}</td></tr>'
                          for a, b, c in rows)
    if guide_live:
        guide_pay = f'<a href="/{guide["slug"]}/#{slugify(pay_q)}">{esc(pay_q)}</a>'
        guide_who = f' The guide explains <a href="/{guide["slug"]}/#{slugify(who_q)}">who can be a nominee</a>.'
        used_in = (f'The <a href="/{guide["slug"]}/">nominees\' annuity guide</a> and the '
                   f'<a href="/{video["slug"]}/">nominees\' annuity video page</a> use')
        related = (f'<div class="related"><p><strong>Where these figures are used:</strong> the guide answer '
                   f'{guide_pay}, and the <a href="/{video["slug"]}/">nominees\' annuity video page</a>.</p></div>')
    else:
        guide_who = ""
        used_in = f'The <a href="/{video["slug"]}/">nominees\' annuity video page</a> uses'
        related = (f'<div class="related"><p><strong>Where these figures are used:</strong> the '
                   f'<a href="/{video["slug"]}/">nominees\' annuity video page</a>.</p></div>')
    page = {
        "@type": "WebPage",
        "@id": url,
        "url": url,
        "name": title,
        "headline": title,
        "description": desc,
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": EVIDENCE_PUBLISHED,
        "dateModified": EVIDENCE_PUBLISHED,
        "publishingPrinciples": CORRECTIONS_URL,
        "about": [{"@type": "Thing", "name": "Nominees' annuity"}, {"@type": "Thing", "name": "Joint life annuity"}],
        "mentions": [{"@type": "Organization", "name": "Just Retirement Limited"},
                     {"@type": "Organization", "name": "Canada Life Limited"}],
        "citation": [source_ld(k) for k in unique(doc_sources + further_sources + nominee_sources
                                                  + duration_sources)],
    }
    ld = {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page]}
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(seo_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_GB">
<style>{CSS}{EVIDENCE_CSS}</style>
{ld_script(ld)}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Provider evidence &middot; Nominees' annuity</p>
<h1>{esc(title)}</h1>
<p class="byline">By <a href="#about-the-author">Steve Hunt ACII TEP</a> &middot; Quotations dated 10 and 11 August 2026 &middot; Extract published {pub}</p>
<p>{used_in} two quotations obtained in August 2026. This page sets out what those two documents say, so that readers can see exactly what the figures rest on. The rates have expired, and nothing here is a recommendation.</p>
<p>These were quotation illustrations for a fictitious example, not records of policies purchased. The Just illustration was supplied by Just itself. The amounts and the guarantee wording below are recorded as historical documentary evidence, not as offers open for acceptance now.</p>

<section class="answer" id="in-short">
<h2>In short</h2>
<p>On 11 August 2026 Just quoted £29,153.64 a year, and on 10 August 2026 Canada Life quoted £28,925.76 a year. Each was for a lifetime annuity on two lives, bought with £500,000 of pension money. The first life was a man aged 75. If he dies first, 100% of the income is then paid to the second life, a woman aged 45. Neither quotation uses the word nominee; that point is explained below. Both rates were guaranteed for a few weeks only, until 24 September 2026 at the latest, and have expired.</p>
</section>

<h2 id="the-quotations">The two quotations</h2>
<div class="tablewrap"><table class="ev">
<caption>Quoted in August 2026. These rates have expired.</caption>
<thead><tr><th scope="col"></th><th scope="col">Just, 11 August 2026</th><th scope="col">Canada Life, 10 August 2026</th></tr></thead>
<tbody>
{rows_html}
</tbody>
</table></div>
<p class="note">The monthly figures and the annuity rates are worked out from the yearly income. Every other figure is as printed on the quotations.</p>
{sources_html(doc_sources)}

<h2 id="terms">What the quotations say</h2>
<ul class="facts">
<li>Product: a lifetime annuity, as both quotations call it, bought with £500,000 from a registered pension scheme. Just's quotation shows no tax-free lump sum taken; Canada Life's does not mention one.</li>
<li>First life: male, aged 75 on the date of the quotation. Second life: female, aged 45. In the guide and the video they are a fictitious father and his daughter.</li>
<li>Level income: it never increases, so its buying power falls as prices rise. Canada Life's quotation warns of this.</li>
<li>Paid monthly in arrears, without proportion: no part payment is made for the days between the last payment and a death.</li>
<li>If the first life dies first, 100% of the income is then paid to the second life. Canada Life's quotation says this starts only after the first life's death. Neither quotation says how long it lasts: see below.</li>
<li>No guarantee period. Canada Life's quotation shows none, and under that heading Just's says only that the income will continue throughout the first life's lifetime.</li>
<li>No value protection on either, and no cash-in or surrender value at any time, so nothing more would be paid once both lives had died. Canada Life's quotation adds that once the cancellation period has passed, the policy cannot be changed in any way.</li>
<li>No adviser charge paid out of the purchase price. Canada Life's quotation shows an adviser charge of £0.00, and Just's says it has not been asked to make any adviser charge payment.</li>
<li>The income is taxable. Both quotations say income tax is normally taken off before the income is paid.</li>
<li>Both quotations say the income could be changed if any of the details given were wrong or changed.</li>
</ul>
<p>Both quotations say they should be read with the insurer's Key Features Document. The quotation alone is not the full contract; the applicable policy conditions and schedule must also be checked. The supporting evidence used for the second life's payment duration is distinguished below.</p>

<h2 id="further-evidence">Further evidence held</h2>
<ul class="facts">
<li>Just: the request for its illustration, sent on 8 August 2026, asked for 100% of the income to continue to the daughter for the rest of her life, and for the standard rate rather than an enhanced one, with both lives in good health. Just supplied the figures on 11 August 2026 as non-underwritten rates on the basis requested, and the same day confirmed that the figure could be published.</li>
<li>Just's published policy conditions say the contract is formed by the application, any medical statements, the policy conditions and the policy schedule (condition 3.1), and that the dependant's income shown in the policy schedule is paid to the surviving dependant "for the remainder of their life" (condition 6.2.1). These are Just's current published conditions, retrieved on 3 October 2026, not a policy schedule issued for this example.</li>
<li>Canada Life: the request for its quotation, sent on 9 August 2026, asked for 100% of the income to continue to the daughter for the rest of her life, and for the standard rate rather than an enhanced one, with both lives in good health. Canada Life supplied the quotation on 10 August 2026 on that request, described the continuing income as a dependant's pension nominated at outset, and the same day confirmed it was happy to be named.</li>
</ul>
{sources_html(further_sources)}

<h2 id="nominee-or-dependant">Nominee or dependant?</h2>
<p>Neither quotation uses the word nominee. Just's quotation calls the second life the dependant, and Canada Life's calls her the second annuitant, with "Dependant's income" in its summary. So the nominee point does not come from these documents. It comes from the pension tax rules and from the insurers' separate answers.</p>
<p>For the annuity and nominee rules discussed here, a member's child aged 23 or over is not a dependant merely because the member supports them financially. Impairment and certain older-scheme protections can change that. The fictitious daughter is assumed to fall outside those exceptions and to be nominated by her father. On those assumptions, a qualifying related annuity for her is a nominees' annuity.</p>
<p>In August 2026 both insurers said they would write a nominees' annuity where the nominee is aged 40 or over. In September 2026 Just told Steve that its documents use the word dependant for both dependants and nominees, and that its application form is the member's binding nomination.{guide_who}</p>
{sources_html(nominee_sources)}

<h2 id="how-long">How long the second life's income lasts</h2>
<p>Neither quotation sheet expressly states how long the second life's income lasts. For the Just example, Steve requested lifetime continuation and Just replied on the requested basis. Just's separately published policy conditions, condition 6.2.1, also provide for the surviving named second life's income for the remainder of that person's life. For the Canada Life example, Steve likewise requested lifetime continuation, and Canada Life quoted on that request. The pension tax rules permit a nominees' annuity to last for life or to end earlier on marriage or civil partnership. That permitted alternative does not establish that either illustration contains such an ending condition.</p>
{sources_html(duration_sources)}

<h2 id="withheld">What this page leaves out, and why</h2>
<ul>
<li>The names and dates of birth on the quotations. The two lives were fictitious, and their ages on the date of the quotation are given instead.</li>
<li>The postcode Canada Life used to price its quotation.</li>
<li>The name and address of the adviser firm that requested Canada Life's quotation.</li>
<li>The intermediary details on Just's quotation. Just produced that quotation itself, so they show one of Just's own accounts, not an adviser firm.</li>
<li>The insurers' reference numbers.</li>
<li>The documents themselves. They are the insurers' documents, so this page describes them rather than reproducing them. The originals are held on file.</li>
</ul>

<h2 id="why-named">Why the insurers are named</h2>
<p>Naming the insurers records where the quotations came from. It is not a recommendation of either insurer or of this kind of annuity. The other insurers asked in August 2026 said no at that time, though some were reviewing, and the market may have changed since.</p>

<h2 id="today">Today's rates</h2>
<p>The quotation guarantees expired by 24 September 2026. These are historical illustrations, not current offers. A new quotation would need to be obtained; its income and terms could differ according to the rates and case details at that time. Canada Life's quotation points readers to MoneyHelper, the free guidance service backed by government, to compare annuities from different insurers: <a href="https://www.moneyhelper.org.uk/en/pensions-and-retirement/taking-your-pension/compare-annuities" target="_blank" rel="noopener">MoneyHelper: Compare annuities</a>.</p>
{nar_today_html()}

{related}

{author_box()}
<p class="disclaimer">This page is education only. It records dated quotations that have expired. It is not advice, not a personal recommendation, and not an invitation to do business, and nothing here takes account of your circumstances.</p>
</article>
</main>
{footer_html()}
</body>
</html>
"""


def not_found_page():
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_BASE}<meta name="robots" content="noindex">
<title>Page not found | {esc(SITE_NAME)}</title>
<style>{CSS}</style>
</head>
<body>
{header_html()}
<main class="wrap">
<h1>That page is not here</h1>
<p>Try the <a href="/">home page</a>, which lists every video with its transcript.</p>
</main>
{footer_html()}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# The page for accountants. Drafted 19 November 2026 from Steve's one page factsheet (version 4).
# 20 November 2026: KISS on top with one download, the tool box in words, and the technical brief underneath.
# The words of the two examples, the worst case panel and the tool box are Steve's own, unchanged.
# ---------------------------------------------------------------------------
ACC_SLUG = "pensions-and-inheritance-tax-from-april-2027/for-accountants"
ACC_PATH = f"/{ACC_SLUG}/"
ACC_URL = f"{SITE}{ACC_PATH}"
ACC_SHORT_TITLE = "Pensions and inheritance tax: for accountants"
ACC_TITLE = "Pensions and inheritance tax from 6 April 2027: what UK accountants need to know"
ACC_PUBLISHED = os.environ.get("ACC_PUBLISHED", "2026-11-20")  # set to the real go-live date when published
ACC_CHECKED = "20 November 2026"  # the law on this page is described as at this date
ACC_READ = "19 and 20 November 2026"  # the dates the law on this page was read at source
ACC_UPDATED = "20 November 2026"  # the date of the last change to this page
TOOL_UPDATED = "2026-11-21"  # the date of the last change to the tool box page
TOOL_READ = "19, 20 and 21 November 2026"  # the dates the law on the tool box page was read at source
ACC_PDF_WORDS_NAME = "pensions-and-inheritance-tax-from-6-april-2027-one-page-factsheet-for-accountants-in-words.pdf"
TOOL_SLUG = "pensions-and-inheritance-tax-from-april-2027/tool-box"
TOOL_PATH = f"/{TOOL_SLUG}/"
TOOL_URL = f"{SITE}{TOOL_PATH}"
TOOL_SHORT_TITLE = "Pensions and inheritance tax: the tool box"
TOOL_TITLE = "Inheritance tax on a pension from 6 April 2027: the tool box"
TOOL_DESC = ("Ten headline ways to plan for inheritance tax on a pension from 6 April 2027, each with "
             "its conditions and the law. For UK accountants.")
TOOL_SHORT = ("Ten headline planning tools for inheritance tax on a pension from 6 April 2027. Each "
              "tool has its conditions and the law beside it.")
TOOL_LEAD = ("This page sets out ten headline tools for planning around inheritance tax on a pension from 6 April "
             "2027: whole of life assurance in trust, a nominees' annuity, an impaired life annuity, gifts out of "
             "income, part of the home in trust, a purchased life annuity, a home income plan, business and "
             "agricultural property relief, outright gifts, and cover paid for by a business.")
ACC_PDF_WORDS = f"/downloads/{ACC_PDF_WORDS_NAME}"
ACC_DESC = ("From 6 April 2027 most unused pension funds count for UK inheritance tax (Finance Act 2026). Worked "
            "examples, payment notices, deadlines and the law.")
ACC_SHORT = ("For deaths on or after 6 April 2027, most unused pension funds and pension death benefits count as "
             "part of the estate for UK inheritance tax. The pension is only charged its share of the estate's "
             "bill. The rest falls on the non-pension assets, which can mean the family home.")
ACC_LEAD = ("For deaths on or after 6 April 2027, most unused pension funds and pension death benefits count as part "
            "of the estate for UK inheritance tax (IHT), under the Finance Act 2026. A pension left to a husband, "
            "wife, civil partner or charity is normally still free of inheritance tax.")
ACC_LEAD2 = ("The pension scheme pays only the pension's own share of the estate's inheritance tax bill, and only "
             "when it is given a payment notice. The rest of the bill falls on the non-pension assets, which can "
             "mean the family home.")
ACC_TIMELINE = ("The pension scheme has 28 days from a request to give the personal representatives the value of "
                "the pension. The inheritance tax is due by the end of the sixth month after the month of death, "
                "with interest after that. The scheme has 35 days to pay its share once it is given a payment "
                "notice. A withholding notice lasts no longer than 15 months after the end of the month of death.")
ACC_BUDGET = [
    ("Prospective personal representatives.", "People who expect to be the personal representatives will be able to "
     "direct a pension scheme administrator to pay the inheritance tax due on the pension to HMRC, when certain "
     "conditions are met. From 6 April 2027."),
    ("Gifts to charity.", "Those administering the estate will be able to choose whether the pension counts in the "
     "general part of the estate or as a separate part, when working out the lower 36% rate of inheritance tax for "
     "an estate that leaves enough to charity. From 6 April 2027."),
    ("The two-year rule.", "Pension death benefits that would be free of income tax will no longer become taxable "
     "just because they are paid more than two years after the scheme administrator learned of the death. For "
     "payments made on or after 28 October 2026."),
    ("Lump sums over the allowance.", "Where the member died under 75 and a lump sum death benefit is more than the "
     "lump sum and death benefit allowance, the tax on the excess will be assessed and collected through a new "
     "stand-alone process, charged on the beneficiary at their marginal rate. The income tax relief for inheritance "
     "tax paid on the same money is kept. The change has retrospective effect for relevant lump sum death benefits "
     "paid on or after 6 April 2024. The inheritance tax parts apply to deaths on or after 6 April 2027."),
]

SOURCES.update({
    "ihta227": ("Law", "Inheritance Tax Act 1984, s.227", f"{LEG}/ukpga/1984/51/section/227"),
    "ootlar_pensions": ("HMRC", "HMRC: Budget 2026, overview of tax legislation and rates, 28 October 2026, "
                        "paragraphs 1.17, 1.18 and 1.27",
                        "https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-"
                        "ootlar/budget-2026-overview-of-tax-legislation-and-rates-ootlar"),
    "fa2004s160": ("Law", "Finance Act 2004, s.160", f"{LEG}/ukpga/2004/12/section/160"),
    "fa2026sch12": ("Law", "Finance Act 2026, Schedule 12", f"{LEG}/ukpga/2026/11/schedule/12"),
    "ihta106": ("Law", "Inheritance Tax Act 1984, s.106", f"{LEG}/ukpga/1984/51/section/106"),
    "fa1986sch20": ("Law", "Finance Act 1986, Schedule 20, paragraph 6", f"{LEG}/ukpga/1986/41/schedule/20"),
    "fa1986s102B": ("Law", "Finance Act 1986, s.102B", f"{LEG}/ukpga/1986/41/section/102B"),
    "ihta117": ("Law", "Inheritance Tax Act 1984, s.117", f"{LEG}/ukpga/1984/51/section/117"),
    "fa2004s164": ("Law", "Finance Act 2004, s.164", f"{LEG}/ukpga/2004/12/section/164"),
    "fa2004s208": ("Law", "Finance Act 2004, s.208", f"{LEG}/ukpga/2004/12/section/208"),
    "hmrc_2yr": ("HMRC", "HMRC policy paper, 28 October 2026: tax treatment of pension and lump sum death benefits "
                 "under the two-year rule",
                 "https://www.gov.uk/government/publications/income-tax-removing-the-pensions-tax-two-year-rule/"
                 "tax-treatment-of-pension-and-lump-sum-death-benefits-under-the-two-year-rule"),
})


def _gbp(n):
    return "£" + f"{int(round(n)):,}"


def acc_figures():
    """Every figure on the page, worked from the inputs, so the build fails if a figure drifts."""
    nrb, rnrb = 325_000, 175_000

    def iht(estate):
        r = max(0, 2 * rnrb - max(0, estate - 2_000_000) / 2)  # taper: £1 lost for every £2 over £2 million
        return max(0, estate - 2 * nrb - r) * 0.40

    f = {}
    # Example 1
    f["e1_before"] = iht(1_000_000)
    f["e1_after"] = iht(1_500_000)
    f["e1_share"] = f["e1_after"] * 500_000 / 1_500_000
    f["e1_rest"] = f["e1_after"] - f["e1_share"]
    # Example 2
    f["e2_before"] = iht(2_000_000)
    f["e2_after"] = iht(2_700_000)
    f["e2_extra"] = f["e2_after"] - f["e2_before"]
    f["e2_pct"] = 700_000 / 2_700_000 * 100
    f["e2_share"] = f["e2_after"] * 700_000 / 2_700_000
    f["e2_rest"] = f["e2_after"] - f["e2_share"]
    f["e2_rest_more"] = f["e2_rest"] - f["e2_before"]
    f["e2_direct"] = 700_000 * 0.40          # tax on the pension itself
    f["e2_rnrb"] = 2 * rnrb * 0.40           # tax from the lost residence nil rate bands
    assert round(f["e2_direct"] + f["e2_rnrb"]) == round(f["e2_extra"]) == 420_000
    # Worst case, on Example 2
    f["left"] = 700_000 - round(f["e2_share"])
    f["yearly"] = f["left"] / 20
    assert f["yearly"] <= 25_140  # every £1 drawn sits inside the £100,000 to £125,140 band
    f["yearly_tax"] = f["yearly"] * 0.60
    f["it20"] = f["left"] * 0.60
    f["worst_total"] = f["e2_extra"] + f["it20"]
    f["basic"] = f["left"] * 0.20
    f["lump_it"] = 25_140 * 0.60 + (f["left"] - 25_140) * 0.45
    f["lump_total"] = f["e2_extra"] + f["lump_it"]
    expect = {"e1_before": 0, "e1_after": 200_000, "e1_share": 66_667, "e1_rest": 133_333,
              "e2_before": 400_000, "e2_after": 820_000, "e2_extra": 420_000, "e2_share": 212_593,
              "e2_rest": 607_407, "e2_rest_more": 207_407, "left": 487_407, "yearly": 24_370,
              "yearly_tax": 14_622, "it20": 292_444, "worst_total": 712_444, "basic": 97_481,
              "lump_it": 223_104, "lump_total": 643_104}
    for k, v in expect.items():
        assert round(f[k]) == v, (k, f[k], v)
    assert f"{f['e2_pct']:.2f}" == "25.93"
    return f


ACC_CSS = """
:root{--red:#A3261D}
.toc{background:#fff;border:1px solid var(--rule);border-radius:4px;padding:12px 18px;margin:1.4em 0}
.toc p{margin:0 0 .3em;font-weight:600;color:var(--navy)}
.toc ol{margin:0;padding-left:1.3em}
.toc li{margin:.25em 0}
.exnote{color:var(--muted);font-style:italic;font-size:.95rem}
.exgrid{display:grid;grid-template-columns:1fr;gap:18px;margin:1.2em 0}
@media(min-width:720px){.exgrid{grid-template-columns:1fr 1fr}}
.ex{border:1px solid var(--rule);border-radius:6px;background:#fff;padding:0 16px 14px}
.ex h3{margin:0 -16px 12px;padding:10px 16px;background:var(--ivory);border-bottom:1px solid var(--rule);font-size:1.12rem;border-radius:6px 6px 0 0}
.ex p{margin:.55em 0;max-width:none}
.crit{font-weight:700;color:var(--navy);margin:1.1em 0 .4em!important;letter-spacing:.02em}
.tablewrap{overflow-x:auto;margin:.8em 0 .4em}
table.fig{border-collapse:collapse;width:100%;font-size:.97rem;margin:.2em 0 .6em}
table.fig caption{caption-side:top;text-align:left;font-weight:700;color:var(--navy);padding:0 0 .35em}
table.fig th{text-align:left;font-weight:400;padding:6px 10px 6px 0;vertical-align:top}
table.fig td{text-align:right;padding:6px 0;white-space:nowrap;font-variant-numeric:tabular-nums;vertical-align:top}
table.fig.lined th,table.fig.lined td{border-bottom:1px solid var(--rule)}
table.fig tr.red th,table.fig tr.red td{color:var(--red);font-weight:700}
table.fig tr.sum th,table.fig tr.sum td{font-weight:700;border-top:2px solid var(--gold);border-bottom:0}
table.fig th small{display:block;color:var(--muted);font-size:.88em}
.worst{background:var(--ivory);border-left:5px solid var(--red);padding:14px 20px;margin:1.3em 0}
.worst h3{margin:0 0 .3em}
.worst ol{margin:.3em 0 .2em;padding-left:1.3em}
.worst li{margin:.25em 0}
.worst .big{color:var(--red);font-weight:700;font-size:1.3rem;line-height:1.3;font-family:Caladea,Cambria,Georgia,serif;margin:.8em 0 .3em}
.worst p{margin:.4em 0}
ol.tools{padding-left:1.4em}
ol.tools li{margin:.75em 0}
ol.ask li{margin:.7em 0;font-size:1.05rem}
.paste{border:1px dashed var(--gold);background:#fff;padding:14px 18px;margin:1em 0;border-radius:4px}
.paste p{margin:.5em 0;max-width:none}
.btn{display:inline-block;background:var(--navy);color:var(--ivory);padding:12px 22px;border-radius:4px;text-decoration:none;font-weight:600;border:0;font:inherit;font-weight:600;cursor:pointer}
.btn:hover{background:var(--navy2);color:var(--ivory)}
.btn.small{padding:8px 16px;font-size:.92rem}
ul.law li{margin:.55em 0}
ol.tools .src{margin:.3em 0 0}
ol.tools .cond{margin:.35em 0 .2em;font-size:.95rem;color:var(--muted);max-width:none}
.keyfacts{background:#fff;border:1px solid var(--rule);border-radius:4px;padding:12px 20px;margin:1.4em 0}
.keyfacts h2{border:0;margin:.2em 0 .4em;padding:0;font-size:1.2rem}
.keyfacts li{margin:.4em 0}
.one{background:var(--ivory);border-left:4px solid var(--gold);padding:10px 16px;margin:1em 0;max-width:none}
.dl{background:#fff;border:1px solid var(--rule);border-left:5px solid var(--gold);border-radius:4px;padding:14px 20px;margin:1.2em 0 1.6em}
.dl p{margin:.4em 0;max-width:none}
.dl .note{margin-top:.8em}
.dl .dl-h{font-weight:700;color:var(--navy);font-size:1.12rem}
.dl .dl-b{display:flex;flex-wrap:wrap;gap:12px;margin-top:.7em}
.brief{border-top:3px solid var(--gold);margin-top:3em;padding-top:.2em}
.brief h2{border-top:0;padding-top:0;margin-top:1em}
"""


def _fig_table(rows, caption=None, lined=False):
    out = ['<div class="tablewrap"><table class="fig' + (" lined" if lined else "") + '">']
    if caption:
        out.append(f"<caption>{esc(caption)}</caption>")
    for row in rows:
        label, amount = row[0], row[1]
        cls = row[2] if len(row) > 2 else ""
        small = row[3] if len(row) > 3 else ""
        sm = f"<small>{esc(small)}</small>" if small else ""
        out.append(f'<tr{(" class=" + chr(34) + cls + chr(34)) if cls else ""}><th scope="row">{esc(label)}{sm}</th>'
                   f"<td>{esc(amount)}</td></tr>")
    out.append("</table></div>")
    return "\n".join(out)


ACC_TOOLS = [
    ("Whole of Life Assurance (WOL)", "life cover that pays out on death, whenever death happens. Written in trust, the payout goes to the trust "
     "for the heirs and is normally outside the estate.",
     'The policy is written in trust, so the payout goes to the trust for the heirs. Each premium is a gift. Premiums above the £3,000 annual exemption (section 19) rely on the exemption for normal expenditure out of income (section 21). Where an annuity has also been bought on the same life, the premiums count as normal expenditure only if the annuity and the policy are shown not to be associated operations (section 21(2)). A premium that no exemption covers is a lifetime gift into the trust.',
     ['ihta19', 'ihta21', 'ihta21_2']),
    ("Nominees' Annuity", "an annuity bought with pension money in the member's lifetime that carries on being "
     "paid to a named person (the nominee) after death. The pension fund used leaves the estate, but "
     "buying one may count as a lifetime gift with a 7-year clock. Providers currently need the nominee to be 40 or "
     "over. Normal Expenditure out of Income (NEOI gifting surplus income) can also be used.",
     "The annuity for the nominee is left out of the estate at death only where it was bought together with the member's own lifetime annuity (section 150A). Whether buying one counts as a lifetime gift is not settled: HMRC has not said and no court has ruled, so the 7-year point is Steve's analysis. The minimum age of 40 is the practice of the insurers that quoted. It is not a rule of law.",
     ['q_age40', 'ihta150A', 'ihta3A', 'ihta7', 'ihta21', 'steve_pet']),
    ("Impaired Life Annuity", "also takes funds out of the estate immediately and again Normal Expenditure out of "
     "Income (NEOI gifting surplus income) can also be used. Either as gifts as cash or into a trust",
     'A lifetime annuity with no guarantee period and no value protection stops at death, so no fund is left to count. A guarantee period or value protection leaves a payment that needs its own inheritance tax assessment. Gifts of the income are exempt only if they meet the three tests in line 4.',
     ['ihta21', 'tn']),
    ("Normal Expenditure out of Income (NEOI)", "genuine regular gifts from surplus income are outside the estate "
     "immediately, with no 7-year clock.",
     "Three tests, and all three must be met: the gift is part of the giver's normal expenditure, it is made out of income, and the giver is left with enough income to keep up the usual standard of living (section 21).",
     ['ihta21']),
    ("Main property into trust", "using an Interest in Possession Trust, part of the property value put into trust "
     "can be out of the estate after seven years, when set up correctly.",
     'A lifetime gift into this kind of trust is not a potentially exempt transfer (section 3A). It is a chargeable transfer when it is made. Kept within the £325,000 nil rate band, with no other chargeable gifts in the seven years before, no inheritance tax is due on the way in, and after seven years the gift no longer counts (section 7). The trust is within the relevant property rules, with a charge at each ten-year anniversary and when property leaves the trust (sections 64 and 65). If the giver goes on living in the home, a full market rent must be paid for the share given away. If it is not, the gift with reservation rules treat that share as still in the estate (Finance Act 1986, sections 102 and 102B, and Schedule 20, paragraph 6).',
     ['ihta3A', 'ihta7', 'ihta64', 'ihta65', 'fa1986s102', 'fa1986s102B', 'fa1986sch20']),
    ("Purchased Life Annuity", "for those in good health where own funds are used to buy an annuity which again "
     "takes assets immediately out of the estate with no 7-year clock.",
     'Buying an annuity from an insurer at the going rate is a purchase and not a gift, so the price paid is not a transfer of value (section 10). An annuity with no guarantee stops at death. The tax-free capital part of each payment is not income for the normal expenditure out of income exemption (section 21(3)), so gifts of that part need another exemption or come under the 7-year rule.',
     ['ihta10', 'ihta21_134', 'ihta3A']),
    ("Home Income Plan", "a loan secured on the main residence is used to buy an income for life. The loan is a "
     "debt, which can reduce the value of the estate.",
     'A debt is taken into account in valuing the estate (section 5(3)), and a loan secured on the home is taken to reduce the value of the home (section 162(4)). At death the loan counts only so far as it is repaid out of the estate (section 175A). Why the estate value matters: above £2,000,000 an estate loses £1 of residence nil rate band for every £2 (section 8D). With 40% inheritance tax, that makes an effective 60% on the estate between £2,000,000 and £2,700,000, where two residence nil rate bands of £175,000 are available. How the loan and the annuity are treated depends on the plan.',
     ['ihta5', 'ihta162', 'ihta175A', 'ihta8D', 'rnrb']),
    ("BPR and APR", "using a business or agricultural property to secure assets up to £2.5 million where two years "
     "can apply and not seven.",
     'The £2.5 million is one allowance for business property and agricultural property together (Finance Act 2026, Schedule 12, new section 124D). Qualifying property above the allowance gets 50% relief. The unused allowance of a husband, wife or civil partner who died first can be transferred (new section 124E). Business property must normally have been owned for two years (section 106). Agricultural property must have been occupied by the owner for two years, or owned for seven years and farmed throughout by the owner or someone else (section 117).',
     ['fa2026sch12', 'ihta106', 'ihta117']),
    ("Pure gifting", "gifts above the allowances carry a 7-year clock",
     'A gift to a person is a potentially exempt transfer: no inheritance tax if the giver lives seven years. A gift into most trusts is a chargeable transfer when it is made (section 3A). The tax on a gift that fails tapers after three years (section 7).',
     ['ihta19', 'ihta3A', 'ihta7']),
    ("Business owners", "life cover can be arranged through the business: relevant life cover, key person cover "
     "and registered group life (death in service) cover. Registered group life benefits stay outside IHT after "
     "April 2027.",
     "Qualifying death in service benefits are left out of the estate (section 150A). Key person cover pays the company, not the family.",
     ['ihta150A', 'tn334']),
]

ACC_QUESTIONS = [
    "What are all of the client's pensions worth today, added together?",
    "What is the whole estate worth once the pensions are added in? Watch for £2 million, where the residence nil "
    "rate band starts to be lost.",
    "Where will the cash come from to pay the inheritance tax that falls on the non-pension assets?",
]

ACC_PASTE = [
    "Pensions and inheritance tax: the rules change on 6 April 2027.",
    "For deaths on or after that date, most unused pension funds count as part of a person's estate for "
    "inheritance tax. Take a "
    "married couple whose home and savings come to £1,000,000, with pensions of £500,000 on top. On the second "
    "death today, the inheritance tax could be nil. From 6 April 2027 it could be £200,000.",
    "The pension scheme only pays the pension's share of that bill, about £67,000. The other £133,000 has to come "
    "from the rest of the estate, which can mean the family home.",
    "The example assumes the home is left to the children and all allowances are unused. Source: Steve Hunt ACII "
    "TEP, inheritancetaxexplained.co.uk. General information, not personal advice.",
]

ACC_FAQ = [
    ("What changes for pensions and inheritance tax on 6 April 2027?", ACC_LEAD + " " + ACC_LEAD2,
     ["ihta150A", "fa2026s66", "fa2026s71", "ihta18", "ihta23", "tn"]),
    ("Does the pension pay the inheritance tax it causes?",
     "No. The pension is only charged its share of the whole estate's inheritance tax bill, in proportion to its "
     "value. With a £1,000,000 estate and a £500,000 pension, all of it taxable, the bill is £200,000 and the "
     "pension is charged one third of it, £66,667. The other £133,333 falls on the non-pension assets.",
     ["ihta265", "ihta226B", "tn732", "steve_example"]),
    ("Can the pension scheme pay the whole inheritance tax bill?",
     "No. A payment notice cannot be for more than the tax, with interest, due on the pension in that scheme, or "
     "more than the benefits the scheme has still to pay out. "
     "Inheritance tax paid under a payment notice is an authorised payment, and there is no authorised way for the "
     "scheme to pay the tax on the other assets direct to HMRC. The scheme cannot be told to pay more than the "
     "pension's share, and it cannot choose to pay more as an authorised payment. The family can draw benefits from "
     "what is left in the pension and pay the rest of the bill themselves.",
     ["ihta226B", "fa2004s160", "fa2004s164", "fa2004s208", "tn732", "tn2_validity"]),
    ("Which pension death benefits are left out of inheritance tax from 6 April 2027?", EXCLUSIONS_TEXT,
     EXCLUSIONS_SOURCES),
    ("How can the tax be more than the pension was worth?",
     "In a worst case, the pension causes extra inheritance tax and the family then pays income tax on what they "
     "draw. With a £2,000,000 estate and a £700,000 pension, the extra inheritance tax is £420,000. If the parent "
     "who dies last is 75 or over, and a daughter earning £100,000 draws the rest over 20 years at 60%, the income "
     "tax is about £292,000. That is about £712,000 of tax on a £700,000 pension, with no growth and at today's "
     "tax rates.",
     ["ihta8D", "ihta265", "itepa579CZA", "ita35", "steve_example"]),
    ("When is the inheritance tax on a pension due, and what are the deadlines?", ACC_TIMELINE,
     ["si2026818", "ihta226", "ihta233", "payiht", "ihta226B", "ihta226A"]),
    ("What did the Budget of 28 October 2026 change for pensions and inheritance tax?",
     "Four changes were announced, all due in Finance Bill 2026-27 and none yet law. " +
     " ".join(f"{h} {t}" for h, t in ACC_BUDGET),
     ["ootlar_pensions", "hmrc_2yr"]),
]


def accountants_ld():
    url = ACC_URL
    keys = unique(k for _, _, ks in ACC_FAQ for k in ks)
    keys = unique(keys + ["ihta8A", "ihta7", "ihta226A", "ihta227", "fa2026s67", "itepa567B", "hmrc_2yr",
                          "ootlar_pensions", "si2026818", "ppi2025", "hmrc_policy2025"])
    faq = {
        "@type": "FAQPage",
        "@id": f"{url}#faq",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a, "citation": [source_ld(k) for k in unique(ks)]}}
            for q, a, ks in ACC_FAQ
        ],
    }
    page = {
        "@type": ["WebPage", "LearningResource", "Article"],
        "@id": url,
        "url": url,
        "name": ACC_TITLE,
        "headline": ACC_TITLE,
        "description": ACC_DESC,
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": ACC_PUBLISHED,
        "dateModified": ACC_PUBLISHED,
        "lastReviewed": ACC_PUBLISHED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"},
        "publishingPrinciples": CORRECTIONS_URL,
        "mainEntity": {"@id": f"{url}#faq"},
        "learningResourceType": "Reference guide",
        "audience": {"@type": "Audience", "audienceType": "UK accountants and tax advisers"},
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Inheritance tax", "Pensions and inheritance tax from 6 April 2027", "Unused pension funds",
                   "Residence nil rate band")],
        "keywords": "pensions and inheritance tax 2027, accountants, unused pension funds, residence nil rate "
                    "band taper, payment notice, section 226B, section 265",
        "encoding": [
            {"@type": "MediaObject", "contentUrl": f"{SITE}{ACC_PDF_WORDS}", "encodingFormat": "application/pdf",
             "name": "Pensions and inheritance tax from 6 April 2027: one page factsheet for accountants"},
        ],
        "citation": [source_ld(k) for k in keys],
    }
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, faq]}


def accountants_home_html():
    return (f'<h2 id="for-accountants" style="border:0;margin-top:1.6em">For accountants</h2>\n'
            f'<p><a href="{ACC_PATH}">{esc(ACC_TITLE)}</a>: two worked examples, the workings, the law with links, '
            f"three questions for the next client meeting and a one page factsheet to download.</p>\n"
            f'<p><a href="{TOOL_PATH}">{esc(TOOL_TITLE)}</a>: ten headline planning tools, each with its conditions '
            f"and the law.</p>\n")


def accountants_page():
    f = acc_figures()
    url = ACC_URL
    seo_title = "Pensions and inheritance tax 2027: guide for UK accountants"
    assert len(seo_title) <= 60 and len(ACC_DESC) <= 155, (len(seo_title), len(ACC_DESC))
    published = nice_date(date.fromisoformat(ACC_PUBLISHED))

    ex1 = f"""<section class="ex">
<h3>Example 1 &nbsp; Mr and Mrs £1m estate</h3>
{_fig_table([("Current estate EXCLUDING pension", "£1,000,000"), ("Combined DC pensions Mr & Mrs", "£500,000"),
             ("IHT Prior to April 2027", "£0"), ("IHT post April 2027", "£200,000", "red")])}
<p class="crit">THIS IS THE CRITICAL PART…</p>
<p>The pension does not pay / cover the £200,000</p>
<p><strong><em>IT IS ONLY CHARGED ITS SHARE</em></strong> based on the whole estate.</p>
<p>The pension is 1/3 of the whole estate so is only charged 1/3 of the IHT bill: <strong>{_gbp(f['e1_share'])}</strong></p>
<p>The remaining <strong>{_gbp(f['e1_rest'])}</strong> comes from the NON-PENSION ASSETS and if that is the house then the house may have to be sold.</p>
</section>"""
    ex2 = f"""<section class="ex">
<h3>Example 2 &nbsp; Mr and Mrs £2m estate</h3>
{_fig_table([("Current estate EXCLUDING pension", "£2,000,000"), ("Combined DC pensions Mr & Mrs", "£700,000"),
             ("IHT Prior to April 2027", "£400,000"), ("IHT post April 2027", "£820,000", "red")])}
<p><strong>And the total loss of the Residence Nil Rate Band (RNRB)</strong></p>
<p class="crit">THIS IS THE CRITICAL PART…</p>
<p>The pension does not pay / cover the £420,000 it is responsible for</p>
<p><strong><em>IT IS ONLY CHARGED ITS SHARE</em></strong> based on the whole estate.</p>
<p>The pension is 25.93% of the whole estate so is only charged 25.93% of the IHT bill: <strong>{_gbp(f['e2_share'])}</strong></p>
<p>The remaining <strong>{_gbp(f['e2_rest'])}</strong> comes from the NON-PENSION ASSETS. That is {_gbp(f['e2_rest_more'])} more than the £400,000 before.</p>
</section>"""

    work1 = _fig_table([
        ("Estate excluding pension", "£1,000,000"),
        ("Pensions", "£500,000"),
        ("Whole estate from 6 April 2027", "£1,500,000", "sum"),
        ("Less two nil rate bands", "£650,000", "", "2 × £325,000"),
        ("Less two residence nil rate bands", "£350,000", "", "2 × £175,000"),
        ("Taxable", "£500,000", "sum"),
        ("Inheritance tax at 40%", _gbp(f["e1_after"]), "red"),
        ("The pension's share", _gbp(f["e1_share"]), "", "£500,000 ÷ £1,500,000 = 1/3 of the bill"),
        ("Falls on the non-pension assets", _gbp(f["e1_rest"]), "", "the other 2/3 of the bill"),
    ], caption="Example 1: the workings", lined=True)
    work2 = _fig_table([
        ("Estate excluding pension", "£2,000,000"),
        ("Pensions", "£700,000"),
        ("Whole estate from 6 April 2027", "£2,700,000", "sum"),
        ("Less two nil rate bands", "£650,000", "", "2 × £325,000"),
        ("Less residence nil rate bands", "£0", "",
         "£1 is lost for every £2 over £2,000,000, so the whole £350,000 is lost at £2,700,000"),
        ("Taxable", "£2,050,000", "sum"),
        ("Inheritance tax at 40%", _gbp(f["e2_after"]), "red"),
        ("Inheritance tax before April 2027", _gbp(f["e2_before"]), "",
         "£2,000,000 less £1,000,000 of allowances, at 40%"),
        ("Extra inheritance tax caused by the pension", _gbp(f["e2_extra"]), "sum"),
        ("The pension's share", _gbp(f["e2_share"]), "",
         "£700,000 ÷ £2,700,000 = 7/27, or 25.93%, of the £820,000 bill"),
        ("Falls on the non-pension assets", _gbp(f["e2_rest"]), "", "the other 74.07% of the bill"),
    ], caption="Example 2: the workings", lined=True)

    worst_work = _fig_table([
        ("Pension at death", "£700,000"),
        ("Less the pension's share of the inheritance tax", _gbp(f["e2_share"]), "",
         "paid by the scheme direct to HMRC"),
        ("Left in the pension for Daughter", _gbp(f["left"]), "sum"),
        ("Drawn over 20 tax years, each year", _gbp(f["yearly"])),
        ("Income tax at 60%, each year", _gbp(f["yearly_tax"])),
        ("Income tax over 20 years", _gbp(f["it20"]), "red"),
    ], caption="The income tax: the workings", lined=True)
    worst_split = _fig_table([
        ("Inheritance tax paid out of the pension", _gbp(f["e2_share"])),
        ("Extra inheritance tax that falls on the non-pension assets", _gbp(f["e2_rest_more"])),
        ("Income tax paid by Daughter on what she draws", _gbp(f["it20"])),
        ("Total tax caused by the £700,000 pension", _gbp(f["worst_total"]), "sum"),
    ], caption="Where the £712,000 falls", lined=True)

    faq_html = "\n".join(f"<h3>{esc(q)}</h3>\n<p>{esc(a_)}</p>\n{sources_html(ks)}" for q, a_, ks in ACC_FAQ)
    asks = "\n".join(f"<li>{esc(q)}</li>" for q in ACC_QUESTIONS)
    paste = "\n".join(f"<p>{esc(p_)}</p>" for p_ in ACC_PASTE)
    law = [
        ("ihta150A", "brings most unused pension funds and pension death benefits into the estate, and lists what "
                     "is left out."),
        ("fa2026s71", "the change applies to deaths on or after 6 April 2027."),
        ("ihta18", "the exemption for a husband, wife or civil partner."),
        ("ihta23", "the exemption for gifts to charity."),
        ("ihta265", "the tax on an estate is attributed to each part in proportion to its value."),
        ("fa2026s67", "rewrites section 210 of the Inheritance Tax Act 1984: who is liable for the tax on the "
                      "pension."),
        ("ihta226A", "withholding notices: no more than 50% of a beneficiary's entitlement is paid out, until 15 "
                     "months after the end of the month of death at the latest. Excluded and exempt benefits are "
                     "outside the limit."),
        ("ihta226B", "payment notices: at least £1,000, no more than the tax and interest the person giving the "
                     "notice is liable for on the pension, and no more than the benefits still to be paid; paid "
                     "within 35 days."),
        ("ihta227", "tax on land can be paid by ten equal yearly instalments."),
        ("ihta8A", "the unused nil rate band of a husband, wife or civil partner who died first can be claimed on "
                   "the second death."),
        ("ihta8D", "the residence nil rate band, and its taper above £2 million."),
        ("fa2004s160", "the payments a registered pension scheme is authorised to make."),
        ("fa2004s164", "the list of authorised payments, which includes inheritance tax paid under section 226B."),
        ("fa2004s208", "the tax charge on an unauthorised payment."),
        ("itepa579CZA", "drawdown income paid to a beneficiary is free of income tax where the member died under "
                        "75 and the conditions are met."),
        ("itepa567B", "relief so that inheritance tax borne on the pension can be taken off before income tax is "
                      "charged on it, where its conditions are met."),
        ("ita35", "the personal allowance falls by £1 for every £2 of adjusted net income over £100,000."),
        ("si2026818", "the timetable for a pension scheme to give the personal representatives the value of the "
                      "pension: within 28 days of a request. A provisional estimate is allowed, with the actual "
                      "value within 14 days of being ascertained."),
        ("ihta226", "inheritance tax is due six months after the end of the month of death."),
        ("ihta233", "interest on inheritance tax paid late."),
    ]
    law_html = "\n".join(f"<li>{source_link(k)}: {esc(t)}</li>" for k, t in law)
    hmrc = ["tn", "tn22", "tn732", "tn2_validity", "tn2_beneficiary", "tn8", "tn1124", "ootlar_pensions",
            "hmrc_2yr", "rnrb", "payiht", "itrates"]
    budget = "\n".join(f"<li><strong>{esc(h)}</strong> {esc(t)}</li>" for h, t in ACC_BUDGET)
    hmrc_html = "\n".join(f"<li>{source_link(k)}</li>" for k in hmrc)
    for k, _ in law:
        assert SOURCES[k][0] == "Law", k
    for k in hmrc:
        assert SOURCES[k][0] == "HMRC", k

    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(seo_title)}</title>
<meta name="description" content="{esc(ACC_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(ACC_TITLE)}">
<meta property="og:description" content="{esc(ACC_DESC)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/pensions-and-inheritance-tax-from-april-2027.jpg">
<meta property="og:locale" content="en_GB">
<meta property="article:published_time" content="{ACC_PUBLISHED}">
<meta name="twitter:card" content="summary_large_image">
<style>{CSS}{ACC_CSS}</style>
{ld_script(accountants_ld())}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">For accountants &middot; The law and the sums &middot; <a href="{TOOL_PATH}">The tool box</a></p>
<h1>{esc(ACC_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a> &middot; Published {published} &middot; Last updated {ACC_UPDATED} &middot; The law on this page was read at source on {ACC_READ}</p>

<section class="answer" id="short-answer">
<h2>What changes for pensions and inheritance tax on 6 April 2027?</h2>
<p>{esc(ACC_LEAD)}</p>
<p>{esc(ACC_LEAD2)}</p>
<p>Add the income tax on what the family then draws and, in a worst case, the total tax can be more than the pension was worth.</p>
</section>
<div class="dl" id="download">
<p class="dl-h">The one page factsheet for accountants, to print or pass on</p>
<p class="dl-b"><a class="btn" href="{ACC_PDF_WORDS}">Download the one page factsheet (PDF)</a></p>
<p class="note">The two examples, the worst case and the tool box on one side of A4.</p>
</div>

<section class="keyfacts" id="key-facts">
<h2>Key facts: pensions and inheritance tax from 6 April 2027</h2>
<ul>
<li><strong>Start date.</strong> Deaths on or after 6 April 2027 (Finance Act 2026, section 71).</li>
<li><strong>What counts.</strong> Most unused pension funds and pension death benefits, including money left in drawdown. The Act calls the value "notional pension property".</li>
<li><strong>What is left out.</strong> Dependants' scheme pensions, dependants' or nominees' annuities bought together with the member's own lifetime annuity, and qualifying death in service benefits.</li>
<li><strong>Still exempt.</strong> A pension left to a husband, wife, civil partner or charity.</li>
<li><strong>The pension's share.</strong> The tax on an estate is shared between its parts in proportion to their values (Inheritance Tax Act 1984, section 265).</li>
<li><strong>Who pays.</strong> The personal representatives are liable. The pension scheme pays its share direct to HMRC within 35 days of a payment notice for at least £1,000 (section 226B).</li>
<li><strong>When.</strong> Inheritance tax is due by the end of the sixth month after the month of death. Interest runs after that.</li>
<li><strong>How many estates.</strong> HMRC estimates that in 2027/28 about 10,500 estates will pay inheritance tax that would not have before, and about 38,500 will pay more.</li>
</ul>
{sources_html(["fa2026s71", "ihta150A", "tn331", "tn332", "tn333", "tn334", "ihta18", "ihta23", "ihta265", "fa2026s67", "ihta226B", "ihta226", "ihta233", "payiht", "hmrc_policy2025"])}
</section>
<p>From 6th April 2027 over £1 tn... of pension funds will come 'in scope' of IHT in the UK. <strong>That is One Trillion Pounds.</strong></p>
<p class="note">{esc(TRILLION_TEXT)}</p>
{sources_html(["ihta150A", "fa2026s66", "fa2026s71", "ihta18", "ihta23", "ppi2025", "pa1trn"])}

<nav class="toc" aria-label="On this page">
<p>On this page</p>
<ol>
<li><a href="#short-answer">What changes on 6 April 2027?</a></li>
<li><a href="#download">Download the one page factsheet</a></li>
<li><a href="#key-facts">Key facts</a></li>
<li><a href="#examples">Two of the most common examples</a></li>
<li><a href="#worst-case">How can the tax be more than the pension was worth?</a></li>
<li><a href="#technical-brief">The technical brief</a>
<ol>
<li><a href="#workings">How is the inheritance tax on a pension worked out?</a></li>
<li><a href="#left-out">Which pension death benefits are left out, and what is exempt?</a></li>
<li><a href="#whole-bill">Who pays the tax, and can the pension scheme pay the whole bill?</a></li>
<li><a href="#timeline">When is the tax due? A timeline</a></li>
<li><a href="#worst-case-workings">The worst case: how is the £712,000 worked out?</a></li>
<li><a href="#budget-2026">What did the Budget of 28 October 2026 change?</a></li>
<li><a href="#tool-box">What can be done? The tool box has a page of its own</a></li>
<li><a href="#three-questions">Three questions for your next client meeting</a></li>
<li><a href="#newsletter">A paragraph for your client newsletter</a></li>
<li><a href="#faq">Questions and answers</a></li>
<li><a href="#the-law">The law, with links</a></li>
</ol></li>
</ol>
</nav>

<h2 id="examples">Two of the most common examples</h2>
<p class="exnote">Both examples assume a married couple, the second death, the home left to the children and all allowances unused.</p>
<div class="exgrid">
{ex1}
{ex2}
</div>
<p class="one"><strong>Example 1 in short.</strong> With a £1,000,000 estate and £500,000 of pensions, the inheritance tax on the second death rises from nil to {_gbp(f['e1_after'])} for a death on or after 6 April 2027. The pension scheme pays {_gbp(f['e1_share'])} of it. The other {_gbp(f['e1_rest'])} falls on the non-pension assets.</p>
<p class="one"><strong>Example 2 in short.</strong> With a £2,000,000 estate and £700,000 of pensions, the inheritance tax rises from {_gbp(f['e2_before'])} to {_gbp(f['e2_after'])}. The pension scheme pays {_gbp(f['e2_share'])}. The other {_gbp(f['e2_rest'])} falls on the non-pension assets.</p>
{sources_html(["ihta150A", "ihta265", "ihta8A", "ihta8D", "ihta7", "steve_example"])}

<h2 id="worst-case">How can the tax be more than the pension was worth?</h2>
<div class="worst">
<h3>Worst case. If:</h3>
<ol>
<li>The parent who dies last is 75 or over</li>
<li>Daughter draws the pension as income, about £24,000 a year</li>
<li>Daughter already earns £100,000, so every £1 drawn is taxed at 60%</li>
<li>The estate is over £2 million, as in Example 2</li>
</ol>
<p class="big">This can result in MORE TAX than the pension was worth!</p>
<p>Example 2: £420,000 of extra IHT, plus about £292,000 of income tax over 20 years, is about £712,000 of tax on a £700,000 pension (no growth, today's tax rates).</p>
</div>
<p class="one"><strong>The worst case in short.</strong> On the facts of Example 2, a £700,000 pension can cause about £712,000 of tax: {_gbp(f['e2_extra'])} of extra inheritance tax, plus about £292,000 of income tax paid by the daughter on what she draws over 20 years.</p>
<p class="note">The workings are in <a href="#worst-case-workings">the technical brief</a> further down this page.</p>
{sources_html(["ihta8D", "ihta265", "itepa579CZA", "ita35", "steve_example"])}

<div class="brief">
<h2 id="technical-brief">The technical brief: how inheritance tax on a pension works from 6 April 2027</h2>
<p>The rest of this page is the detail behind the one page factsheet: the workings, who pays, the deadlines, what the Budget changed and the law, with links.</p>
</div>

<h2 id="workings">How is the inheritance tax on a pension worked out?</h2>
<p>The pension's value is added to the rest of the estate, the inheritance tax is worked out on the total, and the bill is then shared between the pension and the other assets in proportion to their values (section 265).</p>
<p>Before 6 April 2027 a pension with discretionary death benefits normally sits outside the estate, and the examples assume that. In Example 1 the £1,000,000 estate is covered by £1,000,000 of allowances, so there is no inheritance tax. For a death on or after 6 April 2027 the pension is added in.</p>
{work1}
<p>In Example 2 the pension does two things. It is taxed itself, and it takes the estate over £2,000,000, so the residence nil rate bands are lost as well. The extra £420,000 is {_gbp(f['e2_direct'])} of tax on the pension itself (40% of £700,000) plus {_gbp(f['e2_rnrb'])} from the lost residence nil rate bands (40% of £350,000).</p>
{work2}
<h3 id="assumptions">The facts behind the two examples</h3>
<ul>
<li>The first of the couple to die left everything to the survivor, including the pension. No inheritance tax was paid then and no allowance was used. The estate of the first to die was under £2 million.</li>
<li>The survivor still holds both pensions at the second death. An inherited pension that is still in drawdown counts in the survivor's estate.</li>
<li>The home is worth at least £350,000 and goes to the children or grandchildren.</li>
<li>The unused allowances of the first to die are claimed on the second death. No gifts were made in the seven years before it.</li>
<li>The whole estate is taxable, so the tax is shared in proportion to value. Where part of the estate is exempt or gets a relief, for example a share left to a charity, the shares change.</li>
</ul>
{sources_html(["ihta8A", "ihta8D", "ihta7", "ihta265", "ihta18", "tn2_beneficiary", "rnrb", "steve_example"])}

<h2 id="left-out">Which pension death benefits are left out, and what is exempt?</h2>
<p>{esc(EXCLUSIONS_TEXT)}</p>
{sources_html(EXCLUSIONS_SOURCES)}
<p>A pension that goes to a husband, wife, civil partner or charity is normally free of inheritance tax (sections 18 and 23). Tax may then be due when the second of the couple dies, as in the two examples.</p>
{sources_html(["ihta18", "ihta23"])}

<h2 id="whole-bill">Who pays the inheritance tax on a pension, and can the scheme pay the whole bill?</h2>
<p><strong>Who is liable.</strong> The personal representatives are liable for the inheritance tax on the pension. A person in whom the pension property is vested, such as a beneficiary who receives it, is liable too. The trustees of a registered pension scheme are not liable as trustees. A trustee who is also the scheme administrator can still be liable as scheme administrator. The scheme administrator is liable only where a benefit is paid in breach of a withholding notice, or where the administrator fails to act on a payment notice (Inheritance Tax Act 1984, section 210, as rewritten by the Finance Act 2026, section 67).</p>
<p><strong>Can the pension scheme pay the whole inheritance tax bill? No.</strong> The tax on an estate is attributed to its parts in proportion to their values (section 265). In the two examples the whole estate is taxable, so the pension bears its share and no more.</p>
<p><strong>The payment notice.</strong> The personal representatives, or a beneficiary, can give the scheme administrator a payment notice. The notice must be for at least £1,000. It cannot be for more than the tax, with interest, that the person giving the notice is liable for on the pension in that scheme. It also cannot be for more than the benefits the scheme has still to pay out. The scheme administrator then has 35 days to pay HMRC (section 226B).</p>
<p><strong>Why the scheme cannot pay more.</strong> Inheritance tax paid under section 226B is an authorised payment (Finance Act 2004, section 164). There is no authorised way for the scheme to pay the tax on the house or the other assets direct to HMRC. A payment the law does not authorise is not void, but it carries an unauthorised payment charge (sections 160 and 208). So the scheme cannot be told to pay more than the pension's share, and it cannot choose to pay more as an authorised payment.</p>
<p><strong>Where the rest of the money comes from.</strong> The family can still use the pension to help with the rest of the bill. They draw benefits from what is left in the pension and pay the tax themselves. Where the member died at 75 or over, what they draw is taxed as their income first.</p>
<p><strong>The withholding notice.</strong> The personal representatives, or people who expect to be the personal representatives, can also give the scheme administrator a withholding notice. While the notice runs, the scheme may not pay any beneficiary more than 50% of their entitlement. The limit does not apply to an excluded benefit or an exempt benefit, for example a benefit going to a husband, wife, civil partner or charity (section 226A(6)). The notice ends when the tax and interest are paid, when it is withdrawn, or 15 months after the end of the month of death, whichever comes first (section 226A).</p>
<p><strong>Instalments.</strong> Inheritance tax on a house can be paid by ten equal yearly instalments, with interest, if the person paying elects. If the house is sold, the unpaid tax falls due at once (section 227). HMRC's technical note rules out instalments for the pension itself.</p>
<p>The new pension sections (210, 226A and 226B) apply only to deaths on or after 6 April 2027, so no court has yet ruled on them.</p>
{sources_html(["fa2026s67", "ihta265", "ihta226A", "ihta226B", "ihta227", "fa2004s160", "fa2004s164", "fa2004s208", "tn22", "tn732", "tn2_validity", "tn1124", "payiht"])}

<h2 id="timeline">When is the inheritance tax on a pension due? A timeline for the executor and the accountant</h2>
<p>{esc(ACC_TIMELINE)}</p>
<ul class="law">
<li><strong>Within 28 days of a request.</strong> The scheme administrator gives the personal representatives the value of the pension. The value can be a provisional estimate. The actual value then follows within 14 days of being ascertained.</li>
<li><strong>By the end of the sixth month after the month of death.</strong> The inheritance tax is due. Interest runs on tax paid after that.</li>
<li><strong>Within 35 days of a payment notice.</strong> The scheme administrator pays the pension's share to HMRC.</li>
<li><strong>Until 15 months after the end of the month of death, at the latest.</strong> A withholding notice can hold back all but 50% of a beneficiary's entitlement.</li>
<li><strong>Over ten years.</strong> Tax on a house can be paid by ten equal yearly instalments, with interest. Instalments are not available for the pension itself.</li>
</ul>
{sources_html(["si2026818", "ihta226", "ihta233", "payiht", "ihta226B", "ihta226A", "ihta227", "tn1124"])}

<h2 id="worst-case-workings">The worst case: how is the £712,000 worked out?</h2>
<p>The £712,000 is {_gbp(f['e2_extra'])} of extra inheritance tax plus about £292,000 of income tax paid by the daughter on what she draws from the pension over 20 years.</p>
{worst_work}
<p><strong>Why 60%?</strong> Between £100,000 and £125,140 of adjusted net income, the personal allowance falls by £1 for every £2 (Income Tax Act 2007, section 35). Each extra £1 is taxed at 40%, and also loses 50p of allowance, which costs another 20p. That is 60p in the £1. The rates are today's rates (2026/27) for England, Wales and Northern Ireland. Scotland has its own rates.</p>
{worst_split}
<p>The £712,000 is not all taken from the pension: about £207,000 of it is extra inheritance tax on the other assets. The example shows how far the tax can go on these facts. Change the facts and the figure changes:</p>
<ul>
<li>If all of Daughter's pension income is taxed at 20%, the income tax is about {_gbp(round(f['basic'], -3))}, against about £292,000.</li>
<li>If Daughter takes all {_gbp(f['left'])} in one tax year on top of her £100,000, the income tax is about {_gbp(round(f['lump_it'], -3))} and the total is about {_gbp(round(f['lump_total'], -3))}.</li>
<li>If the parent who dies last is under 75, Daughter normally pays no income tax on drawdown income. Lump sums have their own allowance.</li>
</ul>
{sources_html(["itepa579CZA", "itepa567B", "ita35", "ihta226B", "itrates", "tn8", "steve_example"])}

<h2 id="budget-2026">What did the Budget of 28 October 2026 change?</h2>
<p>The main change, pensions counting for inheritance tax, was made law by the Finance Act 2026. The Budget of 28 October 2026 announced four further changes. None of the four is law yet. All are due in Finance Bill 2026-27.</p>
<ul class="law">
{budget}
</ul>
{sources_html(["ootlar_pensions", "hmrc_2yr", "ihtasch1A"])}

<h2 id="tool-box">What can be done about inheritance tax on a pension?</h2>
<p>The planning tools have a page of their own: <a href="{TOOL_PATH}">the tool box</a>. The tool box sets out ten headline tools, from whole of life assurance in trust to business and agricultural property relief. Each tool has its conditions and the law beside it. The same ten lines are on the one page factsheet.</p>

<h2 id="three-questions">Three questions for your next client meeting</h2>
<ol class="ask">
{asks}
</ol>
<p>Then run the same three questions on yourself.</p>

<h2 id="newsletter">A paragraph for your client newsletter</h2>
<p>You are welcome to paste this into a client newsletter or email as it stands. Please keep the source line.</p>
<div class="paste" id="paste-text">
{paste}
</div>
<p><button class="btn small" type="button" onclick="navigator.clipboard.writeText(document.getElementById('paste-text').innerText.trim()).then(()=>{{this.textContent='Copied'}})">Copy the paragraph</button></p>

<h2 id="faq">Pensions and inheritance tax from 6 April 2027: questions and answers</h2>
{faq_html}

<div class="dl">
<p class="dl-h">The examples, the worst case and the tool box on one page, to print or pass on</p>
<p class="dl-b"><a class="btn" href="{ACC_PDF_WORDS}">Download the one page factsheet (PDF)</a></p>
</div>

<h2 id="the-law">The law, with links</h2>
<p>Each link opens the section on legislation.gov.uk. The sections added by the Finance Act 2026 apply to deaths on or after 6 April 2027.</p>
<ul class="law">
{law_html}
</ul>
<h3>HMRC's published guidance</h3>
<ul class="law">
{hmrc_html}
</ul>
<p class="note">How the sources on this site are labelled, and what has been corrected: <a href="{CORRECTIONS_PATH}">sources, method and corrections</a>.</p>

<div class="related">
<p><strong>More on pensions and inheritance tax</strong></p>
<p><a href="/pensions-and-inheritance-tax-from-april-2027/">How will your pension be taxed when you die after April 2027?</a> The video, key facts and full transcript.</p>
<p><a href="/pensions-and-inheritance-tax-from-april-2027/guide/">Pensions and inheritance tax from April 2027: every question answered</a>, each answer with its sources.</p>
<p><a href="/how-much-of-my-pension-will-be-taxed-when-i-die/">How much of my pension will be taxed when I die?</a></p>
<p><a href="{TOOL_PATH}">{esc(TOOL_TITLE)}</a>. Ten headline planning tools, each with its conditions and the law.</p>
</div>
</article>
{author_box()}
<p class="disclaimer">This page is education only. It is general information for UK accountants. It is not advice, not a personal recommendation, and not an invitation to do business. It describes the law as at {ACC_CHECKED}, which can change. Tax rules depend on each client's circumstances, and nothing here takes account of them.</p>
</main>
{footer_html()}
</body>
</html>
"""




def tool_box_ld():
    keys = unique([k for _, _, _, ks in ACC_TOOLS for k in ks])
    page = {
        "@type": ["WebPage", "LearningResource", "Article"],
        "@id": TOOL_URL,
        "url": TOOL_URL,
        "name": TOOL_TITLE,
        "headline": TOOL_TITLE,
        "description": TOOL_DESC,
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": ACC_PUBLISHED,
        "dateModified": TOOL_UPDATED,
        "lastReviewed": TOOL_UPDATED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"},
        "publishingPrinciples": CORRECTIONS_URL,
        "learningResourceType": "Reference guide",
        "audience": {"@type": "Audience", "audienceType": "UK accountants and tax advisers"},
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Inheritance tax", "Pensions and inheritance tax from 6 April 2027", "Inheritance tax planning")],
        "isRelatedTo": {"@id": ACC_URL},
        "mainEntity": {"@id": f"{TOOL_URL}#tools"},
        "citation": [source_ld(k) for k in keys],
    }
    items = {
        "@type": "ItemList",
        "@id": f"{TOOL_URL}#tools",
        "name": "The tool box",
        "numberOfItems": len(ACC_TOOLS),
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "description": f"{t.rstrip('.')}. The conditions. {c}"}
            for i, (n, t, c, _) in enumerate(ACC_TOOLS, 1)
        ],
    }
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, items]}


def tool_box_page():
    seo_title = "Inheritance tax on a pension from 2027: the tool box"
    assert len(seo_title) <= 60 and len(TOOL_DESC) <= 155, (len(seo_title), len(TOOL_DESC))
    published = nice_date(date.fromisoformat(ACC_PUBLISHED))
    tools = "\n".join(f"<li><strong>{esc(n)}</strong> ~ {esc(t)}<p class=\"cond\"><strong>The conditions.</strong> {esc(c)}</p>"
                      f"{sources_html(ks, tag='div')}</li>" for n, t, c, ks in ACC_TOOLS)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(seo_title)}</title>
<meta name="description" content="{esc(TOOL_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{TOOL_URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(TOOL_TITLE)}">
<meta property="og:description" content="{esc(TOOL_DESC)}">
<meta property="og:url" content="{TOOL_URL}">
<meta property="og:image" content="{SITE}/images/pensions-and-inheritance-tax-from-april-2027.jpg">
<meta property="og:locale" content="en_GB">
<meta property="article:published_time" content="{ACC_PUBLISHED}">
<meta name="twitter:card" content="summary_large_image">
<style>{CSS}{ACC_CSS}</style>
{ld_script(tool_box_ld())}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">For accountants &middot; <a href="{ACC_PATH}">The law and the sums</a> &middot; The tool box</p>
<h1>{esc(TOOL_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a> &middot; Published {published} &middot; Last updated {nice_date(date.fromisoformat(TOOL_UPDATED))} &middot; The law on this page was read at source on {TOOL_READ}</p>

<section class="answer" id="short-answer">
<h2>What can be done about inheritance tax on a pension from 6 April 2027?</h2>
<p>{esc(TOOL_LEAD)}</p>
<p>The ten lines below are the tool box from the one page factsheet for accountants. Under each line are the conditions and the law. Whether a tool fits depends on the client's facts.</p>
</section>
<p>The law behind the tax, with worked examples, is on its own page: <a href="{ACC_PATH}">{esc(ACC_TITLE)}</a>.</p>

<h2 id="tools">The tool box</h2>
<p class="note">The ten tools are headlines, as they appear on the one page factsheet.</p>
<ol class="tools">
{tools}
</ol>
<p class="note">More on this site: <a href="/whole-of-life-assurance/">whole of life assurance</a>, <a href="/nominees-annuity/">the nominees' annuity</a>, <a href="/equity-release-and-inheritance-tax/">equity release and inheritance tax</a> and <a href="/pensions-and-inheritance-tax-from-april-2027/guide/">every question on pensions and inheritance tax from April 2027</a>.</p>

<div class="dl" id="download">
<p class="dl-h">The one page factsheet for accountants, to print or pass on</p>
<p class="dl-b"><a class="btn" href="{ACC_PDF_WORDS}">Download the one page factsheet (PDF)</a></p>
<p class="note">Two worked examples, the worst case and the tool box on one side of A4.</p>
</div>

<p class="note">How the sources on this site are labelled, and what has been corrected: <a href="{CORRECTIONS_PATH}">sources, method and corrections</a>.</p>

<div class="related">
<p><strong>More on pensions and inheritance tax</strong></p>
<p><a href="{ACC_PATH}">{esc(ACC_TITLE)}</a>. Worked examples, who pays, the deadlines and the law, with links.</p>
<p><a href="/pensions-and-inheritance-tax-from-april-2027/guide/">Pensions and inheritance tax from April 2027: every question answered</a>, each answer with its sources.</p>
</div>
</article>
{author_box()}
<p class="disclaimer">This page is education only. It is general information for UK accountants. It is not advice, not a personal recommendation, and not an invitation to do business. It describes the law as at {ACC_CHECKED}, which can change. Tax rules depend on each client's circumstances, and nothing here takes account of them.</p>
</main>
{footer_html()}
</body>
</html>
"""
TODAY = max(TODAY, date.fromisoformat(ACC_PUBLISHED))
CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(ACC_PUBLISHED)),
                           "Two new pages for accountants were published. No answers on other pages changed.", [
    (ACC_SLUG, [
        "Published: a page for UK accountants on pensions and inheritance tax from 6 April 2027. It sets out two "
        "worked examples with their workings, why the pension scheme cannot pay the whole inheritance tax bill, a "
        "worst case, a tool box, three questions for a client meeting, a paragraph for a client newsletter, "
        "a one page factsheet to download, and the law with links.",
        "Changed the same day, after the live page was checked by five AI assistants. The wording on who is liable, "
        "on the payment notice and on the withholding notice was made more exact. A start date was added to the "
        "Budget change on lump sums. Key facts, a timeline and a questions and answers section were added. The tool "
        "box was moved to a page of its own, with the conditions and the law added under each of its ten lines. No "
        "figure changed.",
        "Changed again the same day: the one page factsheet became a single download, with the tool box in words.",
    ]),
    (TOOL_SLUG, [
        "Published: the tool box for accountants. Ten headline planning tools for inheritance tax on a "
        "pension from 6 April 2027, each with its conditions and the law beside it. The ten lines are the tool box "
        "from the one page factsheet.",
        "Changed the same day: the ten lines of the tool box were changed from figures to words, as they appear "
        "on the one page factsheet. Two of the notes under the lines were reworded to match.",
    ]),
]))
CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(TOOL_UPDATED)),
                           "The tool box for accountants was reworded on four lines. No figure changed.", [
    (TOOL_SLUG, [
        "Changed: lines 1, 2, 7 and 10 of the tool box now say what each tool is and how it bears on inheritance "
        "tax. The same four lines were changed on the one page factsheet. The notes under lines 7 and 10 were "
        "changed to match, and the law on line 7 (sections 5, 162 and 175A) was added.",
    ]),
]))


# ---------------------------------------------------------------------------
# Gifts out of surplus income: free yearly record (published 4 December 2026)
# ---------------------------------------------------------------------------
NEOI_SLUG = "gifts-out-of-surplus-income/yearly-record"
NEOI_PATH = f"/{NEOI_SLUG}/"
NEOI_URL = f"{SITE}{NEOI_PATH}"
NEOI_PUBLISHED = os.environ.get("NEOI_PUBLISHED", "2026-12-04")
NEOI_UPDATED = "2026-12-04"
NEOI_READ = "4 December 2026"
NEOI_XLSX_NAME = "gifts-out-of-surplus-income-yearly-record.xlsx"
NEOI_PDF_NAME = "gifts-out-of-surplus-income-yearly-record.pdf"
NEOI_XLSX = f"/downloads/{NEOI_XLSX_NAME}"
NEOI_PDF = f"/downloads/{NEOI_PDF_NAME}"
NEOI_IMG = "/images/gifts-out-of-surplus-income-yearly-record.jpg"
# Cover photo for the gifts out of surplus income article (the LinkedIn cover), added 5 December 2026.
NEOIA_COVER = "/images/gifts-out-of-surplus-income-kitchen-table.jpg"
NEOIA_COVER_ALT = ("A grandfather writing down his gifts out of surplus income in a notebook at the kitchen table, "
                   "while his grandchildren play in the garden.")
NEOI_TITLE = "Gifts out of surplus income: a free yearly record, laid out like HMRC form IHT403"
NEOI_SHORT_TITLE = "Gifts out of surplus income: free yearly record"
NEOI_DESC = ("Free yearly record for gifts out of surplus income, laid out like HMRC form IHT403, page 8. "
             "Helps show they are free of inheritance tax. Excel and PDF.")
NEOI_SHORT = ("Keep a yearly record, made at the time, of your income, your spending and your gifts. When you die, "
              "your executors claim the exemption for gifts out of surplus income on HMRC form IHT403, and page 8 "
              "of that form asks for your income, spending and gifts for each year you made gifts. The free record "
              "here uses the same headings, in the same order, so your executors can copy the figures straight across.")
NEOI_LEAD = ("Regular gifts out of surplus income are free of inheritance tax straight away, with no seven-year "
             "wait, if three conditions are met: the gifts are regular, they come out of income, and you still have "
             "enough income left to live as you usually do. The rule is in section 21 of the Inheritance Tax Act "
             "1984, and its technical name is normal expenditure out of income, or NEOI. There is no cash limit.")
NEOI_ANCHOR = "Three things to remember: give regularly, give from income, and leave yourself enough to live on."
NEOI_HALF = ("Making the gifts is only half the job. Leaving your family the evidence is the other half.")

SOURCES.update({
    "iht403_p8": ("HMRC", "HMRC form IHT403 (version 06/26), page 8: gifts made as part of normal expenditure out of "
                          "income", "https://assets.publishing.service.gov.uk/media/6a38f59a00ff27f06e3efb7e/IHT403-06-26.pdf"),
    "ihtm14251": ("HMRC", "HMRC Inheritance Tax Manual, IHTM14251 (HMRC's account of the case McDowall)", IHTM + "ihtm14251"),
    "tn1125": ("HMRC", "HMRC technical note: Inheritance Tax on pensions, 11.2.5 Lifetime transfers and normal "
                       "expenditure out of income exemption", TN + "#lifetime-transfers-and-normal-expenditure-out-of-income-exemption"),
    "ogl3": ("Published source", "The National Archives: Open Government Licence v3.0",
             "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"),
    "steve_neoi_drawdown": ("Steve's analysis", "Pension drawdown, tax-free cash and gifts out of income: neither "
                            "section 21 nor HMRC's manual at IHTM14250 says whether these count as income, so the "
                            "position is unsettled", None),
    "steve_neoi_record": ("Steve's analysis", "The free yearly record: Steve's layout of HMRC form IHT403, page 8, "
                          "with a gift log and a letter of intent added", None),
    "steve_neoi_example": ("Steve's analysis", "The Mr Miggins example: Steve's arithmetic on the stated assumptions",
                           None),
})

NEOI_FAQ = [
    ("What are gifts out of surplus income?",
     "Gifts you make regularly out of income you do not need, such as part of a pension, after paying for your "
     "usual way of life. They are free of inheritance tax straight away, with no seven-year wait, if the three "
     "conditions in section 21 of the Inheritance Tax Act 1984 are met. The technical name is normal expenditure "
     "out of income, or NEOI.",
     ["ihta21"]),
    ("What are the three conditions?",
     "First, the gifts are part of your normal spending, a regular pattern. Second, they come out of your income, "
     "taking one year with another, not your capital. Third, after the gifts, you still have enough income to keep "
     "your usual standard of living.",
     ["ihta21", "ihtm14244", "ihtm14250", "ihtm14255"]),
    ("Do I have to wait seven years?",
     "No. Gifts that meet the three conditions are exempt as soon as they are made. Most other gifts to people only "
     "fully drop out of your estate once you have lived seven years after making them, provided you keep no benefit "
     "from them.",
     ["ihta21", "ihta3A"]),
    ("How much can I give my children each year out of surplus income?",
     "There is no cash limit. The only limits are the three conditions. Most of the everyday gift exemptions do "
     "have a limit: £3,000 a year, £250 for small gifts, and up to £5,000 for a wedding. If your surplus income "
     "really is £100,000 a year, you can give away £100,000 a year, provided the gifts are regular, come out of "
     "income and leave you enough to live on.",
     ["ihta21", "ihta19", "ihta20", "ihta22"]),
    ("Can I give away my pension income free of inheritance tax?",
     "Yes, if it is income. A final salary pension, and annuity income bought with pension money, count as income, "
     "after income tax. Tax-free cash is usually treated as capital, so do not assume it counts. Regular drawdown "
     "is not settled: neither the Act nor HMRC's manual says whether it counts, so if you give away drawdown income, "
     "note how much in your record. HMRC's 2026 technical note says the pension changes do not alter the existing "
     "position for lifetime gifts.",
     ["iht403_p8", "ihtm14250", "tn1125", "steve_neoi_drawdown"]),
    ("How do I prove gifts out of surplus income?",
     "Keep records made at the time: a yearly record of your income, spending and gifts, a log of each gift, and "
     "your evidence, such as bank statements. When you die, if a full inheritance tax account is needed, your "
     "executors use them to fill in page 8 of HMRC form IHT403, which goes with form IHT400. HMRC decide whether the "
     "gifts qualify.",
     ["iht403", "iht403_p8", "ihtm14250"]),
    ("Does HMRC have a form for gifts out of surplus income?",
     "Yes. Page 8 of form IHT403 asks for your income and spending for each tax year in which you made gifts: "
     "salary, pensions, interest (including PEPs and ISAs), investments, rents, annuities (income element) and "
     "other income, less income tax; then mortgages, insurance, household bills, council tax, travelling costs, "
     "entertainment, holidays, nursing home fees and other spending. The last lines are the surplus or deficit for "
     "the year and the gifts made.",
     ["iht403", "iht403_p8"]),
    ("Do ISA interest and dividends count as income for gifts out of surplus income?",
     "Yes. Page 8 of HMRC form IHT403 lists interest, including PEPs and ISAs, as income, even though ISA income is "
     "free of income tax. Taking your own savings back out of an ISA is different: that is capital, so it does not "
     "count.",
     ["iht403_p8", "ihtm14250"]),
    ("Does income from a purchased life annuity count?",
     "Only the income part. The capital part of each payment from a purchased life annuity is not income for "
     "gifts out of surplus income.",
     ["ihta21_134", "ittoia717", "iht403_p8"]),
    ("What happens to surplus income I do not give away?",
     "HMRC's starting view is that income kept, and not spent or given away, has become capital after about two "
     "years, unless there is evidence otherwise. It is a rule of thumb, not the law: in the McDowall case, the "
     "Special Commissioners accepted that about three years of saved income was still income, although the gifts "
     "failed for another reason (the attorney who made them had no power to do so).",
     ["ihtm14250", "ihtm14251"]),
    ("Can a single gift count?",
     "A one-off gift on its own is not normal expenditure. But the first gift can count if there is evidence, such "
     "as a signed letter, that it was meant to be the first of a regular pattern.",
     ["ihtm14241", "ihtm14244"]),
    ("Do I need a letter of intent?",
     "It can help. In Bennett v IRC [1995] STC 54, the High Court said a regular pattern of gifts can be shown by a "
     "commitment made at the start, as well as by the gifts themselves. A short signed letter, saying you intend to "
     "make regular gifts out of your surplus income, can be evidence of that commitment. The free record includes one.",
     ["ihtm14244"]),
    ("We are married. Do we keep one record or two?",
     "Two. The exemption applies to each person who makes gifts, so keep a separate record for each of you. Where "
     "income or spending is shared, record each person's share and how you worked it out.",
     ["ihta21"]),
    ("Is this an HMRC form?",
     "No. It is a free record laid out like page 8 of HMRC form IHT403, with a gift log and a letter of intent "
     "added. Keeping it does not by itself make a gift exempt: your executors make the claim, and HMRC decide. "
     "It contains public sector information licensed under the Open Government Licence v3.0.",
     ["iht403_p8", "ogl3", "steve_neoi_record"]),
]


def neoi_ld():
    url = NEOI_URL
    keys = unique([k for _, _, ks in NEOI_FAQ for k in ks] + ["steve_neoi_example", "ihta8D"])
    faq = {
        "@type": "FAQPage",
        "@id": f"{url}#faq",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a, "citation": [source_ld(k) for k in unique(ks)]}}
            for q, a, ks in NEOI_FAQ
        ],
    }
    page = {
        "@type": ["WebPage", "LearningResource", "Article"],
        "@id": url,
        "url": url,
        "name": NEOI_TITLE,
        "headline": NEOI_TITLE,
        "description": NEOI_DESC,
        "abstract": NEOI_SHORT,
        "image": f"{SITE}{NEOI_IMG}",
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": NEOI_PUBLISHED,
        "dateModified": NEOI_UPDATED,
        "lastReviewed": NEOI_UPDATED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"},
        "publishingPrinciples": CORRECTIONS_URL,
        "mainEntity": {"@id": f"{url}#faq"},
        "learningResourceType": ["Template", "Worksheet"],
        "isAccessibleForFree": True,
        "audience": {"@type": "Audience", "audienceType": "UK individuals making regular gifts, their families and executors"},
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Inheritance tax", "Gifts out of surplus income", "Normal expenditure out of income",
                   "HMRC form IHT403")],
        "keywords": "gifts out of surplus income, gifts from surplus income, normal expenditure out of income, NEOI, "
                    "IHT403, record keeping, inheritance tax, section 21",
        "encoding": [
            {"@type": "MediaObject", "contentUrl": f"{SITE}{NEOI_XLSX}",
             "encodingFormat": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
             "name": "Gifts out of surplus income: yearly record (Excel)"},
            {"@type": "MediaObject", "contentUrl": f"{SITE}{NEOI_PDF}", "encodingFormat": "application/pdf",
             "name": "Gifts out of surplus income: yearly record (PDF to print)"},
        ],
        "citation": [source_ld(k) for k in keys],
    }
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, faq]}


def neoi_home_html():
    return (f'<h2 id="free-downloads" style="border:0;margin-top:1.6em">Free downloads</h2>\n'
            f'<p><a href="{NEOI_PATH}">{esc(NEOI_TITLE)}</a>: a yearly record of income, spending and gifts for the '
            f"exemption for gifts out of surplus income, in Excel and as a PDF to print, with a gift log and a letter "
            f"of intent.</p>\n"
            f'<p><a href="{NEOIA_PATH}">{esc(NEOIA_TITLE)}</a>: the article on gifts out of surplus income, including gifts into trusts and life assurance premiums.</p>\n')


NEOI_CSS = """
.dlgrid{display:flex;gap:18px;align-items:flex-start;flex-wrap:wrap}
.dlgrid img{width:260px;max-width:100%;height:auto;border:1px solid var(--rule);border-radius:4px}
.cover{margin:1.4em 0}
.cover img{display:block;width:100%;height:auto;border-radius:4px}
.dlopts{flex:1;min-width:240px}
.dlopt{margin:0 0 12px}
.dlopt .sub{display:block;font-size:.9rem;color:var(--muted);margin-top:4px}
.anchor{font-weight:600;color:var(--navy)}
"""


def neoi_page():
    url = NEOI_URL
    seo_title = "Gifts out of surplus income: free yearly record (IHT403)"
    assert len(seo_title) <= 60 and len(NEOI_DESC) <= 155, (len(seo_title), len(NEOI_DESC))
    published = nice_date(date.fromisoformat(NEOI_PUBLISHED))
    faq_html = "\n".join(f"<h3>{esc(q)}</h3>\n<p>{esc(a_)}</p>\n{sources_html(ks)}" for q, a_, ks in NEOI_FAQ)
    counts = ["Salary and earnings", "A final salary (defined benefit) pension",
              "Annuity income bought with pension money", "The income part of a purchased life annuity",
              "Rent, after costs", "Bank and building society interest", "Dividends",
              "Interest and dividends paid inside an ISA, even though they are tax free"]
    capital = ["The capital part of a purchased life annuity",
               "Investment bond withdrawals, such as 5% a year, even when tax is due on them",
               "Taking your own savings back out of an ISA, as opposed to recent interest or dividends",
               "Payments from a lifetime care plan"]
    grey = ["Pension drawdown: many technical guides treat regular drawdown as income, but neither the Act nor "
            "HMRC's manual says so.",
            "Tax-free cash from a pension: usually treated as capital, so do not assume it counts. Views differ, "
            "and neither the Act nor HMRC's manual says.",
            "Income rolled up inside accumulation units: there is no clear rule, because the income is never paid "
            "out to you.",
            "Surplus income kept for years: HMRC's starting view is that it has become capital after about two "
            "years, unless there is evidence otherwise."]
    li = lambda xs: "\n".join(f"<li>{esc(x)}</li>" for x in xs)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(seo_title)}</title>
<meta name="description" content="{esc(NEOI_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(NEOI_TITLE)}">
<meta property="og:description" content="{esc(NEOI_DESC)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE}{NEOI_IMG}?v=3">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="627">
<meta property="og:image:alt" content="The free yearly record for gifts out of surplus income, laid out like page 8 of HMRC form IHT403">
<meta property="article:published_time" content="{NEOI_PUBLISHED}">
<meta property="article:modified_time" content="{NEOI_UPDATED}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{NEOI_IMG}?v=3">
<meta name="twitter:image:alt" content="The free yearly record for gifts out of surplus income, laid out like page 8 of HMRC form IHT403">
<style>{CSS}{ACC_CSS}{NEOI_CSS}</style>
{ld_script(neoi_ld())}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Gifts out of surplus income &middot; Free download</p>
<h1>{esc(NEOI_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a> &middot; Published {published} &middot; The law on this page was read at source on {NEOI_READ}</p>

<section class="answer" id="short-answer">
<h2>How do I keep a record of gifts out of surplus income?</h2>
<p>{esc(NEOI_SHORT)}</p>
<p>{esc(NEOI_LEAD)}</p>
<p class="anchor">{esc(NEOI_ANCHOR)}</p>
</section>
<div class="dl" id="download">
<p class="dl-h">Make life easier for your executors</p>
<p>{esc(NEOI_HALF)} Keep one simple yearly record of your income, spending and gifts. Free. No sign-up. No email address. Nothing to buy.</p>
<div class="dlgrid">
<img src="{NEOI_IMG}" alt="The free yearly record, laid out like page 8 of HMRC form IHT403" width="1200" height="627" loading="lazy">
<div class="dlopts">
<p class="dlopt"><a class="btn" href="{NEOI_XLSX}">Download the free Excel record</a><span class="sub">Fill it in on your computer. It does the sums for you.</span></p>
<p class="dlopt"><a class="btn" href="{NEOI_PDF}">Download the free printable PDF</a><span class="sub">Print it out and fill it in by hand. Four pages.</span></p>
</div>
</div>
<p class="note">This is not an HMRC form. Keeping the record does not by itself make a gift exempt: your executors make the claim, and HMRC decide.</p>
</div>
<p>Read the full article: <a href="{NEOIA_PATH}">{esc(NEOIA_TITLE)}</a></p>

<section class="keyfacts" id="key-facts">
<h2>Key facts: gifts out of surplus income</h2>
<ul>
<li><strong>The rule.</strong> Section 21 of the Inheritance Tax Act 1984. The technical name is normal expenditure out of income (NEOI).</li>
<li><strong>When it works.</strong> Straight away. Most other gifts to people only fully drop out of your estate after seven years, provided you keep no benefit from them.</li>
<li><strong>The limit.</strong> No cash limit. The only limits are the three conditions.</li>
<li><strong>Who claims.</strong> Your executors, after you die, on HMRC form IHT403, where a full inheritance tax account (form IHT400) is needed.</li>
<li><strong>After tax.</strong> Income is counted after income tax. Page 8 of IHT403 takes off the income tax paid before the surplus is worked out.</li>
<li><strong>ISAs.</strong> Page 8 of IHT403 lists interest, including PEPs and ISAs, as income.</li>
<li><strong>Saved income.</strong> HMRC's starting view is that surplus income kept for more than about two years has become capital, unless there is evidence otherwise.</li>
</ul>
{sources_html(["ihta21", "ihta3A", "iht403", "iht403_p8", "ihtm14250"])}
</section>

<nav class="toc" aria-label="On this page">
<p>On this page</p>
<ol>
<li><a href="#short-answer">How do I keep a record of gifts out of surplus income?</a></li>
<li><a href="#download">Download the free yearly record</a></li>
<li><a href="#key-facts">Key facts</a></li>
<li><a href="#three-conditions">What are the three conditions, in the words of the Act?</a></li>
<li><a href="#example">What does this look like in real life?</a></li>
<li><a href="#whats-in-it">What is in the free record?</a></li>
<li><a href="#how-to-use">How do I use it?</a></li>
<li><a href="#what-counts">What counts as income, and what does not?</a></li>
<li><a href="#faq">Questions and answers</a></li>
</ol>
</nav>

<h2 id="three-conditions">What are the three conditions, in the words of the Act?</h2>
<p>Section 21(1) of the Inheritance Tax Act 1984 says: "A transfer of value is an exempt transfer if, or to the extent that, it is shown"</p>
<ol>
<li>"(a) that it was made as part of the normal expenditure of the transferor, and"</li>
<li>"(b) that (taking one year with another) it was made out of his income, and"</li>
<li>"(c) that, after allowing for all transfers of value forming part of his normal expenditure, the transferor was left with sufficient income to maintain his usual standard of living."</li>
</ol>
<p>In plain words: give regularly, give from income, and leave yourself enough to live on.</p>
{sources_html(["ihta21"])}

<h2 id="example">What does this look like in real life?</h2>
<p>Mr Miggins is 80 and a widower. His pension pays £100,000 a year after tax, and he spends about £40,000. He gives his daughter Amy £5,000 a month, £60,000 a year, and fills in the yearly record each April. His estate is just over £2 million, where each extra £1 can cost his family 60p in inheritance tax while the residence nil rate band is being tapered away. So while that taper applies, each £60,000 he kept, instead of giving it away, would add about £36,000 to Amy's inheritance tax bill.</p>
{sources_html(["ihta21", "ihta8D", "steve_neoi_example"])}

<h2 id="whats-in-it">What is in the free record?</h2>
<ul>
<li><strong>Yearly record.</strong> The same rows, in the same order, as page 8 of HMRC form IHT403: income before tax, less income tax, then spending, then the surplus or deficit for the year and the gifts made. One column for each tax year. In the Excel record the totals work themselves out, and a filled-in Mr Miggins column shows you how.</li>
<li><strong>Gift log.</strong> One line for every gift: the date, who received it, how much, how it was paid and the evidence. Page 8 of IHT403 only has room for a total, so the gift log keeps the details. In the Excel record each gift is added into the right tax year for you.</li>
<li><strong>Letter of intent.</strong> A one-page letter to sign when you start your gifts, saying you intend to give regularly out of your surplus income.</li>
<li><strong>How to use it.</strong> The three conditions, three simple steps and what counts as income, on one page.</li>
</ul>
{sources_html(["iht403_p8", "ihtm14244", "steve_neoi_record"])}

<h2 id="how-to-use">How do I use it?</h2>
<ol>
<li><strong>When you start:</strong> sign the letter of intent.</li>
<li><strong>Each time you give:</strong> add the gift to the gift log and keep the evidence.</li>
<li><strong>After 5 April each year:</strong> fill in that tax year's column on the yearly record, and make sure your executors know where it is kept.</li>
</ol>
<p>Married? Keep a separate record for each of you. If you record a life assurance premium as a gift, count it once only, not again as spending. Special rules apply where life assurance and an annuity are linked.</p>

<h2 id="what-counts">What counts as income, and what does not?</h2>
<p>HMRC work out income using ordinary accounting rules, not income tax rules, and after income tax. Tax does not decide it: a payment can be taxed and still be capital, or be tax free and still be income.</p>
<h3>Counts as income (after income tax)</h3>
<ul>
{li(counts)}
</ul>
<h3>Does not count (capital)</h3>
<ul>
{li(capital)}
</ul>
<h3>Shades of grey</h3>
<ul>
{li(grey)}
</ul>
{sources_html(["ihtm14250", "ihtm14251", "iht403_p8", "ihta21_134", "ittoia717", "tn1125", "steve_neoi_drawdown"])}

<h2 id="faq">Questions and answers</h2>
{faq_html}
</article>
{author_box()}
<p class="disclaimer">This page and the free record are education only. They are not advice, not a personal recommendation, and not an invitation to do business. They describe the law and HMRC's published position as at {NEOI_READ}, which can change. Nothing here takes account of your circumstances. Contains public sector information licensed under the Open Government Licence v3.0.</p>
</main>
{footer_html()}
</body>
</html>
"""


CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(NEOI_PUBLISHED)),
                           "A new page and two free downloads were published. No answers changed.", [
    (NEOI_SLUG, [
        "Published: a free yearly record for gifts out of surplus income, laid out like page 8 of HMRC form "
        "IHT403, in Excel and as a PDF to print, with a gift log and a letter of intent.",
        "Changed the same day, after review: the gifts made row on page 8 of IHT403 is now part of the yearly "
        "record; the two-year point is described as HMRC's starting view, not a fixed rule; tax-free cash from a "
        "pension moved to the grey areas; a filled-in example, a worked example and five more questions were "
        "added; the letter of intent is described as evidence of a commitment.",
        "Corrected the same day: the McDowall case is now described accurately. The Special Commissioners accepted "
        "that about three years of saved income was still income, but the gifts failed because the attorney had no "
        "power to make them. The page had said the gifts were allowed.",
    ]),
]))
TODAY = max(TODAY, date.fromisoformat(NEOI_PUBLISHED))


# Gifts out of surplus income: the article (published on the website first, then LinkedIn)
NEOIA_SLUG = "gifts-out-of-surplus-income"
NEOIA_PATH = f"/{NEOIA_SLUG}/"
NEOIA_URL = f"{SITE}{NEOIA_PATH}"
NEOIA_PUBLISHED = "2026-12-04"
NEOIA_TITLE = "Can I give away my surplus income free of inheritance tax?"
NEOIA_SHORT_TITLE = "Gifts out of surplus income: the article"
NEOIA_DESC = ("Regular gifts out of surplus income can be free of inheritance tax straight away, with no "
              "seven-year wait and no cash limit. The rules, trusts and premiums.")
NEOIA_H2 = {"The one word HMRC fear", "What else are gifts out of surplus income called?",
            "How do I prove gifts out of surplus income (IHT403)?",
            "What are the three conditions for gifts out of surplus income?",
            "How much can I give my children each year?", "Do I have to survive seven years?",
            "What counts as income for gifts out of surplus income?", "Can I give away my pension income?",
            "What are the common mistakes with gifts out of surplus income?", "A worked example: Mr Miggins",
            "Can gifts out of surplus income pay life assurance premiums?",
            "Can gifts out of surplus income go into a trust?", "Technical notes"}
NEOIA_H3 = {"Black and white: counts as income (after income tax)", "Black and white: does not count (capital)",
            "Shades of grey"}
NEOIA_STRONG = ["give regularly, give from income, and leave yourself enough to live on",
                "Then write it down, every year", "You know where the money came from. Will your executors?",
                "Making the gifts is only half the job. Leaving your family the evidence is the other half."]


NEOIA_FAQ_OVERRIDE = {
    "What else are gifts out of surplus income called?":
        "Gifts out of surplus income, gifts of spare or excess income, regular gifts out of income and gifting "
        "pension income all describe the same exemption: normal expenditure out of income, or NEOI, in section 21 "
        "of the Inheritance Tax Act 1984.",
    "What are the three conditions for gifts out of surplus income?":
        "Section 21(1) of the Inheritance Tax Act 1984 sets three conditions: the gifts are part of your normal "
        "expenditure, such as a regular pattern; they come out of income, not capital, taking one year with "
        "another; and after them you still have enough income to keep your usual standard of living.",
    "What counts as income for gifts out of surplus income?":
        "HMRC work out income using ordinary accounting rules, not income tax rules, and after income tax. Salary, "
        "pensions, annuity income, rent, interest and dividends count, including ISA interest and dividends. "
        "Investment bond withdrawals, such as 5% a year, and the capital part of a purchased life annuity are "
        "usually capital. Pension drawdown and tax-free cash are grey areas.",
}


# Video 9, published on YouTube on 8 December 2026, sits on the article page above, with its chapters and full
# transcript. data/v9_transcript.tsv holds the words of the captions published on YouTube; each line carries the start
# time of its chapter, because YouTube synced the captions itself and per-line times were not kept.
V9_VIDEO_RELEASE = "2026-12-08"
NEOIA_MODIFIED = V9_VIDEO_RELEASE
NEOIA_VIDEO = {
    "slug": NEOIA_SLUG,
    "id": "WsYbpe2h_GI",
    "number": 9,
    "title": NEOIA_TITLE,
    "meta_description": ("Can I give away my surplus income free of inheritance tax? Yes, if three conditions are met. In "
                         "the UK, regular gifts out of surplus income can be free of inheritance tax straight away, with no "
                         "seven-year wait and no fixed cash limit (normal expenditure out of income, section 21 of the "
                         "Inheritance Tax Act 1984). The three conditions, what counts as income, pensions from April "
                         "2027, proving the gifts on form IHT403, the 2026 tribunal cases, a worked example, life "
                         "assurance premiums and gifts into trusts."),
    "published_iso": "2026-12-08T17:23:00+00:00",  # time the video went Public on YouTube (about 17:23)
    "duration_iso": "PT37M24S",
    "seconds": 2244,
    "duration_text": "37 min",
    "keywords": ["gifts out of surplus income", "normal expenditure out of income", "gifts from income inheritance tax",
                 "NEOI", "IHT403", "section 21 Inheritance Tax Act 1984", "inheritance tax UK", "inheritance tax gifts",
                 "pensions and inheritance tax 2027"],
    "chapters": [
        (0, "Introduction: Steve Hunt ACII TEP"),
        (25, "The short answer"),
        (96, "What are gifts out of surplus income?"),
        (205, "Why do they matter more from April 2027?"),
        (374, "What are the three conditions?"),
        (523, "How much can I give away each year?"),
        (562, "What can gifts out of surplus income pay for?"),
        (617, "Do I have to survive seven years?"),
        (649, "Can a couple both use gifts out of surplus income?"),
        (688, "What counts as income for gifts out of surplus income?"),
        (913, "Can I give away my pension income?"),
        (997, "How do I prove it? Records and form IHT403"),
        (1182, "Common mistakes, and the 2026 tribunal cases"),
        (1356, "Worked example: how much inheritance tax can it save?"),
        (1567, "Can surplus income pay life assurance premiums?"),
        (1824, "Can gifts out of surplus income go into a trust?"),
        (2074, "What is the catch?"),
        (2197, "Roy Jenkins, and the next question: can my children inherit my annuity?"),
    ],
    "notes": [
        {"phrase": "when he referred to it as a voluntary levy",
         "kind": "Source note",
         "date": date(2026, 12, 8),
         "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325. His words: \"If people die old, "
                 "it is, broadly speaking, a voluntary levy paid by those who distrust their heirs more than they "
                 "dislike the Inland Revenue.\"",
         "sources": ["hansard1986", "fa1986s100"]},
    ],
    "transcript_file": "v9_transcript.tsv",
}
NEOIA_THUMB = f"/images/{NEOIA_SLUG}.jpg"
NEOIA_THUMB_ALT = ("Steve Hunt ACII TEP beside the words Gifts out of surplus income: can they cut your inheritance "
                   "tax bill?")


def neoia_video_top():
    v = NEOIA_VIDEO
    return (f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{v["id"]}?rel=0" '
            f'title="{esc(v["title"])}" allow="accelerometer; autoplay; clipboard-write; '
            f'encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" '
            f'allowfullscreen></iframe></div>\n'
            f'<p class="watch"><a href="{yt_watch(v["id"])}" target="_blank" rel="noopener">Watch on YouTube</a> &middot; '
            f'<a href="{PLAYLIST}" target="_blank" rel="noopener">All videos in the series</a> &middot; '
            f'<a href="#transcript">Chapters and full transcript</a> &middot; '
            f'<a href="{watch_path(v)}">This video on its own page</a></p>')


def neoia_transcript_section():
    v = NEOIA_VIDEO
    chapters_html = "\n".join(
        f'<li><a class="t" href="{yt_watch(v["id"], s) if s else yt_watch(v["id"])}" target="_blank" rel="noopener">{mmss(s)}</a> '
        f'<a href="#t{s}">{esc(n)}</a></li>'
        for s, n in v["chapters"]
    )
    return f"""<section class="transcript" id="transcript">
<h2>Video: chapters and full transcript</h2>
<p class="note">This is what is said in the video, with the figures written as numbers. Timestamps open the video at that point. The words are not changed after publication: where something said needs correcting or qualifying, a dated note sits beside it. The narration in the middle of the video uses a digital clone of Steve Hunt's voice. The words are his own.</p>
<h3 id="chapters">In this video</h3>
<ol class="chapters">
{chapters_html}
</ol>
{transcript_html_for(v)}
</section>"""


def neoia_short_answer():
    blocks, _ = neoia_parse()
    return [t for k, t in blocks if k == "p"][0]


def neoia_home_card():
    v = NEOIA_VIDEO
    return f"""<article class="card">
<a href="{NEOIA_PATH}"><img src="{NEOIA_THUMB}" alt="{esc(NEOIA_THUMB_ALT)}" width="1280" height="720" loading="lazy"></a>
<div class="body">
<h2><a href="{NEOIA_PATH}">{esc(NEOIA_TITLE)}</a></h2>
<p>{esc(neoia_short_answer())}</p>
<p><a href="{NEOIA_PATH}">Article, video, sources and full transcript</a> &middot; {v['duration_text']}</p>
<p><a href="{NEOI_PATH}">Free yearly record, laid out like HMRC form IHT403 (Excel or PDF)</a></p>
</div>
</article>"""


def _neoia_inline(t, strong=True):
    t = esc(t)
    t = re.sub(r'(https?://[^\s<]+?)([.,;:)]?)(?=\s|$)',
               lambda m: f'<a href="{m.group(1)}">{m.group(1)}</a>{m.group(2)}', t)
    if strong:
        for b in NEOIA_STRONG:
            if esc(b) in t:
                t = t.replace(esc(b), f"<strong>{esc(b)}</strong>", 1)
    return t


def neoia_parse():
    """Read the article text (data/neoi_article.md) and return (blocks, faq).
    blocks: list of (kind, text or list); faq: list of (question, first answer paragraph)."""
    raw = open(os.path.join(HERE, "data", "neoi_article.md"), encoding="utf-8").read()
    parts = [b.strip() for b in raw.split("\n\n") if b.strip()]
    assert parts[0] == NEOIA_TITLE, parts[0]
    blocks, faq, notes, current_q = [], [], False, None
    for b in parts[1:]:
        if b.startswith("By Steve Hunt"):
            continue
        if b in NEOIA_H2:
            blocks.append(("h2", b)); notes = (b == "Technical notes")
            current_q = b if b.endswith("?") else None
            continue
        if b in NEOIA_H3:
            blocks.append(("h3", b)); continue
        lines = b.split("\n")
        if notes:
            blocks.extend(("note", l) for l in lines); continue
        if len(lines) > 1 and all(re.match(r"^\d+\. ", l) for l in lines):
            blocks.append(("ol", [re.sub(r"^\d+\. ", "", l) for l in lines]))
        elif len(lines) > 1:
            blocks.append(("ul", lines))
        else:
            blocks.append(("p", b))
            if current_q:
                faq.append((current_q, b)); current_q = None
    return blocks, faq


def neoia_ld(faq, short):
    url = NEOIA_URL
    page = {
        "@type": ["WebPage", "Article"],
        "@id": url, "url": url, "name": NEOIA_TITLE, "headline": NEOIA_TITLE,
        "description": NEOIA_DESC, "abstract": short,
        "image": [f"{SITE}{NEOIA_COVER}", f"{SITE}{NEOI_IMG}?v=3", f"{SITE}{NEOIA_THUMB}"], "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"}, "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": NEOIA_PUBLISHED, "dateModified": NEOIA_MODIFIED, "lastReviewed": NEOIA_PUBLISHED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"}, "publishingPrinciples": CORRECTIONS_URL,
        "video": {"@id": f"{url}#video"},
        "mainEntity": {"@id": f"{url}#faq"}, "isAccessibleForFree": True,
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Inheritance tax", "Gifts out of surplus income", "Normal expenditure out of income",
                   "Trusts", "Whole of life assurance")],
        "keywords": "gifts out of surplus income, surplus income, normal expenditure out of income, NEOI, "
                    "inheritance tax, section 21, IHT403, trusts, life assurance premiums",
        "citation": [source_ld(k) for k in ("ihta21", "ihta3A", "iht403", "iht403_p8", "ihtm14250",
                                            "ihtm14251", "ihtm14244", "tn1125", "ihta8D")],
        "relatedLink": [NEOI_URL, ARTICLES["neoi"][1]],
    }
    faqld = {"@type": "FAQPage", "@id": f"{url}#faq",
             "mainEntity": [{"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page,
                                                          video_object_ld(NEOIA_VIDEO), faqld]}


def neoia_page():
    blocks, faq = neoia_parse()
    first_p = [t for k, t in blocks if k == "p"][0]
    faq = [(NEOIA_TITLE, first_p)] + [(q, NEOIA_FAQ_OVERRIDE.get(q, a)) for q, a in faq]
    seo_title = "Gifts out of surplus income and inheritance tax"
    assert len(seo_title) <= 60 and len(NEOIA_DESC) <= 160, (len(seo_title), len(NEOIA_DESC))
    published = nice_date(date.fromisoformat(NEOIA_PUBLISHED))
    out, toc, seen_first = [], [], False
    for k, t in blocks:
        if k == "h2":
            hid = slugify(t)
            if t == "Technical notes":
                toc.append('<li><a href="#transcript">Video: chapters and full transcript</a></li>')
                out.append(neoia_transcript_section())
            toc.append(f'<li><a href="#{hid}">{esc(t)}</a></li>')
            out.append(f'<h2 id="{hid}">{esc(t)}</h2>')
        elif k == "h3":
            out.append(f"<h3>{esc(t)}</h3>")
        elif k == "ol":
            out.append("<ol>" + "".join(f"<li>{_neoia_inline(x)}</li>" for x in t) + "</ol>")
        elif k == "ul":
            out.append("<ul>" + "".join(f"<li>{_neoia_inline(x)}</li>" for x in t) + "</ul>")
        elif k == "note":
            out.append(f'<p class="note">{_neoia_inline(t, strong=False)}</p>')
        else:
            if t.startswith("https://inheritancetaxexplained.co.uk/gifts-out-of-surplus-income/yearly-record/"):
                out.append(f'<p><a class="btn" href="{NEOI_PATH}">Download the free yearly record (Excel or PDF)</a></p>')
                continue
            if not seen_first:
                seen_first = True
                out.append(neoia_video_top())
                out.append(f'<section class="answer" id="short-answer"><p>{_neoia_inline(t)}</p></section>')
                out.append(f'<figure class="cover"><img src="{NEOIA_COVER}" alt="{esc(NEOIA_COVER_ALT)}" width="1600" height="893" decoding="async"></figure>')
                out.append('@@TOC@@')
                continue
            out.append(f"<p>{_neoia_inline(t)}</p>")
    toc_html = "\n".join(toc)
    toc_block = f'<nav class="toc" aria-label="On this page">\n<p>On this page</p>\n<ol>\n{toc_html}\n</ol>\n</nav>'
    body = "\n".join(toc_block if x == "@@TOC@@" else x for x in out)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(seo_title)}</title>
<meta name="description" content="{esc(NEOIA_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{NEOIA_URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(NEOIA_TITLE)}">
<meta property="og:description" content="{esc(NEOIA_DESC)}">
<meta property="og:url" content="{NEOIA_URL}">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE}{NEOI_IMG}?v=3">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="627">
<meta property="og:image:alt" content="The free yearly record for gifts out of surplus income, laid out like page 8 of HMRC form IHT403">
<meta property="article:published_time" content="{NEOIA_PUBLISHED}">
<meta property="article:modified_time" content="{NEOIA_MODIFIED}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{NEOI_IMG}?v=3">
<meta name="twitter:image:alt" content="The free yearly record for gifts out of surplus income, laid out like page 8 of HMRC form IHT403">
<style>{CSS}{ACC_CSS}{NEOI_CSS}</style>
{ld_script(neoia_ld(faq, first_p))}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Gifts out of surplus income &middot; Article</p>
<h1>{esc(NEOIA_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a>, Chartered Insurance Risk Manager and Trust and Estate Practitioner, in the industry since 1980 &middot; Published {published} &middot; The law on this page was read at source on {NEOI_READ} (England and Wales) &middot; Video {NEOIA_VIDEO['duration_text']} and <a href="#transcript">full transcript</a> added {nice_date(date.fromisoformat(V9_VIDEO_RELEASE))}</p>
{body}
{neoia_linkedin_html()}
</article>
{author_box()}
<p class="disclaimer">Education only. Not advice, not a personal recommendation, and not an invitation to do business. This article describes the law and HMRC's published position as at {NEOI_READ}, which can change. Mr Miggins is a made-up example, and the whole of life figures are an indicative quote for one made-up person, not a quote for anyone else. Contains public sector information licensed under the Open Government Licence v3.0.</p>
</main>
{footer_html()}
</body>
</html>
"""


CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(NEOIA_PUBLISHED)),
                           "A new article page was published. No answers changed.", [
    (NEOIA_SLUG, [
        "Published: Can I give away my surplus income free of inheritance tax? The article covers the three "
        "conditions, what counts as income, gifts into trusts and life assurance premiums, with technical notes.",
    ]),
]))


# Video 9 moves the home page date on, and the video 8 page gains a "Next video" link.
TODAY = max(TODAY, date.fromisoformat(V9_VIDEO_RELEASE))
for _v in VIDEOS:
    if _v["slug"] == V8_SLUG:
        _v["related"] = _v["related"] + [("Next video", NEOIA_SLUG, NEOIA_TITLE)]
        _v["modified"] = V9_VIDEO_RELEASE

CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(V9_VIDEO_RELEASE)),
                           "A video was added to an article page, and an earlier video page gained a link to it. "
                           "No answers changed.", [
    (NEOIA_SLUG, [
        "Added: the video Can I give away my surplus income free of inheritance tax?, with its chapters and full "
        "transcript. A dated source note beside Roy Jenkins's words gives the Hansard reference. The article text "
        "and its answers were unchanged.",
    ]),
    (V8_SLUG, [
        "A Next video link was added. The answers, key facts and transcript were unchanged.",
    ]),
]))

# The same article went out on LinkedIn on 9 December 2026, and the page links to it.
ARTICLES["neoi"] = (
    "Can I give away my surplus income free of inheritance tax?",
    "https://www.linkedin.com/pulse/can-i-give-away-my-surplus-income-free-inheritance-hunt-acii-tep-fz7re/",
)
NEOIA_LINKEDIN_DATE = "2026-12-09"
NEOIA_MODIFIED = NEOIA_LINKEDIN_DATE
TODAY = max(TODAY, date.fromisoformat(NEOIA_LINKEDIN_DATE))


def neoia_linkedin_html():
    title, link = ARTICLES["neoi"]
    return (f'<div class="related"><p><strong>On LinkedIn:</strong> <a href="{link}" target="_blank" rel="noopener">'
            f'{esc(title)}</a>, the same article, published {nice_date(date.fromisoformat(NEOIA_LINKEDIN_DATE))}</p></div>')


CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(NEOIA_LINKEDIN_DATE)),
                           "An article page gained a link to the same article on LinkedIn. No answers changed.", [
    (NEOIA_SLUG, [
        "A link was added to the same article on LinkedIn, published 9 December 2026. The article text and its "
        "answers were unchanged.",
    ]),
]))



# ---------------------------------------------------------------------------
# UK Nominees' Annuity Rates Monitor: the monthly nominees' annuity rate table
# Draft until Steve says go: built only with INCLUDE_DRAFTS=1 or INCLUDE_NAR=1.
# Quotes run by hand on an adviser quotation system on 9 December 2026, 1.20pm to 1.45pm.
# The insurers are never named on this page.
# ---------------------------------------------------------------------------

NAR_DRAFT = False  # published 9 December 2026 on Steve's go
INCLUDE_NAR = INCLUDE_DRAFTS or os.environ.get("INCLUDE_NAR") == "1" or not NAR_DRAFT
NAR_SLUG = "nominees-annuity-rates"
NAR_PATH = f"/{NAR_SLUG}/"
NAR_URL = f"{SITE}{NAR_PATH}"
NAR_RATES_DATE = "2026-12-09"           # the day the quotes were run
NAR_RATES_NICE = "9 December 2026"
NAR_MONTH = "December 2026"
NAR_PUBLISHED = os.environ.get("NAR_PUBLISHED", "2026-12-09")  # set to the real go-live date when published
NAR_UPDATED = NAR_PUBLISHED
NAR_NEXT = "13 January 2027"            # second Wednesday of each month
NAR_NAME = "UK Nominees' Annuity Rates Monitor"
NAR_TITLE = "Nominees' annuity rates: what your pension pays you, then your son or daughter for life"
NAR_SEO_TITLE = "Nominees' annuity rates UK: December 2026"
NAR_DESC = ("December 2026: £500,000 of pension could buy a man of 65 £31,448 a year, then his daughter the same "
            "for life. Live UK nominees' annuity rates.")
NAR_CSV_NAME = "nominees-annuity-rates-2026-12.csv"
NAR_CSV = f"/downloads/{NAR_CSV_NAME}"
NAR_FUND = 500_000

# (member age, nominee age, level a year, level a month, full RPI first year, full RPI a month,
#  member alone level a year). Best of the two insurers' quotes for each pair, rounded to the nearest pound.
NAR_ROWS = [
    (60, 40, 31039, 2587, 15566, 1297, 35768),
    (65, 40, 31448, 2621, 15899, 1325, 38976),
    (70, 40, 30035, 2503, 14807, 1234, 42816),
    (75, 45, 29524, 2460, 14968, 1247, 48224),
    (80, 50, 30033, 2503, 16953, 1413, 60313),
    (85, 55, 31517, 2626, 19262, 1605, 81898),
]
for _r in NAR_ROWS:
    assert abs(_r[2] / 12 - _r[3]) < 1 and abs(_r[4] / 12 - _r[5]) < 1, _r


def _p(n):
    return f"£{n:,.0f}"


def _per100k(n):
    return round(n * 100_000 / NAR_FUND)


def _pct(n):
    return f"{n * 100 / NAR_FUND:.2f}%"


_lv = [r[2] for r in NAR_ROWS]
_rp = [r[4] for r in NAR_ROWS]
_EX = NAR_ROWS[1]   # the 65 and 40 example used in the short answer
_GAP = NAR_ROWS[3]  # the 75 and 45 example used for "what you give up"

SOURCES.update({
    "q_nar_2026_12": ("Provider evidence", "Live nominees' annuity quotations from the two insurers writing them, obtained by Raven Wealth on "
                      "an adviser quotation system on 9 December 2026, held on file", None),
    "steve_nar_method": ("Steve's analysis", "The UK Nominees' Annuity Rates Monitor: Steve Hunt's method, the higher of the "
                         "two insurers' quotes for each pair of ages, with the per £100,000 figures worked out from the "
                         "£500,000 quotes", None),
    "steve_nar_dip": ("Steve's analysis", "Why the income is lower at 70 than at 65: Steve Hunt's reading of the 9 December 2026 quotes. "
                      "The insurers have not given a reason", None),
    "uksa_rpi_2030": ("Published source", "UK Statistics Authority and HM Treasury: response to the consultation on "
                      "reforming the RPI (25 November 2020)",
                      "https://uksa.statisticsauthority.gov.uk/news/response-to-the-joint-consultation-on-reforming-the-methodology-of-the-retail-prices-index"),
    "fscs_pensions": ("Published source", "Financial Services Compensation Scheme: pensions and annuities",
                      "https://www.fscs.org.uk/what-we-cover/pensions/"),
})

NAR_SHORT = (f"On {NAR_RATES_NICE}, £500,000 of pension money could buy a man of 65 a nominees' annuity paying "
             f"{_p(_EX[2])} a year ({_p(_EX[3])} a month), level. When he dies, the same {_p(_EX[2])} a year carries on "
             f"to his daughter, aged 40, for the rest of her life. With full RPI increases, the income starts at "
             f"{_p(_EX[4])} a year ({_p(_EX[5])} a month). That is about {_p(_per100k(_EX[2]))} a year for each "
             f"£100,000, level, before income tax.")
NAR_SOURCE = ("These are live rates, obtained by Raven Wealth, a trading style of Eadon & Co Ltd, which is authorised "
              "and regulated by the Financial Conduct Authority. Each figure is the higher of the two UK insurers' quotes. "
              f"Next update: {NAR_NEXT}.")
NAR_WHAT = ("A nominees' annuity, sometimes called a non-dependant's annuity, is a pension annuity that pays you for "
            "life and then carries on paying someone you choose who does not depend on you for money, such as a grown-up "
            "son or daughter, for the rest of their life. You may also see it called a joint life annuity with a son or "
            "daughter, or a nominee annuity. As at 9 December 2026 we could "
            "not find any other published UK table of nominees' annuity rates, so this page publishes one each month.")

# 28 December 2026: the page (not the rates) was changed, to add one full sentence for each row of the table.
NAR_PAGE_MODIFIED = "2026-12-28"
NAR_LATEST_VIDEO_SLUGS = {"nominees-annuity", "what-is-a-nominees-annuity"}
NAR_LATEST_GUIDE_SLUG = "nominees-annuity/guide"


def _nar_row_sentence(r):
    """One stand-alone sentence for a row of the table: date, price, both ages, level income, what carries on."""
    m, n, ly, lm, ry, rm, _ = r
    return (f"On {NAR_RATES_NICE}, £500,000 of pension money could buy a father of {m} a level nominees' annuity of "
            f"{_p(ly)} a year ({_p(lm)} a month), with the same {_p(ly)} a year carrying on to his daughter of {n} "
            f"for the rest of her life.")


def _nar_row_answer(r):
    m, n, ly, lm, ry, rm, _ = r
    return (f"{_nar_row_sentence(r)} Divided by five, the level income is {_p(_per100k(ly))} a year for each "
            f"£100,000 of pension money ({_pct(ly)}). With full RPI increases, the income for a father of {m} and a "
            f"daughter of {n} starts at {_p(ry)} a year ({_p(rm)} a month) from £500,000. Each figure is the higher "
            f"of the two UK insurers' quotes, before income tax.")


NAR_ROW_QA = [(f"What does a nominees' annuity pay a father of {r[0]} with a daughter of {r[1]}?", _nar_row_answer(r))
              for r in NAR_ROWS]


def nar_rows_html():
    parts = ['<h2 id="each-age">What does a nominees\' annuity pay at each age?</h2>',
             '<p>Each answer below is one row of the table, written out in full.</p>']
    for q, a in NAR_ROW_QA:
        parts.append(f'<h3 id="{slugify(q)}">{esc(q)}</h3>\n<p>{esc(a)}</p>')
    parts.append(sources_html(["q_nar_2026_12", "steve_nar_method"]))
    return "\n".join(parts)


def nar_latest_html():
    """The latest monthly figures, for the nominees' annuity pages that people and AI assistants land on first."""
    if not INCLUDE_NAR:
        return ""
    r70 = next(r for r in NAR_ROWS if r[0] == 70)

    def one(r):
        return (f"{_nar_row_sentence(r)} Divided by five, the level income is {_p(_per100k(r[2]))} a year for each "
                f"£100,000 of pension money ({_pct(r[2])}).")
    return (f'<section class="answer" id="latest-rates">\n'
            f'<h2>Latest nominees\' annuity rates: {esc(NAR_MONTH)}</h2>\n'
            f'<p>{esc(one(_EX))}</p>\n<p>{esc(one(r70))}</p>\n'
            f'<p>Each figure is the higher of the two UK insurers\' quotes, before income tax. The '
            f'<a href="{NAR_PATH}">{esc(NAR_NAME)}</a> has the full table for six pairs of ages and is updated each '
            f'month. Next update: {NAR_NEXT}.</p>\n</section>')


def nar_today_html():
    """One paragraph for the August 2026 quotations page, pointing to the monthly figures."""
    if not INCLUDE_NAR:
        return ""
    return (f'<p>New quotes are published each month in the <a href="{NAR_PATH}">{esc(NAR_NAME)}</a>. On '
            f'{NAR_RATES_NICE} the {esc(NAR_NAME)} showed {_p(_GAP[2])} a year, level, for £500,000 of pension money '
            f'with a father of 75 and a daughter of 45: the higher of the two UK insurers\' quotes, before income tax, '
            f'on the terms set out on the Rates Monitor page.</p>')

NAR_FAQ = [
    ("What is a nominees' annuity?",
     "A nominees' annuity, sometimes called a non-dependant's annuity, is an annuity paid to someone a pension member "
     "nominates who does not count as their dependant, such as a grown-up son or daughter who does not depend on them "
     "for money. The law is in paragraph 27AA of Schedule 28 to the Finance Act 2004. When it is "
     "bought in the member's lifetime, together with the member's own annuity, the income can carry on to the "
     "nominee for the rest of their life after the member dies.",
     ["fa2004p27AA", "fa2004p27A", "ptm072200"]),
    ("What does bought together mean?",
     "Bought together means the daughter's annuity is in the same contract as her father's own annuity, or in a "
     "separate contract bought within 7 days before or after his. The inheritance tax and income tax points on this "
     "page are for a nominees' annuity bought together in that way.",
     ["fa2004p27AA", "ptm072200"]),
    ("Can I buy an annuity that keeps paying my children after I die?",
     "Yes, if your son or daughter is old enough. A grown-up child who does not depend on you can be your nominee. "
     "Both insurers that write nominees' annuities need the nominee to be at least 40. The table on this page shows "
     "what £500,000 of pension money bought on 9 December 2026, for a father and his daughter.",
     ["fa2004p27AA", "fa2004p27A", "q_age40", "q_nar_2026_12"]),
    ("Who offers nominees' annuities?",
     "Two UK insurers wrote nominees' annuities on 9 December 2026. Other insurers offer joint life annuities only "
     "for a dependant, such as a husband, wife or civil partner, or someone who depends on the member for money. "
     "A grown-up child who does not depend on the parent cannot have one of those, so those quotes are left out of "
     "this table.",
     ["fa2004p15", "ptm071200", "q_nar_2026_12"]),
    ("Why are the insurers not named?",
     f"The {NAR_NAME} is about the rates, not about any one company. For each pair of ages the table shows the higher of "
     "the two insurers' quotes. The other insurer quoted less.",
     ["steve_nar_method"]),
    ("Why is the income lower at 70 than at 65?",
     "On 9 December 2026, with the daughter aged 40, both insurers paid a little less when the father was 70 than when "
     "he was 65. The best level income fell from £31,448 to £30,035 a year. The quotes for the father alone rose with "
     "age in the normal way, and both insurers were quoted from the same details, so the dip is not a mistake in the "
     "ages. The insurers have not said why. Our reading is that because the daughter is so much younger, the price "
     "depends mostly on her age, so his age makes very little difference, and each insurer's own pricing by age can "
     "outweigh that small difference. In the last three rows the daughter is older too. At 80 and 85 that pushes the "
     "income back up. At 75, with a daughter of 45, the level income is still the lowest in the table.",
     ["q_nar_2026_12", "steve_nar_dip"]),
    ("What happens to inheritance tax from April 2027?",
     "For deaths on or after 6 April 2027, most unused pension money will count for inheritance tax. A nominees' "
     "annuity bought together with the member's own lifetime annuity is on the list of pension benefits that do not "
     "count, in section 150A(6)(c) of the Inheritance Tax Act 1984. Whether paying for one counts as a gift for "
     "inheritance tax has not been settled, and this rate table does not cover that question.",
     ["ihta150A", "fa2026s66", "tn333"]),
    ("Is the income taxed?",
     "Yes. The father pays income tax on his annuity as pension income. After he dies, his daughter pays income tax "
     "on her income if he died at 75 or over. For an annuity bought now, if he died under 75, her income is free of "
     "income tax. The figures in the table are before income tax.",
     ["itepa646B", "ptm072210"]),
    ("What happens if the daughter dies first?",
     "The father's income carries on at the same amount for the rest of his life. The annuity stops when both of them "
     "have died. With no guarantee period and no value protection, nothing more is paid after that.",
     ["q_nar_2026_12"]),
    ("Can I take my tax-free cash first?",
     "Yes. The quotes in the table assume the whole £500,000 buys the annuity. Taking tax-free cash first leaves less "
     "to buy it with, so the income would be lower. Taking a quarter as tax-free cash would leave roughly three "
     "quarters of the income shown.",
     ["q_nar_2026_12"]),
    ("Is the income safe if the insurer goes bust?",
     "Annuities from UK-regulated insurers are protected by the Financial Services Compensation Scheme (FSCS). Where "
     "the FSCS can pay compensation, it covers an annuity at 100%, with no upper limit.",
     ["fscs_pensions"]),
    ("How often is the table updated?",
     f"Once a month, on the second Wednesday, using the same six pairs of ages and the same terms each time. The next "
     f"update is due on {NAR_NEXT}. From then on this page will also show how the rates have moved since the month "
     f"before, and each past month's figures will stay on the site at their own address. December 2026 is the first "
     f"month, so there is nothing to compare yet.",
     ["steve_nar_method"]),
    ("Can I quote these figures?",
     f"Yes. Please name the source as the {NAR_NAME}, by Steve Hunt ACII TEP, and link to this page. The figures "
     f"are also free to download as a CSV file. Cite as: Hunt, S. (2026). {NAR_NAME}: {NAR_MONTH}. Inheritance Tax "
     f"Explained.",
     ["steve_nar_method"]),
]


def nar_csv():
    head = ("rates_date,member_age,member_sex,nominee_age,nominee_sex,purchase_price_gbp,share_to_nominee_pct,"
            "payment,escalation,annual_income_gbp,monthly_income_gbp,annual_income_per_100k_gbp,rate_pct,"
            "member_alone_level_annual_gbp,method")
    lines = [head]
    for m, n, ly, lm, ry, rm, single in NAR_ROWS:
        for esc_name, yr, mo in (("level", ly, lm), ("full RPI, first year", ry, rm)):
            lines.append(f'{NAR_RATES_DATE},{m},male,{n},female,{NAR_FUND},100,monthly in arrears,"{esc_name}",'
                         f'{yr},{mo},{_per100k(yr)},{yr * 100 / NAR_FUND:.2f},{single},'
                         f'"best of the two insurers writing nominees\' annuities; live quotes obtained by Raven Wealth"')
    return "\n".join(lines) + "\n"


def nar_short_answer():
    return NAR_SHORT


def nar_ld():
    url = NAR_URL
    keys = unique([k for _, _, ks in NAR_FAQ for k in ks] + ["q_nar_2026_12", "steve_nar_method"])
    faq = {
        "@type": "FAQPage",
        "@id": f"{url}#faq",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a, "citation": [source_ld(k) for k in unique(ks)]}}
            for q, a, ks in NAR_FAQ
        ] + [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a,
                                "citation": [source_ld(k) for k in ("q_nar_2026_12", "steve_nar_method")]}}
            for q, a in NAR_ROW_QA
        ],
    }
    dataset = {
        "@type": "Dataset",
        "@id": f"{url}#dataset",
        "name": f"{NAR_NAME}: {NAR_MONTH}",
        "alternateName": NAR_NAME,
        "description": ("Monthly UK nominees' annuity rates: the income £500,000 of pension money buys for a father, "
                        "with 100% carrying on to his daughter for life, for six pairs of ages, level and full RPI, "
                        "from live quotes on " + NAR_RATES_NICE + ". Best of the two insurers writing nominees' "
                        "annuities. Before income tax."),
        "url": url,
        "creator": {"@id": f"{SITE}/#steve-hunt"},
        "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": NAR_PUBLISHED,
        "dateModified": NAR_UPDATED,
        "temporalCoverage": NAR_RATES_DATE,
        "spatialCoverage": {"@type": "Place", "name": "United Kingdom"},
        "inLanguage": "en-GB",
        "isAccessibleForFree": True,
        "license": f"{url}#can-i-quote-these-figures",
        "keywords": ["nominees' annuity rates", "nominees annuity", "joint life annuity", "annuity rates UK",
                     "inheritance tax", "pension"],
        "measurementTechnique": ("Live quotations obtained by Raven Wealth, a trading style of Eadon & Co Ltd (Financial Conduct Authority firm reference number 816029), from an adviser annuity quotation system on " + NAR_RATES_NICE +
                                 ", standard rates, the higher of the two insurers' quotes for each pair of ages"),
        "variableMeasured": [
            {"@type": "PropertyValue", "name": "Level annual income", "unitText": "GBP a year"},
            {"@type": "PropertyValue", "name": "Full RPI starting annual income", "unitText": "GBP a year"},
            {"@type": "PropertyValue", "name": "Member alone, level annual income", "unitText": "GBP a year"},
        ],
        "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{SITE}{NAR_CSV}",
                          "name": f"{NAR_NAME}: {NAR_MONTH} (CSV)"}],
    }
    page = {
        "@type": ["WebPage", "Article"],
        "@id": url,
        "url": url,
        "name": NAR_TITLE,
        "headline": NAR_TITLE,
        "description": NAR_DESC,
        "abstract": NAR_SHORT,
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": NAR_PUBLISHED,
        "dateModified": NAR_PAGE_MODIFIED,
        "lastReviewed": NAR_UPDATED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"},
        "publishingPrinciples": CORRECTIONS_URL,
        "mainEntity": {"@id": f"{url}#dataset"},
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Nominees' annuity", "Annuity rates", "Inheritance tax", "Pensions")],
        "citation": [source_ld(k) for k in keys],
    }
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, dataset, faq]}


NAR_CSS = """
table.rates{border-collapse:collapse;width:100%;font-size:.95rem;margin:.2em 0 .6em}
table.rates caption{caption-side:top;text-align:left;font-weight:700;color:var(--navy);padding:0 0 .45em;line-height:1.35}
table.rates th,table.rates td{border-bottom:1px solid var(--rule);padding:8px 8px;vertical-align:top}
table.rates thead th{border-bottom:2px solid var(--gold);text-align:right;font-weight:600;color:var(--navy);line-height:1.3}
table.rates thead th:first-child,table.rates thead th:nth-child(2){text-align:left}
table.rates tbody th{text-align:left;font-weight:600}
table.rates td{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
table.rates td.age{text-align:left}
table.rates tr.ex th,table.rates tr.ex td{background:var(--ivory)}
.basis{background:#fff;border:1px solid var(--rule);border-radius:4px;padding:12px 20px;margin:1.2em 0}
.basis h3{margin:.3em 0 .4em}
.basis li{margin:.35em 0}
.next{font-weight:600;color:var(--navy)}
"""


def _rates_table(caption, head, rows, ex_index=None):
    out = ['<div class="tablewrap"><table class="rates">', f"<caption>{esc(caption)}</caption>", "<thead><tr>"]
    out += [f'<th scope="col">{esc(h)}</th>' for h in head]
    out.append("</tr></thead><tbody>")
    for i, r in enumerate(rows):
        cls = ' class="ex"' if i == ex_index else ""
        cells = [f'<th scope="row">{esc(str(r[0]))}</th>', f'<td class="age">{esc(str(r[1]))}</td>']
        cells += [f"<td>{esc(str(c))}</td>" for c in r[2:]]
        out.append(f"<tr{cls}>" + "".join(cells) + "</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


def nar_page():
    url = NAR_URL
    assert len(NAR_SEO_TITLE) <= 60 and len(NAR_DESC) <= 155, (len(NAR_SEO_TITLE), len(NAR_DESC))
    published = nice_date(date.fromisoformat(NAR_PUBLISHED))
    t1 = _rates_table(
        f"Nominees' annuity rates on {NAR_RATES_NICE}: £500,000 of pension money, 100% of the income carrying on to "
        f"the daughter for life, best of the two insurers' quotes, before income tax",
        ["Father's age", "Daughter's age", "Level: a year", "Level: a month", "Full RPI: first year",
         "Full RPI: a month, first year"],
        [(m, n, _p(ly), _p(lm), _p(ry), _p(rm)) for m, n, ly, lm, ry, rm, _ in NAR_ROWS], ex_index=1)
    t2 = _rates_table(
        "The same rates for each £100,000, and as a percentage of the price, worked out from the £500,000 quotes",
        ["Father's age", "Daughter's age", "Level: a year for each £100,000", "Level: rate",
         "Full RPI: first year for each £100,000", "Full RPI: rate"],
        [(m, n, _p(_per100k(ly)), _pct(ly), _p(_per100k(ry)), _pct(ry)) for m, n, ly, lm, ry, rm, _ in NAR_ROWS],
        ex_index=1)
    t3 = _rates_table(
        f"What the father gives up: his income alone, against the nominees' annuity, level, £500,000, "
        f"{NAR_RATES_NICE}",
        ["Father's age", "Daughter's age", "Father alone: a year (stops when he dies)",
         "Nominees' annuity: a year (carries on to her)", "Less each year", "Less, as a share of his income alone"],
        [(m, n, _p(single), _p(ly), _p(single - ly), f"{round((single - ly) * 100 / single)}%")
         for m, n, ly, lm, ry, rm, single in NAR_ROWS], ex_index=3)
    faq_html = "\n".join(f'<h3 id="{slugify(q)}">{esc(q)}</h3>\n<p>{esc(a_)}</p>\n{sources_html(ks)}'
                         for q, a_, ks in NAR_FAQ)
    toc = [("short-answer", "Nominees' annuity rates: the short answer"), ("key-facts", "Key facts"),
           ("rates", f"The rate table, {NAR_MONTH}"), ("each-age", "What it pays at each age"),
           ("per-100000", "Rates for each £100,000"),
           ("father-alone", "How much less than an annuity for one person"), ("basis", "How the quotes were run"),
           ("faq", "Questions and answers")]
    toc_html = "\n".join(f'<li><a href="#{a}">{esc(t)}</a></li>' for a, t in toc)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(NAR_SEO_TITLE)}</title>
<meta name="description" content="{esc(NAR_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(NAR_TITLE)}">
<meta property="og:description" content="{esc(NAR_DESC)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_GB">
<meta property="article:published_time" content="{NAR_PUBLISHED}">
<meta property="article:modified_time" content="{NAR_PAGE_MODIFIED}">
<meta name="twitter:card" content="summary">
<style>{CSS}{ACC_CSS}{NAR_CSS}</style>
{ld_script(nar_ld())}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">{esc(NAR_NAME)} &middot; {esc(NAR_MONTH)}</p>
<h1>{esc(NAR_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a> &middot; Published {published} &middot; Rates checked {NAR_RATES_NICE} &middot; Next update {NAR_NEXT}</p>

<section class="answer" id="short-answer">
<h2>What does a nominees' annuity pay in {esc(NAR_MONTH)}?</h2>
<p>{esc(NAR_SHORT)}</p>
<p>{esc(NAR_SOURCE)}</p>
<p>{esc(NAR_WHAT)}</p>
</section>

<section class="keyfacts" id="key-facts">
<h2>Key facts: nominees' annuity rates, {esc(NAR_MONTH)}</h2>
<ul>
<li><strong>The range.</strong> For the six pairs of ages in the table, a level income of {_p(min(_lv))} to {_p(max(_lv))} a year, or a full RPI income starting at {_p(min(_rp))} to {_p(max(_rp))} a year, from £500,000.</li>
<li><strong>Who offers them.</strong> Two UK insurers, both for a nominee aged 40 or over. Age 40 is the insurers' rule, not the law.</li>
<li><strong>What you give up.</strong> At 75, the father alone would get {_p(_GAP[6])} a year. The nominees' annuity pays him {_p(_GAP[2])} a year, {_p(_GAP[6] - _GAP[2])} less ({round((_GAP[6] - _GAP[2]) * 100 / _GAP[6])}% of his income alone), so that the income can carry on to his daughter of 45 for the rest of her life.</li>
<li><strong>Inheritance tax.</strong> For deaths on or after 6 April 2027, a nominees' annuity bought together with the member's own annuity is on the list of pension benefits that do not count for inheritance tax.</li>
<li><strong>Income tax.</strong> The figures are before income tax. The daughter's income is taxed if her father dies at 75 or over, and free of income tax if he dies under 75.</li>
</ul>
{sources_html(["q_nar_2026_12", "q_age40", "ihta150A", "itepa646B"])}
</section>

<nav class="toc" aria-label="On this page">
<p>On this page</p>
<ol>
{toc_html}
</ol>
</nav>

<h2 id="rates">The nominees' annuity rate table, {esc(NAR_MONTH)}</h2>
<p>Find the father's age and the daughter's age. The shaded row is the example in the short answer. The daughter's age goes up with the father's age in the last three rows.</p>
{t1}
<p class="note">Full RPI means the income goes up each year in line with the Retail Prices Index, with no cap. The table shows the income for the first year. From February 2030 the UK Statistics Authority plans to bring the methods of CPIH, which has usually risen more slowly than RPI, into RPI, so a full RPI income may rise more slowly after 2030 than RPI has in the past. <a class="btn small" href="{NAR_CSV}">Download the figures (CSV)</a></p>
{sources_html(["q_nar_2026_12", "steve_nar_method", "uksa_rpi_2030"])}

{nar_rows_html()}

<h2 id="per-100000">Nominees' annuity rates for each £100,000</h2>
<p>These figures are the £500,000 quotes divided by five, not separate £100,000 quotes. A real quote for a different sum may differ.</p>
{t2}
<p class="note">The rate is the first year's income as a percentage of the price. It is not an interest rate: the £500,000 is swapped for the income and does not come back.</p>
{sources_html(["steve_nar_method"])}

<h2 id="father-alone">How much less does a nominees' annuity pay than an annuity for one person?</h2>
<p>An annuity for the father alone pays more, but it stops when he dies. The nominees' annuity pays less, because it carries on paying his daughter for the rest of her life. These quotes were run the same day, on the same terms.</p>
{t3}
{sources_html(["q_nar_2026_12"])}

<section class="basis" id="basis">
<h2 style="border:0;margin-top:.2em;padding-top:0">How were the quotes run?</h2>
<ul>
<li>Live quotes, obtained by Raven Wealth on an adviser quotation system on {NAR_RATES_NICE}, between 1.20pm and 1.45pm. Raven Wealth is a trading style of Eadon &amp; Co Ltd, which is authorised and regulated by the Financial Conduct Authority (firm reference number 816029).</li>
<li>The whole £500,000 of pension money buys the annuity. No tax-free cash is taken first. Taking tax-free cash first would leave less to buy the annuity.</li>
<li>The member is a man. The nominee is his daughter. Each is exactly the age shown on the day. We plan to check a son, and a mother, in later months.</li>
<li>Joint life: 100% of the income carries on to the daughter for life after her father dies.</li>
<li>Paid monthly in arrears, at the end of each month. Some published annuity tables use payments in advance, which pay a little less.</li>
<li>No guarantee period and no value protection.</li>
<li>Standard rates: no health or lifestyle details were given.</li>
<li>One postcode in Lincolnshire. Rates can differ by postcode.</li>
<li>No adviser charge or commission was taken from the price.</li>
<li>Bought in the father's lifetime, together with his own annuity.</li>
<li>For each pair of ages the table shows the higher of the two insurers' quotes. The other insurer quoted less.</li>
<li>Rates change often, sometimes every day. These figures are not offers.</li>
</ul>
</section>
<p class="next">Next update: {NAR_NEXT}.</p>

<h2 id="faq">Questions and answers</h2>
{faq_html}
<p>Read more: <a href="/nominees-annuity/guide/">the full guide, The nominees' annuity: every question answered</a> &middot; <a href="/nominees-annuity/">the nominees' annuity video and transcript</a></p>
</article>
{author_box(NAR_SLUG)}
<p class="disclaimer">This page is education only. It is not advice, not a personal recommendation, and not an invitation to do business. The rates are illustrations from live quotes on {NAR_RATES_NICE}, before income tax, and they change often. The law is described as at {NAR_RATES_NICE}, and it can change. Nothing here takes account of your circumstances. Steve Hunt is an adviser with Raven Wealth, the firm that obtained the quotes.</p>
</main>
{footer_html()}
</body>
</html>
"""


def nar_home_html():
    if not INCLUDE_NAR:
        return ""
    return (f'<h2 id="rate-tables" style="border:0;margin-top:1.6em">Rate tables</h2>\n'
            f'<p><a href="{NAR_PATH}">{esc(NAR_TITLE)}</a>: the {esc(NAR_NAME)}, updated each month. '
            f'{esc(NAR_SHORT)}</p>\n')


if INCLUDE_NAR:
    CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(NAR_PUBLISHED)),
                               "A new page was published: a monthly table of nominees' annuity rates. No answers changed.", [
        (NAR_SLUG, [
            f"Published: the {NAR_NAME} for {NAR_MONTH}, from live quotes on {NAR_RATES_NICE}, with a CSV download.",
        ]),
    ]))
    TODAY = max(TODAY, date.fromisoformat(NAR_PUBLISHED))



# ---------------------------------------------------------------------------
# Article: Is buying a nominees' annuity a lifetime gift for inheritance tax from April 2027?
# Published on LinkedIn and on this site on 14 December 2026. The words are data/nalg_article.md,
# the words agreed for LinkedIn, unchanged. The headings, bold phrases and links below match the LinkedIn layout.
# ---------------------------------------------------------------------------

NALG_SLUG = "is-buying-a-nominees-annuity-a-lifetime-gift"
NALG_PATH = f"/{NALG_SLUG}/"
NALG_URL = f"{SITE}{NALG_PATH}"
NALG_PUBLISHED = "2026-12-14"
NALG_MODIFIED = "2026-12-22"  # link to research paper 2026/02 added; no answers changed
NALG_READ = "14 December 2026"
NALG_TITLE = "Is buying a nominees' annuity a lifetime gift for inheritance tax from April 2027?"
NALG_SHORT_TITLE = "Nominees' annuity: is buying one a lifetime gift? The article"
NALG_SEO_TITLE = "Nominees' annuity: a lifetime gift for inheritance tax?"
NALG_DESC = ("Before 6 April 2027, buying a nominees' annuity may be a lifetime gift for inheritance tax. "
             "From then, on one reading of the Act, it is not. Both sides.")
NALG_COVER = "/images/nominees-annuity-lifetime-gift.jpg"
NALG_COVER_ALT = ("An older man and his grown-up daughter at a kitchen table, reading a folder of pension papers: "
                  "Mr Miggins and his daughter Amy, the made-up example in this article on whether buying a "
                  "nominees' annuity is a lifetime gift for inheritance tax.")
NALG_CAPTION = ("Mr Miggins and his daughter Amy go through his pension papers. Did his estate get smaller on the "
                "day he bought the nominees' annuity?")
ARTICLES["nalg"] = (
    NALG_TITLE,
    "https://www.linkedin.com/pulse/buying-nominees-annuity-lifetime-gift-inheritance-tax-hunt-acii-tep-ukjhf/",
)
NALG_H2 = ["The short answer", "Does a pension member have a right or a power?",
           "What is a nominees' annuity, and what is a lifetime gift for inheritance tax?",
           "Is a pension member's choice of benefit a right or a power for inheritance tax?",
           "What changes for pensions and inheritance tax on 6 April 2027?",
           "What is the case against this reading of the inheritance tax law?",
           "So is buying a nominees' annuity a lifetime gift for inheritance tax or not?",
           "Quick questions on the nominees' annuity and inheritance tax", "Technical notes"]
# (start of the paragraph, exact words to make bold)
NALG_STRONG = [
    ("Before 6 April 2027, buying a nominees' annuity (also called", "may be a lifetime gift"),
    ("Before 6 April 2027, buying a nominees' annuity (also called",
     "is not a lifetime gift where the pension is held under a trust"),
    ("Before 6 April 2027, buying a nominees' annuity (also called", '"other than settled property"'),
    ("Before 6 April 2027, buying a nominees' annuity (also called",
     "HMRC has not confirmed this reading, and no court has decided it."),
    ("On further examination", "The member's choice can be both a right and a power."),
    ("So the whole question comes down", "what a pension member owns while he is alive"),
    ("Section 272 then deals", 'Property "does not include a settlement power".'),
    ("In my simple words", "a right he owns, a power he does not own"),
    ("Four words come back into play", "everything hinges on those four words"),
    ("I think the removal of section 151(4)", "the law of unforeseen consequences"),
    ("There is a real case against", "There is a real case against, and readers should weigh it."),
    ("Until HMRC or a court confirms", "a lifetime gift is possible on either side of 6 April 2027"),
]
_NALG_L = "https://www.legislation.gov.uk/ukpga/1984/51/section/"
# (start of the paragraph, exact words to link, address)
NALG_LINKS = [
    ("My article of 24 September", "Osborne's Get Out of Jail Card Under Attack", ARTICLES["jail"][1]),
    ("1. Inheritance Tax Act 1984", "section 3(1)", _NALG_L + "3"),
    ("2. Section 5(1)", "Section 5(1)", _NALG_L + "5"),
    ("3. Section 43", "Section 43", _NALG_L + "43"),
    ("4. Section 47A", "Section 47A", _NALG_L + "47A"),
    ("4. Section 47A", "Finance Act 2002, section 119", "https://www.legislation.gov.uk/ukpga/2002/23/section/119"),
    ("5. Section 272", "Section 272", _NALG_L + "272"),
    ("6. Section 151(4)", "Section 151(4)", _NALG_L + "151"),
    ("6. Section 151(4)", "Finance Act 2026, section 69(9)", "https://www.legislation.gov.uk/ukpga/2026/11/section/69"),
    ("6. Section 151(4)", "section 71", "https://www.legislation.gov.uk/ukpga/2026/11/section/71"),
    ("7. Section 150A", "Section 150A", _NALG_L + "150A"),
    ("8. Section 3A", "Section 3A", _NALG_L + "3A"),
    ("8. Section 3A", "Section 12(2ZA)", _NALG_L + "12"),
    ("9. Finance Act 2004", "Finance Act 2004, Schedule 28, paragraph 27AA",
     "https://www.legislation.gov.uk/ukpga/2004/12/schedule/28/paragraph/27AA"),
    ("10. Melville", "Melville v IRC [2001] EWCA Civ 1247", "https://www.bailii.org/ew/cases/EWCA/Civ/2001/1247.html"),
    ("11. HMRC v Parry", "HMRC v Parry and others [2020] UKSC 35", "https://supremecourt.uk/cases/uksc-2018-0208"),
    ("12. HMRC technical note", "HMRC technical note, Inheritance Tax on pensions",
     "https://www.gov.uk/government/publications/inheritance-tax-on-pensions-technical-note/technical-note-inheritance-tax-on-pensions"),
    ("12. HMRC technical note", "IHTM17035", "https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm17035"),
]
# Questions and answers for the page's structured data. Every answer is made of sentences taken from the article.
NALG_FAQ_EXTRA = [
    ("What is a nominees' annuity?",
     "A nominees' annuity is a pension annuity that carries on paying an income, after the member dies, to someone "
     "who is not the member's dependant, such as a grown-up son or daughter (Finance Act 2004, Schedule 28, "
     "paragraph 27AA)."),
    ("What is a lifetime gift for inheritance tax?",
     "A lifetime gift, in inheritance tax law, is a \"transfer of value\". A transfer of value is something a person "
     "does that makes his estate smaller (Inheritance Tax Act 1984, section 3(1))."),
    ("What changes for pensions and inheritance tax on 6 April 2027?",
     "Section 151(4) says that, for a pension, section 5(2) is read as if the words \"other than settled property\" "
     "were not there. The Finance Act 2026 removes section 151(4) from 6 April 2027. The four words then apply to "
     "pensions again."),
    ("What is the case against this reading of the inheritance tax law?",
     "HMRC's technical note says the 2027 changes \"do not alter the existing position for lifetime transfers\" "
     "(paragraph 11.2.5). No court has decided whether a pension member's choice of benefit is a settlement power."),
]


def nalg_parse():
    """Read the article text (data/nalg_article.md) and return its blocks: (kind, text or list)."""
    raw = open(os.path.join(HERE, "data", "nalg_article.md"), encoding="utf-8").read()
    parts = [b.strip() for b in raw.split("\n\n") if b.strip()]
    assert parts[0] == NALG_TITLE, parts[0]
    blocks, notes = [], False
    for b in parts[1:]:
        if b.startswith("By Steve Hunt"):
            continue
        if b in NALG_H2:
            blocks.append(("h2", b)); notes = (b == "Technical notes")
            continue
        lines = b.split("\n")
        if notes:
            blocks.extend(("note", l) for l in lines); continue
        if all(l.startswith("- ") for l in lines):
            blocks.append(("ul", [l[2:] for l in lines]))
        else:
            assert len(lines) == 1, b
            blocks.append(("p", b))
    assert [t for k, t in blocks if k == "h2"] == NALG_H2
    return blocks


def nalg_short_answer():
    return [t for k, t in nalg_parse() if k == "p"][0]


_NALG_USED = set()


def _nalg_inline(t):
    out = esc(t)
    for anc, ph in NALG_STRONG:
        if t.startswith(anc):
            assert esc(ph) in out, (anc, ph)
            out = out.replace(esc(ph), f"<strong>{esc(ph)}</strong>", 1); _NALG_USED.add((anc, ph))
    for anc, ph, url in NALG_LINKS:
        if t.startswith(anc):
            assert esc(ph) in out, (anc, ph)
            out = out.replace(esc(ph), f'<a href="{url}">{esc(ph)}</a>', 1); _NALG_USED.add((anc, ph))
    return out


def nalg_faq(blocks):
    text = " ".join(x for k, t in blocks for x in (t if isinstance(t, list) else [t]))
    faq = [(NALG_TITLE, nalg_short_answer())] + list(NALG_FAQ_EXTRA)
    quick, on = [], False
    for k, t in blocks:
        if k == "h2":
            on = t.startswith("Quick questions")
        elif on and k == "p" and "? " in t:
            q, a = t.split("? ", 1)
            quick.append((q + "?", a))
    assert len(quick) == 3, quick
    faq += quick
    for q, a in faq:
        for sent in re.split(r'(?<=[.)])\s+(?=[A-Z"])', a):
            assert sent in text, sent
    return faq


def nalg_related_html():
    title, link = ARTICLES["nalg"]
    guide = [g for g in GUIDES if g["slug"] == "nominees-annuity/guide"][0]
    more = [f'<a href="/can-my-children-inherit-my-annuity/">Can my children inherit my annuity? Inheritance tax from April 2027</a>',
            f'<a href="/what-is-a-nominees-annuity/">{esc(V7_TITLE)}</a>',
            f'<a href="/{guide["slug"]}/">{esc(guide["title"])}</a>']
    if INCLUDE_NAR:
        more.append(f'<a href="{NAR_PATH}">{esc(NAR_NAME)}</a>')
    return (f'<div class="related"><p><strong>On LinkedIn:</strong> <a href="{link}" target="_blank" rel="noopener">'
            f'{esc(title)}</a>, the same article, published {nice_date(date.fromisoformat(NALG_PUBLISHED))}</p>'
            f'<p><strong>Research paper, 22 December 2026:</strong> <a href="{PAPER2_URL}" target="_blank" rel="noopener">'
            f'{esc(PAPER2_TITLE)}</a> (Paper 2026/02, Zenodo, DOI {PAPER2_DOI}). The paper sets out the reading on this page, and the case against the reading, in more detail.</p>'
            f'<p><strong>More on this site:</strong> ' + " &middot; ".join(more) + '</p></div>')


def nalg_ld(faq, short):
    url = NALG_URL
    page = {
        "@type": ["WebPage", "Article"],
        "@id": url, "url": url, "name": NALG_TITLE, "headline": NALG_TITLE,
        "description": NALG_DESC, "abstract": short,
        "image": [f"{SITE}{NALG_COVER}"], "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"}, "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": NALG_PUBLISHED, "dateModified": NALG_MODIFIED, "lastReviewed": NALG_PUBLISHED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"}, "publishingPrinciples": CORRECTIONS_URL,
        "mainEntity": {"@id": f"{url}#faq"}, "isAccessibleForFree": True,
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Inheritance tax", "Nominees' annuity", "Non-dependant annuity", "Lifetime gifts",
                   "Pensions and inheritance tax from 6 April 2027", "Settlement power")],
        "keywords": "nominees' annuity, non-dependant annuity, lifetime gift, transfer of value, inheritance tax, "
                    "pensions, 6 April 2027, settlement power, settled property, section 272, section 47A, "
                    "section 151(4), Inheritance Tax Act 1984, Finance Act 2026",
        "citation": [{"@type": "CreativeWork", "name": ph, "url": u} for _, ph, u in NALG_LINKS],
        "relatedLink": [ARTICLES["nalg"][1], PAPER2_URL, f"{SITE}/what-is-a-nominees-annuity/"],
    }
    faqld = {"@type": "FAQPage", "@id": f"{url}#faq",
             "mainEntity": [{"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, faqld, PAPER2_LD]}


def nalg_home_html():
    return (f'<h2 id="articles" style="border:0;margin-top:1.6em">Articles</h2>\n'
            + hst_home_html() + pla_home_html() + svj_home_html() + cmci_home_html() +
            f'<p><a href="{NALG_PATH}">{esc(NALG_TITLE)}</a> {esc(NALG_DESC)}</p>\n')


def nalg_page():
    blocks = nalg_parse()
    short = nalg_short_answer()
    faq = nalg_faq(blocks)
    assert len(NALG_SEO_TITLE) <= 60 and len(NALG_DESC) <= 160, (len(NALG_SEO_TITLE), len(NALG_DESC))
    published = nice_date(date.fromisoformat(NALG_PUBLISHED))
    _NALG_USED.clear()
    out, toc, i = [], [], 0
    while i < len(blocks):
        k, t = blocks[i]
        if k == "h2" and t == "The short answer":
            assert blocks[i + 1][0] == "p"
            out.append(f'<section class="answer" id="short-answer"><h2>{esc(t)}</h2><p>{_nalg_inline(blocks[i + 1][1])}</p></section>')
            out.append(f'<figure class="cover"><img src="{NALG_COVER}" alt="{esc(NALG_COVER_ALT)}" width="1600" height="900" decoding="async">'
                       f'<figcaption>{esc(NALG_CAPTION)}</figcaption></figure>')
            out.append('@@TOC@@')
            i += 2
            continue
        if k == "h2":
            hid = slugify(t)
            toc.append(f'<li><a href="#{hid}">{esc(t)}</a></li>')
            out.append(f'<h2 id="{hid}">{esc(t)}</h2>')
        elif k == "ul":
            out.append("<ul>" + "".join(f"<li>{_nalg_inline(x)}</li>" for x in t) + "</ul>")
        elif k == "note":
            out.append(f'<p class="note">{_nalg_inline(t)}</p>')
        else:
            out.append(f"<p>{_nalg_inline(t)}</p>")
        i += 1
    missing = [x for x in NALG_STRONG if x not in _NALG_USED] + [x[:2] for x in NALG_LINKS if x[:2] not in _NALG_USED]
    assert not missing, missing
    toc_html = "\n".join(toc)
    toc_block = f'<nav class="toc" aria-label="On this page">\n<p>On this page</p>\n<ol>\n{toc_html}\n</ol>\n</nav>'
    body = "\n".join(toc_block if x == "@@TOC@@" else x for x in out)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(NALG_SEO_TITLE)}</title>
<meta name="description" content="{esc(NALG_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{NALG_URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(NALG_TITLE)}">
<meta property="og:description" content="{esc(NALG_DESC)}">
<meta property="og:url" content="{NALG_URL}">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE}{NALG_COVER}">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="900">
<meta property="og:image:alt" content="{esc(NALG_COVER_ALT)}">
<meta property="article:published_time" content="{NALG_PUBLISHED}">
<meta property="article:modified_time" content="{NALG_MODIFIED}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{NALG_COVER}">
<meta name="twitter:image:alt" content="{esc(NALG_COVER_ALT)}">
<style>{CSS}{NEOI_CSS}.cover figcaption{{font-size:.9rem;color:var(--muted);margin-top:.5em}}</style>
{ld_script(nalg_ld(faq, short))}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Nominees' annuity &middot; Article</p>
<h1>{esc(NALG_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a>, Chartered Insurance Risk Manager and Trust and Estate Practitioner, in the industry since 1980 &middot; Published {published} &middot; The law on this page was read at source on {NALG_READ}</p>
{body}
{nalg_related_html()}
</article>
{author_box(NALG_SLUG)}
<p class="disclaimer">Education only. Not advice, not a personal recommendation, and not an invitation to do business. This article describes the law and HMRC's published position as at {NALG_READ}, which can change. Mr Miggins and Amy are a made-up example. HMRC has not confirmed the reading of the Inheritance Tax Act 1984 set out in this article, and no court has decided it. Contains public sector information licensed under the Open Government Licence v3.0.</p>
</main>
{footer_html()}
</body>
</html>
"""


CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(NALG_PUBLISHED)),
                           "A new article page was published. No answers changed.", [
    (NALG_SLUG, [
        "Published: Is buying a nominees' annuity a lifetime gift for inheritance tax from April 2027? The article "
        "sets out a reading of sections 5(2), 47A, 151(4) and 272 of the Inheritance Tax Act 1984, the case against "
        "that reading, and technical notes. The same article was published on LinkedIn on the same day.",
    ]),
]))
TODAY = max(TODAY, date.fromisoformat(NALG_PUBLISHED))



# ---------------------------------------------------------------------------
# Article: Can my children inherit my annuity? Inheritance tax from April 2027
# Published on LinkedIn and on this site on 16 December 2026. The words are data/cmci_article.md: the words agreed
# for LinkedIn (master version 5), unchanged, except that the gift box link goes to this site's page and the five
# quick questions agreed for the website version sit before the closing line.
# ---------------------------------------------------------------------------

CMCI_SLUG = "can-my-children-inherit-my-annuity"
CMCI_PATH = f"/{CMCI_SLUG}/"
CMCI_URL = f"{SITE}{CMCI_PATH}"
CMCI_PUBLISHED = "2026-12-16"
CMCI_MODIFIED = CMCI_PUBLISHED
CMCI_READ = "15 December 2026"
CMCI_TITLE = "Can my children inherit my annuity? Inheritance tax from April 2027"
CMCI_SHORT_TITLE = "Can my children inherit my annuity? The article"
CMCI_SEO_TITLE = "Can my children inherit my annuity? Inheritance tax 2027"
CMCI_DESC = ("Can your children inherit your annuity? Guarantee period, value protection and nominees' annuity "
             "compared under the April 2027 inheritance tax rules.")
CMCI_COVER = "/images/can-my-children-inherit-my-annuity.jpg"
CMCI_COVER_ALT = ("Mr Miggins, a made-up retired father, at his kitchen table with his grown-up daughter Amy and his "
                  "son, going through his annuity papers and asking whether his children can inherit his annuity "
                  "under the April 2027 inheritance tax rules.")
CMCI_CAPTION = "Mr Miggins with his daughter Amy and his son, talking over his annuity at the kitchen table."
ARTICLES["cmci"] = (
    CMCI_TITLE,
    "https://www.linkedin.com/pulse/can-my-children-inherit-annuity-inheritance-tax-from-hunt-acii-tep-7ddae/",
)
_CMCI_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
_CMCI_URL = re.compile(r"https?://[^\s<>\"]+")
CMCI_CSS = """
.toc{background:#fff;border:1px solid var(--rule);border-radius:4px;padding:12px 18px;margin:1.4em 0}
.toc p{margin:0 0 .3em;font-weight:600;color:var(--navy)}
.toc ol{margin:0;padding-left:1.3em}
.toc li{margin:.25em 0}
.tablewrap{overflow-x:auto;margin:1em 0 .4em}
table.figures{border-collapse:collapse;width:100%;font-size:.95rem}
table.figures th,table.figures td{border-bottom:1px solid var(--rule);padding:8px 10px;text-align:left;vertical-align:top}
table.figures thead th{border-bottom:2px solid var(--gold)}
.giftbox{background:var(--ivory);border:1px solid var(--rule);border-left:4px solid var(--gold);padding:12px 18px;margin:1.6em 0;border-radius:4px}
.giftbox p{margin:.6em 0}
ol.notes li{color:var(--muted);font-size:.95rem;margin:.45em 0;overflow-wrap:anywhere}
.cover figcaption{font-size:.9rem;color:var(--muted);margin-top:.5em}
"""


def _cmci_inline(t):
    """Markdown bold, [text](link) and bare web addresses to HTML. Everything else is escaped."""
    out, pos = [], 0
    tokens = []
    for m in _CMCI_LINK.finditer(t):
        tokens.append((m.start(), m.end(), "link", m.group(1), m.group(2)))
    for m in _CMCI_URL.finditer(t):
        if any(s <= m.start() < e for s, e, *_ in tokens):
            continue
        url = m.group(0).rstrip(".,);")
        tokens.append((m.start(), m.start() + len(url), "url", url, url))
    tokens.sort()
    for s, e, kind, text, url in tokens:
        out.append(_cmci_bold(t[pos:s]))
        ext = url.startswith("http")
        attr = ' target="_blank" rel="noopener"' if ext and "inheritancetaxexplained.co.uk" not in url else ""
        out.append(f'<a href="{esc(url)}"{attr}>{_cmci_bold(text)}</a>')
        pos = e
    out.append(_cmci_bold(t[pos:]))
    return "".join(out)


def _cmci_bold(s):
    out, pos = [], 0
    for m in BOLD.finditer(s):
        out.append(esc(s[pos:m.start()]))
        out.append(f"<strong>{esc(m.group(1))}</strong>")
        pos = m.end()
    out.append(esc(s[pos:]))
    return "".join(out)


def cmci_parse():
    """Read data/cmci_article.md and return blocks: (kind, payload)."""
    raw = open(os.path.join(HERE, "data", "cmci_article.md"), encoding="utf-8").read()
    parts = [b.strip("\n") for b in raw.split("\n\n") if b.strip()]
    assert parts[0] == "# " + CMCI_TITLE, parts[0]
    blocks, i = [], 1
    while i < len(parts):
        b = parts[i]
        lines = b.split("\n")
        if b.startswith("By Steve Hunt"):
            pass
        elif b.startswith("**The short answer.**"):
            blocks.append(("short", b[len("**The short answer.**"):].strip()))
        elif b.startswith("## "):
            blocks.append(("h2", b[3:].strip()))
        elif b.startswith(">"):
            paras, cur = [], []
            for l in lines:
                s = l.lstrip(">").strip()
                if not s:
                    if cur:
                        paras.append(" ".join(cur)); cur = []
                else:
                    cur.append(s)
            if cur:
                paras.append(" ".join(cur))
            blocks.append(("box", paras))
        elif all(l.startswith("|") for l in lines):
            rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
            assert set("".join(rows[1])) <= set("-: "), rows[1]
            blocks.append(("table", (rows[0], rows[2:])))
        elif all(l.startswith("- ") for l in lines):
            blocks.append(("ul", [l[2:] for l in lines]))
        elif all(re.match(r"\d+\. ", l) for l in lines):
            blocks.append(("ol", [l.split(". ", 1)[1] for l in lines]))
        else:
            assert len(lines) == 1, b
            blocks.append(("p", b))
        i += 1
    return blocks


def cmci_short_answer():
    return [t for k, t in cmci_parse() if k == "short"][0]


def cmci_plain(t):
    t = _CMCI_LINK.sub(lambda m: m.group(1), t)
    return BOLD.sub(lambda m: m.group(1), t)


def cmci_faq(blocks):
    faq, on = [], False
    for k, t in blocks:
        if k == "h2":
            on = t.startswith("Quick questions")
        elif on and k == "p" and t.startswith("**"):
            q, a = t[2:].split("** ", 1)
            faq.append((q, a))
    assert len(faq) == 5, faq
    return faq


def cmci_related_html():
    title, link = ARTICLES["cmci"]
    more = [f'<a href="{NALG_PATH}">{esc(NALG_TITLE)}</a>',
            f'<a href="/what-is-a-nominees-annuity/">{esc(V7_TITLE)}</a>',
            '<a href="/pensions-and-inheritance-tax-from-april-2027/">Pensions and inheritance tax from April 2027</a>']
    if INCLUDE_NAR:
        more.append(f'<a href="{NAR_PATH}">{esc(NAR_NAME)}</a>')
    return (f'<div class="related"><p><strong>On LinkedIn:</strong> <a href="{link}" target="_blank" rel="noopener">'
            f'{esc(title)}</a>, the same article, published {nice_date(date.fromisoformat(CMCI_PUBLISHED))}</p>'
            f'<p><strong>More on this site:</strong> ' + " &middot; ".join(more) + '</p></div>')


def cmci_ld(faq, short):
    url = CMCI_URL
    cites = []
    for k, t in cmci_parse():
        if k == "ol" and any("legislation.gov.uk" in x or "gov.uk" in x for x in t):
            for x in t:
                for m in _CMCI_URL.finditer(x):
                    u = m.group(0).rstrip(".,);")
                    if u not in [c["url"] for c in cites] and "inheritancetaxexplained" not in u:
                        cites.append({"@type": "CreativeWork", "url": u})
    page = {
        "@type": ["WebPage", "Article"],
        "@id": url, "url": url, "name": CMCI_TITLE, "headline": CMCI_TITLE,
        "description": CMCI_DESC, "abstract": cmci_plain(short),
        "image": {"@type": "ImageObject", "url": f"{SITE}{CMCI_COVER}", "width": 1600, "height": 900,
                  "caption": CMCI_CAPTION, "description": CMCI_COVER_ALT},
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"}, "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": CMCI_PUBLISHED, "dateModified": CMCI_MODIFIED, "lastReviewed": CMCI_PUBLISHED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"}, "publishingPrinciples": CORRECTIONS_URL,
        "video": {"@id": f"{url}#video"},
        "mainEntity": {"@id": f"{url}#faq"}, "isAccessibleForFree": True,
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Inheritance tax", "Annuities", "Guarantee period", "Value protection",
                   "Nominees' annuity", "Non-dependant annuity", "Pensions and inheritance tax from 6 April 2027")],
        "keywords": "can my children inherit my annuity, annuity inheritance tax, guarantee period, value protection, "
                    "annuity protection lump sum, nominees' annuity, non-dependant annuity, joint life annuity, "
                    "excluded benefit, section 150A, Inheritance Tax Act 1984, Finance Act 2026, 6 April 2027",
        "citation": cites,
        "relatedLink": [ARTICLES["cmci"][1], NALG_URL, f"{SITE}/what-is-a-nominees-annuity/"],
    }
    faqld = {"@type": "FAQPage", "@id": f"{url}#faq",
             "mainEntity": [{"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": cmci_plain(a)}} for q, a in faq]}
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, cmci_video_ld(), faqld]}


def cmci_home_html():
    return f'<p><a href="{CMCI_PATH}">{esc(CMCI_TITLE)}</a> {esc(CMCI_DESC)}</p>\n'


def cmci_page():
    blocks = cmci_parse()
    short = cmci_short_answer()
    faq = cmci_faq(blocks)
    assert len(CMCI_SEO_TITLE) <= 60 and len(CMCI_DESC) <= 160, (len(CMCI_SEO_TITLE), len(CMCI_DESC))
    published = nice_date(date.fromisoformat(CMCI_PUBLISHED))
    out, toc = [], []
    notes = False
    for k, t in blocks:
        if k == "short":
            out.append(cmci_video_top())
            out.append(f'<section class="answer" id="short-answer"><h2>The short answer</h2><p>{_cmci_inline(t)}</p></section>')
            out.append(nar_latest_html())
            if INCLUDE_RT:
                out.append(rt_latest_html("pa"))
            out.append(f'<figure class="cover"><img src="{CMCI_COVER}" alt="{esc(CMCI_COVER_ALT)}" width="1600" height="900" decoding="async">'
                       f'<figcaption>{esc(CMCI_CAPTION)}</figcaption></figure>')
            out.append('@@TOC@@')
        elif k == "h2":
            hid = slugify(t)
            notes = (t == "Technical notes")
            if notes:
                toc.append('<li><a href="#transcript">Video: chapters and full transcript</a></li>')
                out.append(cmci_transcript_section())
            toc.append(f'<li><a href="#{hid}">{esc(t)}</a></li>')
            out.append(f'<h2 id="{hid}">{esc(t)}</h2>')
        elif k == "ul":
            out.append("<ul>" + "".join(f"<li>{_cmci_inline(x)}</li>" for x in t) + "</ul>")
        elif k == "ol":
            cls = ' class="notes"' if notes else ""
            out.append(f"<ol{cls}>" + "".join(f"<li>{_cmci_inline(x)}</li>" for x in t) + "</ol>")
        elif k == "table":
            head, rows = t
            th = "".join(f'<th scope="col">{_cmci_inline(c)}</th>' for c in head)
            body = "".join("<tr>" + "".join((f'<th scope="row">{_cmci_inline(c)}</th>' if j == 0 else f"<td>{_cmci_inline(c)}</td>")
                                            for j, c in enumerate(r)) + "</tr>" for r in rows)
            out.append(f'<div class="tablewrap"><table class="figures"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>')
        elif k == "box":
            out.append('<aside class="giftbox">' + "".join(f"<p>{_cmci_inline(p)}</p>" for p in t) + "</aside>")
        else:
            cls = ' class="note"' if notes else ""
            out.append(f"<p{cls}>{_cmci_inline(t)}</p>")
    toc_block = ('<nav class="toc" aria-label="On this page">\n<p>On this page</p>\n<ol>\n' + "\n".join(toc)
                 + '\n</ol>\n</nav>')
    body = "\n".join(toc_block if x == "@@TOC@@" else x for x in out)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(CMCI_SEO_TITLE)}</title>
<meta name="description" content="{esc(CMCI_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{CMCI_URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(CMCI_TITLE)}">
<meta property="og:description" content="{esc(CMCI_DESC)}">
<meta property="og:url" content="{CMCI_URL}">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE}{CMCI_COVER}">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="900">
<meta property="og:image:alt" content="{esc(CMCI_COVER_ALT)}">
<meta property="article:published_time" content="{CMCI_PUBLISHED}">
<meta property="article:modified_time" content="{CMCI_MODIFIED}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{CMCI_COVER}">
<meta name="twitter:image:alt" content="{esc(CMCI_COVER_ALT)}">
<style>{CSS}{NEOI_CSS}{CMCI_CSS}</style>
{ld_script(cmci_ld(faq, short))}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Annuities &middot; Article</p>
<h1>{esc(CMCI_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a>, Chartered Insurance Risk Manager and Trust and Estate Practitioner, in the industry since 1980 &middot; Published {published} &middot; The law on this page was read at source on {CMCI_READ} &middot; Last reviewed {published} &middot; Video {CMCI_VIDEO['duration_text']} and <a href="#transcript">full transcript</a> added {nice_date(date.fromisoformat(V10_VIDEO_RELEASE))}</p>
{body}
{cmci_related_html()}
</article>
{author_box()}
<p class="disclaimer">Education only. Not advice, not a personal recommendation, and not an invitation to do business. This article describes the law and HMRC's published position as at {CMCI_READ}, which can change. Mr Miggins, Amy and Mr Miggins's brother are a made-up example; the quotes are real quotes from 6 December 2026 and change daily. Contains public sector information licensed under the Open Government Licence v3.0.</p>
</main>
{footer_html()}
</body>
</html>
"""


CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(CMCI_PUBLISHED)),
                           "A new article page was published. No answers changed.", [
    (CMCI_SLUG, [
        "Published: Can my children inherit my annuity? Inheritance tax from April 2027. The article compares a "
        "guarantee period, value protection and a nominees' annuity under section 150A of the Inheritance Tax Act "
        "1984 from 6 April 2027, with a worked example from real quotes and technical notes. The same article was "
        "published on LinkedIn on the same day.",
    ]),
]))
TODAY = max(TODAY, date.fromisoformat(CMCI_PUBLISHED))

# 16 December 2026: the Professional Paraplanner line on the nominees' annuity pages
PP_LINE_DATE = "2026-12-16"
CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(PP_LINE_DATE)),
                           "A line was added to five pages. No answers changed.", [
    (NALG_SLUG, [
        "Added under About Steve Hunt on the five nominees' annuity pages: Standard Life referred to Steve Hunt's "
        "work on nominees' annuities in Professional Paraplanner on 10 December 2026, with a link to the article.",
    ]),
]))


# Video 10, published on YouTube on 16 December 2026, sits on the article page above, with its chapters and full
# transcript. data/v10_transcript.tsv holds the words of the timed captions published on YouTube, one line per caption,
# with the start time of each caption (seconds rounded down, kept inside its chapter).
V10_VIDEO_RELEASE = "2026-12-16"
CMCI_VIDEO = {
    "slug": CMCI_SLUG,
    "id": "Vv2Sqhfqs_U",
    "number": 10,
    "title": "Can my children inherit my annuity? UK inheritance tax, April 2027",
    "meta_description": ("Can your children inherit your annuity when you die? In the UK, yes, but only if you choose a "
                         "guarantee period, value protection or a joint life annuity with your child on the day you buy "
                         "the annuity. For deaths on or after 6 April 2027, a guarantee period and value protection count "
                         "towards your estate for inheritance tax. A nominees' annuity (a non-dependant annuity), bought "
                         "together with your own lifetime annuity, is left out of your estate when you die (section 150A, "
                         "Inheritance Tax Act 1984)."),
    "published_iso": "2026-12-16T15:26:00+00:00",  # time the video went Public on YouTube (about 15:26)
    "duration_iso": "PT25M7S",
    "seconds": 1507,
    "duration_text": "25 min",
    "keywords": ["can my children inherit my annuity", "annuity inheritance tax", "nominees' annuity",
                 "non-dependant annuity", "annuity guarantee period", "annuity value protection",
                 "joint life annuity", "section 150A Inheritance Tax Act 1984", "pensions and inheritance tax 2027"],
    "chapters": [
        (0, "Can my children inherit my annuity? (UK)"),
        (38, "The short answer: three ways an annuity can pay your children"),
        (138, "What happens to an annuity when you die?"),
        (230, "Inheritance tax on annuities from 6 April 2027"),
        (326, "Is an annuity guarantee period taxed when I die?"),
        (382, "Is annuity value protection taxed when I die?"),
        (434, "What is a nominees' annuity or non-dependant annuity?"),
        (489, "Is a joint life annuity with my child free of inheritance tax?"),
        (569, "Who pays inheritance tax on an annuity?"),
        (643, "Income tax on an inherited annuity: before and after 75"),
        (744, "Guarantee period v value protection v nominees' annuity"),
        (802, "Worked example: \u00a3200,000 annuity, real quotes and the tax"),
        (1068, "Does April 2027 affect an annuity I already have?"),
        (1199, "Is buying a nominees' annuity a lifetime gift?"),
        (1294, "Seven catches with a nominees' annuity"),
        (1444, "Roy Jenkins, and the next question: single life or joint life whole of life?"),
    ],
    "notes": [
        {"phrase": "when he referred to it as a voluntary levy",
         "kind": "Source note",
         "date": date(2026, 12, 16),
         "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325. His words: \"If people die old, "
                 "it is, broadly speaking, a voluntary levy paid by those who distrust their heirs more than they "
                 "dislike the Inland Revenue.\"",
         "sources": ["hansard1986", "fa1986s100"]},
    ],
    "transcript_file": "v10_transcript.tsv",
}
CMCI_VIDEO_THUMB = f"/images/{CMCI_SLUG}-video.jpg"


def cmci_video_top():
    v = CMCI_VIDEO
    return (f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{v["id"]}?rel=0" '
            f'title="{esc(v["title"])}" allow="accelerometer; autoplay; clipboard-write; '
            f'encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" '
            f'allowfullscreen></iframe></div>\n'
            f'<p class="watch"><a href="{yt_watch(v["id"])}" target="_blank" rel="noopener">Watch on YouTube</a> &middot; '
            f'<a href="{PLAYLIST}" target="_blank" rel="noopener">All videos in the series</a> &middot; '
            f'<a href="#transcript">Chapters and full transcript</a> &middot; '
            f'<a href="{watch_path(v)}">This video on its own page</a></p>')


def cmci_transcript_section():
    v = CMCI_VIDEO
    chapters_html = "\n".join(
        f'<li><a class="t" href="{yt_watch(v["id"], s) if s else yt_watch(v["id"])}" target="_blank" rel="noopener">{mmss(s)}</a> '
        f'<a href="#t{s}">{esc(n)}</a></li>'
        for s, n in v["chapters"]
    )
    return f"""<section class="transcript" id="transcript">
<h2>Video: chapters and full transcript</h2>
<p class="note">This is what is said in the video, with the figures written as numbers. Timestamps open the video at that point. The words are not changed after publication: where something said needs correcting or qualifying, a dated note sits beside it. The narration in the middle of the video uses a digital clone of Steve Hunt's voice. The words are his own.</p>
<h3 id="chapters">In this video</h3>
<ol class="chapters">
{chapters_html}
</ol>
{transcript_html_for(v)}
</section>"""


def cmci_video_ld():
    ld = video_object_ld(CMCI_VIDEO)
    ld["thumbnailUrl"] = [f"{SITE}{CMCI_VIDEO_THUMB}", f"https://i.ytimg.com/vi/{CMCI_VIDEO['id']}/maxresdefault.jpg"]
    return ld


CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(V10_VIDEO_RELEASE)),
                           "A video was added to an article page. No answers changed.", [
    (CMCI_SLUG, [
        "Added: the video Can my children inherit my annuity? UK inheritance tax, April 2027, with its chapters and "
        "full transcript. A dated source note beside Roy Jenkins's words gives the Hansard reference. The article "
        "text and its answers were unchanged.",
    ]),
]))



# ---------------------------------------------------------------------------
# Article: Single life or joint life second death? Whole of life assurance and inheritance tax
# Published on LinkedIn and on this site on 22 December 2026. The words are data/svj_article.md: the LinkedIn words, with
# a stand-alone short answer at the top, the condition on 'never late' written out, and abbreviations spelled out.
# ---------------------------------------------------------------------------

SVJ_SLUG = "single-life-or-joint-life-second-death"
SVJ_PATH = f"/{SVJ_SLUG}/"
SVJ_URL = f"{SITE}{SVJ_PATH}"
SVJ_PUBLISHED = "2026-12-22"
SVJ_MODIFIED = SVJ_PUBLISHED
SVJ_READ = "19 December 2026"
SVJ_TITLE = "Single life or joint life second death? Whole of life assurance and inheritance tax"
SVJ_SHORT_TITLE = "Single life or joint life second death? The article"
SVJ_SEO_TITLE = "Whole of life for IHT: single or joint life second death?"
SVJ_DESC = ("Single life or joint life second death whole of life assurance for UK inheritance tax? Total cost, who pays, "
            "when the money arrives, and dated quotes compared.")
SVJ_COVER = "/images/single-life-or-joint-life-second-death.jpg"
SVJ_COVER_ALT = ("Split picture of the made-up Miggins family with a chest of gold sovereigns. Left, single life whole of life: "
                 "Mr Miggins has died and the money has arrived while Mrs Miggins is alive. Right, joint life second death: "
                 "both have died, the children are older, and the money has only now arrived.")
SVJ_CAPTION = "Example: single life pays when Dad dies at 75. Joint life second death pays 17 years later, when Mum dies at 90."
ARTICLES["svj"] = (
    "Single life or joint life second death? For Whole of life (WOL) assurance and inheritance tax which is best?",
    "https://www.linkedin.com/pulse/single-life-joint-second-death-whole-wol-assurance-hunt-acii-tep-ailte/",
)


def svj_parse():
    """Read data/svj_article.md and return blocks: (kind, payload)."""
    raw = open(os.path.join(HERE, "data", "svj_article.md"), encoding="utf-8").read()
    parts = [b.strip("\n") for b in raw.split("\n\n") if b.strip()]
    assert parts[0] == "# " + SVJ_TITLE, parts[0]
    blocks, i = [], 1
    while i < len(parts):
        b = parts[i]
        lines = b.split("\n")
        if b.startswith("By Steve Hunt"):
            pass
        elif b.startswith("**The short answer.**"):
            blocks.append(("short", b[len("**The short answer.**"):].strip()))
        elif b.startswith("## "):
            blocks.append(("h2", b[3:].strip()))
        elif b.startswith(">"):
            paras, cur = [], []
            for l in lines:
                s = l.lstrip(">").strip()
                if not s:
                    if cur:
                        paras.append(" ".join(cur)); cur = []
                else:
                    cur.append(s)
            if cur:
                paras.append(" ".join(cur))
            blocks.append(("box", paras))
        elif all(l.startswith("|") for l in lines):
            rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
            assert set("".join(rows[1])) <= set("-: "), rows[1]
            blocks.append(("table", (rows[0], rows[2:])))
        elif all(l.startswith("- ") for l in lines):
            blocks.append(("ul", [l[2:] for l in lines]))
        elif all(re.match(r"\d+\. ", l) for l in lines):
            blocks.append(("ol", [l.split(". ", 1)[1] for l in lines]))
        else:
            assert len(lines) == 1, b
            blocks.append(("p", b))
        i += 1
    return blocks


def svj_short_answer():
    return [t for k, t in svj_parse() if k == "short"][0]


def svj_faq(blocks):
    faq, on = [], False
    for k, t in blocks:
        if k == "h2":
            on = t.startswith("Quick questions")
        elif on and k == "p" and t.startswith("**"):
            q, a = t[2:].split("** ", 1)
            faq.append((q, a))
    assert len(faq) == 7, faq
    return faq


def svj_related_html():
    title, link = ARTICLES["svj"]
    more = ['<a href="/whole-of-life-assurance/guide/">Whole of life assurance and inheritance tax: the guide</a>',
            '<a href="/can-life-insurance-pay-my-inheritance-tax-bill/">Can life insurance pay my inheritance tax bill?</a>',
            f'<a href="{NEOIA_PATH}">{esc(NEOIA_TITLE)}</a>',
            f'<a href="{NEOI_PATH}">{esc(NEOI_TITLE)}</a>']
    return (f'<div class="related"><p><strong>On LinkedIn:</strong> <a href="{link}" target="_blank" rel="noopener">'
            f'{esc(title)}</a>, the article, published {nice_date(date.fromisoformat(SVJ_PUBLISHED))}</p>'
            f'<p><strong>Research paper, 22 December 2026:</strong> <a href="{PAPER4_URL}" target="_blank" rel="noopener">'
            f'{esc(PAPER4_TITLE)}</a> (Paper 2026/04, Zenodo, DOI {PAPER4_DOI}). The paper sets out the method and the tests behind '
            f'the 4 in 10 and 6 in 10 figures on this page, and adds interest and the trust\'s ten-year charges. The death rates and the calculation are published with it.</p>'
            f'<p><strong>More on this site:</strong> ' + " &middot; ".join(more) + '</p></div>')


def svj_ld(faq, short):
    url = SVJ_URL
    cites = []
    for k, t in svj_parse():
        if k == "ol" and any("legislation.gov.uk" in x or "gov.uk" in x for x in t):
            for x in t:
                for m in _CMCI_URL.finditer(x):
                    u = m.group(0).rstrip(".,);")
                    if u not in [c["url"] for c in cites] and "inheritancetaxexplained" not in u:
                        cites.append({"@type": "CreativeWork", "url": u})
    page = {
        "@type": ["WebPage", "Article"],
        "@id": url, "url": url, "name": SVJ_TITLE, "headline": SVJ_TITLE,
        "description": SVJ_DESC, "abstract": cmci_plain(short),
        "image": {"@type": "ImageObject", "url": f"{SITE}{SVJ_COVER}", "width": 1600, "height": 900,
                  "caption": SVJ_CAPTION, "description": SVJ_COVER_ALT},
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"}, "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": SVJ_PUBLISHED, "dateModified": SVJ_MODIFIED, "lastReviewed": SVJ_PUBLISHED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"}, "publishingPrinciples": CORRECTIONS_URL,
        "video": {"@id": f"{url}#video"},
        "mainEntity": {"@id": f"{url}#faq"}, "isAccessibleForFree": True,
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Inheritance tax", "Whole of life assurance", "Whole of life insurance", "Joint life second death",
                   "Single life assurance", "Spouse exemption", "Life assurance held in trust", "Normal expenditure out of income")],
        "keywords": "single life or joint life second death, whole of life assurance, whole of life insurance, inheritance tax, "
                    "IHT, joint life second death, spouse exemption, life insurance in trust, ten-year charge, "
                    "normal expenditure out of income, potentially exempt transfer, 6 April 2027",
        "citation": cites,
        "relatedLink": [ARTICLES["svj"][1], PAPER4_URL, f"{SITE}/whole-of-life-assurance/guide/", f"{SITE}/can-life-insurance-pay-my-inheritance-tax-bill/", NEOIA_URL],
    }
    faqld = {"@type": "FAQPage", "@id": f"{url}#faq",
             "mainEntity": [{"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": cmci_plain(a)}} for q, a in faq]}
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, svj_video_ld(), PAPER4_LD, faqld]}


def svj_home_html():
    return f'<p><a href="{SVJ_PATH}">{esc(SVJ_TITLE)}</a> {esc(SVJ_DESC)}</p>\n'


def svj_page():
    blocks = svj_parse()
    short = svj_short_answer()
    faq = svj_faq(blocks)
    assert len(SVJ_SEO_TITLE) <= 60 and len(SVJ_DESC) <= 160, (len(SVJ_SEO_TITLE), len(SVJ_DESC))
    published = nice_date(date.fromisoformat(SVJ_PUBLISHED))
    out, toc = [], []
    notes = False
    for k, t in blocks:
        if k == "short":
            out.append(svj_video_top())
            out.append(f'<section class="answer" id="short-answer"><h2>The short answer</h2><p>{_cmci_inline(t)}</p></section>')
            if INCLUDE_RT:
                out.append(rt_latest_html("wol"))
            out.append(f'<figure class="cover"><img src="{SVJ_COVER}" alt="{esc(SVJ_COVER_ALT)}" width="1600" height="900" decoding="async">'
                       f'<figcaption>{esc(SVJ_CAPTION)}</figcaption></figure>')
            out.append('@@TOC@@')
        elif k == "h2":
            hid = slugify(t)
            notes = (t == "Technical notes")
            if notes:
                toc.append('<li><a href="#transcript">Video: chapters and full transcript</a></li>')
                out.append(svj_transcript_section())
            toc.append(f'<li><a href="#{hid}">{esc(t)}</a></li>')
            out.append(f'<h2 id="{hid}">{esc(t)}</h2>')
        elif k == "ul":
            out.append("<ul>" + "".join(f"<li>{_cmci_inline(x)}</li>" for x in t) + "</ul>")
        elif k == "ol":
            cls = ' class="notes"' if notes else ""
            out.append(f"<ol{cls}>" + "".join(f"<li>{_cmci_inline(x)}</li>" for x in t) + "</ol>")
        elif k == "table":
            head, rows = t
            th = "".join(f'<th scope="col">{_cmci_inline(c)}</th>' for c in head)
            body = "".join("<tr>" + "".join((f'<th scope="row">{_cmci_inline(c)}</th>' if j == 0 else f"<td>{_cmci_inline(c)}</td>")
                                            for j, c in enumerate(r)) + "</tr>" for r in rows)
            out.append(f'<div class="tablewrap"><table class="figures"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>')
        elif k == "box":
            out.append('<aside class="giftbox">' + "".join(f"<p>{_cmci_inline(p)}</p>" for p in t) + "</aside>")
        else:
            cls = ' class="note"' if notes else ""
            out.append(f"<p{cls}>{_cmci_inline(t)}</p>")
    toc_block = ('<nav class="toc" aria-label="On this page">\n<p>On this page</p>\n<ol>\n' + "\n".join(toc)
                 + '\n</ol>\n</nav>')
    body = "\n".join(toc_block if x == "@@TOC@@" else x for x in out)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(SVJ_SEO_TITLE)}</title>
<meta name="description" content="{esc(SVJ_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{SVJ_URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(SVJ_TITLE)}">
<meta property="og:description" content="{esc(SVJ_DESC)}">
<meta property="og:url" content="{SVJ_URL}">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE}{SVJ_COVER}">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="900">
<meta property="og:image:alt" content="{esc(SVJ_COVER_ALT)}">
<meta property="article:published_time" content="{SVJ_PUBLISHED}">
<meta property="article:modified_time" content="{SVJ_MODIFIED}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{SVJ_COVER}">
<meta name="twitter:image:alt" content="{esc(SVJ_COVER_ALT)}">
<style>{CSS}{NEOI_CSS}{CMCI_CSS}</style>
{ld_script(svj_ld(faq, short))}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Whole of life assurance &middot; Article</p>
<h1>{esc(SVJ_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a>, Chartered Insurance Risk Manager and Trust and Estate Practitioner, in the industry since 1980 &middot; Published {published} &middot; The law on this page was read at source on {SVJ_READ} &middot; Last reviewed {published} &middot; Video {SVJ_VIDEO['duration_text']} and <a href="#transcript">full transcript</a> added {nice_date(date.fromisoformat(V11_VIDEO_RELEASE))}</p>
{body}
{svj_related_html()}
</article>
{author_box()}
<p class="disclaimer">Education only. Not advice, not a personal recommendation, and not an invitation to do business. This article describes the law and HMRC's published position as at {SVJ_READ}, which can change. Mr and Mrs Miggins are a made-up example; the quotes are real indicative quotes from 16 December 2026, and real premiums depend on health and underwriting. Contains public sector information licensed under the Open Government Licence v3.0.</p>
</main>
{footer_html()}
</body>
</html>
"""


CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(SVJ_PUBLISHED)),
                           "A new article page was published. No answers changed.", [
    (SVJ_SLUG, [
        "Published: Single life or joint life second death? Whole of life assurance and inheritance tax. The article compares "
        "total cost, who pays and when the money arrives, with three worked examples from quotes dated 16 December 2026 and "
        "technical notes. The article was published on LinkedIn on the same day.",
    ]),
]))
TODAY = max(TODAY, date.fromisoformat(SVJ_PUBLISHED))


# Video 11, published on YouTube on 22 December 2026, sits on the article page above, with its chapters and full
# transcript. data/v11_transcript.tsv holds the words of the timed captions published on YouTube, one line per caption,
# with the start time of each caption (seconds rounded down, kept inside its chapter).
V11_VIDEO_RELEASE = "2026-12-22"
SVJ_VIDEO = {
    "slug": SVJ_SLUG,
    "id": "DJUh1vzmZqM",
    "number": 11,
    "title": "Whole of Life Insurance for IHT: Single or Joint Life Second Death?",
    "meta_description": ("Which whole of life insurance is better for UK inheritance tax, single life or joint life second death? "
                         "Neither is always better. Joint life second death costs less each year and pays on the second death, when "
                         "the inheritance tax bill usually comes. Single life on the main breadwinner costs more each year and pays "
                         "when he dies. Compared with quotes dated 16 December 2026 and Office for National Statistics death rates."),
    "published_iso": "2026-12-22T14:05:00+00:00",  # time the video went Public on YouTube (about 14:05)
    "duration_iso": "PT22M4S",
    "seconds": 1324,
    "duration_text": "22 min",
    "keywords": ["whole of life insurance", "whole of life assurance", "joint life second death", "single life",
                 "inheritance tax", "IHT", "life insurance in trust", "ONS life expectancy", "pensions and inheritance tax 2027"],
    "chapters": [
        (0, 'Whole of life insurance for IHT: single or joint life second death?'),
        (77, 'The short answer: price, total cost and when it pays'),
        (178, 'What is the difference between single life and joint life second death?'),
        (244, 'Why is joint life second death the usual choice?'),
        (315, 'Which costs less in total, single life or joint life?'),
        (455, 'What does average UK life expectancy mean? (ONS figures)'),
        (610, 'Who pays the premiums after the first death?'),
        (781, 'Is the higher single life premium all extra cost?'),
        (843, 'Can there be inheritance tax when the first of a couple dies?'),
        (923, 'Why does it matter when the money arrives?'),
        (999, 'Is the money in the trust taxed while it waits?'),
        (1090, 'When is joint life second death the better choice?'),
        (1144, 'Would two single life plans be better than one joint plan?'),
        (1179, 'What is the catch with single life whole of life?'),
        (1259, 'Roy Jenkins, and the next question: should I put my house into a lifetime trust?'),
    ],
    "notes": [
        {"phrase": "when he referred to it as a voluntary levy",
         "kind": "Source note",
         "date": date(2026, 12, 22),
         "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325. His words: \"If people die old, "
                 "it is, broadly speaking, a voluntary levy paid by those who distrust their heirs more than they "
                 "dislike the Inland Revenue.\"",
         "sources": ["hansard1986", "fa1986s100"]},
    ],
    "transcript_file": "v11_transcript.tsv",
}
SVJ_VIDEO_THUMB = f"/images/{SVJ_SLUG}-video.jpg"


def svj_video_top():
    v = SVJ_VIDEO
    return (f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{v["id"]}?rel=0" '
            f'title="{esc(v["title"])}" allow="accelerometer; autoplay; clipboard-write; '
            f'encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" '
            f'allowfullscreen></iframe></div>\n'
            f'<p class="watch"><a href="{yt_watch(v["id"])}" target="_blank" rel="noopener">Watch on YouTube</a> &middot; '
            f'<a href="{PLAYLIST}" target="_blank" rel="noopener">All videos in the series</a> &middot; '
            f'<a href="#transcript">Chapters and full transcript</a> &middot; '
            f'<a href="{watch_path(v)}">This video on its own page</a></p>')


def svj_transcript_section():
    v = SVJ_VIDEO
    chapters_html = "\n".join(
        f'<li><a class="t" href="{yt_watch(v["id"], s) if s else yt_watch(v["id"])}" target="_blank" rel="noopener">{mmss(s)}</a> '
        f'<a href="#t{s}">{esc(n)}</a></li>'
        for s, n in v["chapters"]
    )
    return f"""<section class="transcript" id="transcript">
<h2>Video: chapters and full transcript</h2>
<p class="note">This is what is said in the video, with the figures written as numbers. Timestamps open the video at that point. The words are not changed after publication: where something said needs correcting or qualifying, a dated note sits beside it. The narration in the middle of the video uses a digital clone of Steve Hunt's voice. The words are his own.</p>
<h3 id="chapters">In this video</h3>
<ol class="chapters">
{chapters_html}
</ol>
{transcript_html_for(v)}
</section>"""


def svj_video_ld():
    ld = video_object_ld(SVJ_VIDEO)
    ld["thumbnailUrl"] = [f"{SITE}{SVJ_VIDEO_THUMB}", f"https://i.ytimg.com/vi/{SVJ_VIDEO['id']}/maxresdefault.jpg"]
    return ld


CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(V11_VIDEO_RELEASE)),
                           "A video was added to an article page. No answers changed.", [
    (SVJ_SLUG, [
        "Added: the video Whole of Life Insurance for IHT: Single or Joint Life Second Death?, with its chapters and full "
        "transcript. A dated source note beside Roy Jenkins's words gives the Hansard reference. The article text and its "
        "answers were unchanged.",
    ]),
]))


CORRECTIONS_LOG.insert(0, ("22 December 2026",
                           "One answer in the nominees' annuity guide was updated to match Steve's later reading of the "
                           "law. No figures changed.", [
    ("nominees-annuity/guide", [
        "The answer on why it matters whether a pension is a right or a power gave Steve's view of 2 October 2026, that a "
        "right was the more likely answer. The answer now also gives his reading since 14 December 2026, that the member's "
        "choice can be both a right and a settlement power, and the strongest argument against his reading. A link to the "
        "14 December page was added to two answers. The other answers were unchanged.",
    ]),
]))


# 23 December 2026: research paper 2026/05 tests the smart home income plan. The smart home income plan page (video 5)
# gains a link to the paper, and one sentence on what the £50,000 margin of safety below £1 million costs. The £950,000
# setting is Steve's own (19 October 2026) and stays.
SHIP_CORRECTION_DATE = "2026-12-23"
TODAY = max(TODAY, date.fromisoformat(SHIP_CORRECTION_DATE))
SOURCES.update({
    "steve_paper5": ("Steve's analysis", "Hunt, S. (2026), The smart home income plan and UK inheritance tax, Paper "
                     "2026/05, section 5 (Zenodo, 23 December 2026)", PAPER5_URL),
})
for _v in VIDEOS:
    if _v["slug"] == "smart-home-income-plan":
        _v["modified"] = SHIP_CORRECTION_DATE
        _v["paper_ld"] = PAPER5_LD
        _v["paper_top"] = (f'<strong>Research paper, 23 December 2026:</strong> <a href="{PAPER5_URL}" target="_blank" '
                           f'rel="noopener">{esc(PAPER5_TITLE)}</a> (Paper 2026/05, Zenodo, DOI {PAPER5_DOI}). The paper '
                           f'tests the smart home income plan year by year with death rates, and sets out what the '
                           f'family gives up and when the annuity is worth having. The death rates and the calculation are published with the paper.')
        _v["notes"] = _v["notes"] + [
            {"phrase": "Set the dial at £950,000,",
             "kind": "Update",
             "date": date(2026, 12, 23),
             "text": "The £50,000 gap between £950,000 and £1 million is a margin of safety in case the valuation is out. "
                     "The margin costs the family £50,000, because below £1 million there is no inheritance tax left to "
                     f"save. The working is in section 5 of [Steve's research paper of 23 December 2026]({PAPER5_URL}).",
             "sources": ["ihta8A", "ihtm46040", "steve_paper5"]},
        ]

CORRECTIONS_LOG.insert(0, ("23 December 2026",
                           "Update: one sentence was added to a key fact and an answer on the smart home income plan "
                           "page, with a link to Steve's research paper. No figures changed.", [
    ("smart-home-income-plan", [
        "For a £1.5 million house, the page sets the dial at £950,000. The key fact and the answer on a smaller house now "
        "also say that the £50,000 gap is a margin of safety in case the valuation is out, and that the margin costs the "
        "family £50,000, because below £1 million there is no inheritance tax left to save. A dated note beside the "
        "video's words says the same. For a short time on 23 December 2026 the page gave the setting as £1 million or a "
        "little more. The £950,000 has been put back.",
        "A link to Steve's research paper of 23 December 2026 (Paper 2026/05) was added near the top. The other answers "
        "were unchanged.",
    ]),
]))


# ---------------------------------------------------------------------------
# Steve Hunt's inheritance tax ideas and names: a dated record (published 21 December 2026)
# Words agreed by Steve on 21 December 2026 after a 5AI round (ChatGPT, Grok, Perplexity, Gemini,
# independent Claude). Each date is the date the original carries; the Wayback copies were saved 21 Dec 2026.
# ---------------------------------------------------------------------------
IDEAS_SLUG = "steve-hunt-inheritance-tax-ideas"
IDEAS_PATH = f"/{IDEAS_SLUG}/"
IDEAS_URL = f"{SITE}{IDEAS_PATH}"
IDEAS_PUBLISHED = "2026-12-21"
IDEAS_MODIFIED = "2026-12-29"
IDEAS_TITLE = "Steve Hunt's inheritance tax ideas and names: a dated record"
IDEAS_DESC = ("Certainty³, Twice Removed, the smart home income plan, the sharing rule and more: what each is and "
              "the date Steve Hunt ACII TEP published it.")
IDEAS_SHORT = ("Steve Hunt ACII TEP has published eight inheritance tax ideas in 2026. Four of them carry names he "
               "published: Certainty³ (5 February), Twice Removed (9 September), the smart home income plan "
               "(28 October) and the sharing rule (3 November). He also wrote about nominees' annuities (29 July) and "
               "about health and annuities (26 August). On 4 December he published a free yearly record for "
               "gifts out of surplus income, and on 22 December a comparison of single life and joint life second "
               "death whole of life assurance. Each entry below says what the idea is, when Steve Hunt ACII TEP "
               "published it, and where to read the original.")
WAYBACK = "https://web.archive.org/web/"
IPAPER_URL = ("https://inews.co.uk/inews-lifestyle/money/pensions-and-retirement/"
              "tactic-could-protect-pension-inheritance-tax-raid-risks-4731525")
IPAPER_TITLE = "The tactic that could protect your pension from inheritance tax raid, and the risks"
TWICE_REMOVED_URL = "https://www.linkedin.com/pulse/twice-removed-chartered-risk-manager-trust-estate-practitioner-iagqe/"

# One entry per idea: anchor, heading, body paragraphs (HTML), published line, original (title, url, date, kind),
# Wayback copy, related page on this site, and the defined term if Steve published the name.
IDEAS = [
    {
        "id": "certainty-cubed",
        "q": "What is Certainty³ (Certainty cubed)?",
        "body": [
            'Certainty³ (said "Certainty cubed") uses guaranteed pension income to pay the premiums on a whole of '
            'life assurance policy written in trust. The pension income can come from a final salary pension or from '
            'an annuity bought with pension money. Certainty³ uses pension income, not a purchased life annuity bought '
            'with savings. In Steve\'s words: "Guaranteed income funding guaranteed premiums to create a guaranteed '
            'outcome." Steve Hunt ACII TEP gave Certainty³ its name on 5 February 2026.',
            "On 21 December 2026 Steve Hunt ACII TEP published a research paper on Certainty³, with a worked example "
            "and the law checked at source.",
        ],
        "published": "LinkedIn, 5 February 2026.",
        "orig": (ARTICLES["certainties"][0], ARTICLES["certainties"][1] + "/", "2026-02-05", "Article"),
        "wayback": WAYBACK + "20261221094503/https://www.linkedin.com/pulse/two-certainties-life-death-taxes-after-forty-six-i-steve-hunt-5yfjf/",
        "related": ("/whole-of-life-assurance/", "Whole of life assurance on this website"),
        "term": ("Certainty³", ["Certainty cubed", "Certainty 3"],
                 "Using guaranteed pension income to pay the premiums on a whole of life assurance policy written in trust."),
    },
    {
        "id": "nominees-annuities",
        "q": "What has Steve Hunt written about nominees' annuities and inheritance tax?",
        "body": [
            "A nominees' annuity, also called a non-dependant annuity, is a pension income for life, paid after you "
            "die to someone you chose who is not your dependant, such as a son or daughter aged 23 or over. Nominees' "
            "annuities have been in UK pension law since 6 April 2015 (Finance Act 2004, Schedule 28, paragraph 27AA). "
            "On 29 July 2026 Steve Hunt ACII TEP wrote that he could find no mainstream insurer that had ever marketed "
            "a nominees' annuity, and that the April 2027 inheritance tax changes to pensions could bring nominees' "
            "annuities into use. On 9 December 2026 he published nominees' annuity rates for December 2026.",
            "On 22 December 2026 Steve Hunt ACII TEP published a research paper asking whether buying a nominees' "
            "annuity is a lifetime gift, with his reading of the law from April 2027 and the case against his reading.",
        ],
        "published": "LinkedIn, 29 July 2026. Rates: this website, 9 December 2026.",
        "orig": (ARTICLES["killed"][0], ARTICLES["killed"][1] + "/", "2026-07-29", "Article"),
        "wayback": WAYBACK + "20261221094014/https://www.linkedin.com/pulse/george-osborne-killed-annuity-market-one-sentence-he-steve-hunt-vi1gc/",
        "related": ("/what-is-a-nominees-annuity/", "What is a nominees' annuity? on this website"),
        "extra": (NAR_PATH, "Nominees' annuity rates, December 2026",
                  WAYBACK + "20261221093128/https://inheritancetaxexplained.co.uk/nominees-annuity-rates/"),
        "term": None,
    },
    {
        "id": "her-health-is-the-gatekeeper",
        "q": 'What does "her health is the gatekeeper" mean?',
        "body": [
            "On 26 August 2026, writing about a widow who inherits her husband's pension, Steve Hunt ACII TEP said: "
            '"Her health is the gatekeeper." The widow\'s health decides her choices. While she is in good health, she '
            "can still get whole of life assurance. Poorer health can mean more income for life from an annuity bought "
            "with the pension money. From April 2027, pension money left unused counts in her estate for inheritance "
            "tax, and an annuity turns the pension money into income. In Steve's example, the annuity income pays the "
            "whole of life premiums, and any income left over can be given away as gifts out of surplus income.",
        ],
        "published": "LinkedIn, 26 August 2026.",
        "orig": (ARTICLES["husband"][0], ARTICLES["husband"][1] + "/", "2026-08-26", "Article"),
        "wayback": WAYBACK + "20261221095639/https://www.linkedin.com/pulse/your-husband-left-you-500000-pension-could-cost-tax-steve-hunt-mjiae/?trk=public_profile_article_view",
        "related": ("/pensions-and-inheritance-tax-from-april-2027/", "Pensions and inheritance tax from April 2027 on this website"),
        "term": None,
    },
    {
        "id": "twice-removed",
        "q": "What is Twice Removed?",
        "body": [
            "Twice Removed is an inheritance tax idea built around the family home. Twice Removed takes money out of an "
            "estate twice. First, a share of the home goes into a trust, and once the person who gave it has lived "
            "seven years, that share is out of their estate for inheritance tax. Second, the rent paid to the trust "
            "takes more money out of the estate every year, as a payment rather than a gift. In Steve's example, Mr "
            "and Mrs Miggins each put a share of their home into their own trust, set up in their lifetime (an "
            "interest in possession trust). They keep living in the home and pay the trusts a full market rent for "
            "the shares the trusts own. A purchased life annuity can help pay the rent. In Steve's words, rent paid at "
            'full market value "is a commercial transaction and not a gift". Steve Hunt ACII TEP published the name '
            "Twice Removed on 9 September 2026.",
            "On 29 December 2026 Steve Hunt ACII TEP published a worked example of Twice Removed. In the example Mrs "
            "Miggins, who is made up, puts a £300,000 share of the couple's £1 million home into an interest in "
            "possession trust for her grandchildren, and pays the trust a full market rent. On today's values and "
            "allowances, the inheritance tax bill in the example falls from £580,000 to nil after seven years, when the "
            "share of the home in trust is used together with a nominees' annuity.",
        ],
        "published": "LinkedIn, 9 September 2026. Worked example: LinkedIn and this website, 29 December 2026.",
        "orig": ("Twice Removed", TWICE_REMOVED_URL, "2026-09-09", "Article"),
        "wayback": WAYBACK + "20261221093900/" + TWICE_REMOVED_URL,
        "related": None,
        "extras": [
            ("/putting-your-house-in-trust/",
             "The worked example on this website: Putting your house in trust in the UK: a good idea, yes or no?",
             WAYBACK + "20261229210603/https://inheritancetaxexplained.co.uk/putting-your-house-in-trust/"),
            ("https://www.linkedin.com/pulse/putting-your-house-trust-uk-good-idea-yes-steve-hunt-acii-tep-kfaxe/",
             "Steve's LinkedIn article with the worked example",
             WAYBACK + "20261229205702/https://www.linkedin.com/pulse/putting-your-house-trust-uk-good-idea-yes-steve-hunt-acii-tep-kfaxe/"),
        ],
        "term": ("Twice Removed", [],
                 "An inheritance tax idea built around the family home that takes money out of an estate twice: a "
                 "share of the home into a lifetime trust, then a full market rent paid to the trust."),
    },
    {
        "id": "smart-home-income-plan",
        "q": "What is a smart home income plan?",
        "body": [
            "A smart home income plan, or smart HIP, is a home income plan with a dial. A lifetime mortgage buys a "
            "purchased life annuity. Each year the mortgage interest is either paid or left to roll up (added to the "
            "loan), to hold the estate just under £2 million. Above £2 million, the residence nil rate band is taken "
            "away at £1 for every £2 (Inheritance Tax Act 1984, section 8D). From April 2027, unused pension money "
            "counts towards the £2 million. A smart HIP uses a lifetime mortgage and a purchased life annuity, both on "
            "sale today, and is a way of using the two together. Steve Hunt ACII TEP gave the smart HIP its name on "
            "28 October 2026.",
        ],
        "published": "LinkedIn, 28 October 2026 (where he also called it HIP 3.0). Full name on this website: 29 October 2026.",
        "orig": (ARTICLES["mansion"][0], ARTICLES["mansion"][1], "2026-10-28", "Article"),
        "wayback": WAYBACK + "20261221095604/https://www.linkedin.com/pulse/government-launch-its-own-equity-release-scheme-tax-hunt-acii-tep-ywf9e/?trk=public_profile_article_view",
        "related": ("/smart-home-income-plan/", "What is a smart home income plan? on this website"),
        "term": ("Smart home income plan", ["Smart HIP", "HIP 3.0"],
                 "A home income plan with a dial: a lifetime mortgage buys a purchased life annuity, and each year the "
                 "interest is paid or rolled up to hold the estate just under £2 million."),
    },
    {
        "id": "sharing-rule",
        "q": "What is the sharing rule for pensions and inheritance tax?",
        "body": [
            "The sharing rule is how the inheritance tax bill is shared across everything in an estate, in proportion "
            "to value (Inheritance Tax Act 1984, section 265). From 6 April 2027, most unused pensions count as part "
            "of the estate (Finance Act 2026). In Steve's example, the pension is one fifth of the estate, so one fifth "
            "of the inheritance tax bill falls on the pension. A separate rule, section 226B, lets the pension scheme "
            "pay the pension's share straight to HMRC, but the scheme cannot pay more than that share. In the same "
            "made-up example, using 2026/27 rates and allowances, a £500,000 pension costs one family £516,000 in tax: "
            "£300,000 of extra inheritance tax and £216,000 of income tax. Steve Hunt ACII TEP gave the sharing rule "
            "its name on 3 November 2026.",
        ],
        "published": "this website, 3 November 2026.",
        "orig": ("How much of my pension will be taxed when I die? A 103% UK example",
                 f"{SITE}/how-much-of-my-pension-will-be-taxed-when-i-die/", "2026-11-03", "WebPage"),
        "wayback": WAYBACK + "20261221092731/https://inheritancetaxexplained.co.uk/how-much-of-my-pension-will-be-taxed-when-i-die/",
        "related": None,
        "term": ("The sharing rule", ["Sharing rule"],
                 "How the inheritance tax bill is shared across everything in an estate in proportion to value "
                 "(Inheritance Tax Act 1984, section 265), including a pension from 6 April 2027."),
    },
    {
        "id": "gifts-out-of-surplus-income-yearly-record",
        "q": "What is the gifts out of surplus income yearly record?",
        "body": [
            "The gifts out of surplus income yearly record is a free form Steve Hunt ACII TEP published on 4 December "
            "2026 for people who make regular gifts out of their surplus income (Inheritance Tax Act 1984, section "
            "21). The yearly record uses the same headings, in the same order, as page 8 of HMRC form IHT403 "
            "(version 06/26), so executors can copy the figures straight across. The yearly record comes with a gift "
            "log and a one-page letter of intent, in Excel and PDF.",
        ],
        "published": "this website, 4 December 2026.",
        "orig": (NEOI_TITLE, NEOI_URL, "2026-12-04", "DigitalDocument"),
        "wayback": WAYBACK + "20261221093106/https://inheritancetaxexplained.co.uk/gifts-out-of-surplus-income/yearly-record/",
        "related": None,
        "term": None,
    },
    {
        "id": "single-life-or-joint-life-second-death",
        "q": "What did Steve Hunt's comparison of single life and joint life second death find?",
        "body": [
            "On 22 December 2026 Steve Hunt ACII TEP published a comparison of single life and joint life second death "
            "whole of life assurance for inheritance tax. He used real quotes for a made-up couple, a man of 70 and his "
            "wife of 68, with £2 million of cover, and Office for National Statistics death rates. Joint life second "
            "death cost less in total about 6 times in 10. On average the two cost almost the same, about £940,000 for "
            "joint life and £960,000 for single life, and single life paid out about seven years sooner.",
        ],
        "published": "this website, 22 December 2026, with an article on LinkedIn the same day.",
        "orig": (SVJ_TITLE, SVJ_URL, SVJ_PUBLISHED, "Article"),  # the full comparison is on the website page
        "wayback": WAYBACK + "20261222150608/https://inheritancetaxexplained.co.uk/single-life-or-joint-life-second-death/",
        "saved": "22 December 2026",
        "extra": (ARTICLES["svj"][1], "Steve's LinkedIn article on the same question",
                  WAYBACK + "20261222150827/https://www.linkedin.com/pulse/single-life-joint-second-death-whole-wol-assurance-hunt-acii-tep-ailte/"),
        "related": None,
        "term": None,
    },
]


def ideas_entry_html(n, idea):
    parts = [f'<h2 id="{idea["id"]}">{n}. {esc(idea["q"])}</h2>']
    parts += [f"<p>{esc(p)}</p>" for p in idea["body"]]
    title, url, _, _ = idea["orig"]
    links = [f'<a href="{esc(url)}"' + ('' if url.startswith(SITE) else ' target="_blank" rel="noopener"')
             + f'>Read the original: {esc(title)}</a>',
             f'<a href="{esc(idea["wayback"])}" target="_blank" rel="noopener">Wayback Machine copy, saved {idea.get("saved", "21 December 2026")}</a>']
    if idea.get("extra"):
        epath, etitle, ewb = idea["extra"]
        etarget = "" if epath.startswith("/") else ' target="_blank" rel="noopener"'
        links.append(f'<a href="{epath}"{etarget}>{esc(etitle)}</a> (<a href="{esc(ewb)}" target="_blank" rel="noopener">Wayback copy</a>)')
    for epath, etitle, ewb in idea.get("extras", []):
        etarget = "" if epath.startswith("/") else ' target="_blank" rel="noopener"'
        links.append(f'<a href="{epath}"{etarget}>{esc(etitle)}</a> (<a href="{esc(ewb)}" target="_blank" rel="noopener">Wayback copy, saved 29 December 2026</a>)')
    if idea.get("related"):
        rpath, rtitle = idea["related"]
        links.append(f'<a href="{rpath}">{esc(rtitle)}</a>')
    if idea["id"] == "certainty-cubed":
        links.append(f'<a href="{PAPER_URL}" target="_blank" rel="noopener">Read the research paper: {esc(PAPER_TITLE)}</a> '
                     f'(Paper 2026/01, Zenodo, DOI {PAPER_DOI})')
    if idea["id"] == "nominees-annuities":
        links.append(f'<a href="{PAPER2_URL}" target="_blank" rel="noopener">Read the research paper: {esc(PAPER2_TITLE)}</a> '
                     f'(Paper 2026/02, Zenodo, DOI {PAPER2_DOI})')
    if idea["id"] == "sharing-rule":
        links.append(f'<a href="{PAPER3_URL}" target="_blank" rel="noopener">Read the research paper: {esc(PAPER3_TITLE)}</a> '
                     f'(Paper 2026/03, Zenodo, 22 December 2026, DOI {PAPER3_DOI})')
    if idea["id"] == "single-life-or-joint-life-second-death":
        links.append(f'<a href="{PAPER4_URL}" target="_blank" rel="noopener">Read the research paper: {esc(PAPER4_TITLE)}</a> '
                     f'(Paper 2026/04, Zenodo, 22 December 2026, DOI {PAPER4_DOI})')
    if idea["id"] == "smart-home-income-plan":
        links.append(f'<a href="{PAPER5_URL}" target="_blank" rel="noopener">Read the research paper: {esc(PAPER5_TITLE)}</a> '
                     f'(Paper 2026/05, Zenodo, 23 December 2026, DOI {PAPER5_DOI})')
    parts.append(f'<p><strong>Published:</strong> {esc(idea["published"])}</p>')
    parts.append("<ul>" + "".join(f"<li>{l}</li>" for l in links) + "</ul>")
    return "\n".join(parts)


def ideas_ld():
    url = IDEAS_URL
    person_id = {"@id": f"{SITE}/#steve-hunt"}
    terms = []
    items = []
    for n, idea in enumerate(IDEAS, 1):
        title, ourl, odate, okind = idea["orig"]
        item = {"@type": okind, "headline": title, "name": title, "url": ourl, "datePublished": odate,
                "author": person_id, "archivedAt": idea["wayback"], "inLanguage": "en-GB"}
        if okind == "DigitalDocument":
            item["isAccessibleForFree"] = True
            item["encodingFormat"] = ["application/pdf",
                                      "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"]
        if idea["term"]:
            tname, alts, tdesc = idea["term"]
            term = {"@type": "DefinedTerm", "@id": f"{url}#{idea['id']}", "name": tname, "description": tdesc,
                    "url": f"{url}#{idea['id']}", "inDefinedTermSet": {"@id": f"{url}#names"},
                    "subjectOf": {"@type": okind if okind != "DigitalDocument" else "CreativeWork", "url": ourl,
                                  "datePublished": odate, "author": person_id}}
            if alts:
                term["alternateName"] = alts
            if idea["id"] == "certainty-cubed":
                term["subjectOf"] = [term["subjectOf"], {
                    "@type": "ScholarlyArticle", "@id": PAPER_URL, "headline": PAPER_TITLE, "url": PAPER_URL,
                    "datePublished": "2026-12-21", "author": person_id, "inLanguage": "en-GB",
                    "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": PAPER_DOI, "url": PAPER_URL},
                    "publisher": {"@type": "Organization", "name": "Zenodo"},
                    "license": "https://creativecommons.org/licenses/by-nc-nd/4.0/"}]
            if idea["id"] == "sharing-rule":
                term["subjectOf"] = [term["subjectOf"], {"@id": PAPER3_URL}]
            if idea["id"] == "smart-home-income-plan":
                term["subjectOf"] = [term["subjectOf"], {"@id": PAPER5_URL}]
            if idea["id"] == "twice-removed":
                term["subjectOf"] = [term["subjectOf"], {
                    "@type": "Article", "headline": HST_TITLE, "url": HST_URL, "datePublished": HST_PUBLISHED,
                    "author": person_id, "inLanguage": "en-GB", "archivedAt": idea["extras"][0][2]}]
            terms.append(term)
            item["about"] = {"@id": f"{url}#{idea['id']}"}
        items.append({"@type": "ListItem", "position": n, "name": idea["q"], "url": f"{url}#{idea['id']}", "item": item})
    person = add_orcid(person_ld())
    person["subjectOf"] = [
        {"@type": "NewsArticle", "headline": IPAPER_TITLE, "url": IPAPER_URL, "datePublished": "2026-08-27",
         "publisher": {"@type": "Organization", "name": "i"}},
        {"@type": "Article", "headline": PP_MENTION_TITLE, "url": PP_MENTION_URL, "datePublished": "2026-12-10",
         "author": {"@type": "Person", "name": "Neil Jones", "jobTitle": "Senior Technical Engagement Manager, Standard Life"},
         "publisher": {"@type": "Organization", "name": "Professional Paraplanner"}},
    ]
    page = {
        "@type": "CollectionPage",
        "@id": url,
        "url": url,
        "name": IDEAS_TITLE,
        "headline": IDEAS_TITLE,
        "description": IDEAS_DESC,
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": person_id,
        "about": person_id,
        "datePublished": IDEAS_PUBLISHED,
        "dateModified": london_datetime(date.fromisoformat(IDEAS_MODIFIED)),
        "publishingPrinciples": CORRECTIONS_URL,
        "mainEntity": {"@id": f"{url}#ideas"},
    }
    item_list = {"@type": "ItemList", "@id": f"{url}#ideas", "name": "Inheritance tax ideas published by Steve Hunt ACII TEP",
                 "numberOfItems": len(items), "itemListElement": items}
    term_set = {"@type": "DefinedTermSet", "@id": f"{url}#names", "name": "Names published by Steve Hunt ACII TEP",
                "creator": person_id, "hasDefinedTerm": terms}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "About Steve Hunt", "item": ABOUT_URL},
        {"@type": "ListItem", "position": 3, "name": IDEAS_TITLE, "item": url}]}
    return {"@context": "https://schema.org", "@graph": [website_ld(), person, page, item_list, term_set, PAPER2_LD, PAPER3_LD, PAPER4_LD, PAPER5_LD, crumbs]}


def ideas_page():
    url = IDEAS_URL
    contents = "".join(f'<li><a href="#{i["id"]}">{esc(i["q"])}</a></li>' for i in IDEAS)
    entries = "\n\n".join(ideas_entry_html(n, i) for n, i in enumerate(IDEAS, 1))
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(IDEAS_TITLE)}</title>
<meta name="description" content="{esc(IDEAS_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(IDEAS_TITLE)}">
<meta property="og:description" content="{esc(IDEAS_DESC)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_GB">
<meta property="article:published_time" content="{london_datetime(date.fromisoformat(IDEAS_PUBLISHED))}">
<meta property="article:modified_time" content="{london_datetime(date.fromisoformat(IDEAS_MODIFIED))}">
<style>{CSS}</style>
{ld_script(ideas_ld())}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">A dated record</p>
<h1>{esc(IDEAS_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a> &middot; Published {nice_date(date.fromisoformat(IDEAS_PUBLISHED))} &middot; Last updated {nice_date(date.fromisoformat(IDEAS_MODIFIED))}</p>

<h2 id="short-answer">The short answer</h2>
<p>{esc(IDEAS_SHORT)}</p>
<p>Steve Hunt (Stephen Hunt) ACII TEP is a Chartered Insurance Risk Manager and Trust and Estate Practitioner, in the industry since 1980. His ORCID iD, a permanent author number that links his published work to him, is <a href="{ORCID_URL}" rel="me">{ORCID_ID}</a>. <a href="{ABOUT_PATH}">More about Steve</a>.</p>

<nav aria-label="On this page"><p><strong>On this page</strong></p><ol>{contents}</ol></nav>

{entries}

<h2 id="press">Who else has written about Steve Hunt's work?</h2>
<ul>
<li>The i Paper named and quoted Steve Hunt ACII TEP in <a href="{IPAPER_URL}" target="_blank" rel="noopener">"{esc(IPAPER_TITLE)}"</a> (27 August 2026).</li>
<li>In Professional Paraplanner, Standard Life's Neil Jones wrote that Standard Life is "aware of Stephen Hunt's media content on the subject" (<a href="{PP_MENTION_URL}" target="_blank" rel="noopener">{esc(PP_MENTION_TITLE)}</a>, 10 December 2026).</li>
</ul>

<h2 id="dates">How are these dates kept?</h2>
<ul>
<li>Each original article and page shows the date LinkedIn or this website gave it.</li>
<li>The Internet Archive's Wayback Machine has saved a copy of each one, on the date shown beside the link. The archive stamps its own date and time on each copy, and Steve cannot change that date. Each copy shows the piece as it stood on the day it was saved, with its published date.</li>
<li>Each new piece is saved in the Wayback Machine on the day it goes live.</li>
<li>The dates show when Steve Hunt published each piece. Other people may have had similar thoughts.</li>
<li>UK law does not let anyone own an idea. Copyright protects the words of Steve's articles. A short name on its own is not protected by copyright.</li>
</ul>

<h2 id="authors-statement">Author's statement</h2>
<p>Stephen (Steve) Hunt ACII TEP asserts his right to be identified as the author of the works listed on this page, under sections 77 and 78 of the Copyright, Designs and Patents Act 1988.</p>

<p class="disclaimer">Everything on this site is education only. It is not advice, not a personal recommendation, and not an invitation to do business. Tax rules change, and nothing here takes account of your circumstances.</p>
</article>
</main>
{footer_html()}
</body>
</html>
"""



# ---------------------------------------------------------------------------
# Education page: What is a purchased life annuity, how is it taxed, and can it reduce inheritance tax?
# Published on this site on 28 December 2026, on Steve's yes. The words are data/pla_article.md: the words Steve read
# and approved, with links added to the law, the case and HMRC's guidance (each read at source on 28 December 2026).
# The dated example is the same illustration used on the
# equity release page. On 31 December 2026 two sections were added (the married couple's example and the Million Act), from Steve's LinkedIn
# article of that day, with its cover picture. Every question heading on the page is also a question in the page's FAQ data, with the words
# under the heading as its answer, so the visible answers and their data copies always change together.
# ---------------------------------------------------------------------------

PLA_SLUG = "purchased-life-annuity"
PLA_PATH = f"/{PLA_SLUG}/"
PLA_URL = f"{SITE}{PLA_PATH}"
PLA_PUBLISHED = "2026-12-28"
PLA_MODIFIED = "2026-12-31"
PLA_COVER = "/images/purchased-life-annuity.jpg"
PLA_COVER_ALT = ("Mr and Mrs Miggins, a made-up couple in their eighties, laugh together over two holiday brochures beside a "
                 "warm fire on a snowy evening, to stand for the income for life that a purchased life annuity pays.")
PLA_CAPTION = "Mr and Mrs Miggins (made up): an income for life, and where to spend it. Picture made with AI."
ARTICLES["pla"] = (
    "What is a purchased life annuity (PLA), and can it cut your UK inheritance tax bill?",
    "https://www.linkedin.com/pulse/what-purchased-life-annuity-pla-can-cut-your-uk-tax-hunt-acii-tep-7qore/",
)
PLA_READ = "28 December 2026"
PLA_TITLE = "What is a purchased life annuity, how is it taxed, and can it reduce inheritance tax?"
PLA_SHORT_TITLE = "Purchased life annuity: tax and inheritance tax"
PLA_SEO_TITLE = "Purchased life annuity: tax and inheritance tax (UK)"
PLA_DESC = ("What a purchased life annuity is, how each payment is taxed in the UK, and why the price leaves your "
            "estate for inheritance tax at once. With a dated example.")
PLA_CSS = "ul.notes li{color:var(--muted);font-size:.95rem;margin:.45em 0;overflow-wrap:anywhere}\n"
PLA_END = "Tax rules can change, and how they apply depends on your own circumstances."


# Video 13, published on YouTube on 31 December 2026, sits on the purchased life annuity page, with its chapters and full
# transcript. data/v13_transcript.tsv holds the words of the timed captions published on YouTube.
PLA_VIDEO = {
    "slug": PLA_SLUG,
    "id": "xm6_QvrLXoE",
    "number": 13,
    "title": "Purchased life annuity UK: can it cut your inheritance tax?",
    "meta_description": ("Can a purchased life annuity cut your UK inheritance tax bill? Yes: the price is normally outside "
                         "inheritance tax from the day you buy. The catch: you cannot take the money back, so there is normally "
                         "less to leave to the family. With a worked example of a married couple with £2.5 million."),
    "published_iso": "2026-12-31T12:46:00+00:00",  # time the video went Public on YouTube (about 12:46)
    "duration_iso": "PT18M41S",
    "seconds": 1121,
    "duration_text": "19 min",
    "watch_published": "2026-12-31",
    "keywords": ["purchased life annuity", "PLA", "purchased life annuity tax", "inheritance tax", "IHT", "annuity",
                 "income for life", "seven-year rule", "gifts out of surplus income", "pensions and inheritance tax 2027"],
    "chapters": [
        (0, 'Purchased life annuities and inheritance tax: the question'),
        (86, 'The short answer'),
        (133, 'Where did annuities come from?'),
        (211, 'What is the difference between a purchased life annuity and a pension annuity?'),
        (244, 'How is a purchased life annuity taxed?'),
        (317, 'Is buying a purchased life annuity a gift for inheritance tax?'),
        (358, 'What happens to a purchased life annuity when you die?'),
        (408, 'How much inheritance tax could a purchased life annuity save a married couple?'),
        (638, 'Why turn savings into an income for life?'),
        (665, 'What is the catch with a purchased life annuity?'),
        (732, 'Why not just spend the savings instead?'),
        (817, 'What if the insurance company fails?'),
        (834, 'Can I give away the income free of inheritance tax?'),
        (898, "Can life cover put the children's money back?"),
        (967, 'Who is a purchased life annuity not for?'),
        (1025, 'Roy Jenkins, and the next question: how can I reduce my inheritance tax bill from April 2027?'),
    ],
    "notes": [
        {"phrase": "where he said it was a voluntary levy",
         "kind": "Source note",
         "date": date(2026, 12, 31),
         "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325. His words: \"If people die old, "
                 "it is, broadly speaking, a voluntary levy paid by those who distrust their heirs more than they "
                 "dislike the Inland Revenue.\"",
         "sources": ["hansard1986", "fa1986s100"]},
    ],
    "transcript_file": "v13_transcript.tsv",
}
PLA_VIDEO_THUMB = f"/images/{PLA_SLUG}-video.jpg"


def pla_video_ld():
    ld = video_object_ld(PLA_VIDEO)
    ld["thumbnailUrl"] = [f"{SITE}{PLA_VIDEO_THUMB}", f"https://i.ytimg.com/vi/{PLA_VIDEO['id']}/maxresdefault.jpg"]
    return ld


def pla_parse():
    """Read data/pla_article.md and return blocks: (kind, payload)."""
    raw = open(os.path.join(HERE, "data", "pla_article.md"), encoding="utf-8").read()
    parts = [b.strip("\n") for b in raw.split("\n\n") if b.strip()]
    assert parts[0] == "# " + PLA_TITLE, parts[0]
    blocks = []
    for b in parts[1:]:
        lines = b.split("\n")
        if b.startswith("By Steve Hunt"):
            continue
        if b.startswith("**The short answer.**"):
            blocks.append(("short", b[len("**The short answer.**"):].strip()))
        elif b.startswith("## "):
            blocks.append(("h2", b[3:].strip()))
        elif all(l.startswith("- ") for l in lines):
            blocks.append(("ul", [l[2:] for l in lines]))
        else:
            assert len(lines) == 1, b
            blocks.append(("p", b))
    return blocks


def pla_short_answer():
    return [t for k, t in pla_parse() if k == "short"][0]


def pla_faq(blocks):
    """The headline question with the short answer, then one question for each question heading on the page."""
    faq = [(PLA_TITLE, cmci_plain(pla_short_answer()))]
    q, ans = None, []
    for k, t in blocks + [("h2", "")]:
        if k == "h2":
            if q and ans:
                faq.append((q, " ".join(ans)))
            ans = []
            q = t[:t.rindex("?") + 1] if "?" in t else None
        elif q and k in ("p", "ul"):
            for x in (t if isinstance(t, list) else [t]):
                if not x.startswith(PLA_END):
                    ans.append(cmci_plain(x))
    assert len(faq) == 17, len(faq)
    return faq


def pla_related_html():
    vt = {v["slug"]: v["title"] for v in VIDEOS}
    gt = {g["slug"]: g["title"] for g in GUIDES}
    more = [f'<a href="/equity-release-and-inheritance-tax/">{esc(vt["equity-release-and-inheritance-tax"])}</a>',
            f'<a href="/equity-release-and-inheritance-tax/guide/">{esc(gt["equity-release-and-inheritance-tax/guide"])}</a>',
            f'<a href="/smart-home-income-plan/">{esc(vt["smart-home-income-plan"])}</a>',
            f'<a href="{NEOIA_PATH}">{esc(NEOIA_TITLE)}</a>',
            f'<a href="/whole-of-life-assurance/guide/">{esc(gt["whole-of-life-assurance/guide"])}</a>',
            f'<a href="/what-is-a-nominees-annuity/">{esc(V7_TITLE)}</a>']
    return ('<div class="related"><p><strong>More on this site:</strong> ' + " &middot; ".join(more) + '</p></div>')


def pla_ld(faq, short):
    url = PLA_URL
    cites, notes = [], False
    for k, t in pla_parse():
        if k == "h2":
            notes = (t == "Technical notes")
        elif notes and k == "ul":
            for x in t:
                for m in _CMCI_LINK.finditer(x):
                    if m.group(2).startswith("http") and m.group(2) not in [c["url"] for c in cites]:
                        cites.append({"@type": "CreativeWork", "name": m.group(1), "url": m.group(2)})
    page = {
        "@type": ["WebPage", "Article"],
        "@id": url, "url": url, "name": PLA_TITLE, "headline": PLA_TITLE,
        "description": PLA_DESC, "abstract": cmci_plain(short),
        "image": {"@type": "ImageObject", "url": f"{SITE}{PLA_COVER}", "width": 1600, "height": 900,
                  "caption": PLA_CAPTION, "description": PLA_COVER_ALT},
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"}, "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": PLA_PUBLISHED, "dateModified": PLA_MODIFIED, "lastReviewed": PLA_PUBLISHED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"}, "publishingPrinciples": CORRECTIONS_URL,
        "video": {"@id": f"{url}#video"},
        "mainEntity": {"@id": f"{url}#faq"}, "isAccessibleForFree": True,
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Purchased life annuity", "Inheritance tax", "Income tax on annuities", "Savings income",
                   "Immediate needs annuity", "Normal expenditure out of income", "Associated operations")],
        "keywords": "purchased life annuity, PLA, purchased life annuity tax, capital element, savings income, "
                    "inheritance tax, IHT, seven-year rule, guarantee period, capital protection, value protection, "
                    "normal expenditure out of income, section 21(3), section 263, Statement of Practice E4, "
                    "immediate needs annuity, care fees annuity, 6 April 2027",
        "citation": cites,
        "relatedLink": [ARTICLES["pla"][1], f"{SITE}/equity-release-and-inheritance-tax/", f"{SITE}/smart-home-income-plan/", NEOIA_URL,
                        f"{SITE}/whole-of-life-assurance/guide/", f"{SITE}/what-is-a-nominees-annuity/"],
    }
    faqld = {"@type": "FAQPage", "@id": f"{url}#faq",
             "mainEntity": [{"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, pla_video_ld(), faqld]}


def pla_home_html():
    return f'<p><a href="{PLA_PATH}">{esc(PLA_TITLE)}</a> {esc(PLA_DESC)}</p>\n'


def pla_page():
    blocks = pla_parse()
    short = pla_short_answer()
    faq = pla_faq(blocks)
    assert len(PLA_SEO_TITLE) <= 60 and len(PLA_DESC) <= 160, (len(PLA_SEO_TITLE), len(PLA_DESC))
    published = nice_date(date.fromisoformat(PLA_PUBLISHED))
    out, toc = [], []
    notes = False
    for k, t in blocks:
        if k == "short":
            out.append(hst_video_top(PLA_VIDEO))
            out.append(f'<section class="answer" id="short-answer"><h2>The short answer</h2><p>{_cmci_inline(t)}</p></section>')
            if INCLUDE_RT:
                out.append(rt_latest_html("pla"))
            out.append(f'<figure class="cover"><img src="{PLA_COVER}" alt="{esc(PLA_COVER_ALT)}" width="1600" height="900" decoding="async">'
                       f'<figcaption>{esc(PLA_CAPTION)}</figcaption></figure>')
            out.append('@@TOC@@')
        elif k == "h2":
            hid = slugify(t)
            notes = (t == "Technical notes")
            if notes:
                toc.append('<li><a href="#transcript">Video: chapters and full transcript</a></li>')
                out.append(hst_transcript_section(PLA_VIDEO))
            toc.append(f'<li><a href="#{hid}">{esc(t)}</a></li>')
            out.append(f'<h2 id="{hid}">{esc(t)}</h2>')
        elif k == "ul":
            cls = ' class="notes"' if notes else ""
            out.append(f"<ul{cls}>" + "".join(f"<li>{_cmci_inline(x)}</li>" for x in t) + "</ul>")
        elif notes:
            out.append(f'<p class="note"><strong>{esc(t)}</strong></p>')
        else:
            out.append(f"<p>{_cmci_inline(t)}</p>")
    toc_block = ('<nav class="toc" aria-label="On this page">\n<p>On this page</p>\n<ol>\n' + "\n".join(toc)
                 + '\n</ol>\n</nav>')
    body = "\n".join(toc_block if x == "@@TOC@@" else x for x in out)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(PLA_SEO_TITLE)}</title>
<meta name="description" content="{esc(PLA_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{PLA_URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(PLA_TITLE)}">
<meta property="og:description" content="{esc(PLA_DESC)}">
<meta property="og:url" content="{PLA_URL}">
<meta property="og:locale" content="en_GB">
<meta property="article:published_time" content="{PLA_PUBLISHED}">
<meta property="article:modified_time" content="{PLA_MODIFIED}">
<meta property="og:image" content="{SITE}{PLA_COVER}">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="900">
<meta property="og:image:alt" content="{esc(PLA_COVER_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{PLA_COVER}">
<meta name="twitter:image:alt" content="{esc(PLA_COVER_ALT)}">
<style>{CSS}{NEOI_CSS}{PLA_CSS}</style>
{ld_script(pla_ld(faq, short))}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Purchased life annuity &middot; Explained</p>
<h1>{esc(PLA_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a>, Chartered Insurance Risk Manager and Trust and Estate Practitioner, in the industry since 1980 &middot; Published {published} &middot; Last updated {nice_date(date.fromisoformat(PLA_MODIFIED))} &middot; The law on this page was read at source on {PLA_READ} &middot; Video {PLA_VIDEO['duration_text']} and <a href="#transcript">full transcript</a></p>
{body}
<p class="note">Steve's LinkedIn article on the same subject: <a href="{ARTICLES['pla'][1]}" target="_blank" rel="noopener">{esc(ARTICLES['pla'][0])}</a></p>
{pla_related_html()}
</article>
{author_box()}
<p class="disclaimer">Education only. Not advice, not a personal recommendation, and not an invitation to do business. This page describes the law and HMRC's published position as at {PLA_READ}, which can change. Mr and Mrs Miggins are made-up examples. The numbers for Mrs Miggins on her own come from an insurance company's illustration dated 12 October 2026, and the numbers for the couple use the UK Purchased Life Annuity Rates Monitor of 28 December 2026. The rates have expired or can change at any time.</p>
</main>
{footer_html()}
</body>
</html>
"""


for _v in VIDEOS:
    if _v["slug"] in ("equity-release-and-inheritance-tax", "smart-home-income-plan"):
        _v["related"] = _v["related"] + [("Purchased life annuities explained", PLA_SLUG, PLA_TITLE)]
CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(PLA_PUBLISHED)),
                           "A new page was published. No answers changed.", [
    (PLA_SLUG, [
        "Published: What is a purchased life annuity, how is it taxed, and can it reduce inheritance tax? The page sets "
        "out the income tax rules, the change due on 6 April 2027, the inheritance tax position on purchase and on death, "
        "the rules for gifts out of surplus income and for life assurance on the same life, a dated example and technical "
        "notes.",
    ]),
    ("equity-release-and-inheritance-tax", [
        "A link to the new purchased life annuity page was added under the related links. No answers changed.",
    ]),
    ("smart-home-income-plan", [
        "A link to the new purchased life annuity page was added under the related links. No answers changed.",
    ]),
]))


CORRECTIONS_LOG.insert(0, ("28 December 2026",
                           "Update: the nominees' annuity rates page now has one full answer for each row of its "
                           "table, and five other nominees' annuity pages now point to the latest monthly figures. "
                           "No figure changed.", [
    (NAR_SLUG, [
        "A new section, 'What does a nominees' annuity pay at each age?', writes out each row of the 9 December 2026 "
        "table as a full answer. The figures are the same figures as the table. The structured data lists the same "
        "questions.",
    ]),
    ("nominees-annuity/guide", ["A 'Latest nominees' annuity rates' box was added under the short answer. The box gives the 9 December 2026 figures for a father of 65 and a father of 70, each with a daughter of 40, and links to the UK Nominees' Annuity Rates Monitor. No answers changed."]),
    ("nominees-annuity", ["A 'Latest nominees' annuity rates' box was added under the short answer. The box gives the 9 December 2026 figures for a father of 65 and a father of 70, each with a daughter of 40, and links to the UK Nominees' Annuity Rates Monitor. No answers changed."]),
    ("what-is-a-nominees-annuity", ["A 'Latest nominees' annuity rates' box was added under the short answer. The box gives the 9 December 2026 figures for a father of 65 and a father of 70, each with a daughter of 40, and links to the UK Nominees' Annuity Rates Monitor. No answers changed."]),
    ("can-my-children-inherit-my-annuity", ["A 'Latest nominees' annuity rates' box was added under the short answer. The box gives the 9 December 2026 figures for a father of 65 and a father of 70, each with a daughter of 40, and links to the UK Nominees' Annuity Rates Monitor. No answers changed."]),
    ("nominees-annuity/quotations", [
        "The 'Today's rates' section now links to the UK Nominees' Annuity Rates Monitor and gives its 9 December "
        "2026 figure for a father of 75 and a daughter of 45. The August 2026 quotations were not changed.",
    ]),
]))
TODAY = max(TODAY, date.fromisoformat(PLA_PUBLISHED))


# ---------------------------------------------------------------------------
# The UK Rates Monitor, December 2026: an index page and three new rate tables (pension annuity, purchased life
# annuity, whole of life assurance). Quotes run by hand on 28 December 2026 with made-up clients: the two annuity
# tables on AMS (Raven Wealth login), the whole of life table on iPipeline SolutionBuilder (Tuto Money login).
# Every figure was read on screen (for the purchased life annuity, on each insurer's own illustration) and typed
# into a working file as each quote came back, then checked row by row.
# The insurers are named on these three pages on Steve's instruction of 28 December 2026.
# The layout follows the two five AI rounds of 28 December 2026: a full sentence for every row, separate tables for
# one person and for a couple, the insurer beside each figure, "No quote" never blank, the basis and the date in
# every caption, a method list, CSV and JSON downloads.
# The nominees' annuity rates page is not changed by this section.
# ---------------------------------------------------------------------------
from decimal import Decimal, ROUND_HALF_UP

RT_DRAFT = False  # published 28 December 2026 on Steve's yes (21:08)
INCLUDE_RT = INCLUDE_DRAFTS or os.environ.get("INCLUDE_RT") == "1" or not RT_DRAFT
RT_DATE = "2026-12-28"            # the day the quotes were run
RT_NICE = "28 December 2026"
RT_MONTH = "December 2026"
RT_YM = "2026-12"
RT_PUBLISHED = os.environ.get("RT_PUBLISHED", "2026-12-28")  # set to the real go-live date when published
RT_NEXT = NAR_NEXT                # second Wednesday of each month, the same day as the nominees' annuity table
# Wording clarifications from the five AI check of the live pages (28 December 2026).
# Live on 29 December 2026 on Steve's yes (06:46). RT_CLARIFY=0 rebuilds the pages as they were on 28 December.
RT_CLARIFY = os.environ.get("RT_CLARIFY", "1") == "1"
RT_CLARIFY_DATE = os.environ.get("RT_CLARIFY_DATE", "2026-12-29")
RT_ROUND_NOTE = (" Each figure is worked out from the pence, so a sum done with the rounded figures can be £1 out."
                 if RT_CLARIFY else "")
RT_TERMS_NOTE = (" The terms of each annuity count as well as the price and the age, so two insurers' illustrations "
                 "can show slightly different capital parts for the same age." if RT_CLARIFY else "")
RT_HUB_SLUG = "rates"
PAR_SLUG = "pension-annuity-rates"
PLR_SLUG = "purchased-life-annuity-rates"
WLR_SLUG = "whole-of-life-assurance-rates"
RT_HUB_NAME = "UK Rates Monitor"
PAR_NAME = "UK Pension Annuity Rates Monitor"
PLR_NAME = "UK Purchased Life Annuity Rates Monitor"
WLR_NAME = "UK Whole of Life Assurance Rates Monitor"

# --- the quotes, exactly as typed into the working file on 28 December 2026 ---
# Real quotes obtained 28 December 2026. Source of truth: quotes_28dec.md (typed as each result came back).

# Pension annuity, GBP 100,000, pounds a year. None = unable to quote.
PA_INS = ["Scottish Widows", "Canada Life", "Standard Life", "Aviva", "Just", "Legal & General"]
PA_SINGLE = {
 60: [7500.36, 7215.36, 7178.64, 7039.80, 6967.08, None],
 65: [8278.44, 7871.76, 7868.88, 7629.96, 7557.24, None],
 70: [8970.60, 8558.28, 8614.56, 8373.36, 8264.40, None],
 75: [10306.20, 9550.20, 9794.04, 9786.96, 9698.76, None],
 80: [12348.72, 11020.80, 11670.12, 11867.28, 12063.36, None],
 85: [15877.08, 14501.64, 14611.56, 15102.96, 16420.44, None],
 90: [23169.12, 19618.32, None, 19800.24, 24722.28, None],
}
PA_JOINT = {
 (60,56): [6656.52, 6541.44, 6391.68, 6285.12, 6303.36, None],
 (65,61): [6994.20, 6886.08, 6833.52, 6584.76, 6602.64, None],
 (70,66): [7473.12, 7316.16, 7279.32, 7080.24, 7088.88, None],
 (75,71): [8153.64, 7716.24, 7953.60, 7810.68, 7770.96, None],
 (80,76): [9413.52, 8717.40, 9030.00, 8946.00, 8874.84, None],
 (85,81): [11305.32, 10561.68, 10587.48, 10702.08, 10947.36, None],
 (90,86): [14925.36, 13495.32, None, 13372.92, 14759.76, None],
}

# Purchased life annuity, GBP 100,000. Aviva: (yearly gross, monthly gross, monthly interest part, monthly tax at 20%, monthly after tax)
# Canada Life: (yearly gross, capital element a year, percent shown, net a year shown)
PLA_SINGLE = {
 65: ((7449.96, 620.83, 206.08, 41.21, 579.62), (5264.64, 4977.00, "94.54", 5207.16)),
 70: ((8289.84, 690.82, 168.98, 33.79, 657.03), (6194.40, 6194.40, "100.00", 6194.40)),
 75: ((9601.80, 800.15, 123.15, 24.63, 775.52), (7665.60, 7665.60, "100.00", 7665.60)),
 80: ((11810.28, 984.19, 79.52, 15.90, 968.29), (10003.20, 10003.20, "100.00", 10003.20)),
 85: ((15330.36, 1277.53, 37.86, 7.57, 1269.96), (14035.92, 14035.92, "100.00", 14035.92)),
 90: ((20987.64, 1748.97, 21.97, 4.40, 1744.57), (21311.76, 20977.00, "98.43", 21244.80)),
}
PLA_JOINT = {
 (65,61): ((6576.84, 548.07, 238.98, 47.80, 500.27), (4418.76, 3709.00, "83.94", 4276.80)),
 (70,66): ((7051.20, 587.60, 214.01, 42.80, 544.80), (4974.60, 4483.00, "90.12", 4876.32)),
 (75,71): ((7771.32, 647.61, 182.86, 36.57, 611.04), (5776.92, 5577.00, "96.54", 5736.96)),
 (80,76): ((8913.36, 742.78, 146.19, 29.24, 713.54), (7035.84, 7035.84, "100.00", 7035.84)),
 (85,81): ((10861.32, 905.11, 115.02, 23.00, 882.11), (9148.56, 9148.56, "100.00", 9148.56)),
 (90,86): ((14117.88, 1176.49, 100.82, 20.16, 1156.33), (12771.84, 12771.84, "100.00", 12771.84)),
}

# Whole of life, GBP 1,000,000, guaranteed premium, pounds a month. None = no quote.
WOL_INS = ["Aviva", "Zurich", "Royal London", "Legal & General"]
WOL_SINGLE = {
 65: [1813.43, 1833.31, 1830.98, None],
 70: [2421.19, 2414.58, 2449.00, None],
 75: [3426.57, 3310.26, 3421.94, None],
 80: [5119.16, 4775.39, 4751.03, None],
 85: [8309.84, None, 7380.92, None],
}
WOL_JL2D = {
 (65,61): [1184.65, None, 1129.62, None],
 (70,66): [1531.76, None, 1462.12, None],
 (75,71): [2052.24, None, 1945.09, None],
 (80,76): [2935.04, None, 2687.77, None],
 (85,81): [4651.17, None, 3849.46, None],
}
# --- end of the quotes ---

RT_PA_AZ = sorted(PA_INS)
RT_WOL_AZ = sorted(WOL_INS)
_RT_N = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}


def _dec(x):
    return x if isinstance(x, Decimal) else Decimal(str(x))


def _whole(x):
    return int(_dec(x).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def _rtp(x):
    """Pounds, rounded to the nearest pound."""
    return f"£{_whole(x):,}"


def _pence(x):
    return str(_dec(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def _rtpp(x):
    """Pounds and pence."""
    return f"£{_dec(x).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):,}"


def _rt_flat(a):
    """An answer as one run of text. An answer is a string, or (lead, [one line for each insurer], tail)."""
    return a if isinstance(a, str) else " ".join([a[0]] + list(a[1]) + [a[2]])


def _rt_ans_html(a):
    if isinstance(a, str):
        return f"<p>{esc(a)}</p>"
    return (f"<p>{esc(a[0])}</p>\n<ul>\n" + "\n".join(f"<li>{esc(x)}</li>" for x in a[1]) + f"\n</ul>\n<p>{esc(a[2])}</p>")


def _rt_pct2(x):
    """A yearly income for a price of £100,000, as a percentage of the price."""
    return f"{(_dec(x) / 1000).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}%"


def _rt_share(part, whole):
    return f"{int((_dec(part) * 100 / _dec(whole)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))}%"


def _rt_join(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _rt_an(age):
    return "an" if str(age)[0] == "8" else "a"


def _rt_label(key):
    return f"{key[0]} and {key[1]}" if isinstance(key, tuple) else str(key)


for _k in ("ittoia717", "ita18", "fa2026s5", "ihtm20634"):
    assert _k in SOURCES, _k  # already on the site, used again below
_RT_NEW_SOURCES = {
    "q_par_2026_12": ("Provider evidence", "Live pension annuity quotations from five UK insurers, obtained by Raven Wealth on the "
                      "AMS adviser annuity quotation system on 28 December 2026, saved on the quotation system", None),
    "q_plr_2026_12": ("Provider evidence", "Live purchased life annuity quotations from Aviva and Canada Life, obtained by Raven "
                      "Wealth on the AMS adviser annuity quotation system on 28 December 2026, with each insurer's own "
                      "illustration of the same date, saved on the quotation system", None),
    "q_wlr_2026_12": ("Provider evidence", "Live whole of life quotations from Aviva, Royal London and Zurich, obtained by Tuto "
                      "Money on the iPipeline SolutionBuilder adviser quotation system on 28 December 2026, saved on the "
                      "quotation system", None),
    "steve_rt_method": ("Steve's analysis", "The UK Rates Monitor: Steve Hunt's method. Every insurer asked is listed, on the "
                        "same terms and the same day. Monthly figures, yearly figures and percentages are worked out "
                        "from the quoted figures", None),
    "eqa2012": ("Law", "Equality Act 2010 (Amendment) Regulations 2012 (SI 2012/2992), regs 2 and 3",
                f"{LEG}/uksi/2012/2992/made"),
    "itepa_p9": ("Law", "Income Tax (Earnings and Pensions) Act 2003, Part 9 (pension income)", f"{LEG}/ukpga/2003/1/part/9"),
    "ittoia423": ("Law", "Income Tax (Trading and Other Income) Act 2005, s.423", f"{LEG}/ukpga/2005/5/section/423"),
    "ittoia720": ("Law", "Income Tax (Trading and Other Income) Act 2005, s.720", f"{LEG}/ukpga/2005/5/section/720"),
    "ihtm20633": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20633 (annuities ceasing on death)", IHTM + "ihtm20633"),
    "ihtm20635": ("HMRC", "HMRC Inheritance Tax Manual, IHTM20635 (joint annuities)", IHTM + "ihtm20635"),
    "pla_page": ("Steve's analysis", "What is a purchased life annuity, how is it taxed, and can it reduce inheritance tax? "
                 "(this website, 28 December 2026)", PLA_URL),
    "wol_guide_page": ("Steve's analysis", "Whole of life assurance: every question answered (the guide on this website)",
                       f"{SITE}/whole-of-life-assurance/guide/"),
    "svj_page": ("Steve's analysis", "Single life or joint life second death? Whole of life assurance and inheritance tax "
                 "(this website, 22 December 2026)", SVJ_URL),
    "budget2026_savings": ("HMRC", "HMRC policy paper: Income Tax: changes to tax rates for property and savings income "
                           "(Budget 2026)",
                           "https://www.gov.uk/government/publications/income-tax-changes-to-tax-rates-for-property-and-savings-income/"
                           "income-tax-changes-to-tax-rates-for-property-and-savings-income"),
}
assert not set(_RT_NEW_SOURCES) & set(SOURCES), set(_RT_NEW_SOURCES) & set(SOURCES)
SOURCES.update(_RT_NEW_SOURCES)

RT_NOQUOTE_NOTE = (f'"No quote" means the insurer returned no figure to this firm on this quotation system on {RT_NICE}. '
                   "It does not mean the insurer never quotes at that age.")
RT_UPDATE_ANSWER = (f"Once a month, using the same ages and the same terms each time. {RT_MONTH} is the first month, and "
                    f"the quotes were run on {RT_NICE}. From January 2027 the table is updated on the second Wednesday "
                    f"of each month, and the page shows the day the quotes were run. The next update is due on "
                    f"{RT_NEXT}. From then on this page will also show how the figures have moved since the month "
                    f"before, and each past month's figures will stay on the website at their own address. The CSV "
                    f"and JSON files for {RT_MONTH} keep their own addresses.")


def _rt_cite(name, hub=False):
    dl = ("Each table's figures are also free to download from the table's own page." if (hub and RT_CLARIFY)
          else "The figures are also free to download as a CSV file and as a JSON file.")
    return (f"Yes. Please name the source as the {name}, by Steve Hunt ACII TEP, and link to this page. {dl} "
            f"Cite as: Hunt, S. (2026). {name}: {RT_MONTH}. Inheritance Tax Explained.")


RT_CSS = """
table.rates.num thead th:nth-child(2){text-align:right}
.dlrow{display:flex;flex-wrap:wrap;gap:10px;margin:.6em 0 1em}
"""


def _rt_table(caption, head, rows, num=False):
    """A plain table. The first cell of each row is the row heading. A cell given as a one-item tuple is text, set left."""
    out = [f'<div class="tablewrap"><table class="rates{" num" if num else ""}">', f"<caption>{esc(caption)}</caption>",
           "<thead><tr>"]
    out += [f'<th scope="col">{esc(h)}</th>' for h in head]
    out.append("</tr></thead><tbody>")
    for r in rows:
        assert len(r) == len(head), (caption, r)
        cells = [f'<th scope="row">{esc(str(r[0]))}</th>']
        for c in r[1:]:
            assert c not in ("", None), (caption, r)
            cells.append(f'<td class="age">{esc(c[0])}</td>' if isinstance(c, tuple) else f"<td>{esc(str(c))}</td>")
        out.append("<tr>" + "".join(cells) + "</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


def _rt_rows_html(hid, heading, qa, keys):
    parts = [f'<h2 id="{hid}">{esc(heading)}</h2>', "<p>The same figures in words, one age at a time.</p>"]
    for q, a in qa:
        parts.append(f'<h3 id="{slugify(q)}">{esc(q)}</h3>\n{_rt_ans_html(a)}')
    parts.append(sources_html(keys))
    return "\n".join(parts)


def _rt_downloads(csv_name, json_name):
    return (f'<p class="dlrow"><a class="btn small" href="/downloads/{csv_name}">Download the figures (CSV)</a> '
            f'<a class="btn small" href="/downloads/{json_name}">Download the figures (JSON)</a></p>')


def _rt_page(slug, name, title, seo_title, desc, h2_short, short_paras, keyfacts, keyfact_keys, toc, body, basis,
             faq, row_qa, row_keys, more, disclaimer, ld):
    url = f"{SITE}/{slug}/"
    assert len(seo_title) <= 60 and len(desc) <= 155, (seo_title, len(seo_title), len(desc))
    published = nice_date(date.fromisoformat(RT_PUBLISHED))
    faq_html = "\n".join(f'<h3 id="{slugify(q)}">{esc(q)}</h3>\n<p>{esc(a_)}</p>\n{sources_html(ks)}' for q, a_, ks in faq)
    toc_html = "\n".join(f'<li><a href="#{a}">{esc(t)}</a></li>' for a, t in toc)
    kf = "\n".join(f"<li><strong>{esc(h)}</strong> {esc(t)}</li>" for h, t in keyfacts)
    basis_html = "\n".join(f"<li>{esc(b)}</li>" for b in basis)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(seo_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_GB">
<meta property="article:published_time" content="{RT_PUBLISHED}">
<meta property="article:modified_time" content="{RT_PUBLISHED}">
<meta name="twitter:card" content="summary">
<style>{CSS}{ACC_CSS}{NAR_CSS}{RT_CSS}</style>
{ld_script(ld)}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">{esc(name)} &middot; {esc(RT_MONTH)}</p>
<h1>{esc(title)}, {esc(RT_MONTH)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a> &middot; Quotes run {RT_NICE} &middot; Next update {RT_NEXT}</p>

<section class="answer" id="short-answer">
<h2>{esc(h2_short)}</h2>
{chr(10).join((f"<p>{esc(p)}</p>" if isinstance(p, str) else f"<p>{esc(p[0])}</p>" + chr(10) + "<ul>" + chr(10) + chr(10).join(f"<li>{esc(x)}</li>" for x in p[1]) + chr(10) + "</ul>") for p in short_paras)}
</section>
<p class="byline">Steve Hunt ACII TEP is a Chartered Insurance Risk Manager and a Trust and Estate Practitioner, in the industry since 1980. <a href="{ABOUT_PATH}">About Steve, and where to check his qualifications</a>. Published {published}.</p>

<section class="keyfacts" id="key-facts">
<h2>Key facts: {esc(RT_MONTH)}</h2>
<ul>
{kf}
</ul>
{sources_html(keyfact_keys)}
</section>

<nav class="toc" aria-label="On this page">
<p>On this page</p>
<ol>
{toc_html}
</ol>
</nav>

{body}

<section class="basis" id="basis">
<h2 style="border:0;margin-top:.2em;padding-top:0">How were the quotes run?</h2>
<ul>
{basis_html}
</ul>
</section>
<p class="next">Next update: {RT_NEXT}.</p>

<h2 id="faq">Questions and answers</h2>
{faq_html}
{more}
</article>
{author_box(slug)}
<p class="disclaimer">{esc(disclaimer)}</p>
</main>
{footer_html()}
</body>
</html>
"""


def _rt_ld(slug, name, title, desc, abstract, dataset_desc, technique, variables, csv_name, json_name, faq, row_qa,
           row_keys, about, keywords):
    url = f"{SITE}/{slug}/"
    keys = unique([k for _, _, ks in faq for k in ks] + list(row_keys))
    faqld = {
        "@type": "FAQPage", "@id": f"{url}#faq",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a, "citation": [source_ld(k) for k in unique(ks)]}}
            for q, a, ks in faq
        ] + [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": _rt_flat(a), "citation": [source_ld(k) for k in row_keys]}}
            for q, a in row_qa
        ],
    }
    dataset = {
        "@type": "Dataset", "@id": f"{url}#dataset",
        "name": f"{name}: {RT_MONTH}", "alternateName": name, "description": dataset_desc, "url": url,
        "creator": {"@id": f"{SITE}/#steve-hunt"}, "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": RT_PUBLISHED, "dateModified": RT_PUBLISHED, "temporalCoverage": RT_DATE,
        "spatialCoverage": {"@type": "Place", "name": "United Kingdom"},
        "inLanguage": "en-GB", "isAccessibleForFree": True,
        "license": f"{url}#can-i-quote-these-figures",
        "keywords": keywords,
        "measurementTechnique": technique,
        "variableMeasured": [{"@type": "PropertyValue", "name": n, "unitText": u} for n, u in variables],
        "distribution": [
            {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{SITE}/downloads/{csv_name}",
             "name": f"{name}: {RT_MONTH} (CSV)"},
            {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": f"{SITE}/downloads/{json_name}",
             "name": f"{name}: {RT_MONTH} (JSON)"},
        ],
    }
    page = {
        "@type": ["WebPage", "Article"], "@id": url, "url": url, "name": title, "headline": title,
        "description": desc, "abstract": abstract, "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"}, "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": RT_PUBLISHED, "dateModified": RT_PUBLISHED, "lastReviewed": RT_PUBLISHED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"}, "publishingPrinciples": CORRECTIONS_URL,
        "mainEntity": {"@id": f"{url}#dataset"},
        "about": [{"@type": "Thing", "name": n} for n in about],
        "citation": [source_ld(k) for k in keys],
    }
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, dataset, faqld]}


def _rt_csv_line(cells):
    out = []
    for c in cells:
        c = "" if c is None else str(c)
        out.append('"' + c.replace('"', '""') + '"' if ("," in c or '"' in c) else c)
    return ",".join(out)


# ---------------------------------------------------------------------------
# Pension annuity rates
# ---------------------------------------------------------------------------
PAR_PATH = f"/{PAR_SLUG}/"
PAR_URL = f"{SITE}{PAR_PATH}"
PAR_TITLE = "Pension annuity rates: what £100,000 of pension money pays a year for life"
PAR_SEO_TITLE = "Pension annuity rates UK: December 2026, ages 60 to 90"
PAR_CSV_NAME = f"pension-annuity-rates-{RT_YM}.csv"
PAR_JSON_NAME = f"pension-annuity-rates-{RT_YM}.json"
PAR_BASIS_SHORT = ("£100,000 of pension money, level income for life, paid monthly in arrears, no guarantee period asked "
                   "for, standard rates with no health details, before income tax")


def _pa_split(vals):
    """The insurers that quoted, highest first, and the insurers that gave no quote, A to Z."""
    got = sorted(((v, n) for n, v in zip(PA_INS, vals) if v is not None), key=lambda t: (-t[0], t[1]))
    none = sorted(n for n, v in zip(PA_INS, vals) if v is None)
    assert len(got) >= 2 and got[0][0] > got[1][0], vals
    return got, none


def _pa_first(key, vals):
    """One stand-alone sentence pair for a row: date, price, age, the highest quote and the insurer."""
    got, _ = _pa_split(vals)
    top, top_n = got[0]
    money = f"{_rtp(top)} a year ({_rtp(_dec(top) / 12)} a month, {_rt_pct2(top)} of the £100,000)"
    tail = f"{_rtp(top)} a year was the highest of the {_RT_N[len(got)]} quotes obtained, and came from {top_n}."
    if isinstance(key, tuple):
        return (f"On {RT_NICE}, £100,000 of pension money could buy a man of {key[0]} with a wife of {key[1]} a joint "
                f"life pension annuity paying {money} for as long as either of them is alive. {tail}")
    return (f"On {RT_NICE}, £100,000 of pension money could buy {_rt_an(key)} {key} year old a pension annuity paying "
            f"{money} for life. {tail}")


def _pa_answer(key, vals):
    got, none = _pa_split(vals)
    rest = got[1:]
    s = _pa_first(key, vals)
    s += (f" The other {_RT_N[len(rest)]} quotes, in pounds a year: "
          + _rt_join([f"{n} {_rtp(v)}" for v, n in rest]) + ".")
    assert any(n == "Aviva" for _, n in got)
    s += " Aviva's figure includes a one year guarantee as standard."
    if none:
        s += f" {_rt_join(none)} gave no quote on {RT_NICE}."
    s += (" The income is level, which means the same every year. The income is paid monthly, at the end of each "
          "month, on standard rates with no health details, and is before income tax.")
    return s


def _pa_q(key):
    if isinstance(key, tuple):
        return f"What joint life pension annuity can a couple aged {key[0]} and {key[1]} buy with £100,000?"
    return f"What pension annuity can {_rt_an(key)} {key} year old buy with £100,000?"


PAR_ROW_QA_SINGLE = [(_pa_q(k), _pa_answer(k, v)) for k, v in PA_SINGLE.items()]
PAR_ROW_QA_JOINT = [(_pa_q(k), _pa_answer(k, v)) for k, v in PA_JOINT.items()]
_pa65, _pa65j = _pa_split(PA_SINGLE[65])[0][0], _pa_split(PA_JOINT[(65, 61)])[0][0]
_pa_tops = {k: _pa_split(v)[0][0] for k, v in PA_SINGLE.items()}
_pa_topj = {k: _pa_split(v)[0][0] for k, v in PA_JOINT.items()}
# The words in the key facts below are written for these results. If a month's results differ, rewrite the words.
assert [_pa_tops[a][1] for a in (60, 65, 70, 75, 80, 85, 90)] == ["Scottish Widows"] * 5 + ["Just"] * 2
assert all(t[1] == "Scottish Widows" for t in _pa_topj.values())
assert all(v[PA_INS.index("Legal & General")] is None for v in list(PA_SINGLE.values()) + list(PA_JOINT.values()))
assert [k for k, v in PA_SINGLE.items() if v[PA_INS.index("Standard Life")] is None] == [90]
assert [k for k, v in PA_JOINT.items() if v[PA_INS.index("Standard Life")] is None] == [(90, 86)]

PAR_DESC = (f"{RT_NICE}: £100,000 of pension money could buy a 65 year old {_rtp(_pa65[0])} a year for life. "
            f"Named UK insurers' quotes, ages 60 to 90.")
_pa65_low = _pa_split(PA_SINGLE[65])[0][-1][0]
PAR_SHORT = (f"On {RT_NICE}, £100,000 of pension money could buy a 65 year old a pension annuity paying "
             f"{_rtp(_pa65[0])} a year ({_rtp(_dec(_pa65[0]) / 12)} a month) for life. {_rtp(_pa65[0])} a year was the highest "
             f"of the five quotes obtained, and came from {_pa65[1]}. The five quotes ran from {_rtp(_pa65_low)} to "
             f"{_rtp(_pa65[0])} a year. For a man of 65 with a wife of 61, with the full "
             f"income paid for as long as either of them is alive, the highest quote was {_rtp(_pa65j[0])} a year "
             f"({_rtp(_dec(_pa65j[0]) / 12)} a month), also from {_pa65j[1]}. The income is level, which means the same "
             f"every year. The figures are before income tax, on standard rates with no health details given.")
PAR_SOURCE = ("These are live quotes on " + RT_NICE + ", obtained by Raven Wealth, a trading style of Eadon & Co Ltd, "
              "which is authorised and regulated by the Financial Conduct Authority, on the AMS adviser annuity "
              "quotation system. Six UK insurers were asked. Five quoted: Aviva, Canada Life, Just, Scottish Widows and "
              f"Standard Life. Legal & General gave no quote. Next update: {RT_NEXT}.")
PAR_WHAT = ("A pension annuity, also called a lifetime annuity, is an income for life bought from an insurance company "
            "with money that is still inside a pension. The tables on this page show ages 60 to 90 in five year steps, "
            "for one person and for a couple.")

assert RT_NICE == "28 December 2026"  # the questions and answers below carry this date in their words
PAR_FAQ = [
    ("What is a pension annuity?",
     "A pension annuity, also called a lifetime annuity, is an income for life bought from an insurance company with "
     "money that is still inside a pension. The pension money is swapped for the income and does not come back. A "
     "pension annuity paid to the person who built up the pension is taxed as pension income.",
     ["itepa_p9"]),
    ("Which insurers quoted pension annuity rates on 28 December 2026?",
     "Five of the six insurers asked: Aviva, Canada Life, Just, Scottish Widows and Standard Life. Legal & General "
     "returned 'Unable to quote' on every quote. Standard Life returned 'Unable to quote' for one person of 90 and "
     "for the couple aged 90 and 86. The quotation system gave no reason. " + RT_NOQUOTE_NOTE,
     ["q_par_2026_12"]),
    ("Why does this page name the insurers?",
     "So that each figure can be checked. The tables list every insurer that was asked, with the figure each insurer "
     "returned on the same terms on the same day. The tables do not recommend any insurer, and the highest quote on "
     "one day is not a promise of the highest quote on another day.",
     ["steve_rt_method"]),
    ("Are pension annuity rates the same for men and women?",
     "In these quotes, yes. On 28 December 2026 a man of 65 and a woman of 65 got the same figure from every insurer "
     "that quoted. Regulations made in 2012 removed the insurance exception from the Equality Act 2010, which covers "
     "England, Wales and Scotland, for contracts made on or after 21 December 2012. That exception had let insurers "
     "set different premiums and benefits for men and women.",
     ["q_par_2026_12", "eqa2012"]),
    ("Does Aviva's figure include a guarantee?",
     "Yes. No guarantee period was asked for, but Aviva's quotes said they include a one year guarantee as standard. "
     "The other insurers' quotes have no guarantee period. So Aviva's figures are not exactly like for like with "
     "the other insurers' figures.",
     ["q_par_2026_12"]),
    ("Is the income from a pension annuity taxed?",
     "Yes. A pension annuity paid to the person who built up the pension is taxed as pension income. The figures "
     "in the tables are before income tax.",
     ["itepa_p9"]),
    ("Can I take my tax-free cash first?",
     "Yes. The quotes are for £100,000 of pension money going into the annuity. Any tax-free cash is taken out of "
     "the pension before the annuity is bought, and is on top of the £100,000.",
     ["q_par_2026_12"]),
    ("What happens to a pension annuity when I die, and does it count for inheritance tax?",
     "For deaths on or after 6 April 2027, most unused pension money will count for inheritance tax. A pension annuity "
     "on one life with no guarantee period and no value protection has no death benefit, so there is nothing left in "
     "the annuity to count when the person dies. Payments that carry on to someone else under a guarantee period do "
     "count. A dependants' annuity for a husband, wife or civil partner, bought together with the person's own "
     "annuity, is on the list of pension benefits that do not count.",
     ["ihta150A", "fa2026s66", "tn322", "tn333", "tn2_ex1"]),
    ("Is the income safe if the insurer goes bust?",
     "Annuities from UK-regulated insurers are protected by the Financial Services Compensation Scheme (FSCS). Where "
     "the FSCS can pay compensation, it covers an annuity at 100%, with no upper limit.",
     ["fscs_pensions"]),
    ("How often is the table updated?", RT_UPDATE_ANSWER, ["steve_rt_method"]),
    ("Can I quote these figures?", _rt_cite(PAR_NAME), ["steve_rt_method"]),
]


def _pa_tables(table, joint):
    who = "a couple, a man with a wife four years younger, full income paid while either is alive" if joint else "one person"
    first = "Ages (man and wife)" if joint else "Age"
    t1 = _rt_table(
        f"Pension annuity rates on {RT_NICE}, {who}: {PAR_BASIS_SHORT}. The highest quote obtained at each age. "
        f"Aviva's figures include a one year guarantee as standard",
        [first, "Insurer with the highest quote", "Highest quote: a year", "The same quote: a month",
         "Insurers that quoted"],
        [(_rt_label(k), (_pa_split(v)[0][0][1],), _rtp(_pa_split(v)[0][0][0]), _rtp(_dec(_pa_split(v)[0][0][0]) / 12),
          f"{len(_pa_split(v)[0])} of {len(PA_INS)}") for k, v in table.items()])
    t2 = _rt_table(
        f"Every insurer's pension annuity quote on {RT_NICE}, {who}: income a year for {PAR_BASIS_SHORT}. "
        f"Insurers in A to Z order. Aviva's figures include a one year guarantee as standard",
        [first] + [(f"{n}: a year, with a one year guarantee" if n == "Aviva" else f"{n}: a year") for n in RT_PA_AZ],
        [tuple([_rt_label(k)] + [(_rtp(v[PA_INS.index(n)]) if v[PA_INS.index(n)] is not None else "No quote")
                                 for n in RT_PA_AZ]) for k, v in table.items()], num=True)
    return t1, t2


def par_csv():
    head = ["rates_date", "product", "lives", "age", "second_age", "insurer", "status", "annual_income_gbp",
            "monthly_income_gbp", "rate_pct", "highest_quote_obtained", "purchase_price_gbp", "basis", "source"]
    lines = [",".join(head)]
    for lives, table in (("one person", PA_SINGLE), ("couple, 100% joint life", PA_JOINT)):
        for k, v in table.items():
            top_n = _pa_split(v)[0][0][1]
            a, b = (k if isinstance(k, tuple) else (k, ""))
            for n in RT_PA_AZ:
                x = v[PA_INS.index(n)]
                note = "level; monthly in arrears; no guarantee period asked for; standard rates; before income tax"
                if n == "Aviva":
                    note += "; Aviva's quote includes a one year guarantee as standard"
                lines.append(_rt_csv_line([
                    RT_DATE, "pension annuity", lives, a, b, n, "quoted" if x is not None else "no quote",
                    _pence(x) if x is not None else "", _pence(_dec(x) / 12) if x is not None else "",
                    str((_dec(x) / 1000).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)) if x is not None else "",
                    "yes" if n == top_n else "no", 100000, note,
                    "live quotes obtained by Raven Wealth on the AMS adviser annuity quotation system"]))
    return "\n".join(lines) + "\n"


def _rt_json(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1) + "\n"


def par_json():
    def rows(table):
        out = []
        for k, v in table.items():
            got, none = _pa_split(v)
            row = {"age": k[0], "second_age": k[1]} if isinstance(k, tuple) else {"age": k}
            row["highest_quote_obtained"] = {"insurer": got[0][1], "annual_income_gbp": float(_pence(got[0][0]))}
            row["quotes_annual_income_gbp"] = {n: (float(_pence(v[PA_INS.index(n)])) if v[PA_INS.index(n)] is not None
                                                   else None) for n in RT_PA_AZ}
            row["no_quote"] = none
            row["sentence"] = _pa_first(k, v)
            out.append(row)
        return out
    return _rt_json({
        "name": f"{PAR_NAME}: {RT_MONTH}", "url": PAR_URL, "author": "Steve Hunt ACII TEP",
        "quotes_run_on": RT_DATE, "next_update": "2027-01-13", "currency": "GBP", "purchase_price_gbp": 100000,
        "basis": ("Level income for life, paid monthly in arrears, no guarantee period asked for, no value protection, "
                  "standard rates with no health details, before income tax. Aviva's quotes include a one year "
                  "guarantee as standard."),
        "source": ("Live quotes obtained by Raven Wealth, a trading style of Eadon & Co Ltd (Financial Conduct "
                   "Authority firm reference number 816029), on the AMS adviser annuity quotation system."),
        "insurers_asked": RT_PA_AZ,
        "null_means": "no quote returned to this firm on this quotation system on this date",
        "one_person": rows(PA_SINGLE),
        "couple_man_with_wife_four_years_younger_full_income_while_either_is_alive": rows(PA_JOINT),
        "cite_as": f"Hunt, S. (2026). {PAR_NAME}: {RT_MONTH}. Inheritance Tax Explained. {PAR_URL}",
    })


def par_page():
    t1, t2 = _pa_tables(PA_SINGLE, False)
    t3, t4 = _pa_tables(PA_JOINT, True)
    lo, hi = _pa_tops[60][0], _pa_tops[90][0]
    loj, hij = _pa_topj[(60, 56)][0], _pa_topj[(90, 86)][0]
    keyfacts = [
        ("One person.", f"On {RT_NICE} the highest pension annuity quote obtained for £100,000 ran from {_rtp(lo)} a "
                        f"year at 60 to {_rtp(hi)} a year at 90."),
        ("A couple.", f"On {RT_NICE}, for a man with a wife four years younger, the highest joint life pension annuity "
                      f"quote obtained for £100,000 ran from {_rtp(loj)} a year at 60 and 56 to {_rtp(hij)} a year at 90 "
                      f"and 86, with the full income paid while either is alive."),
        ("Who quoted.", f"On {RT_NICE} five of the six insurers asked gave quotes. Scottish Widows gave the highest of "
                        f"the quotes obtained for one person at 60, 65, 70, 75 and 80, and for every couple. Just gave "
                        f"the highest of the quotes obtained for one person at 85 and 90. Legal & General gave no "
                        f"quote."),
        ("What the second life costs.", f"On {RT_NICE} the highest pension annuity quote for one person of 65 was "
                                        f"{_rtp(_pa65[0])} a year. For a man of 65 with a wife of 61 the highest quote "
                                        f"was {_rtp(_pa65j[0])} a year, "
                                        f"{_rtp(_whole(_pa65[0]) - _whole(_pa65j[0]))} a year less."),
        ("Men and women.", f"On {RT_NICE} a man of 65 and a woman of 65 got the same pension annuity figure from every "
                           f"insurer that quoted."),
        ("Like for like.", "Aviva's pension annuity quotes include a one year guarantee as standard. The other "
                           "insurers' quotes have no guarantee period."),
    ]
    note = (f'<p class="note">Aviva\'s quotes include a one year guarantee as standard, so Aviva\'s figures are not '
            f'exactly like for like with the other insurers\' figures. {esc(RT_NOQUOTE_NOTE)} Figures are rounded to the '
            f'nearest pound.</p>')
    body = f"""<h2 id="one-person">Pension annuity rates for one person, {esc(RT_MONTH)}</h2>
<p>Find the age. Each row shows the highest quote obtained on {RT_NICE} and the insurer that gave the highest quote.</p>
{t1}
{_rt_downloads(PAR_CSV_NAME, PAR_JSON_NAME)}
<h3 id="every-insurer-one-person">Every insurer's pension annuity quote for one person</h3>
<p>The same quotes, insurer by insurer, in A to Z order. Every insurer was asked on the same terms on the same day.</p>
{t2}
{note}
{sources_html(["q_par_2026_12", "steve_rt_method"])}

{_rt_rows_html("each-age", "What does a pension annuity pay at each age?", PAR_ROW_QA_SINGLE, ["q_par_2026_12", "steve_rt_method"])}

<h2 id="couple">Joint life pension annuity rates for a couple, {esc(RT_MONTH)}</h2>
<p>The joint life quotes were run for a man with a wife four years younger. The full income is paid for as long as either of them is alive. A joint life annuity that pays the full income to the survivor is often called a 100% joint life annuity.</p>
{t3}
<h3 id="every-insurer-couple">Every insurer's pension annuity quote for a couple</h3>
{t4}
{note}
{sources_html(["q_par_2026_12", "steve_rt_method"])}

{_rt_rows_html("each-couple", "What does a joint life pension annuity pay a couple at each age?", PAR_ROW_QA_JOINT, ["q_par_2026_12", "steve_rt_method"])}"""
    basis = [
        f"Live quotes, obtained by Raven Wealth on the AMS adviser annuity quotation system on {RT_NICE}. Raven Wealth "
        f"is a trading style of Eadon & Co Ltd, which is authorised and regulated by the Financial Conduct Authority "
        f"(firm reference number 816029).",
        "The price is £100,000 of pension money, after any tax-free cash has been taken.",
        "Level income: the income stays the same each year.",
        "Paid monthly in arrears, at the end of each month.",
        "No guarantee period and no value protection were asked for. Aviva's quotes include a one year guarantee as "
        "standard.",
        "Standard rates: no health or lifestyle details were given.",
        f"One person: each age is the exact age on {RT_NICE}. At 65 a man and a woman were both quoted and got the "
        f"same figure from every insurer. The other ages were quoted for a woman.",
        "A couple: a man with a wife four years younger. The full income (100%) is paid for as long as either of "
        "them is alive.",
        "One postcode in Lincolnshire. Rates can differ by postcode.",
        "Advised, with no adviser charge taken from the price. Aviva's quotes said they were run on Aviva's default "
        "terms.",
        "Six insurers were asked: Aviva, Canada Life, Just, Legal & General, Scottish Widows and Standard Life.",
        RT_NOQUOTE_NOTE,
        "Figures on this page are rounded to the nearest pound. The CSV and JSON downloads carry the pence."
        + RT_ROUND_NOTE,
        "Rates change often, sometimes every day. These figures are not offers.",
    ]
    toc = [("short-answer", "Pension annuity rates: the short answer"), ("key-facts", "Key facts"),
           ("one-person", "Rates for one person"), ("each-age", "What a pension annuity pays at each age"),
           ("couple", "Rates for a couple"), ("each-couple", "What a couple gets at each age"),
           ("basis", "How the quotes were run"), ("faq", "Questions and answers")]
    row_qa = PAR_ROW_QA_SINGLE + PAR_ROW_QA_JOINT
    ld = _rt_ld(
        PAR_SLUG, PAR_NAME, PAR_TITLE, PAR_DESC, PAR_SHORT,
        (f"Monthly UK pension annuity rates: the income a year that £100,000 of pension money buys, for one person "
         f"aged 60 to 90 and for a couple (a man with a wife four years younger, full income paid while either is "
         f"alive), level, from live quotes on {RT_NICE}. Every insurer asked is listed with its figure."),
        (f"Live quotations obtained by Raven Wealth, a trading style of Eadon & Co Ltd (Financial Conduct Authority "
         f"firm reference number 816029), on the AMS adviser annuity quotation system on {RT_NICE}, standard rates, "
         f"six insurers asked"),
        [("Annual income, one person", "GBP a year"), ("Annual income, couple", "GBP a year")],
        PAR_CSV_NAME, PAR_JSON_NAME, PAR_FAQ, row_qa, ["q_par_2026_12", "steve_rt_method"],
        ("Pension annuity", "Lifetime annuity", "Annuity rates", "Joint life annuity", "Inheritance tax", "Pensions"),
        ["pension annuity rates", "annuity rates UK", "lifetime annuity", "joint life annuity rates",
         "annuity rates age 70", "annuity rates age 80", "inheritance tax", "pension"])
    more = (f'<p>Read more: <a href="/{RT_HUB_SLUG}/">the {esc(RT_HUB_NAME)}: all four tables</a> &middot; '
            f'<a href="{NAR_PATH}">nominees\' annuity rates</a> &middot; '
            f'<a href="/{PLR_SLUG}/">purchased life annuity rates</a> &middot; '
            f'<a href="{CMCI_PATH}">{esc(CMCI_TITLE)}</a> &middot; '
            f'<a href="/pensions-and-inheritance-tax-from-april-2027/">pensions and inheritance tax from April 2027</a></p>')
    disclaimer = (f"This page is education only. It is not advice, not a personal recommendation, and not an invitation "
                  f"to do business. The figures are illustrations from live quotes on {RT_NICE}, before income tax, and "
                  f"they change often. The tables list every insurer asked and do not recommend any insurer. The law is "
                  f"described as at {RT_NICE}, and it can change. Nothing here takes account of your circumstances. "
                  f"Steve Hunt is an adviser with Raven Wealth, the firm that obtained the quotes.")
    return _rt_page(PAR_SLUG, PAR_NAME, PAR_TITLE, PAR_SEO_TITLE, PAR_DESC,
                    f"What does a pension annuity pay in {RT_MONTH}?", [PAR_SHORT, PAR_WHAT, PAR_SOURCE],
                    keyfacts, ["q_par_2026_12", "steve_rt_method"], toc, body, basis, PAR_FAQ, row_qa,
                    ["q_par_2026_12", "steve_rt_method"], more, disclaimer, ld)


# ---------------------------------------------------------------------------
# Purchased life annuity rates
# ---------------------------------------------------------------------------
PLR_PATH = f"/{PLR_SLUG}/"
PLR_URL = f"{SITE}{PLR_PATH}"
PLR_TITLE = "Purchased life annuity rates: what £100,000 of your own money pays a year, and how much is tax-free"
PLR_SEO_TITLE = "Purchased life annuity rates UK: December 2026"
PLR_CSV_NAME = f"purchased-life-annuity-rates-{RT_YM}.csv"
PLR_JSON_NAME = f"purchased-life-annuity-rates-{RT_YM}.json"
PLR_BASIS_SHORT = "£100,000 of the buyer's own money, level income for life, paid monthly in arrears"


def _pla_fig(pair):
    """The figures for one row, from both insurers' illustrations."""
    (av_year, av_m, av_int, av_tax, av_net), (cl_year, cl_cap, cl_pct, cl_net) = pair
    assert _dec(av_m) * 12 == _dec(av_year), pair            # Aviva: monthly payment x 12 is the yearly income
    assert abs(_dec(av_m) - _dec(av_tax) - _dec(av_net)) <= Decimal("0.01"), pair
    assert _dec(cl_cap) <= _dec(cl_year) and _dec(cl_net) <= _dec(cl_year), pair
    assert f"{(_dec(cl_cap) * 100 / _dec(cl_year)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}" == cl_pct, pair
    return {"av": _dec(av_year), "av_cap": (_dec(av_m) - _dec(av_int)) * 12, "av_after": _dec(av_net) * 12,
            "cl": _dec(cl_year), "cl_cap": _dec(cl_cap), "cl_after": _dec(cl_net)}


def _pla_tax_words(name, f, k, key):
    """One line for one insurer, carrying the insurer, the age, the income, the capital part and the income left after tax.
    The differences are worked out from the rounded pounds shown, so the sums on the page add up."""
    gross, cap, after = f[k], f[k + "_cap"], f[k + "_after"]
    who = f"for a man of {key[0]} and his wife of {key[1]}" if isinstance(key, tuple) else f"at {key}"
    lead = f"{name} {who}: {_rtp(gross)} a year"
    if k == "cl":
        d = _whole(f["cl"]) - _whole(f["av"])
        lead += f", £{abs(d):,} a year {'more' if d > 0 else 'less'} than Aviva"
    if cap == gross:
        assert after == gross
        return (f"{lead}. All of {name}'s {_rtp(gross)} is the capital part, free of income tax, on {name}'s "
                f"illustration, so no tax is taken off.")
    return (f"{lead}. Of {name}'s {_rtp(gross)}, {_rtp(cap)} ({_rt_share(cap, gross)}) is the capital part, free of "
            f"income tax. After 20% tax is taken off the other £{_whole(gross) - _whole(cap):,}, {_rtp(after)} a year "
            f"is left.")


def _pla_first(key, pair):
    f = _pla_fig(pair)
    av = f"{_rtp(f['av'])} a year ({_rtp(f['av'] / 12)} a month) from Aviva"
    cl = f"{_rtp(f['cl'])} a year ({_rtp(f['cl'] / 12)} a month) from Canada Life"
    if isinstance(key, tuple):
        return (f"On {RT_NICE}, £100,000 of a couple's own money (not pension money) could buy a man of {key[0]} and "
                f"his wife of {key[1]} a joint life purchased life annuity paying {av}, or {cl}, for as long as either "
                f"of them is alive. Aviva and Canada Life were the two insurers that quoted.")
    return (f"On {RT_NICE}, £100,000 of a person's own money (not pension money) could buy {_rt_an(key)} {key} year "
            f"old a purchased life annuity paying {av}, or {cl}, for life. Aviva and Canada Life were the two insurers "
            f"that quoted.")


def _pla_answer(key, pair):
    f = _pla_fig(pair)
    return (_pla_first(key, pair),
            [_pla_tax_words("Aviva", f, "av", key), _pla_tax_words("Canada Life", f, "cl", key)],
            "Aviva's figure includes a one year guarantee and 90 day capital protection as standard. Canada Life's "
            "figure includes neither. The income is level, which means the same every year, and is paid monthly, at "
            "the end of each month.")


def _pla_q(key):
    if isinstance(key, tuple):
        return f"What does a joint life purchased life annuity pay a couple aged {key[0]} and {key[1]} for £100,000?"
    return f"What does a purchased life annuity pay {_rt_an(key)} {key} year old for £100,000?"


PLR_ROW_QA_SINGLE = [(_pla_q(k), _pla_answer(k, v)) for k, v in PLA_SINGLE.items()]
PLR_ROW_QA_JOINT = [(_pla_q(k), _pla_answer(k, v)) for k, v in PLA_JOINT.items()]
_plf = {k: _pla_fig(v) for k, v in list(PLA_SINGLE.items()) + list(PLA_JOINT.items())}
# The words in the key facts and the answers below are written for these results. If a month's results differ, rewrite them.
assert all(_plf[a]["av"] > _plf[a]["cl"] for a in (65, 70, 75, 80, 85)) and _plf[90]["cl"] > _plf[90]["av"]
assert all(_plf[k]["av"] > _plf[k]["cl"] for k in PLA_JOINT)
assert [a for a in PLA_SINGLE if _plf[a]["cl_cap"] == _plf[a]["cl"]] == [70, 75, 80, 85]
assert [k for k in PLA_JOINT if _plf[k]["cl_cap"] == _plf[k]["cl"]] == [(80, 76), (85, 81), (90, 86)]
assert all(_plf[k]["av_cap"] < _plf[k]["av"] for k in _plf)
assert all((_plf[k]["cl"] < _plf[k]["av_cap"]) == (_plf[k]["cl_cap"] == _plf[k]["cl"]) for k in _plf)
assert all(_plf[k]["cl"] < _plf[k]["av_after"] for k in _plf if _plf[k]["cl_cap"] == _plf[k]["cl"])
assert _whole(_plf[65]["av_cap"]) == _whole(_plf[65]["cl_cap"])
assert [k for k in _plf if _plf[k]["av_cap"] / _plf[k]["av"] > _plf[k]["cl_cap"] / _plf[k]["cl"]] == [90]
assert _whole(_plf[90]["av_cap"]) != _whole(_plf[90]["cl_cap"])
_pl70 = _plf[70]

PLR_DESC = (f"{RT_NICE}: £100,000 could buy a 70 year old a purchased life annuity of {_rtp(_pl70['av'])} a year, "
            f"{_rtp(_pl70['av_cap'])} of it tax-free. Two UK insurers' quotes.")
PLR_SHORT = (f"{_pla_first(70, PLA_SINGLE[70])} {_pla_tax_words('Aviva', _pl70, 'av', 70)} "
             f"{_pla_tax_words('Canada Life', _pl70, 'cl', 70)}")
PLR_SOURCE = ("These are live quotes on " + RT_NICE + ", obtained by Raven Wealth, a trading style of Eadon & Co Ltd, "
              "which is authorised and regulated by the Financial Conduct Authority, on the AMS adviser annuity "
              "quotation system. The capital part and the tax are read from each insurer's own illustration of the "
              f"same date. Next update: {RT_NEXT}.")
PLR_WHAT = ("A purchased life annuity is an income for life that you buy from an insurance company with your own money, "
            "not with pension money. Part of each payment is your own capital coming back and is free of income tax. "
            "The tables on this page show ages 65 to 90 in five year steps, for one person and for a couple.")

PLR_FAQ = [
    ("What is a purchased life annuity?",
     "A purchased life annuity is an income for life that you buy from an insurance company with a lump sum of your "
     "own money, not with pension money. Purchased life annuity is often shortened to PLA. The money cannot be taken "
     "back once the purchased life annuity has been bought.",
     ["ittoia423", "pla_page"]),
    ("How much of a purchased life annuity is tax-free?",
     f"Each payment has two parts. The capital part is your own money coming back, and is free of income tax. The "
     f"income part is the rest, and is taxed as savings income. The capital part is worked out under tax law, from the "
     f"price paid and from life expectancy tables named in the law. The insurer does not choose the capital part. "
     + (f"The terms of each annuity count as well as the price and the age, because the law values that annuity's own "
        f"payments. Aviva's quotes include a one year guarantee and Canada Life's include none. At 65 both insurers' "
        f"illustrations show the same capital part, {_rtp(_plf[65]['av_cap'])} a year. At 90 Aviva's illustration "
        f"shows {_rtp(_plf[90]['av_cap'])} a year and Canada Life's shows {_rtp(_plf[90]['cl_cap'])}. "
        if RT_CLARIFY else "") +
     f"On {RT_NICE} the capital part of Aviva's income for one person ran from "
     f"{_rt_share(_plf[65]['av_cap'], _plf[65]['av'])} of the income at 65 to "
     f"{_rt_share(_plf[90]['av_cap'], _plf[90]['av'])} at 90. As a rule, the older the buyer, the bigger the capital "
     f"part.",
     ["ittoia717", "ittoia720", "ita18", "q_plr_2026_12", "pla_page"]),
    ("Why is Canada Life's tax-free share bigger than Aviva's at most ages?" if RT_CLARIFY
     else "Why is Canada Life's tax-free share bigger than Aviva's?",
     f"Because Canada Life's income is lower. At 65 both insurers' illustrations show the same capital part, "
     f"{_rtp(_plf[65]['av_cap'])} a year, for the same £100,000. Canada Life's income at 65 is "
     f"{_rtp(_plf[65]['cl'])} a year and Aviva's is {_rtp(_plf[65]['av'])} a year, so the same "
     f"{_rtp(_plf[65]['av_cap'])} is a bigger share of Canada Life's income. A bigger tax-free share does not mean "
     f"more money."
     + (f" The one exception in these tables is one person of 90, where the capital part is "
        f"{_rt_share(_plf[90]['av_cap'], _plf[90]['av'])} of Aviva's income and "
        f"{_rt_share(_plf[90]['cl_cap'], _plf[90]['cl'])} of Canada Life's income." if RT_CLARIFY else ""),
     ["ittoia720", "q_plr_2026_12"]),
    ("Why is all of Canada Life's income tax-free at some ages?",
     "For one person of 70, 75, 80 and 85, and for the couples aged 80 and 76, 85 and 81, and 90 and 86, Canada "
     "Life's income for the year is lower than the capital part shown on Aviva's illustration for the same age. "
     "Canada Life's illustration shows all of the income as the capital part, so no tax is taken off. At each of "
     "those ages Canada Life's income is still lower than Aviva's income after tax. It is not a general rule that a "
     "purchased life annuity is free of income tax.",
     ["ittoia720", "q_plr_2026_12"]),
    ("Why is Canada Life's income lower than Aviva's at most ages?",
     "The insurers have not said. Each insurer sets its own rates. Every figure on this page was read from the "
     "insurer's own illustration dated 28 December 2026, for the same price and the same ages. For one person of 90, "
     "Canada Life's income was higher than Aviva's.",
     ["q_plr_2026_12"]),
    ("Which insurers quoted purchased life annuity rates on 28 December 2026?",
     "Two insurers returned quotes on the quotation system: Aviva and Canada Life. Aviva's income was higher for one "
     "person at 65, 70, 75, 80 and 85 and for every couple. Canada Life's income was higher for one person at 90.",
     ["q_plr_2026_12"]),
    ("Are the two insurers' quotes like for like?",
     "Not exactly. No death benefits were asked for. Aviva's quotes said they include a one year guarantee and 90 day "
     "capital protection as standard. Canada Life's quotes include neither. A guarantee period can leave payments "
     "still to come after death. Capital protection pays a lump sum on death.",
     ["q_plr_2026_12"]),
    ("Why does this page name the insurers?",
     "So that each figure can be checked. The tables list both insurers that quoted, with the figure each insurer "
     "returned on the same terms on the same day. The tables do not recommend either insurer.",
     ["steve_rt_method"]),
    ("Is a purchased life annuity the same as a pension annuity?",
     "No. A pension annuity is bought with money that is still inside a pension, and a pension annuity paid to the "
     "person who built up the pension is taxed in full as pension income. A purchased life annuity is bought with "
     "money that is not in a pension, and only part of each payment is taxed.",
     ["itepa_p9", "ittoia717", "pla_page"]),
    ("What tax is taken off, and what changes on 6 April 2027?",
     "Each illustration takes 20% off the income part, the rate for the 2026 to 2027 tax year. The tax taken off may "
     "not be the final tax bill. Parliament has fixed 22% as the basic rate on savings income from 6 April 2027. "
     "Budget 2026 announced 24% from 6 April 2027, which is not yet law. The capital part stays free of income tax.",
     ["ita18", "fa2026s5", "budget2026_savings", "pla_page"]),
    ("Can a purchased life annuity reduce inheritance tax?",
     "When a purchased life annuity stops on death, HMRC normally counts nothing for the annuity in the estate, so the "
     "price paid is outside inheritance tax from the day of purchase, with no seven-year wait. Payments still to come "
     "under a guarantee period, and a lump sum under capital protection, do count. Aviva's quotes on this page "
     "include a one year guarantee and 90 day capital protection. Other rules can apply where life assurance is "
     "taken out on the same life as the annuity.",
     ["ihtm20633", "ihtm20634", "ihta263", "pla_page"]),
    ("Does a joint purchased life annuity need care for inheritance tax?",
     "It can. HMRC's manual says inheritance tax can come into play where two people buy one annuity together and one "
     "of them paid more than half of the price, is much older or is in poor health. Gifts between a husband and wife, "
     "or between civil partners, are usually exempt from inheritance tax.",
     ["ihtm20635", "ihta18", "pla_page"]),
    ("Are purchased life annuity rates the same for men and women?",
     "In these quotes, yes. On 28 December 2026 a woman of 70 got the same income from Aviva and from Canada Life as a "
     "man of 70, and the same split between capital and income on Aviva's illustration. Regulations made in 2012 "
     "removed the insurance exception from the Equality Act 2010, which covers England, Wales and Scotland, for "
     "contracts made on or after 21 December 2012.",
     ["q_plr_2026_12", "eqa2012"]),
    ("Is the income safe if the insurance company fails?",
     "The Financial Services Compensation Scheme protects annuities from insurance companies regulated in the UK by "
     "the Prudential Regulation Authority. Where the insurance company failed on or after 3 July 2015, the Financial "
     "Services Compensation Scheme covers 100% of an eligible annuity claim.",
     ["fscs_ins"]),
    ("How often is the table updated?", RT_UPDATE_ANSWER, ["steve_rt_method"]),
    ("Can I quote these figures?", _rt_cite(PLR_NAME), ["steve_rt_method"]),
]


def _pla_tables(table, joint):
    who = ("a couple, a man with a wife four years younger, full income paid while either is alive" if joint
           else "one person")
    first = "Ages (man and wife)" if joint else "Age"
    ta = _rt_table(
        f"Purchased life annuity rates on {RT_NICE}, {who}: {PLR_BASIS_SHORT}. Both insurers that quoted, pounds a "
        f"year, before tax and after 20% tax on the income part. Aviva's figures include a one year guarantee and "
        f"90 day capital protection as standard",
        [first, "Aviva: income a year", "Aviva: left a year after 20% tax on the income part",
         "Canada Life: income a year", "Canada Life: left a year after 20% tax on the income part"],
        [(_rt_label(k), _rtp(_plf[k]["av"]), _rtp(_plf[k]["av_after"]), _rtp(_plf[k]["cl"]), _rtp(_plf[k]["cl_after"]))
         for k in table], num=True)
    tb = _rt_table(
        f"The two parts of each purchased life annuity on {RT_NICE}, {who}: the capital part, free of income tax, and "
        f"the income part, which is taxed. From each insurer's own illustration, {PLR_BASIS_SHORT}, pounds a year",
        [first, "Aviva: capital part a year, free of income tax", "Aviva: income part a year, taxed",
         "Canada Life: capital part a year, free of income tax", "Canada Life: income part a year, taxed"],
        [(_rt_label(k), _rtp(_plf[k]["av_cap"]), f"£{_whole(_plf[k]['av']) - _whole(_plf[k]['av_cap']):,}",
          _rtp(_plf[k]["cl_cap"]), f"£{_whole(_plf[k]['cl']) - _whole(_plf[k]['cl_cap']):,}") for k in table],
        num=True)
    return ta, tb


def plr_csv():
    head = ["rates_date", "product", "lives", "age", "second_age", "insurer", "annual_income_gbp", "monthly_income_gbp",
            "capital_part_annual_gbp", "capital_part_pct_of_income", "annual_income_after_20pct_tax_on_income_part_gbp",
            "purchase_price_gbp", "basis", "source"]
    lines = [",".join(head)]
    for lives, table in (("one person", PLA_SINGLE), ("couple, 100% joint life", PLA_JOINT)):
        for k in table:
            f = _plf[k]
            a, b = (k if isinstance(k, tuple) else (k, ""))
            for n, p in (("Aviva", "av"), ("Canada Life", "cl")):
                note = "level; monthly in arrears; no death benefits asked for"
                if n == "Aviva":
                    note += "; Aviva's quote includes a one year guarantee and 90 day capital protection as standard"
                pct = (f[p + "_cap"] * 100 / f[p]).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
                lines.append(_rt_csv_line([
                    RT_DATE, "purchased life annuity", lives, a, b, n, _pence(f[p]), _pence(f[p] / 12),
                    _pence(f[p + "_cap"]), str(pct), _pence(f[p + "_after"]), 100000, note,
                    "live quotes obtained by Raven Wealth on the AMS adviser annuity quotation system; capital part "
                    "and tax from each insurer's own illustration"]))
    return "\n".join(lines) + "\n"


def plr_json():
    def rows(table):
        out = []
        for k, v in table.items():
            f = _plf[k]
            row = {"age": k[0], "second_age": k[1]} if isinstance(k, tuple) else {"age": k}
            for n, p in (("Aviva", "av"), ("Canada Life", "cl")):
                row[n] = {"annual_income_gbp": float(_pence(f[p])),
                          "capital_part_annual_gbp": float(_pence(f[p + "_cap"])),
                          "annual_income_after_20pct_tax_on_income_part_gbp": float(_pence(f[p + "_after"]))}
            row["sentence"] = _pla_first(k, v)
            out.append(row)
        return out
    return _rt_json({
        "name": f"{PLR_NAME}: {RT_MONTH}", "url": PLR_URL, "author": "Steve Hunt ACII TEP",
        "quotes_run_on": RT_DATE, "next_update": "2027-01-13", "currency": "GBP", "purchase_price_gbp": 100000,
        "basis": ("The buyer's own money, not pension money. Level income for life, paid monthly in arrears, no death "
                  "benefits asked for. Aviva's quotes include a one year guarantee and 90 day capital protection as "
                  "standard. Canada Life's quotes include neither. The capital part is free of income tax. The "
                  "after tax figure takes 20% off the income part, the rate each illustration uses."),
        "source": ("Live quotes obtained by Raven Wealth, a trading style of Eadon & Co Ltd (Financial Conduct "
                   "Authority firm reference number 816029), on the AMS adviser annuity quotation system. Capital part "
                   "and tax read from each insurer's own illustration dated 28 December 2026."),
        "insurers_that_quoted": ["Aviva", "Canada Life"],
        "one_person": rows(PLA_SINGLE),
        "couple_man_with_wife_four_years_younger_full_income_while_either_is_alive": rows(PLA_JOINT),
        "cite_as": f"Hunt, S. (2026). {PLR_NAME}: {RT_MONTH}. Inheritance Tax Explained. {PLR_URL}",
    })


def plr_page():
    ta, tb = _pla_tables(PLA_SINGLE, False)
    tc, td = _pla_tables(PLA_JOINT, True)
    f65, f90 = _plf[65], _plf[90]
    keyfacts = [
        ("Who quoted.", f"On {RT_NICE} two insurers gave purchased life annuity quotes: Aviva and Canada Life."),
        ("One person.", f"On {RT_NICE}, for £100,000, Aviva's purchased life annuity income ran from "
                        f"{_rtp(f65['av'])} a year at 65 to {_rtp(f90['av'])} a year at 90. Canada Life's ran from "
                        f"{_rtp(f65['cl'])} a year at 65 to {_rtp(f90['cl'])} a year at 90."),
        ("The tax-free part.", f"On Aviva's illustrations of {RT_NICE}, the capital part, which is free of income "
                               f"tax, was {_rt_share(f65['av_cap'], f65['av'])} of the income at 65 and "
                               f"{_rt_share(f90['av_cap'], f90['av'])} at 90. The capital part is worked out under "
                               f"tax law, not chosen by the insurer."),
        ("A couple.", f"On {RT_NICE}, for a man of 65 and his wife of 61, Aviva quoted {_rtp(_plf[(65, 61)]['av'])} a "
                      f"year and Canada Life {_rtp(_plf[(65, 61)]['cl'])} a year for £100,000, with the full income "
                      f"paid while either is alive."),
        ("Like for like.", "Aviva's purchased life annuity quotes include a one year guarantee and 90 day capital "
                           "protection as standard. Canada Life's quotes include neither."),
        ("Men and women.", f"On {RT_NICE} a woman of 70 got the same purchased life annuity figures as a man of 70 "
                           f"from both insurers."),
    ]
    note = ('<p class="note">Aviva\'s quotes include a one year guarantee and 90 day capital protection as standard. '
            'Canada Life\'s quotes include neither, so the two insurers\' figures are not exactly like for like. The '
            'tax taken off may not be the final tax bill. Figures are rounded to the nearest pound.</p>')
    body = f"""<h2 id="one-person">Purchased life annuity rates for one person, {esc(RT_MONTH)}</h2>
<p>Find the age. Each row shows both insurers' quotes on {RT_NICE}, and what is left after 20% tax is taken off the income part.</p>
{ta}
{_rt_downloads(PLR_CSV_NAME, PLR_JSON_NAME)}
<h3 id="tax-free-part-one-person">How much of each payment is tax-free for one person?</h3>
<p>Each payment from a purchased life annuity has a capital part, which is free of income tax, and an income part, which is taxed. The capital part is worked out under tax law, from the price paid and from life expectancy tables named in the law. The insurer does not choose the capital part.{RT_TERMS_NOTE} The figures in the table are read from each insurer's own illustration dated {RT_NICE}.</p>
{tb}
{note}
{sources_html(["q_plr_2026_12", "ittoia717", "ittoia720", "steve_rt_method"])}

{_rt_rows_html("each-age", "What does a purchased life annuity pay at each age?", PLR_ROW_QA_SINGLE, ["q_plr_2026_12", "steve_rt_method"])}

<h2 id="couple">Joint life purchased life annuity rates for a couple, {esc(RT_MONTH)}</h2>
<p>The joint life quotes were run for a man with a wife four years younger, buying one purchased life annuity between them. The full income is paid for as long as either of them is alive.</p>
{tc}
<h3 id="tax-free-part-couple">How much of each payment is tax-free for a couple?</h3>
{td}
{note}
{sources_html(["q_plr_2026_12", "ittoia717", "steve_rt_method"])}

{_rt_rows_html("each-couple", "What does a joint life purchased life annuity pay a couple at each age?", PLR_ROW_QA_JOINT, ["q_plr_2026_12", "steve_rt_method"])}"""
    basis = [
        f"Live quotes, obtained by Raven Wealth on the AMS adviser annuity quotation system on {RT_NICE}. Raven Wealth "
        f"is a trading style of Eadon & Co Ltd, which is authorised and regulated by the Financial Conduct Authority "
        f"(firm reference number 816029).",
        "The price is £100,000 of the buyer's own money, not pension money.",
        "Level income: the income stays the same each year.",
        "Paid monthly in arrears, at the end of each month.",
        "No death benefits were asked for. Aviva's quotes include a one year guarantee and 90 day capital protection "
        "as standard. Canada Life's quotes include neither.",
        "Standard terms: the quotation system does not take health details for a purchased life annuity.",
        f"One person: each age is the exact age on {RT_NICE}. The quotes were run for a man. At 70 a woman was also "
        f"quoted and got the same figures from both insurers.",
        "A couple: a man with a wife four years younger. The full income (100%) is paid for as long as either of "
        "them is alive.",
        "One postcode in Lincolnshire.",
        "Advised, with no adviser charge taken from the price. Aviva's quotes said they were run on Aviva's default "
        "terms.",
        "The capital part: Canada Life's illustration gives the capital part for the year. Aviva's illustration gives "
        "the monthly payment and the taxable part of the monthly payment, which Aviva calls the interest part. The "
        "capital part for the year is the monthly payment less the interest part, times 12.",
        "The figure after tax: each illustration takes 20% off the income part. Aviva's figure for the year is the "
        "monthly payment after tax, times 12.",
        "Two insurers returned quotes on the quotation system: Aviva and Canada Life.",
        "Figures on this page are rounded to the nearest pound. The CSV and JSON downloads carry the pence."
        + RT_ROUND_NOTE,
        "Rates change often, sometimes every day. These figures are not offers.",
    ]
    toc = [("short-answer", "Purchased life annuity rates: the short answer"), ("key-facts", "Key facts"),
           ("one-person", "Rates for one person"), ("tax-free-part-one-person", "How much is tax-free"),
           ("each-age", "What a purchased life annuity pays at each age"), ("couple", "Rates for a couple"),
           ("each-couple", "What a couple gets at each age"), ("basis", "How the quotes were run"),
           ("faq", "Questions and answers")]
    row_qa = PLR_ROW_QA_SINGLE + PLR_ROW_QA_JOINT
    ld = _rt_ld(
        PLR_SLUG, PLR_NAME, PLR_TITLE, PLR_DESC, PLR_SHORT,
        (f"Monthly UK purchased life annuity rates: the income a year that £100,000 of the buyer's own money buys, the "
         f"capital part that is free of income tax, and the income after 20% tax on the income part, for one person "
         f"aged 65 to 90 and for a couple, level, from live quotes and insurers' illustrations on {RT_NICE}. Aviva and "
         f"Canada Life."),
        (f"Live quotations obtained by Raven Wealth, a trading style of Eadon & Co Ltd (Financial Conduct Authority "
         f"firm reference number 816029), on the AMS adviser annuity quotation system on {RT_NICE}; capital part and "
         f"tax read from each insurer's own illustration of the same date"),
        [("Annual income", "GBP a year"), ("Capital part, free of income tax", "GBP a year"),
         ("Annual income after 20% tax on the income part", "GBP a year")],
        PLR_CSV_NAME, PLR_JSON_NAME, PLR_FAQ, row_qa, ["q_plr_2026_12", "steve_rt_method"],
        ("Purchased life annuity", "Annuity rates", "Income tax on annuities", "Inheritance tax"),
        ["purchased life annuity rates", "PLA rates", "purchased life annuity", "capital element",
         "tax-free part of a purchased life annuity", "annuity rates UK", "inheritance tax"])
    more = (f'<p>Read more: <a href="{PLA_PATH}">{esc(PLA_TITLE)}</a> &middot; '
            f'<a href="/{RT_HUB_SLUG}/">the {esc(RT_HUB_NAME)}: all four tables</a> &middot; '
            f'<a href="/{PAR_SLUG}/">pension annuity rates</a> &middot; '
            f'<a href="/equity-release-and-inheritance-tax/">equity release and inheritance tax</a></p>')
    disclaimer = (f"This page is education only. It is not advice, not a personal recommendation, and not an invitation "
                  f"to do business. The figures are illustrations from live quotes on {RT_NICE}, and they change often. "
                  f"The tables list both insurers that quoted and do not recommend either insurer. The law is described "
                  f"as at {RT_NICE}, and it can change. Nothing here takes account of your circumstances. Steve Hunt is "
                  f"an adviser with Raven Wealth, the firm that obtained the quotes.")
    return _rt_page(PLR_SLUG, PLR_NAME, PLR_TITLE, PLR_SEO_TITLE, PLR_DESC,
                    f"What does a purchased life annuity pay in {RT_MONTH}?",
                    [(_pla_first(70, PLA_SINGLE[70]), [_pla_tax_words("Aviva", _pl70, "av", 70),
                                                       _pla_tax_words("Canada Life", _pl70, "cl", 70)]),
                     PLR_WHAT, PLR_SOURCE],
                    keyfacts, ["q_plr_2026_12", "ittoia717", "ittoia720", "steve_rt_method"], toc, body, basis, PLR_FAQ, row_qa,
                    ["q_plr_2026_12", "steve_rt_method"], more, disclaimer, ld)


# ---------------------------------------------------------------------------
# Whole of life assurance rates
# ---------------------------------------------------------------------------
WLR_PATH = f"/{WLR_SLUG}/"
WLR_URL = f"{SITE}{WLR_PATH}"
WLR_TITLE = "Whole of life assurance (insurance) rates: what £1 million of cover costs a month"
WLR_SEO_TITLE = "Whole of life assurance (insurance) cost UK: December 2026"
WLR_CSV_NAME = f"whole-of-life-assurance-rates-{RT_YM}.csv"
WLR_JSON_NAME = f"whole-of-life-assurance-rates-{RT_YM}.json"
WLR_BASIS_SHORT = ("£1 million of cover, guaranteed premiums, never smoked, quoted before any health questions, "
                   "pounds a month")
WLR_FOLLOWS = "Aviva, Legal & General, Royal London and Zurich"
assert RT_WOL_AZ == ["Aviva", "Legal & General", "Royal London", "Zurich"]


def _wol_split(vals):
    got = sorted(((v, n) for n, v in zip(WOL_INS, vals) if v is not None), key=lambda t: (t[0], t[1]))
    none = sorted(n for n, v in zip(WOL_INS, vals) if v is None)
    assert len(got) >= 2 and got[0][0] < got[1][0], vals
    return got, none


def _wol_first(key, vals):
    got, _ = _wol_split(vals)
    low, low_n = got[0]
    money = f"{_rtpp(low)} a month ({_rtp(_dec(low) * 12)} a year), from {low_n}"
    lead = f"On {RT_NICE}, among the four UK insurers followed ({WLR_FOLLOWS}), the lowest quote for £1 million of"
    count = f"{_RT_N[len(got)].capitalize()} of the four insurers quoted."
    if isinstance(key, tuple):
        return (f"{lead} joint life second death whole of life assurance on a man of {key[0]} and his wife of "
                f"{key[1]}, neither of whom has ever smoked, was {money}. The £1 million is paid out when the second "
                f"of them dies. {count}")
    return (f"{lead} whole of life assurance on the life of one {key} year old who has never smoked was {money}. "
            f"{count}")


def _wol_answer(key, vals):
    got, none = _wol_split(vals)
    rest = got[1:]
    s = _wol_first(key, vals)
    s += (" The other quote: " if len(rest) == 1 else " The other quotes: ")
    s += _rt_join([f"{n} {_rtpp(v)} a month" for v, n in rest]) + "."
    if none:
        s += f" {_rt_join(none)} gave no quote on {RT_NICE}."
    s += (" Once a policy starts, its premiums are guaranteed not to change. The quotes were run before any health "
          "questions, so the premium a person is offered depends on the insurer's health checks, called medical "
          "underwriting.")
    return s


def _wol_q(key):
    if isinstance(key, tuple):
        return (f"What does £1 million of joint life second death whole of life assurance cost a couple aged "
                f"{key[0]} and {key[1]}?")
    return f"What does £1 million of whole of life assurance cost at {key}?"


WLR_ROW_QA_SINGLE = [(_wol_q(k), _wol_answer(k, v)) for k, v in WOL_SINGLE.items()]
WLR_ROW_QA_JOINT = [(_wol_q(k), _wol_answer(k, v)) for k, v in WOL_JL2D.items()]
_wl = {k: _wol_split(v)[0][0] for k, v in list(WOL_SINGLE.items()) + list(WOL_JL2D.items())}
# The words in the key facts and the answers below are written for these results. If a month's results differ, rewrite them.
assert [_wl[a][1] for a in (65, 70, 75, 80, 85)] == ["Aviva", "Zurich", "Zurich", "Royal London", "Royal London"]
assert all(_wl[k][1] == "Royal London" for k in WOL_JL2D)
assert all(v[WOL_INS.index("Legal & General")] is None for v in list(WOL_SINGLE.values()) + list(WOL_JL2D.values()))
assert [k for k, v in WOL_SINGLE.items() if v[WOL_INS.index("Zurich")] is None] == [85]
assert all(v[WOL_INS.index("Zurich")] is None for v in WOL_JL2D.values())
assert all(_wl[(a, a - 4)][0] < _wl[a][0] for a in (65, 70, 75, 80, 85))

WLR_DESC = (f"{RT_NICE}: £1 million of whole of life assurance (insurance) at 65, lowest quote {_rtpp(_wl[65][0])} a "
            f"month. Named UK insurers, ages 65 to 85.")
WLR_SHORT = (f"On {RT_NICE}, among the four UK insurers followed ({WLR_FOLLOWS}), the lowest quote for £1 million of "
             f"whole of life assurance (sometimes referred to as whole of life insurance) on the life of one 65 year "
             f"old who has never smoked was {_rtpp(_wl[65][0])} a month ({_rtp(_dec(_wl[65][0]) * 12)} a year), from "
             f"{_wl[65][1]}. For a man of 65 and his wife of 61, with the £1 million paid out when the second of them "
             f"dies, the lowest quote was {_rtpp(_wl[(65, 61)][0])} a month "
             f"({_rtp(_dec(_wl[(65, 61)][0]) * 12)} a year), from {_wl[(65, 61)][1]}. Once a policy starts, its "
             f"premiums are guaranteed not to change. The quotes were run before any health questions, so the premium "
             f"a person is offered depends on the insurer's health checks.")
WLR_SOURCE = ("These are live quotes on " + RT_NICE + ", obtained by Tuto Money Limited, which is authorised and "
              "regulated by the Financial Conduct Authority, on the iPipeline SolutionBuilder adviser quotation system. "
              f"This page follows four insurers: {WLR_FOLLOWS}. Aviva, Royal London and Zurich quoted for one person. "
              "Aviva and Royal London quoted for a couple. Legal & General gave no quote. "
              f"Next update: {RT_NEXT}.")
WLR_WHAT = ("Whole of life assurance pays a fixed sum, called the sum assured, when the person insured dies, whenever "
            "that is, provided the premiums have been paid. The tables on this page show ages 65 to 85 in five year "
            "steps, for one person and for a couple.")

# 29 December 2026, asked for by Kim Bascombe (Tuto Money Limited) by email at 08:50 and actioned on Steve's
# instruction at 11:11: a further note straight after the quotes. RT_AGENCY_NOTE=0 rebuilds the page without it.
RT_AGENCY_NOTE = os.environ.get("RT_AGENCY_NOTE", "1") == "1"
WLR_AGENCY_NOTE = ("These quotes are for illustration only and are not advice. A quote in the tables does not "
                   "mean that Tuto Money Limited holds an active agency with that insurer. An agency is the "
                   "agreement an adviser firm needs with an insurer before the firm can arrange that insurer's "
                   "policies.")

WLR_FAQ = [
    ("What is whole of life assurance?",
     "Whole of life assurance pays a fixed sum, called the sum assured, when the person insured dies, whenever that "
     "is, provided the premiums have been paid. Whole of life assurance is sometimes referred to as whole of life "
     "insurance.",
     ["mh_life", "wol_guide_page"]),
    ("How much is £1 million of whole of life insurance?",
     f"Whole of life insurance is another name for whole of life assurance. On {RT_NICE}, among the four UK insurers "
     f"followed ({WLR_FOLLOWS}), the lowest quote for £1 million of cover on one person who has never smoked was "
     f"{_rtpp(_wl[65][0])} a month at 65, {_rtpp(_wl[70][0])} a month at 70, {_rtpp(_wl[75][0])} a month at 75, "
     f"{_rtpp(_wl[80][0])} a month at 80 and {_rtpp(_wl[85][0])} a month at 85. The quotes were run before any "
     f"health questions, so the premium a person is offered depends on the insurer's health checks.",
     ["q_wlr_2026_12", "steve_rt_method"]),
    ("What does guaranteed premium mean?",
     "On a guaranteed policy, the premium and the payout are both fixed when the policy starts. On a reviewable "
     "policy, the insurer can ask for a higher premium or offer a lower payout at each review. Every quote on this "
     "page is for guaranteed premiums.",
     ["fos", "mh_life", "q_wlr_2026_12"]),
    ("Which insurers quoted whole of life assurance on 28 December 2026?",
     "For one person, Aviva, Royal London and Zurich quoted at 65, 70, 75 and 80, and Aviva and Royal London quoted "
     "at 85. For a couple on a joint life second death basis, Aviva and Royal London quoted at every pair of ages. "
     "Legal & General gave no quote.",
     ["q_wlr_2026_12"]),
    ("Does this page show every insurer?",
     f"No. This page follows the same four insurers each month: {WLR_FOLLOWS}. Other insurers on the quotation system, "
     f"such as Vitality, are not in the tables. So the lowest quote on this page means the lowest of these four "
     f"insurers on the day, not the lowest in the UK.",
     ["steve_rt_method"]),
    ("Why is there no Legal & General figure, and no Zurich figure in some rows?",
     "Legal & General returned 'We are not currently able to quote for this product' on every quote. Zurich returned "
     "no quote at 85, where the quotation system said the age at the start of the policy is not supported, and no "
     "joint life second death quote, where the quotation system said joint life second death quotes are not "
     "supported. " + RT_NOQUOTE_NOTE,
     ["q_wlr_2026_12"]),
    ("Why does this page name the insurers?",
     "So that each figure can be checked. The tables list the four insurers this page follows, with the figure each "
     "insurer returned on the same terms on the same day. The tables do not recommend any insurer.",
     ["steve_rt_method"]),
    ("Would I pay the premium shown?",
     "Not necessarily. The quotes were run before any health questions, at standard rates for a person who has never "
     "smoked. Cover of this size needs health checks by the insurer, called medical underwriting, so age and health "
     "affect both the price and whether cover is offered.",
     ["q_wlr_2026_12", "wol_guide_page"]),
    ("Is single life or joint life second death cover cheaper?",
     f"On {RT_NICE} the joint life second death quotes were lower each month than the single life quotes at every age "
     f"in the tables. At 65 the lowest single life quote was {_rtpp(_wl[65][0])} a month, and the lowest joint life "
     f"second death quote for a man of 65 and his wife of 61 was {_rtpp(_wl[(65, 61)][0])} a month. Single life cover "
     f"pays out when the one person insured dies. Joint life second death cover pays out only when the second of the "
     f"two dies. The article 'Single life or joint life second death?' on this website compares the two.",
     ["q_wlr_2026_12", "svj_page"]),
    ("Do the premiums include commission?",
     "Yes. The quotes were run on the quotation system's default commission setting, so the premiums shown include "
     "commission paid by the insurer to the adviser firm.",
     ["q_wlr_2026_12"]),
    ("Are whole of life premiums the same for men and women?",
     "In these quotes, yes. On 28 December 2026 a woman of 65 got the same single life figure as a man of 65 from "
     "every insurer that quoted. Regulations made in 2012 removed the insurance exception from the Equality Act 2010, "
     "which covers England, Wales and Scotland, for contracts made on or after 21 December 2012.",
     ["q_wlr_2026_12", "eqa2012"]),
    ("How does whole of life assurance help with inheritance tax?",
     "The payout can give a family money to help meet an inheritance tax bill. A suitable trust can keep the policy outside the "
     "estate of the person insured. "
     + ("Premiums paid on a policy held in trust are gifts for inheritance tax" if RT_CLARIFY
        else "The premiums are gifts for inheritance tax") +
     ", so each premium needs an exemption or counts as a lifetime gift. "
     "The whole of life assurance guide on this website answers these questions with the law.",
     ["wol_guide_page"]),
    ("What happens if the insurer fails?",
     "The Financial Services Compensation Scheme lists eligible whole of life assurance claims among those it protects "
     "at 100%. To be eligible, the insurer that failed must have been regulated by the Prudential Regulation "
     "Authority.",
     ["fscs_ins"]),
    ("How often is the table updated?", RT_UPDATE_ANSWER, ["steve_rt_method"]),
    ("Can I quote these figures?", _rt_cite(WLR_NAME), ["steve_rt_method"]),
]


def _wol_tables(table, joint):
    who = ("joint life second death, a man with a wife four years younger, paid out when the second of them dies"
           if joint else "single life, one person")
    first = "Ages (man and wife)" if joint else "Age"
    t1 = _rt_table(
        f"Whole of life assurance on {RT_NICE}, {who}: {WLR_BASIS_SHORT}. The lowest quote among the four insurers "
        f"this page follows",
        [first, "Insurer with the lowest quote", "Lowest quote: a month", "The same quote: a year",
         "Insurers that quoted"],
        [(_rt_label(k), (_wol_split(v)[0][0][1],), _rtpp(_wol_split(v)[0][0][0]), _rtp(_dec(_wol_split(v)[0][0][0]) * 12),
          f"{len(_wol_split(v)[0])} of {len(WOL_INS)}") for k, v in table.items()])
    t2 = _rt_table(
        f"Every insurer's whole of life quote on {RT_NICE}, {who}: {WLR_BASIS_SHORT}. Insurers in A to Z order",
        [first] + [f"{n}: a month" for n in RT_WOL_AZ],
        [tuple([_rt_label(k)] + [(_rtpp(v[WOL_INS.index(n)]) if v[WOL_INS.index(n)] is not None else "No quote")
                                 for n in RT_WOL_AZ]) for k, v in table.items()], num=True)
    return t1, t2


def wlr_csv():
    head = ["rates_date", "product", "lives", "age", "second_age", "insurer", "status", "monthly_premium_gbp",
            "annual_premium_gbp", "lowest_of_the_four_insurers_followed", "sum_assured_gbp", "basis", "source"]
    lines = [",".join(head)]
    for lives, table in (("single life", WOL_SINGLE), ("joint life second death", WOL_JL2D)):
        for k, v in table.items():
            low_n = _wol_split(v)[0][0][1]
            a, b = (k if isinstance(k, tuple) else (k, ""))
            for n in RT_WOL_AZ:
                x = v[WOL_INS.index(n)]
                lines.append(_rt_csv_line([
                    RT_DATE, "whole of life assurance", lives, a, b, n, "quoted" if x is not None else "no quote",
                    _pence(x) if x is not None else "", _pence(_dec(x) * 12) if x is not None else "",
                    "yes" if n == low_n else "no", 1000000,
                    "guaranteed premiums; level cover; monthly premiums; never smoked; quoted before any health "
                    "questions; default commission",
                    "live quotes obtained by Tuto Money on the iPipeline SolutionBuilder adviser quotation system"]))
    return "\n".join(lines) + "\n"


def wlr_json():
    def rows(table):
        out = []
        for k, v in table.items():
            got, none = _wol_split(v)
            row = {"age": k[0], "second_age": k[1]} if isinstance(k, tuple) else {"age": k}
            row["lowest_quote_of_the_four_insurers_followed"] = {"insurer": got[0][1],
                                                                 "monthly_premium_gbp": float(_pence(got[0][0]))}
            row["quotes_monthly_premium_gbp"] = {n: (float(_pence(v[WOL_INS.index(n)]))
                                                     if v[WOL_INS.index(n)] is not None else None) for n in RT_WOL_AZ}
            row["no_quote"] = none
            row["sentence"] = _wol_first(k, v)
            out.append(row)
        return out
    return _rt_json({
        "name": f"{WLR_NAME}: {RT_MONTH}", "url": WLR_URL, "author": "Steve Hunt ACII TEP",
        "quotes_run_on": RT_DATE, "next_update": "2027-01-13", "currency": "GBP", "sum_assured_gbp": 1000000,
        "basis": ("Whole of life assurance, guaranteed premiums, level cover of £1,000,000, monthly premiums, never "
                  "smoked, quoted before any health questions, default commission. A real premium depends on medical "
                  "underwriting."),
        "source": ("Live quotes obtained by Tuto Money Limited (Financial Conduct Authority firm reference number "
                   "492514) on the iPipeline SolutionBuilder adviser quotation system."),
        "insurers_followed": RT_WOL_AZ,
        "null_means": "no quote returned to this firm on this quotation system on this date",
        "single_life_one_person": rows(WOL_SINGLE),
        "joint_life_second_death_man_with_wife_four_years_younger": rows(WOL_JL2D),
        "cite_as": f"Hunt, S. (2026). {WLR_NAME}: {RT_MONTH}. Inheritance Tax Explained. {WLR_URL}",
    })


def wlr_page():
    t1, t2 = _wol_tables(WOL_SINGLE, False)
    t3, t4 = _wol_tables(WOL_JL2D, True)
    keyfacts = [
        ("One person.", f"On {RT_NICE}, among the four insurers followed, the lowest quote for £1 million of whole of "
                        f"life assurance ran from {_rtpp(_wl[65][0])} a month at 65 to {_rtpp(_wl[85][0])} a month at "
                        f"85."),
        ("A couple.", f"On {RT_NICE}, on a joint life second death basis, the lowest quote for £1 million of cover ran "
                      f"from {_rtpp(_wl[(65, 61)][0])} a month for a man of 65 and his wife of 61 to "
                      f"{_rtpp(_wl[(85, 81)][0])} a month at 85 and 81."),
        ("Who quoted.", f"On {RT_NICE}, of the four insurers followed, Aviva, Royal London and Zurich quoted for one "
                        f"person up to 80. Aviva and Royal London quoted at 85 and for every couple. Legal & General "
                        f"gave no quote."),
        ("Lowest quote.", f"On {RT_NICE} the lowest of the quotes for one person came from Aviva at 65, Zurich at 70 "
                          f"and 75, and Royal London at 80 and 85. For every couple the lowest quote came from Royal "
                          f"London."),
        ("Before health questions.", "The quotes are standard rates for a person who has never smoked. A real premium "
                                     "depends on the insurer's health checks, called medical underwriting."),
        ("Guaranteed premiums.", "Every quote is for a policy whose premiums are guaranteed not to change once the "
                                 "policy starts."),
    ]
    note = (f'<p class="note">{esc(RT_NOQUOTE_NOTE)} The quotes were run before any health questions. Monthly '
            f'premiums are shown to the penny. Yearly figures are 12 monthly premiums, rounded to the nearest pound.</p>')
    agency = f'\n<p class="note">{esc(WLR_AGENCY_NOTE)}</p>' if RT_AGENCY_NOTE else ''
    body = f"""<h2 id="one-person">Whole of life assurance on one life: £1 million of cover, {esc(RT_MONTH)}</h2>
<p>Find the age. Each row shows the lowest quote on {RT_NICE} among the four insurers this page follows, and the insurer that gave the lowest quote. Single life cover pays out when the one person insured dies.</p>
{t1}
{_rt_downloads(WLR_CSV_NAME, WLR_JSON_NAME)}
<h3 id="every-insurer-one-person">Every insurer's whole of life quote for one person</h3>
<p>The same quotes, insurer by insurer, in A to Z order. Every insurer was asked on the same terms on the same day.</p>
{t2}
{note}{agency}
{sources_html(["q_wlr_2026_12", "steve_rt_method"])}

{_rt_rows_html("each-age", "What does £1 million of whole of life assurance cost at each age?", WLR_ROW_QA_SINGLE, ["q_wlr_2026_12", "steve_rt_method"])}

<h2 id="couple">Joint life second death: £1 million of cover for a couple, {esc(RT_MONTH)}</h2>
<p>The joint life second death quotes were run for a man with a wife four years younger. Joint life second death cover pays out once, when the second of the two dies.</p>
{t3}
<h3 id="every-insurer-couple">Every insurer's whole of life quote for a couple</h3>
{t4}
{note}{agency}
{sources_html(["q_wlr_2026_12", "steve_rt_method"])}

{_rt_rows_html("each-couple", "What does £1 million of joint life second death cover cost a couple at each age?", WLR_ROW_QA_JOINT, ["q_wlr_2026_12", "steve_rt_method"])}"""
    basis = [
        f"Live quotes, obtained by Tuto Money Limited on the iPipeline SolutionBuilder adviser quotation system on "
        f"{RT_NICE}. Tuto Money Limited is authorised and regulated by the Financial Conduct Authority (firm reference "
        f"number 492514).",
        "Whole of life assurance. The payout, called the sum assured, is £1,000,000 and stays the same.",
        "Guaranteed premiums, paid monthly. No waiver of premium.",
        "Never smoked.",
        "Quoted before any health questions. A real premium depends on the insurer's health checks, called medical "
        "underwriting.",
        "One person: each age is the age at the last birthday, with the birthday on 6 October. The quotes were run for "
        "a man. At 65 a woman was also quoted and got the same figure from every insurer that quoted.",
        "A couple: joint life second death, a man with a wife four years younger, both with a birthday on 6 October.",
        "Commission: the quotation system's default setting. The premiums shown include commission paid by the insurer "
        "to the adviser firm.",
        f"This page follows four insurers: {WLR_FOLLOWS}. Other insurers on the quotation system, such as Vitality, "
        f"are not in the tables.",
        RT_NOQUOTE_NOTE,
        "Monthly premiums are shown to the penny. Yearly figures are 12 monthly premiums, rounded to the nearest "
        "pound.",
        "Premiums change. These figures are not offers.",
    ]
    toc = [("short-answer", "Whole of life assurance rates: the short answer"), ("key-facts", "Key facts"),
           ("one-person", "£1 million of cover on one life"), ("each-age", "What £1 million of cover costs at each age"),
           ("couple", "Joint life second death for a couple"), ("each-couple", "What a couple pays at each age"),
           ("basis", "How the quotes were run"), ("faq", "Questions and answers")]
    row_qa = WLR_ROW_QA_SINGLE + WLR_ROW_QA_JOINT
    ld = _rt_ld(
        WLR_SLUG, WLR_NAME, WLR_TITLE, WLR_DESC, WLR_SHORT,
        (f"Monthly UK whole of life assurance premiums for £1 million of cover: single life at ages 65 to 85 and joint "
         f"life second death for a couple (a man with a wife four years younger), guaranteed premiums, never smoked, "
         f"quoted before any health questions, from live quotes on {RT_NICE}. Four insurers followed: {WLR_FOLLOWS}."),
        (f"Live quotations obtained by Tuto Money Limited (Financial Conduct Authority firm reference number 492514) "
         f"on the iPipeline SolutionBuilder adviser quotation system on {RT_NICE}, standard rates before underwriting, "
         f"four insurers followed"),
        [("Monthly premium, single life", "GBP a month"), ("Monthly premium, joint life second death", "GBP a month")],
        WLR_CSV_NAME, WLR_JSON_NAME, WLR_FAQ, row_qa, ["q_wlr_2026_12", "steve_rt_method"],
        ("Whole of life assurance", "Whole of life insurance", "Life insurance premiums", "Inheritance tax"),
        ["whole of life assurance", "whole of life insurance cost", "whole of life insurance quotes",
         "£1 million life insurance", "joint life second death", "inheritance tax", "life insurance for inheritance tax"])
    more = (f'<p>Read more: <a href="/whole-of-life-assurance/guide/">the guide, Whole of life assurance: every question '
            f'answered</a> &middot; <a href="{SVJ_PATH}">{esc(SVJ_TITLE)}</a> &middot; '
            f'<a href="/whole-of-life-assurance/">the whole of life assurance video and transcript</a> &middot; '
            f'<a href="/{RT_HUB_SLUG}/">the {esc(RT_HUB_NAME)}: all four tables</a></p>')
    disclaimer = (f"This page is education only. It is not advice, not a personal recommendation, and not an invitation "
                  f"to do business. The figures are illustrations from live quotes on {RT_NICE}, run before any health "
                  f"questions, and they change. The tables list the four insurers this page follows and do not "
                  f"recommend any insurer. The law is described as at {RT_NICE}, and it can change. Nothing here takes "
                  f"account of your circumstances. Steve Hunt is an adviser with Tuto Money, the firm that obtained "
                  f"the quotes.")
    return _rt_page(WLR_SLUG, WLR_NAME, WLR_TITLE, WLR_SEO_TITLE, WLR_DESC,
                    f"What does £1 million of whole of life assurance cost in {RT_MONTH}?",
                    [WLR_SHORT, WLR_WHAT, WLR_SOURCE], keyfacts, ["q_wlr_2026_12", "steve_rt_method"], toc, body, basis,
                    WLR_FAQ, row_qa, ["q_wlr_2026_12", "steve_rt_method"], more, disclaimer, ld)


# ---------------------------------------------------------------------------
# The index page
# ---------------------------------------------------------------------------
RTH_PATH = f"/{RT_HUB_SLUG}/"
RTH_URL = f"{SITE}{RTH_PATH}"
RTH_TITLE = "UK annuity and whole of life rates: the Rates Monitor"
RTH_SEO_TITLE = "UK annuity and whole of life rates: December 2026"
RTH_DESC = ("Four UK rate tables from live quotes, updated monthly: pension, nominees' and purchased life annuities, "
            "and £1 million of whole of life assurance.")
_nar65 = next(r for r in NAR_ROWS if r[0] == 65)
_nar70 = next(r for r in NAR_ROWS if r[0] == 70)
RTH_LEAD = (f"The {RT_HUB_NAME} is four tables of live insurance company quotes, published each month by Steve Hunt "
            f"ACII TEP. Here is one figure from each table for a 70 year old, in {RT_MONTH}.")
_p70 = _pa_tops[70]
RTH_BULLETS = [
    (f"Pension annuity, bought with pension money: on {RT_NICE}, £100,000 could buy a 70 year old {_rtp(_p70[0])} a "
     f"year for life, the highest of the five quotes obtained, from {_p70[1]}."),
    (f"Purchased life annuity, bought with a person's own money, not pension money: on {RT_NICE}, £100,000 could buy a "
     f"70 year old {_rtp(_pl70['av'])} a year for life from Aviva, with {_rtp(_pl70['av_cap'])} of the "
     f"{_rtp(_pl70['av'])} free of income tax, or {_rtp(_pl70['cl'])} a year from Canada Life, all of it free of "
     f"income tax."),
    (f"Nominees' annuity, a pension annuity that carries on to a grown-up son or daughter: on {NAR_RATES_NICE}, "
     f"£500,000 of pension money could buy a father of 70 {_p(_nar70[2])} a year, with the same {_p(_nar70[2])} a "
     f"year carrying on to his daughter of 40 for life. {_p(_nar70[2])} a year from £500,000 is "
     f"{_p(_per100k(_nar70[2]))} a year for each £100,000."),
    (f"Whole of life assurance: on {RT_NICE}, among the four UK insurers followed ({WLR_FOLLOWS}), the lowest quote "
     f"for £1 million of cover on one 70 year old who has never smoked was {_rtpp(_wl[70][0])} a month, from "
     f"{_wl[70][1]}, before any health questions."),
]
RTH_SHORT = RTH_LEAD + " " + " ".join(RTH_BULLETS)

RTH_FAQ = [
    (f"What is the {RT_HUB_NAME}?",
     f"The {RT_HUB_NAME} is a set of four rate tables on Inheritance Tax Explained, written by Steve Hunt ACII TEP. "
     f"Each table shows the figures that live insurance company quotes returned on one day, on terms set out on the "
     f"page, and each table is updated once a month.",
     ["steve_rt_method"]),
    ("Who runs the quotes?",
     "The annuity quotes are obtained by Raven Wealth, a trading style of Eadon & Co Ltd, on the AMS adviser annuity "
     "quotation system. The whole of life quotes are obtained by Tuto Money Limited on the iPipeline SolutionBuilder "
     "adviser quotation system. Eadon & Co Ltd and Tuto Money Limited are authorised and regulated by the Financial "
     "Conduct Authority. Steve Hunt is an adviser with Raven Wealth and with Tuto Money.",
     ["steve_rt_method"]),
    ("Are these the best rates in the UK?",
     "No. No table can show the best rates in the UK. Each table shows the highest income or the lowest premium "
     "that came back to the firm on one day, from the insurers asked, on standard terms. Another firm, another "
     "insurer, health details or another day can give a different figure.",
     ["steve_rt_method"]),
    ("Are the insurers named?",
     "The pension annuity, purchased life annuity and whole of life tables name the insurer beside each figure, so "
     "that each figure can be checked. The nominees' annuity table shows the higher of two insurers' quotes without "
     "naming the insurers. No table recommends an insurer.",
     ["steve_rt_method"]),
    ("How often are the tables updated?",
     f"Once a month. From January 2027 the tables are updated on the second Wednesday of each month, and each "
     f"table shows the day the quotes were run. The next update is due on {RT_NEXT}. Each past month's figures will "
     f"stay on the website at their own address.",
     ["steve_rt_method"]),
    ("Can I quote these figures?", _rt_cite(RT_HUB_NAME, hub=True), ["steve_rt_method"]),
]


def rth_ld():
    url = RTH_URL
    parts = [(PAR_NAME, PAR_URL), (NAR_NAME, NAR_URL), (PLR_NAME, PLR_URL), (WLR_NAME, WLR_URL)]
    page = {
        "@type": ["CollectionPage", "WebPage"], "@id": url, "url": url, "name": RTH_TITLE, "headline": RTH_TITLE,
        "description": RTH_DESC, "abstract": RTH_SHORT, "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"}, "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": RT_PUBLISHED, "dateModified": RT_PUBLISHED,
        "publishingPrinciples": CORRECTIONS_URL,
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Annuity rates", "Pension annuity", "Nominees' annuity", "Purchased life annuity",
                   "Whole of life assurance", "Inheritance tax")],
        "hasPart": [{"@type": "WebPage", "@id": u, "name": f"{n}", "url": u} for n, u in parts],
        "mainEntity": {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "url": u} for i, (n, u) in enumerate(parts)]},
    }
    faqld = {"@type": "FAQPage", "@id": f"{url}#faq",
             "mainEntity": [{"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": a,
                                                "citation": [source_ld(k) for k in ks]}} for q, a, ks in RTH_FAQ]}
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, faqld]}


def rth_page():
    assert len(RTH_SEO_TITLE) <= 60 and len(RTH_DESC) <= 155, (len(RTH_SEO_TITLE), len(RTH_DESC))
    published = nice_date(date.fromisoformat(RT_PUBLISHED))
    pj65, pj70 = _pa_topj[(65, 61)], _pa_topj[(70, 66)]
    p70 = _pa_tops[70]
    f65 = _plf[65]
    unnamed = ("Not named: the higher of two insurers",)
    rows_a = [
        ("Pension annuity, one person, £100,000", _rtp(_pa65[0]), (_pa65[1],), _rtp(p70[0]), (p70[1],)),
        ("Pension annuity, a couple, £100,000: the man is the age shown and his wife is four years younger",
         _rtp(pj65[0]), (pj65[1],), _rtp(pj70[0]), (pj70[1],)),
        (f"Nominees' annuity, for each £100,000: the father is the age shown and his daughter is 40. Worked out from "
         f"£500,000 quotes run on {NAR_RATES_NICE}",
         _p(_per100k(_nar65[2])), unnamed, _p(_per100k(_nar70[2])), unnamed),
        ("Purchased life annuity, one person, £100,000, Aviva", _rtp(f65["av"]), ("Aviva",), _rtp(_pl70["av"]),
         ("Aviva",)),
        ("Purchased life annuity, one person, £100,000, Canada Life", _rtp(f65["cl"]), ("Canada Life",),
         _rtp(_pl70["cl"]), ("Canada Life",)),
    ]
    rows_w = [
        ("One person, £1 million of cover: the lowest quote among the four insurers followed", _rtpp(_wl[65][0]),
         (_wl[65][1],), _rtpp(_wl[70][0]), (_wl[70][1],)),
        ("A couple, £1 million of cover paid out on the second death: the man is the age shown and his wife is four "
         "years younger. The lowest quote among the four insurers followed",
         _rtpp(_wl[(65, 61)][0]), (_wl[(65, 61)][1],), _rtpp(_wl[(70, 66)][0]), (_wl[(70, 66)][1],)),
    ]
    table = _rt_table(
        f"Annuity rates at a glance, {RT_MONTH}: income a year, before income tax, at 65 and at 70. Quotes run on "
        f"{RT_NICE}, except the nominees' annuity quotes, which were run on {NAR_RATES_NICE}",
        ["Annuity: income a year", "Aged 65", "Insurer at 65", "Aged 70", "Insurer at 70"], rows_a, num=True)
    table += "\n" + _rt_table(
        f"Whole of life assurance at a glance, {RT_MONTH}: premium a month for £1 million of cover, never smoked, "
        f"before any health questions, at 65 and at 70. Quotes run on {RT_NICE}",
        ["Whole of life assurance: premium a month", "Aged 65", "Insurer at 65", "Aged 70", "Insurer at 70"], rows_w,
        num=True)
    cards = [
        (PAR_PATH, PAR_NAME, "Pension annuity rates",
         [_pa_first(65, PA_SINGLE[65]), _pa_first(70, PA_SINGLE[70]), _pa_first((65, 61), PA_JOINT[(65, 61)])],
         "Ages 60 to 90, one person and a couple. Six insurers asked, each named with its figure."),
        (NAR_PATH, NAR_NAME, "Nominees' annuity rates",
         [f"{_nar_row_sentence(r)} Divided by five, the level income is {_p(_per100k(r[2]))} a year for each "
          f"£100,000 of pension money ({_pct(r[2])})." for r in (_nar65, _nar70)],
         f"Six pairs of ages, with a level income and with an income that rises each year in line with the Retail "
         f"Prices Index. The higher of the two insurers' quotes, run on {NAR_RATES_NICE}. Both insurers paid a little "
         f"less to a father of 70 than to a father of 65 with a daughter of 40, and the nominees' annuity page says "
         f"why."),
        (PLR_PATH, PLR_NAME, "Purchased life annuity rates",
         [_pla_first(70, PLA_SINGLE[70]) + " " + _pla_tax_words("Aviva", _pl70, "av", 70) + " "
          + _pla_tax_words("Canada Life", _pl70, "cl", 70),
          _pla_first((70, 66), PLA_JOINT[(70, 66)])],
         "Ages 65 to 90, one person and a couple, with the part of each payment that is free of income tax."),
        (WLR_PATH, WLR_NAME, "Whole of life assurance rates",
         [_wol_first(65, WOL_SINGLE[65]), _wol_first(70, WOL_SINGLE[70]), _wol_first((65, 61), WOL_JL2D[(65, 61)])],
         "£1 million of cover, ages 65 to 85, single life and joint life second death. Four insurers followed."),
    ]
    cards_html = "\n".join(
        f'<h2 id="{slugify(h)}"><a href="{p}">{esc(h)}</a>, {esc(RT_MONTH)}</h2>\n'
        + "\n".join(f"<p>{esc(s)}</p>" for s in ss)
        + f'\n<p class="note">{esc(what)} <a href="{p}">See the {esc(n)}</a>.</p>'
        for p, n, h, ss, what in cards)
    faq_html = "\n".join(f'<h3 id="{slugify(q)}">{esc(q)}</h3>\n<p>{esc(a_)}</p>\n{sources_html(ks)}' for q, a_, ks in RTH_FAQ)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(RTH_SEO_TITLE)}</title>
<meta name="description" content="{esc(RTH_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{RTH_URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(RTH_TITLE)}">
<meta property="og:description" content="{esc(RTH_DESC)}">
<meta property="og:url" content="{RTH_URL}">
<meta property="og:locale" content="en_GB">
<meta property="article:published_time" content="{RT_PUBLISHED}">
<meta property="article:modified_time" content="{RT_PUBLISHED}">
<meta name="twitter:card" content="summary">
<style>{CSS}{ACC_CSS}{NAR_CSS}{RT_CSS}</style>
{ld_script(rth_ld())}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">{esc(RT_HUB_NAME)} &middot; {esc(RT_MONTH)}</p>
<h1>{esc(RTH_TITLE)}, {esc(RT_MONTH)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a> &middot; Next update {RT_NEXT}</p>

<section class="answer" id="short-answer">
<h2>UK annuity rates and whole of life rates in {esc(RT_MONTH)}: the short answer</h2>
<p>{esc(RTH_LEAD)}</p>
<ul>
{chr(10).join(f"<li>{esc(b)}</li>" for b in RTH_BULLETS)}
</ul>
<p>The annuity quotes are obtained by Raven Wealth, a trading style of Eadon &amp; Co Ltd, and the whole of life quotes by Tuto Money Limited. Eadon &amp; Co Ltd and Tuto Money Limited are authorised and regulated by the Financial Conduct Authority. Every figure is dated, and each table sets out the terms the quotes were run on. Next update: {RT_NEXT}.</p>
</section>
<p class="byline">Steve Hunt ACII TEP is a Chartered Insurance Risk Manager and a Trust and Estate Practitioner, in the industry since 1980. <a href="{ABOUT_PATH}">About Steve, and where to check his qualifications</a>. Published {published}.</p>

<h2 id="at-a-glance">The four tables at a glance, {esc(RT_MONTH)}</h2>
<p>One figure from each table, at 65 and at 70. Each table has more ages and a full sentence for every row. Three of the four tables name the insurers.</p>
{table}
{sources_html(["q_par_2026_12", "q_nar_2026_12", "q_plr_2026_12", "q_wlr_2026_12", "steve_rt_method"])}

{cards_html}

<p class="next">Next update: {RT_NEXT}.</p>

<h2 id="faq">Questions and answers</h2>
{faq_html}
</article>
{author_box(RT_HUB_SLUG)}
<p class="disclaimer">This page is education only. It is not advice, not a personal recommendation, and not an invitation to do business. The figures are illustrations from live quotes on the dates shown, and they change often. No table recommends an insurer. Nothing here takes account of your circumstances. Steve Hunt is an adviser with Raven Wealth and with Tuto Money, the firms that obtained the quotes.</p>
</main>
{footer_html()}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Links to the new tables from the pages people and AI assistants land on first
# ---------------------------------------------------------------------------
def rt_latest_html(kind):
    """A 'latest rates' box for a guide, article or video page. Nothing is shown until the tables are published."""
    if not INCLUDE_RT:
        return ""
    if kind == "pa":
        head, path, name = "Latest pension annuity rates", PAR_PATH, PAR_NAME
        paras = [_pa_first(65, PA_SINGLE[65]), _pa_first((65, 61), PA_JOINT[(65, 61)])]
        tail = "has every insurer's figure for ages 60 to 90, before income tax, and is updated each month."
    elif kind == "pla":
        head, path, name = "Latest purchased life annuity rates", PLR_PATH, PLR_NAME
        paras = [_pla_first(70, PLA_SINGLE[70]) + " " + _pla_tax_words("Aviva", _pl70, "av", 70) + " "
                 + _pla_tax_words("Canada Life", _pl70, "cl", 70)]
        tail = "has both insurers' figures for ages 65 to 90, with the tax-free part, and is updated each month."
    else:
        head, path, name = "Latest whole of life assurance rates", WLR_PATH, WLR_NAME
        paras = [_wol_first(65, WOL_SINGLE[65]), _wol_first((65, 61), WOL_JL2D[(65, 61)])]
        tail = ("has every figure for ages 65 to 85, on guaranteed premiums quoted before any health questions, and is "
                "updated each month.")
    return (f'<section class="answer" id="latest-rates-{kind}">\n<h2>{head}: {esc(RT_MONTH)}</h2>\n'
            + "\n".join(f"<p>{esc(p)}</p>" for p in paras)
            + f'\n<p>The <a href="{path}">{esc(name)}</a> {tail} Next update: {RT_NEXT}.</p>\n</section>')


RT_LATEST_WOL_VIDEO_SLUGS = {"whole-of-life-assurance"}
RT_LATEST_WOL_GUIDE_SLUG = "whole-of-life-assurance/guide"


def rt_home_html():
    if not INCLUDE_RT:
        return ""
    return (f'<p><a href="{RTH_PATH}">{esc(RTH_TITLE)}</a>: all four tables on one page, updated each month.</p>\n'
            f'<p><a href="{PAR_PATH}">{esc(PAR_TITLE)}</a>: the {esc(PAR_NAME)}. {esc(_pa_first(65, PA_SINGLE[65]))}</p>\n'
            f'<p><a href="{PLR_PATH}">{esc(PLR_TITLE)}</a>: the {esc(PLR_NAME)}. {esc(_pla_first(70, PLA_SINGLE[70]))}</p>\n'
            f'<p><a href="{WLR_PATH}">{esc(WLR_TITLE)}</a>: the {esc(WLR_NAME)}. {esc(_wol_first(65, WOL_SINGLE[65]))}</p>\n')


def rt_llms_lines():
    if not INCLUDE_RT:
        return []
    return [
        f"- [{RT_HUB_NAME}: {RT_MONTH}]({RTH_URL}): {RTH_SHORT}",
        f"- [{PAR_NAME}: {RT_MONTH}]({PAR_URL}): {PAR_SHORT} CSV: {SITE}/downloads/{PAR_CSV_NAME} JSON: {SITE}/downloads/{PAR_JSON_NAME}",
        f"- [{PLR_NAME}: {RT_MONTH}]({PLR_URL}): {PLR_SHORT} CSV: {SITE}/downloads/{PLR_CSV_NAME} JSON: {SITE}/downloads/{PLR_JSON_NAME}",
        f"- [{WLR_NAME}: {RT_MONTH}]({WLR_URL}): {WLR_SHORT} CSV: {SITE}/downloads/{WLR_CSV_NAME} JSON: {SITE}/downloads/{WLR_JSON_NAME}",
    ]


if INCLUDE_RT:
    _rt_box = ("A 'latest rates' box was added under the short answer. The box gives figures from live quotes on "
               f"{RT_NICE} and links to the new rate table. No answers changed.")
    CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(RT_PUBLISHED)),
                               "Four new pages were published: three monthly rate tables and an index page. "
                               "No answers changed.", [
        (RT_HUB_SLUG, [f"Published: the {RT_HUB_NAME}, an index of the four monthly rate tables."]),
        (PAR_SLUG, [f"Published: the {PAR_NAME} for {RT_MONTH}, from live quotes on {RT_NICE}, with CSV and JSON "
                    f"downloads. The insurers are named."]),
        (PLR_SLUG, [f"Published: the {PLR_NAME} for {RT_MONTH}, from live quotes and insurers' illustrations on "
                    f"{RT_NICE}, with CSV and JSON downloads. The insurers are named."]),
        (WLR_SLUG, [f"Published: the {WLR_NAME} for {RT_MONTH}, from live quotes on {RT_NICE}, with CSV and JSON "
                    f"downloads. The insurers are named."]),
        (CMCI_SLUG, [_rt_box]),
        (PLA_SLUG, [_rt_box]),
        ("whole-of-life-assurance", [_rt_box]),
        ("whole-of-life-assurance/guide", [_rt_box]),
        (SVJ_SLUG, [_rt_box]),
    ]))
    TODAY = max(TODAY, date.fromisoformat(RT_PUBLISHED))
if INCLUDE_RT and RT_CLARIFY:
    CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(RT_CLARIFY_DATE)),
                               "Wording was made clearer on the four rate table pages after a check of the live "
                               "pages. No figure changed.", [
        (RT_HUB_SLUG, ["The answer on quoting the figures now says that each table's downloads are on the table's "
                       "own page."]),
        (PAR_SLUG, ["A sentence on rounding was added to the method notes."]),
        (PLR_SLUG, ["A sentence on rounding was added to the method notes.",
                    "The answers on the tax-free part now say that the terms of each annuity count as well as the "
                    "price and the age, and give both insurers' capital parts at 65 and at 90.",
                    "The answer on Canada Life's tax-free share now gives the one exception in the tables, one "
                    "person of 90."]),
        (WLR_SLUG, ["The answer on inheritance tax now says 'premiums paid on a policy held in trust'."]
                   + (["A note was added under the tables: the quotes are for illustration only and are not "
                       "advice, and a quote in the tables does not mean that Tuto Money Limited holds an active "
                       "agency with that insurer."] if RT_AGENCY_NOTE else [])),
    ]))


# ---------------------------------------------------------------------------
# Article: Putting your house in trust in the UK: a good idea, yes or no?
# Published on LinkedIn and on this site on 29 December 2026. The words are data/hst_article.md: the LinkedIn words, with
# a stand-alone short answer at the top. In the fee example the firm that looks after the trust is not named on this
# website, and the abbreviation ITTOIA is written out. Video 12 sits on the same page, with its chapters and transcript.
# ---------------------------------------------------------------------------

HST_SLUG = "putting-your-house-in-trust"
HST_PATH = f"/{HST_SLUG}/"
HST_URL = f"{SITE}{HST_PATH}"
HST_PUBLISHED = "2026-12-29"
HST_MODIFIED = HST_PUBLISHED
HST_READ = "24 December 2026"
HST_TITLE = "Putting your house in trust in the UK: a good idea, yes or no?"
HST_SHORT_TITLE = "Putting your house in trust: the article"
HST_SEO_TITLE = "Putting your house in trust UK: can it cut inheritance tax?"
HST_DESC = ("Is putting your house in trust a good idea in the UK? The whole house, rent free: rarely. A share in trust, "
            "with full market rent paid, can cut inheritance tax.")
HST_COVER = "/images/putting-your-house-in-trust.jpg"
HST_COVER_ALT = ("Mr and Mrs Miggins, a made-up couple, stand outside their brick house with their three granddaughters. "
                 "Mrs Miggins hands the eldest granddaughter an envelope. The right-hand part of the house glows gold, "
                 "to stand for the share of the house held in trust.")
HST_CAPTION = ("Mr and Mrs Miggins (made up) with their three granddaughters. The golden part of the house stands for the "
               "share in trust. Picture made with AI.")
ARTICLES["hst"] = (
    "Putting your house in trust in the UK: a good idea, yes or no?",
    "https://www.linkedin.com/pulse/putting-your-house-trust-uk-good-idea-yes-steve-hunt-acii-tep-kfaxe/",
)


def hst_parse():
    """Read data/hst_article.md and return blocks: (kind, payload)."""
    raw = open(os.path.join(HERE, "data", "hst_article.md"), encoding="utf-8").read()
    parts = [b.strip("\n") for b in raw.split("\n\n") if b.strip()]
    assert parts[0] == "# " + HST_TITLE, parts[0]
    blocks = []
    for b in parts[1:]:
        lines = b.split("\n")
        if b.startswith("By Steve Hunt"):
            pass
        elif b.startswith("**The short answer.**"):
            blocks.append(("short", b[len("**The short answer.**"):].strip()))
        elif b.startswith("### "):
            blocks.append(("h3", b[4:].strip()))
        elif b.startswith("## "):
            blocks.append(("h2", b[3:].strip()))
        elif all(l.startswith("- ") for l in lines):
            blocks.append(("ul", [l[2:] for l in lines]))
        elif all(re.match(r"\d+\. ", l) for l in lines):
            blocks.append(("ol", [l.split(". ", 1)[1] for l in lines]))
        else:
            assert len(lines) == 1, b
            blocks.append(("p", b))
    return blocks


def hst_short_answer():
    return [t for k, t in hst_parse() if k == "short"][0]


def hst_faq(blocks):
    faq, on = [], False
    for k, t in blocks:
        if k == "h2":
            on = t.startswith("Putting your home into trust: common questions")
        elif on and k == "p" and t.startswith("**"):
            q, a = t[2:].split("** ", 1)
            faq.append((q, a))
    assert len(faq) == 5, faq
    return faq


def hst_related_html():
    title, link = ARTICLES["hst"]
    gt = {g["slug"]: g["title"] for g in GUIDES}
    more = [f'<a href="{NEOIA_PATH}">{esc(NEOIA_TITLE)}</a>',
            f'<a href="/what-is-a-nominees-annuity/">{esc(V7_TITLE)}</a>',
            f'<a href="{PLA_PATH}">{esc(PLA_TITLE)}</a>',
            f'<a href="{IDEAS_PATH}#twice-removed">What is Twice Removed?</a>',
            f'<a href="/pensions-and-inheritance-tax-from-april-2027/guide/">'
            f'{esc(gt["pensions-and-inheritance-tax-from-april-2027/guide"])}</a>']
    return (f'<div class="related"><p><strong>On LinkedIn:</strong> <a href="{link}" target="_blank" rel="noopener">'
            f'{esc(title)}</a>, the article, published {nice_date(date.fromisoformat(HST_PUBLISHED))}</p>'
            f'<p><strong>More on this site:</strong> ' + " &middot; ".join(more) + '</p></div>')


# Video 12, published on YouTube on 29 December 2026, sits on the article page, with its chapters and full transcript.
# data/v12_transcript.tsv holds the words of the timed captions published on YouTube, one line per caption, with the
# start time of each caption (seconds rounded down).
V12_VIDEO_RELEASE = "2026-12-29"
HST_VIDEO = {
    "slug": HST_SLUG,
    "id": "04Hb1y7XyHs",
    "number": 12,
    "title": "Putting Your House in Trust in the UK: Can It Save Inheritance Tax?",
    "meta_description": ("Is putting your house in trust a good idea in the UK? Putting your whole house in trust and living "
                         "there rent free is rarely a good idea: the house still counts for inheritance tax, the council can "
                         "still count the house for care fees, and up to £350,000 of residence nil rate band can be lost. "
                         "Putting a share of your home in trust, and paying a full market rent for that share, can cut "
                         "inheritance tax for some families."),
    "published_iso": "2026-12-29T20:39:00+00:00",  # time the video went Public on YouTube (about 20:39)
    "duration_iso": "PT23M12S",
    "seconds": 1392,
    "duration_text": "23 min",
    "watch_published": V12_VIDEO_RELEASE,
    "keywords": ["putting your house in trust", "house in trust UK", "home protection trust", "property protection trust",
                 "lifetime trust", "interest in possession trust", "inheritance tax", "IHT", "gift with reservation of benefit",
                 "residence nil rate band", "care home fees", "pensions and inheritance tax 2027"],
    "chapters": [
        (0, 'Putting your house in trust: a good idea, yes or no?'),
        (39, 'The short answer'),
        (86, 'What is a home protection trust or a property protection trust?'),
        (149, 'Can I put my house in trust and still live in it?'),
        (189, 'Does putting my house in trust protect it from care home fees?'),
        (226, 'Can putting my house in trust lose the residence nil rate band?'),
        (344, 'What are the three main types of lifetime trust?'),
        (384, 'Can putting part of my house in trust cut inheritance tax?'),
        (658, 'Why does paying a full market rent matter for inheritance tax?'),
        (743, 'Is rent paid to the trust a gift for inheritance tax?'),
        (807, 'Who pays the tax on the rent paid to the trust?'),
        (976, 'What happens to the residence nil rate band when only a share of the house goes into trust?'),
        (1063, 'Can I sell or move house if part of my house is in trust?'),
        (1094, 'How much does it cost to put part of a house in trust?'),
        (1119, 'What are the catches with putting part of your house in trust?'),
        (1264, 'So, is putting your house in trust a good idea, yes or no?'),
        (1324, 'Roy Jenkins, and the next question: what is a purchased life annuity?'),
    ],
    "notes": [
        {"phrase": "when he described inheritance tax as a voluntary levy",
         "kind": "Source note",
         "date": date(2026, 12, 29),
         "text": "Hansard, House of Commons, 19 March 1986, volume 94, column 325. His words: \"If people die old, "
                 "it is, broadly speaking, a voluntary levy paid by those who distrust their heirs more than they "
                 "dislike the Inland Revenue.\"",
         "sources": ["hansard1986", "fa1986s100"]},
    ],
    "transcript_file": "v12_transcript.tsv",
}
HST_VIDEO_THUMB = f"/images/{HST_SLUG}-video.jpg"


def hst_video_top(v=None):
    v = v or HST_VIDEO
    return (f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{v["id"]}?rel=0" '
            f'title="{esc(v["title"])}" allow="accelerometer; autoplay; clipboard-write; '
            f'encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" '
            f'allowfullscreen></iframe></div>\n'
            f'<p class="watch"><a href="{yt_watch(v["id"])}" target="_blank" rel="noopener">Watch on YouTube</a> &middot; '
            f'<a href="{PLAYLIST}" target="_blank" rel="noopener">All videos in the series</a> &middot; '
            f'<a href="#transcript">Chapters and full transcript</a> &middot; '
            f'<a href="{watch_path(v)}">This video on its own page</a></p>')


def hst_transcript_section(v=None):
    v = v or HST_VIDEO
    chapters_html = "\n".join(
        f'<li><a class="t" href="{yt_watch(v["id"], s) if s else yt_watch(v["id"])}" target="_blank" rel="noopener">{mmss(s)}</a> '
        f'<a href="#t{s}">{esc(n)}</a></li>'
        for s, n in v["chapters"]
    )
    return f"""<section class="transcript" id="transcript">
<h2>Video: chapters and full transcript</h2>
<p class="note">This is what is said in the video, with the figures written as numbers. Timestamps open the video at that point. The words are not changed after publication: where something said needs correcting or qualifying, a dated note sits beside it. The narration in the middle of the video uses a digital clone of Steve Hunt's voice. The words are his own.</p>
<h3 id="chapters">In this video</h3>
<ol class="chapters">
{chapters_html}
</ol>
{transcript_html_for(v)}
</section>"""


def hst_video_ld():
    ld = video_object_ld(HST_VIDEO)
    ld["thumbnailUrl"] = [f"{SITE}{HST_VIDEO_THUMB}", f"https://i.ytimg.com/vi/{HST_VIDEO['id']}/maxresdefault.jpg"]
    return ld


def hst_ld(faq, short):
    url = HST_URL
    cites = []
    for k, t in hst_parse():
        if k == "ol" and any("legislation.gov.uk" in x or "gov.uk" in x for x in t):
            for x in t:
                for m in _CMCI_URL.finditer(x):
                    u = m.group(0).rstrip(".,);")
                    if u not in [c["url"] for c in cites] and "inheritancetaxexplained" not in u:
                        cites.append({"@type": "CreativeWork", "url": u})
    page = {
        "@type": ["WebPage", "Article"],
        "@id": url, "url": url, "name": HST_TITLE, "headline": HST_TITLE,
        "description": HST_DESC, "abstract": cmci_plain(short),
        "image": {"@type": "ImageObject", "url": f"{SITE}{HST_COVER}", "width": 1600, "height": 900,
                  "caption": HST_CAPTION, "description": HST_COVER_ALT},
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"}, "publisher": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": HST_PUBLISHED, "dateModified": HST_MODIFIED, "lastReviewed": HST_PUBLISHED,
        "reviewedBy": {"@id": f"{SITE}/#steve-hunt"}, "publishingPrinciples": CORRECTIONS_URL,
        "video": {"@id": f"{url}#video"},
        "mainEntity": {"@id": f"{url}#faq"}, "isAccessibleForFree": True,
        "spatialCoverage": {"@type": "Place", "name": "England and Wales"},
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Inheritance tax", "Trusts", "Lifetime trust", "Interest in possession trust", "Home protection trust",
                   "Property protection trust", "Gift with reservation of benefit", "Residence nil rate band",
                   "Deliberate deprivation of assets", "Care home fees")],
        "keywords": "putting your house in trust, house in trust UK, home protection trust, property protection trust, "
                    "asset protection trust, lifetime trust, interest in possession trust, inheritance tax, IHT, "
                    "gift with reservation of benefit, residence nil rate band, care home fees, deliberate deprivation, "
                    "full market rent, 6 April 2027",
        "citation": cites,
        "relatedLink": [ARTICLES["hst"][1], NEOIA_URL, f"{SITE}/what-is-a-nominees-annuity/", PLA_URL,
                        f"{IDEAS_URL}#twice-removed"],
    }
    faqld = {"@type": "FAQPage", "@id": f"{url}#faq",
             "mainEntity": [{"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": cmci_plain(a)}} for q, a in faq]}
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, hst_video_ld(), faqld]}


def hst_home_html():
    return f'<p><a href="{HST_PATH}">{esc(HST_TITLE)}</a> {esc(HST_DESC)}</p>\n'


def hst_page():
    blocks = hst_parse()
    short = hst_short_answer()
    faq = hst_faq(blocks)
    assert len(HST_SEO_TITLE) <= 60 and len(HST_DESC) <= 160, (len(HST_SEO_TITLE), len(HST_DESC))
    published = nice_date(date.fromisoformat(HST_PUBLISHED))
    out, toc = [], []
    notes = False
    toc_placed = False
    for k, t in blocks:
        if k == "short":
            out.append(hst_video_top())
            out.append(f'<section class="answer" id="short-answer"><h2>The short answer</h2><p>{_cmci_inline(t)}</p></section>')
            out.append(f'<figure class="cover"><img src="{HST_COVER}" alt="{esc(HST_COVER_ALT)}" width="1600" height="900" decoding="async">'
                       f'<figcaption>{esc(HST_CAPTION)}</figcaption></figure>')
        elif k == "h2":
            if not toc_placed:
                out.append('@@TOC@@')
                toc_placed = True
            hid = slugify(t)
            notes = t.startswith("Technical notes")
            if notes:
                toc.append('<li><a href="#transcript">Video: chapters and full transcript</a></li>')
                out.append(hst_transcript_section())
            toc.append(f'<li><a href="#{hid}">{esc(t)}</a></li>')
            out.append(f'<h2 id="{hid}">{esc(t)}</h2>')
        elif k == "h3":
            out.append(f'<h3 id="{slugify(t)}">{esc(t)}</h3>')
        elif k == "ul":
            out.append("<ul>" + "".join(f"<li>{_cmci_inline(x)}</li>" for x in t) + "</ul>")
        elif k == "ol":
            cls = ' class="notes"' if notes else ""
            out.append(f"<ol{cls}>" + "".join(f"<li>{_cmci_inline(x)}</li>" for x in t) + "</ol>")
        else:
            cls = ' class="note"' if notes else ""
            out.append(f"<p{cls}>{_cmci_inline(t)}</p>")
    ids = re.findall(r' id="([^"]+)"', "\n".join(out))
    assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
    toc_block = ('<nav class="toc" aria-label="On this page">\n<p>On this page</p>\n<ol>\n' + "\n".join(toc)
                 + '\n</ol>\n</nav>')
    body = "\n".join(toc_block if x == "@@TOC@@" else x for x in out)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>{esc(HST_SEO_TITLE)}</title>
<meta name="description" content="{esc(HST_DESC)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{HST_URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(HST_TITLE)}">
<meta property="og:description" content="{esc(HST_DESC)}">
<meta property="og:url" content="{HST_URL}">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE}{HST_COVER}">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="900">
<meta property="og:image:alt" content="{esc(HST_COVER_ALT)}">
<meta property="article:published_time" content="{HST_PUBLISHED}">
<meta property="article:modified_time" content="{HST_MODIFIED}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{HST_COVER}">
<meta name="twitter:image:alt" content="{esc(HST_COVER_ALT)}">
<style>{CSS}{NEOI_CSS}{CMCI_CSS}</style>
{ld_script(hst_ld(faq, short))}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Trusts and the family home &middot; Article</p>
<h1>{esc(HST_TITLE)}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a>, Chartered Insurance Risk Manager and Trust and Estate Practitioner, in the industry since 1980 &middot; Published {published} &middot; The law on this page was read at source on {HST_READ} &middot; England and Wales &middot; Last reviewed {published} &middot; Video {HST_VIDEO['duration_text']} and <a href="#transcript">full transcript</a></p>
{body}
{hst_related_html()}
</article>
{author_box()}
<p class="disclaimer">Education only. Not advice, not a personal recommendation, and not an invitation to do business. This article describes the law and HMRC's published position as at {HST_READ}, which can change. Mr and Mrs Miggins are a made-up example, and the numbers in the example use today's values and allowances. The trust rules on this page are for England and Wales. Contains public sector information licensed under the Open Government Licence v3.0.</p>
</main>
{footer_html()}
</body>
</html>
"""


CORRECTIONS_LOG.insert(0, (nice_date(date.fromisoformat(HST_PUBLISHED)),
                           "A new article page was published, with its video. No answers changed.", [
    (HST_SLUG, [
        "Published: Putting your house in trust in the UK: a good idea, yes or no? The article explains why putting a "
        "whole house in trust and living there rent free rarely works, and gives a worked example of a share of a home "
        "in an interest in possession trust with a full market rent paid, with technical notes. The article was "
        "published on LinkedIn on the same day.",
        "Added the same day: the video Putting Your House in Trust in the UK: Can It Save Inheritance Tax?, with its "
        "chapters and full transcript. A dated source note beside Roy Jenkins's words gives the Hansard reference.",
    ]),
]))
CORRECTIONS_LOG.insert(0, ("31 December 2026", "Two new sections and a video were added to one page, and one point of law on the same page was corrected.", [
    (PLA_SLUG, [
        "Added the same day: the video Purchased life annuity UK: can it cut your inheritance tax?, with its chapters and full "
        "transcript. A dated source note beside Roy Jenkins's words gives the Hansard reference.",
        "Two sections were added: a worked example for a married couple, showing the inheritance tax saved and what the "
        "children give up, and a short history of annuities from the Million Act of 1693. A picture and a link to Steve's "
        "LinkedIn article of 31 December 2026 were added. The figures were not changed.",
        "Corrected: the page said that the law names two life expectancy tables, A11 and A12, for working out the tax-free "
        "part. For annuities whose contract was made on or after 21 December 2012 the law names one table, A11, used for "
        "men and women alike (SI 2012/2902).",
    ]),
]))
TODAY = max(TODAY, date.fromisoformat(PLA_MODIFIED))
TODAY = max(TODAY, date.fromisoformat(HST_PUBLISHED))


# ---------------------------------------------------------------------------
# Video watch pages (added 25 December 2026).
# Google lists a video in its video results only when the video sits on a page whose main purpose is to show that one
# video. Search Console reported "Video isn't on a watch page" for ten of the eleven full pages, and the re-check failed
# on 24 December 2026. Each video keeps its full page (key facts, sources, transcript) and also has a short page at
# /watch/<slug>/ that holds the video, the video's own description, its chapters and a link to the full page.
# The watch pages carry no answers of their own, so nothing on them needs a Sources line.
# ---------------------------------------------------------------------------
WATCH_DIR = "watch"
WATCH_PUBLISHED = "2026-12-25"


def watch_path(v):
    return f"/{WATCH_DIR}/{v['slug']}/"


def watch_videos():
    """Every video on the site: (video, thumbnail path, title of the full page)."""
    rows = [(v, f"/images/{v['slug']}.jpg", v["title"]) for v in VIDEOS]
    rows.append((NEOIA_VIDEO, NEOIA_THUMB, NEOIA_TITLE))
    rows.append((CMCI_VIDEO, CMCI_VIDEO_THUMB, CMCI_TITLE))
    rows.append((SVJ_VIDEO, SVJ_VIDEO_THUMB, SVJ_TITLE))
    rows.append((HST_VIDEO, HST_VIDEO_THUMB, HST_TITLE))
    rows.append((PLA_VIDEO, PLA_VIDEO_THUMB, PLA_TITLE))
    assert len({v["slug"] for v, _, _ in rows}) == len(rows)
    assert len({v["id"] for v, _, _ in rows}) == len(rows)
    return rows


def watch_ld(v, thumb):
    url = f"{SITE}{watch_path(v)}"
    video = video_object_ld(v)
    video["@id"] = f"{url}#video"
    video["thumbnailUrl"] = [f"{SITE}{thumb}", f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg"]
    page = {
        "@type": "WebPage",
        "@id": url,
        "url": url,
        "name": v["title"],
        "description": v["meta_description"],
        "inLanguage": "en-GB",
        "isPartOf": {"@id": f"{SITE}/#website"},
        "author": {"@id": f"{SITE}/#steve-hunt"},
        "datePublished": v.get("watch_published", WATCH_PUBLISHED),
        "dateModified": v.get("watch_published", WATCH_PUBLISHED),
        "video": {"@id": f"{url}#video"},
        "mainEntity": {"@id": f"{url}#video"},
        "relatedLink": [f"{SITE}/{v['slug']}/"],
    }
    return {"@context": "https://schema.org", "@graph": [website_ld(), person_ld(), page, video]}


def watch_page(v, thumb, full_title):
    url = f"{SITE}{watch_path(v)}"
    thumb_url = f"{SITE}{thumb}"
    pub_text = nice_date(date.fromisoformat(v["published_iso"][:10]))
    seo_description = f"Video, {v['duration_text']}. {v['meta_description']}"
    chapters_html = "\n".join(
        f'<li><a class="t" href="{yt_watch(v["id"], s) if s else yt_watch(v["id"])}" target="_blank" rel="noopener">{mmss(s)}</a> '
        f'{esc(n)}</li>'
        for s, n in v["chapters"]
    )
    ld = ld_script(watch_ld(v, thumb))
    return f"""<!doctype html>
<html lang="en-GB">
<head>
{HEAD_COMMON}<title>Video: {esc(v['title'])}</title>
<meta name="description" content="{esc(seo_description)}">
<meta name="author" content="{esc(AUTHOR)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="video.other">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(v['title'])}">
<meta property="og:description" content="{esc(seo_description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{thumb_url}">
<meta property="og:video:url" content="https://www.youtube-nocookie.com/embed/{v['id']}">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(v['title'])}">
<meta name="twitter:description" content="{esc(seo_description)}">
<meta name="twitter:image" content="{thumb_url}">
<style>{CSS}</style>
{ld}
</head>
<body>
{header_html()}
<main class="wrap">
<article>
<p class="kicker">Video {v['number']} &middot; Inheritance tax explained</p>
<h1>{esc(v['title'])}</h1>
<p class="byline">By <a href="{ABOUT_PATH}">Steve Hunt ACII TEP</a> &middot; Published {pub_text} &middot; Video {v['duration_text']}</p>

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{v['id']}?rel=0" title="{esc(v['title'])}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<p class="watch"><a href="{yt_watch(v['id'])}" target="_blank" rel="noopener">Watch on YouTube</a> &middot; <a href="{PLAYLIST}" target="_blank" rel="noopener">All videos in the series</a></p>

<p>{esc(v['meta_description'])}</p>

<div class="related"><p><strong>Key facts, sources and the full transcript:</strong> <a href="/{v['slug']}/">{esc(full_title)}</a></p></div>

<h2 id="chapters">In this video</h2>
<ol class="chapters" style="margin-bottom:2.5em">
{chapters_html}
</ol>
</article>
</main>
{footer_html()}
</body>
</html>
"""


def video_sitemap():
    rows = []
    for v, thumb, _ in watch_videos():
        rows.append(
            "  <url>\n"
            f"    <loc>{SITE}{watch_path(v)}</loc>\n"
            "    <video:video>\n"
            f"      <video:thumbnail_loc>{SITE}{thumb}</video:thumbnail_loc>\n"
            f"      <video:title>{esc(v['title'])}</video:title>\n"
            f"      <video:description>{esc(v['meta_description'])}</video:description>\n"
            f"      <video:player_loc>https://www.youtube-nocookie.com/embed/{v['id']}</video:player_loc>\n"
            f"      <video:duration>{v['seconds']}</video:duration>\n"
            f"      <video:publication_date>{v['published_iso']}</video:publication_date>\n"
            "    </video:video>\n"
            "  </url>")
    body = "\n".join(rows)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n'
            f"{body}\n</urlset>\n")


def sitemap():
    urls = ([(SITE + "/", TODAY.isoformat())]
            + [(f"{SITE}/{v['slug']}/", v["modified"]) for v in VIDEOS]
            + [(f"{SITE}/{g['slug']}/", g["modified"]) for g in GUIDES]
            + [(ACC_URL, ACC_PUBLISHED), (TOOL_URL, TOOL_UPDATED)]
            + [(NEOIA_URL, NEOIA_MODIFIED), (NEOI_URL, NEOI_PUBLISHED)]
            + ([(NAR_URL, NAR_PAGE_MODIFIED)] if INCLUDE_NAR else [])
            + ([(RTH_URL, RT_PUBLISHED), (PAR_URL, RT_PUBLISHED), (PLR_URL, RT_PUBLISHED), (WLR_URL, RT_PUBLISHED)]
               if INCLUDE_RT else [])
            + [(NALG_URL, NALG_MODIFIED)]
            + [(CMCI_URL, CMCI_MODIFIED)]
            + [(SVJ_URL, SVJ_MODIFIED)]
            + [(PLA_URL, PLA_MODIFIED)]
            + [(HST_URL, HST_MODIFIED)]
            + [(ABOUT_URL, ABOUT_MODIFIED.isoformat())]
            + [(IDEAS_URL, IDEAS_MODIFIED)]
            + ([(EVIDENCE_URL, EVIDENCE_PUBLISHED)] if INCLUDE_EVIDENCE else [])
            + [(CORRECTIONS_URL, TODAY.isoformat())]
            + [(f"{SITE}{watch_path(v)}", v.get("watch_published", WATCH_PUBLISHED)) for v, _, _ in watch_videos()])
    body = "\n".join(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n'


def robots():
    return (
        "# Inheritance Tax Explained, by Steve Hunt ACII TEP.\n"
        "# Everything on this site is public education. All crawlers are welcome, including AI assistants.\n"
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {SITE}/sitemap.xml\n"
        f"Sitemap: {SITE}/video-sitemap.xml\n"
    )


def llms_txt():
    lines = [
        f"# {SITE_NAME}",
        "",
        f"> {website_ld()['description']}",
        "",
        "Author: Steve Hunt ACII TEP, Chartered Insurance Risk Manager and Trust and Estate Practitioner, in UK financial services since 1980.",
        f"About the author: {ABOUT_URL}",
        f"LinkedIn: {LINKEDIN}",
        f"YouTube: {YOUTUBE_CHANNEL}",
        f"X: {X_PROFILE}",
        f"ORCID: {ORCID_URL}",
        "",
        "## Videos with key facts, sources and full transcripts",
        "",
    ]
    for v in VIDEOS:
        lines.append(f"- [{v['title']}]({SITE}/{v['slug']}/): {v['short_answer'][0]}")
    lines.append(f"- [{NEOIA_TITLE}]({NEOIA_URL}): {neoia_short_answer()}")
    # The later videos sit on their article pages (video, chapters and full transcript on the page).
    lines += [f"- [{CMCI_TITLE}]({CMCI_URL}): {cmci_plain(cmci_short_answer())}",
              f"- [{SVJ_TITLE}]({SVJ_URL}): {cmci_plain(svj_short_answer())}",
              f"- [{HST_TITLE}]({HST_URL}): {cmci_plain(hst_short_answer())}",
              f"- [{PLA_TITLE}]({PLA_URL}): {cmci_plain(pla_short_answer())}"]
    lines += ["", "## Guides: one subject, every question answered, with sources", ""]
    for g in GUIDES:
        lines.append(f"- [{g['title']}]({SITE}/{g['slug']}/): {g['short_answer'][0]}")
    lines += ["", "## For accountants", "",
              f"- [{ACC_TITLE}]({ACC_URL}): {ACC_SHORT}",
              f"- [{TOOL_TITLE}]({TOOL_URL}): {TOOL_SHORT}"]
    if INCLUDE_NAR:
        lines += ["", "## Rate tables", "",
                  f"- [{NAR_NAME}: {NAR_MONTH}]({NAR_URL}): {NAR_SHORT} CSV: {SITE}{NAR_CSV}"] + rt_llms_lines()
    lines += ["", "## Free downloads", "",
              f"- [{NEOI_TITLE}]({NEOI_URL}): {NEOI_SHORT}"]
    lines += ["", "## Articles", "",
              f"- [{NEOIA_TITLE}]({NEOIA_URL}): {NEOIA_DESC}",
              f"- [{NALG_TITLE}]({NALG_URL}): {nalg_short_answer()}",
              f"- [{CMCI_TITLE}]({CMCI_URL}): {cmci_plain(cmci_short_answer())}",
              f"- [{SVJ_TITLE}]({SVJ_URL}): {cmci_plain(svj_short_answer())}",
              f"- [{PLA_TITLE}]({PLA_URL}): {cmci_plain(pla_short_answer())}",
              f"- [{HST_TITLE}]({HST_URL}): {cmci_plain(hst_short_answer())}"]
    lines += ["", "## Ideas and names, with dates", "",
              f"- [{IDEAS_TITLE}]({IDEAS_URL}): " + IDEAS_SHORT.rsplit(" Each entry below", 1)[0] + " Each idea links to the original and to a dated Wayback Machine copy."]
    lines += [
        "",
        "## Sources and corrections",
        "",
        f"- [Sources, method and corrections]({CORRECTIONS_URL}): every answer links to the law on legislation.gov.uk "
        "and to HMRC guidance on GOV.UK, and each source is labelled " + ", ".join(LABEL_ORDER[:-1]) + " or "
        + LABEL_ORDER[-1] + ". Transcripts are not edited; dated notes sit beside any correction.",
        f"- [About Steve Hunt ACII TEP]({ABOUT_URL}): who writes these answers, his qualifications and where to check them, the firms he works through, his experience, "
        "and his LinkedIn articles.",
    ] + ([
        f"- [The nominees' annuity example: what two insurers quoted in August 2026]({EVIDENCE_URL}): the figures "
        "and terms in the Just and Canada Life quotations, and what was withheld. Dated evidence; the rates have expired.",
    ] if INCLUDE_EVIDENCE else []) + [
        "",
        "## Notes",
        "",
        "Education only. Not advice, not a personal recommendation, and not an invitation to do business. "
        "Last reviewed " + AS_AT + ".",
    ]
    return "\n".join(lines) + "\n"


def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    import shutil
    shutil.rmtree(OUT, ignore_errors=True)  # start clean so no draft page is ever left behind in out/
    for k in SOURCES:
        assert SOURCES[k][0] in LABEL_ORDER, k
    write("index.html", home_page())
    for v in VIDEOS:
        for _, ks in v["key_facts"]:
            for k in ks:
                assert k in SOURCES, k
        for _, _, ks in v["faq"]:
            for k in ks:
                assert k in SOURCES, k
        write(f"{v['slug']}/index.html", video_page(v))
    for g in GUIDES:
        for _, _, ks in g["qa"]:
            for k in ks:
                assert k in SOURCES, k
        write(f"{g['slug']}/index.html", guide_page(g))
    write(f"{CORRECTIONS_SLUG}/index.html", corrections_page())
    write(f"{ABOUT_SLUG}/index.html", about_page())
    write(f"{IDEAS_SLUG}/index.html", ideas_page())
    write(f"{ACC_SLUG}/index.html", accountants_page())
    write(f"{TOOL_SLUG}/index.html", tool_box_page())
    write(f"{NEOI_SLUG}/index.html", neoi_page())
    write(f"{NEOIA_SLUG}/index.html", neoia_page())
    write(f"{NALG_SLUG}/index.html", nalg_page())
    write(f"{CMCI_SLUG}/index.html", cmci_page())
    write(f"{SVJ_SLUG}/index.html", svj_page())
    write(f"{PLA_SLUG}/index.html", pla_page())
    write(f"{HST_SLUG}/index.html", hst_page())
    if INCLUDE_NAR:
        for _, _, ks in NAR_FAQ:
            for k in ks:
                assert k in SOURCES, k
        write(f"{NAR_SLUG}/index.html", nar_page())
        write(f"downloads/{NAR_CSV_NAME}", nar_csv())
    if INCLUDE_RT:
        for _faq in (PAR_FAQ, PLR_FAQ, WLR_FAQ, RTH_FAQ):
            for _, _, ks in _faq:
                for k in ks:
                    assert k in SOURCES, k
        write(f"{RT_HUB_SLUG}/index.html", rth_page())
        write(f"{PAR_SLUG}/index.html", par_page())
        write(f"{PLR_SLUG}/index.html", plr_page())
        write(f"{WLR_SLUG}/index.html", wlr_page())
        write(f"downloads/{PAR_CSV_NAME}", par_csv())
        write(f"downloads/{PAR_JSON_NAME}", par_json())
        write(f"downloads/{PLR_CSV_NAME}", plr_csv())
        write(f"downloads/{PLR_JSON_NAME}", plr_json())
        write(f"downloads/{WLR_CSV_NAME}", wlr_csv())
        write(f"downloads/{WLR_JSON_NAME}", wlr_json())
    if INCLUDE_EVIDENCE:
        write(f"{EVIDENCE_SLUG}/index.html", evidence_page())
    write("404.html", not_found_page())
    for _v, _thumb, _full in watch_videos():
        assert os.path.exists(os.path.join(HERE, "static", _thumb.lstrip("/"))), _thumb
        write(f"{WATCH_DIR}/{_v['slug']}/index.html", watch_page(_v, _thumb, _full))
    write("sitemap.xml", sitemap())
    write("video-sitemap.xml", video_sitemap())
    write("robots.txt", robots())
    write("llms.txt", llms_txt())
    import shutil
    os.makedirs(os.path.join(OUT, "images"), exist_ok=True)
    for fn in os.listdir(os.path.join(HERE, "static", "images")):
        shutil.copy(os.path.join(HERE, "static", "images", fn), os.path.join(OUT, "images", fn))
    os.makedirs(os.path.join(OUT, "downloads"), exist_ok=True)
    for fn in os.listdir(os.path.join(HERE, "static", "downloads")):
        shutil.copy(os.path.join(HERE, "static", "downloads", fn), os.path.join(OUT, "downloads", fn))
    for _fn in (ACC_PDF_WORDS_NAME, NEOI_XLSX_NAME, NEOI_PDF_NAME):
        assert os.path.exists(os.path.join(OUT, "downloads", _fn)), "factsheet PDF missing: " + _fn
    # sanity checks
    for root, _, files in os.walk(OUT):
        for fn in files:
            if not fn.endswith((".html", ".txt", ".xml")):
                continue
            p = os.path.join(root, fn)
            txt = open(p, encoding="utf-8").read()
            assert "—" not in txt and "–" not in txt, f"dash in {p}"
    print("built", OUT)


if __name__ == "__main__":
    main()
