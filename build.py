"""Builds diworkers.com (Temy Digital Workers) into static html. Run: python build.py ; deploy: sh deploy.sh"""
import html as H
from pathlib import Path

ROOT = Path(__file__).parent
HELLO = "hello@diworkers.com"
SUPPORT = "support@diworkers.com"
APP = "https://app.diworkers.com/"
LEGAL = "Team Technologies Development Center LLP"
OFFICE = "Ground Floor, 41 Devonshire Street, London W1G 7AJ, United Kingdom"
FOOT_LEGAL = (f"Temy Digital Workers is a trading name of {LEGAL}, a limited liability partnership registered in "
              f"England and Wales, registration number OC404423. Registered office: {OFFICE}.")

ICONS = {
    "invoice": '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h5"/>',
    "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "check": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
    "sales": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    "radar": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><path d="M12 12l6-6"/>',
    "plug": '<path d="M9 7V3M15 7V3M7 7h10v4a5 5 0 0 1-10 0zM12 16v5"/>',
    "hand": '<path d="M7 11V6a2 2 0 0 1 4 0v5M11 10V4a2 2 0 0 1 4 0v6M15 10V6a2 2 0 0 1 4 0v8a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-3l-3-5a2 2 0 0 1 3-2l2 2"/>',
    "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 8h.01M7 17h.01"/>',
    "flow": '<rect x="3" y="3" width="6" height="6" rx="1.5"/><rect x="15" y="15" width="6" height="6" rx="1.5"/><path d="M9 6h5a3 3 0 0 1 3 3v6"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20a7 7 0 0 1 14 0M16 4a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 4 6"/>',
    "coin": '<circle cx="12" cy="12" r="9"/><path d="M15 9a3 3 0 0 0-3-1.5c-1.7 0-3 .9-3 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.2-3 2.2A3 3 0 0 1 9 15M12 6v1.5M12 16.5V18"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}


def icon(name, size=24):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


ARROW = icon("arrow", 16)

NAV = [("/workers.html", "Back office"), ("/software-development.html", "Software development"), ("/how-it-works.html", "How it works"),
       ("/pricing.html", "Pricing"), ("/trust.html", "Security"), ("/partners.html", "Partners"), ("/about.html", "About")]
BO = "Temy Digital Workers for Back Office"
DEV = "Temy Digital Workers for Software Development"
SETUP_LINE = "Setup and any extra work are agreed with you before we start and priced in your Microsoft private offer."
BUY_LINE = ("Buy a plan on Microsoft Marketplace, or accept a private offer from us. We activate it after a call and your "
            "Microsoft 365 administrator's approval; nothing is charged before.")
DEV_BUY_LINE = "A purchase of a public plan is activated only after we agree the term with you; nothing is charged before."
DEV_AI_LINE = "Flows run on Claude (Anthropic). AI tokens are paid on your own Anthropic account (an API key), on top of the plan."
HOSTING_LINE = "<!-- HOSTING -->You choose where it runs. On Temy's Azure, hosting included: your workers and hub run on Microsoft Azure servers we set up and pay for. Or on your own Azure subscription, or your IT provider's: we set up and look after an Azure virtual machine there, and you pay Microsoft for it directly. The plan price is the same either way.<!-- /HOSTING -->"  # WORDING item 2 long (2026-12-21)
HOSTING_DEV = "<!-- HOSTING -->On your own Azure subscription, or your IT provider's. We set up and look after an Azure virtual machine there, and you pay Microsoft for it directly. Your code and data stay in your Azure.<!-- /HOSTING -->"  # development: always client's Azure (2026-12-21)
HOSTING_BOTH = "<!-- HOSTING -->Back office: you choose where it runs, on Temy's Azure with hosting included or on your own or your IT provider's Azure subscription, at the same plan price. Software development: the workers always run on your own Azure subscription, or your IT provider's, and you pay Microsoft for it directly.<!-- /HOSTING -->"
HOSTING_SHORT = "<!-- HOSTING -->Runs on Microsoft Azure: ours, hosting included, or your own Azure subscription (you pay Microsoft for the machine).<!-- /HOSTING -->"
DATA_PROVIDER = "a contact-data provider you choose (your own account)"
BO_PLANS = [("Starter", "$345", 1, (100, 30, 7), "$3,450", "$150.95"), ("Standard", "$655", 2, (400, 130, 40), "$6,550", "$657.50"),
            ("Pro", "$1,320", 4, (900, 300, 90), "$13,200", "$1,489.50")]
# 2026-12-21 (Andrew): task sizes explained everywhere, same words as the Partner Center listing.
TASK_PRICES = [("Micro", "$0.20", "One quick check, for example a status lookup"),
               ("Simple", "$0.87", "One document read and filed, for example an invoice from a known supplier"),
               ("Medium", "$1.35", "Read, check and decide, for example an invoice matched to its order"),
               ("Complex", "$3.35", "Several steps or systems, for example a new supplier's invoice with a mismatch"),
               ("Large", "$6.70", "A long job, for example a full review of security settings"),
               ("Extra-large", "$15", "The biggest jobs, for example a monthly report from many sources")]
DEV_PLANS = [(1, "$600", "$340"), (2, "$940", "$260"), (3, "$1,200", "$230"), (5, "$1,600", "$230"), (10, "$2,270", "$230")]


def layout(path, title, desc, body, active=""):
    nav = "".join(f'<a href="{h}"{" class=on" if active == h else ""}>{t}</a>' for h, t in NAV)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H.escape(title)}</title>
<meta name="description" content="{H.escape(desc)}">
<meta property="og:title" content="{H.escape(title)}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://diworkers.com{path}">
<meta property="og:image" content="https://diworkers.com/assets/video/ready-workers-overview.jpg">
<link rel="canonical" href="https://diworkers.com{path}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/img/favicon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hind+Vadodara:wght@400;500;600&family=Montserrat:wght@600;700&display=swap">
<link rel="stylesheet" href="/assets/css/site.css?v=6">
</head>
<body>
<header class="hdr"><div class="wrap"><div class="pill">
<a class="brand" href="/" aria-label="Temy Digital Workers, home"><img src="/assets/img/temy-logo.svg" alt="Temy" width="81" height="24"><span class="sub">Digital<br>Workers</span></a>
<nav class="nav" aria-label="Main">{nav}<a class="m-only" href="{APP}">Sign in</a><a class="m-only go" href="/contact.html">Contact us</a></nav>
<div style="display:flex;align-items:center;gap:8px"><a class="btn ghost sm" href="{APP}">Sign in</a><a class="btn red sm cta-top" href="/contact.html">Contact us</a>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button></div>
</div></div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div class="cols">
<div><a class="brand" href="/"><img src="/assets/img/temy-logo.svg" alt="Temy" width="81" height="24"><span class="sub">Digital<br>Workers</span></a>
<p style="margin-top:18px;max-width:340px">Ready digital workers for back-office jobs in Microsoft 365 and for software development, set up for you, with a person approving what matters.</p>
<a href="mailto:{SUPPORT}" style="margin-top:14px">{SUPPORT}</a></div>
<div><h4>Back office workers</h4>{"".join(f'<a href="/workers/{w["slug"]}.html">{w["name"]}</a>' for w in WORKERS)}</div>
<div><h4>Product</h4><a href="/software-development.html">Software development</a><a href="/how-it-works.html">How it works</a><a href="/pricing.html">Pricing</a><a href="/custom.html">Setup and extra work</a><a href="/trust.html">Security and data</a><a href="/partners.html">For IT partners</a><a href="{APP}">Sign in</a></div>
<div><h4>Company</h4><a href="/about.html">About</a><a href="/contact.html">Contact us</a><a href="/support.html">Support</a><a href="/privacy.html">Privacy policy</a><a href="/terms.html">Terms of service</a></div>
</div>
<div class="legal">{FOOT_LEGAL}<br>&copy; 2026 {LEGAL}. All rights reserved. Product names and logos of other companies belong to their owners and are shown only to name the systems our workers connect to.</div>
</div></footer>
<script src="/assets/js/site.js?v=4" defer></script>
</body>
</html>
"""


def write(path, title, desc, body, active=""):
    out = ROOT / path.lstrip("/")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(layout(path, title, desc, body, active), encoding="utf-8")


def logos(names):
    return "".join(f'<img src="/assets/logos/{n}.svg" alt="{LOGO_NAMES[n]}" title="{LOGO_NAMES[n]}" width="26" height="26">' for n in names)


def chips(names):
    return "".join(f'<span class="chip"><img src="/assets/logos/{n}.svg" alt="" width="22" height="22">{LOGO_NAMES[n]}</span>' for n in names)


LOGO_NAMES = {"quickbooks": "QuickBooks Online", "google-chat": "Google Chat", "gmail": "Gmail", "halo": "HaloPSA",
              "hudu": "Hudu", "hubspot": "HubSpot", "jira": "Jira",
              "github": "GitHub", "digitalocean": "DigitalOcean", "serpapi": "SerpAPI", "google-sheets": "Google Sheets",
              "business-central": "Dynamics 365 Business Central", "outlook": "Outlook", "microsoft-365": "Microsoft 365",
              "dynamics-365": "Dynamics 365 Sales", "entra": "Microsoft Entra ID", "defender": "Microsoft Defender",
              "teams": "Microsoft Teams", "sharepoint": "SharePoint"}

FLOWS = [
    ("flow-client-briefs", "Client Briefs", "The real Client Briefs flow: on a schedule it collects tickets and contracts from HaloPSA and documentation from Hudu, joins them, has the AI write five briefs and publishes them to the worker's hub."),
]

# ------------------------------------------------------------------ workers
WORKERS = [
    dict(
        slug="ap-clerk", name="AP Clerk", icon="invoice", family="Finance",
        logos=["outlook", "business-central", "quickbooks"],
        card="Reads supplier invoices from the AP mailbox, codes every line and drafts the purchase invoice in Business Central. Anything new, unsure or over your limit waits for a person.",
        h1='Every supplier invoice, from the inbox <em class="r">to the books</em>.',
        lead="The AP Clerk picks up bills wherever they arrive, reads them, matches the supplier, codes each line to the right G/L account and drafts the invoice in your accounting system. When it is not sure, it stops and waits for a person.",
        facts=[("25", "supplier emails in our Business Central test run"), ("17", "entered as draft purchase invoices with no human touch"), ("5 + 3", "sent to a person, plus 2 duplicates and 1 statement stopped")],
        problem="Someone on the team spends hours a week opening PDFs, retyping supplier names, amounts and VAT, choosing an expense account and chasing duplicates. It is slow, it is boring, and the mistakes show up at month end.",
        steps=[
            ("Finds the invoice", "Reads the AP mailbox in Outlook (or a chat space). A PDF or a photo of a bill is enough.", "script"),
            ("Reads and understands it", "Extracts supplier, invoice number, dates, lines, tax and totals, even from scans.", "ai"),
            ("Checks against your books", "Looks up suppliers, G/L accounts and recent invoices in Business Central, spots duplicates and unknown suppliers.", "script"),
            ("Codes every line", "Chooses the G/L account for each line, separates VAT and scores its own confidence.", "ai"),
            ("Asks when unsure", "Below the confidence threshold, for a new supplier or when the arithmetic does not add up, it waits for a person.", "human"),
            ("Enters the invoice", "Creates a draft purchase invoice in Business Central with the original PDF attached, checks the VAT total and emails a report.", "script"),
        ],
        case_title="Case: 25 supplier emails into Business Central",
        case="We emailed 25 UK supplier documents to an AP mailbox and ran the AP Clerk against a Dynamics 365 Business Central company (the CRONUS UK demo). 17 were entered as draft purchase invoices with the right G/L accounts and the PDF attached, with no human touch. 5 went to a person: a blurry phone photo, a vague \"services as agreed\" line, an invoice whose lines did not add up, and 2 new suppliers. It stopped a byte-identical resend and a reused invoice number, and recognised a statement as not an invoice. On 7 drafts Business Central's VAT total differed from the printed one because those suppliers were set up without UK VAT, and the worker flagged each before posting.",
        media=("img", "/assets/img/bc-ap-drafts.jpg", "The 17 draft purchase invoices the AP Clerk entered in Business Central from 25 supplier emails (CRONUS UK demo company)."),
        video=None,
        systems=["outlook", "business-central", "quickbooks", "google-chat", "gmail"],
        next_note="Runs on Dynamics 365 Business Central and QuickBooks Online today. Invoices arrive through Outlook, Google Chat or Gmail.",
        faq=[("Does it post anything without approval?", "In Business Central it creates drafts only; a person reviews and posts them. You set the confidence threshold and which suppliers or amounts must be approved before a draft is made."),
             ("What if the invoice is a bad scan?", "It reads scans and photos, but if a field cannot be read with confidence it asks rather than guesses."),
             ("Can it handle VAT and multiple currencies?", "It reads tax lines and currency from the document and uses the tax codes set up in your accounting system.")],
    ),
    dict(
        slug="ar-collections", name="AR Collections Clerk", icon="invoice", family="Finance",
        logos=["business-central", "outlook"],
        card="Reads open customer invoices in Business Central, ages them and drafts a polite reminder per overdue customer in Outlook for a person to send.",
        h1='Overdue invoices, <em class="r">chased politely and on time</em>.',
        lead="The AR Collections Clerk reads your open sales invoices, sorts them by how overdue they are, drafts one reminder per customer with the exact invoices and amounts, and sends the finance team a summary with a cash-in forecast. Nothing goes to a customer until a person sends it.",
        facts=[("13", "open invoices read in our Business Central test"), ("4", "reminders drafted, one per overdue customer"), ("0", "emails sent to customers without a person")],
        problem="Chasing late payers is the job everyone postpones. Reminders go out late, with the wrong amounts, or not at all, and cash sits in receivables.",
        steps=[
            ("Reads the ledger", "Takes open sales invoices and customer balances from Business Central.", "script"),
            ("Ages every invoice", "Sorts them into current, 1-30, 31-60, 61-90 and 90+ days overdue.", "script"),
            ("Drafts the reminders", "Writes one reminder per customer in the right tone for how late it is, with a table of that customer's invoices.", "ai"),
            ("Leaves them for a person", "Saves each reminder as an Outlook draft. A person reviews and sends.", "human"),
            ("Reports", "Emails the finance team the ageing table and a weekly cash-in forecast.", "script"),
        ],
        case_title="Case: a Business Central test company",
        case="We ran the AR Collections Clerk on the CRONUS UK test company in Dynamics 365 Business Central. It read 13 open sales invoices across 4 customers, aged them, and found £44,005.48 overdue, all more than 90 days past due. It wrote one reminder per customer, each with a table of that customer's invoices built from Business Central figures, and left all 4 in Outlook Drafts for a person to review and send. Nothing went to customers; it sent one summary with the ageing table and the cash-in forecast to the finance mailbox.",
        media=None, video=None, systems=["business-central", "outlook"],
        next_note="Runs on Dynamics 365 Business Central today.",
        faq=[("Will it email my customers on its own?", "No. Reminders are drafts until a person sends them."),
             ("Can it match our tone?", "Yes. The tone per ageing bucket is set when the worker is configured.")],
    ),
    dict(
        slug="client-briefs", name="Client Briefs", icon="brief", family="IT services",
        logos=["halo", "hudu"],
        card="For IT service providers: reads each client's tickets, contract and devices in HaloPSA plus documentation in Hudu, and writes five briefs before the call.",
        h1='Know every client <em class="r">before the call</em>.',
        lead="Client Briefs joins what your PSA and your documentation platform know about each client and turns it into five short briefs, with every figure linked back to its source. Account managers walk into reviews prepared, in minutes instead of hours.",
        facts=[("5", "briefs per client, every figure linked to its source"), ("2", "systems joined: HaloPSA and Hudu"), ("100", "clients in our test IT-provider dataset")],
        problem="Before a quarterly review an account manager clicks through dozens of tickets, the contract, the device list, licences and backup status, spread over two systems that do not talk to each other. Most of the time the preparation simply does not happen.",
        steps=[
            ("Collects from HaloPSA", "Tickets, contract and devices for each client.", "script"),
            ("Collects from Hudu", "Documentation, licences and backups for the same client.", "script"),
            ("Joins the two", "Matches devices by serial number and people by email, so both systems describe one client.", "script"),
            ("Writes five briefs", "Health, open issues, assets, risks and talking points, each claim linked to the ticket or record behind it.", "ai"),
            ("Publishes to the hub", "Account managers open the client page, read, and jump to the evidence in one click.", "script"),
        ],
        case_title="Case: a 100-client IT provider, end to end",
        case="We built a realistic IT-provider dataset of 100 fictional clients in HaloPSA and Hudu, with problems planted in it (expiring warranties, failed backups, licence gaps). Client Briefs runs on a schedule, refreshes a client when its data changes, and publishes five briefs per client with links straight back to the ticket or the Hudu record. Passwords stored in the documentation platform are read only as names and dates, never as values.",
        media=None, video="flow-client-briefs", systems=["halo", "hudu"], next_note="",
        faq=[("Does it change anything in HaloPSA or Hudu?", "No. It only reads. Briefs are published to the worker's own portal."),
             ("Can we use it with another PSA?", "The worker reads HaloPSA and Hudu today. Ask us about another PSA or documentation tool; it is agreed with you before we start and priced in your Microsoft private offer.")],
    ),
    dict(
        slug="security-operations", name="Security Operations", icon="shield", family="Security",
        logos=["microsoft-365", "entra", "defender"],
        card="Security workers on one board: Microsoft 365 and Entra ID controls graded, evidence collected, exploited vulnerabilities and Defender alerts triaged, and a plain-English briefing.",
        h1='A security team of digital workers, <em class="r">on one board</em>.',
        lead="Specialised workers share one findings board. Each does one job well (enrichment, hunting, triage, posture checks) and the later ones build on what the earlier ones found. A person approves every containment action.",
        facts=[("13", "security workers on one board"), ("1", "board for every finding, with its source"), ("0", "containment steps without an analyst")],
        problem="Small security teams drown in alerts and checklists. The important signal, an exposed bucket, an unpatched exploited CVE, a missing DMARC record, sits in a queue nobody has time to work through.",
        steps=[
            ("Indicator enrichment", "Looks up suspicious IPs, domains and hashes in public threat-intelligence feeds.", "script"),
            ("Threat hunting", "Correlates fresh intelligence with what is already known and writes hunt queries.", "ai"),
            ("Alert triage", "Scores alerts against the list of vulnerabilities known to be exploited in the wild.", "ai"),
            ("Posture checks", "Attack surface from certificate logs, email identity (SPF, DKIM, DMARC), public cloud storage, endpoint coverage.", "script"),
            ("Response proposals", "Drafts containment steps as a dry run. Nothing runs until an analyst approves it.", "human"),
            ("Daily briefing", "A SOC copilot summarises the whole board every morning.", "ai"),
        ],
        case_title="How we use it ourselves",
        case="Temy runs these workers on its own systems. Each finding keeps the evidence that produced it. Response actions are proposals only: they are recorded, explained and wait for a person. We do not publish our own results, and we will never publish yours.",
        media=("img", "/assets/img/shots/defender-triage-flow.webp", "The Defender alert worker: collect, triage, build, record, draft in Outlook."), video=None,
        systems=["microsoft-365", "entra", "defender", "outlook", "github", "digitalocean", "google-chat"],
        next_note="Microsoft 365 evidence (Entra ID, Secure Score) and Microsoft Defender alert triage write to the same board. Defender triage leaves its summary as a draft in Outlook.",
        faq=[("Will it block anything on its own?", "No. Containment is always a proposal that an analyst approves."),
             ("Which workers are in the team?", "Indicator enrichment, threat hunter, detection engineer (Sigma, Elastic, YARA), alert triage, incident investigator, attack surface, identity posture, endpoint coverage gaps, response proposals, SOC copilot, compliance evidence, Microsoft 365 evidence and Defender alert triage.")],
    ),
    dict(
        slug="compliance-evidence", name="Compliance Evidence", icon="check", family="Compliance",
        logos=["microsoft-365", "entra", "github"],
        card="Collects evidence for ISO 27001, SOC 2 and Cyber Essentials controls straight from Microsoft 365 and your other systems, grades each control and explains every gap.",
        h1='Audit evidence that <em class="r">collects itself</em>.',
        lead="The Compliance Evidence worker checks your controls against the systems that actually run your business, keeps the evidence with a timestamp and tells you in plain words what is missing.",
        facts=[("3", "frameworks: ISO 27001, SOC 2, Cyber Essentials"), ("1", "grade per control, with the check behind it"), ("0", "controls marked as passed without evidence")],
        problem="Before an audit, people take screenshots, export lists and paste them into folders. The evidence is out of date by the time the auditor reads it, and nobody can say how it was collected.",
        steps=[
            ("Reads the controls", "Starts from the ISO 27001 and SOC 2 controls you are in scope for.", "script"),
            ("Checks the real systems", "Microsoft 365 and Entra (MFA, admin roles, sign-in policy, Secure Score), email DNS, cloud resources, source code settings and certificates.", "script"),
            ("Grades each control", "Pass, partial or fail, with the exact check that produced the grade.", "ai"),
            ("Explains the gaps", "Writes what is missing and what would close it, in language a manager understands.", "ai"),
            ("Keeps the evidence", "Stores artefacts, provenance and history so the auditor sees how each result was made.", "script"),
        ],
        case_title="How we use it ourselves",
        case="We run the Compliance Evidence worker on our own Microsoft 365 and engineering systems, with controls mapped to ISO 27001:2022, SOC 2 and Cyber Essentials. Each control is graded with the evidence behind it and the change that would close a gap. A control the worker has no permission to read is marked not collected, never passed.",
        media=None, video=None, systems=["microsoft-365", "entra", "digitalocean", "github", "jira"],
        next_note="Intune device compliance, SharePoint sharing and mailbox forwarding are added as soon as the tenant grants their read permissions.",
        faq=[("Does this replace the auditor?", "No. It replaces the evidence-gathering, so the auditor's time goes on judgement."),
             ("Can we add our own controls?", "Yes. A control is a check plus a rule for grading it.")],
    ),
    dict(
        slug="sales-assistant", name="Sales Assistant", icon="sales", family="Sales",
        logos=["dynamics-365", "hubspot", "outlook"],
        card="Enriches and scores new leads in Dynamics 365 Sales or HubSpot, explains each score on the record and drafts the first email in Outlook.",
        h1='Every new lead, <em class="r">researched before you call</em>.',
        lead="The Sales Assistant takes new leads from your CRM, finds verified company and contact data, and writes it back to the record, so sales starts from facts instead of a bare email address.",
        facts=[("10", "Dynamics 365 leads enriched and scored in our test run"), ("5", "first-touch emails left as Outlook drafts"), ("0", "existing CRM fields overwritten")],
        problem="Leads arrive as a name and an email. Someone has to look up the company, the role and a verified address before anyone can call, and that research is where good leads go cold.",
        steps=[
            ("Picks up new leads", "Takes a small batch of open leads from Dynamics 365 Sales or HubSpot that have not been enriched yet.", "script"),
            ("Researches the person and company", "Looks them up with " + DATA_PROVIDER + ".", "script"),
            ("Verifies the email", "Keeps only addresses the provider can verify.", "script"),
            ("Checks and scores", "Matches each lead against existing contacts and accounts, then scores it with its reasons.", "ai"),
            ("Writes back safely", "Adds a note to the CRM record and drafts the first email in Outlook. It never overwrites what your team typed or sends anything itself.", "script"),
        ],
        case_title="Case: Dynamics 365 Sales, and our own HubSpot",
        case="We ran the Sales Assistant on a Dynamics 365 Sales trial with 10 open leads. It enriched all 10 through a contact-data provider and checked each against existing contacts and accounts (1 was already a contact, 5 worked at known accounts). It scored and explained every lead (5 worth a short email, 5 not worth outreach now), added the reasoning as a note on each lead without changing any field, and left 5 first-touch emails as Outlook drafts for a salesperson to send. On Temy's own HubSpot portal it runs every hour in small batches and writes its results to separate fields.",
        media=None, video=None, systems=["dynamics-365", "hubspot", "outlook"],
        next_note="Runs on Dynamics 365 Sales and HubSpot today.",
        faq=[("Will it email leads on its own?", "No. It researches and records. Outreach stays with your team."),
             ("Which contact-data provider does it use?", "It uses " + DATA_PROVIDER + ". Paid contact-data credits are bought on that account, not on our plan.")],
    ),
    dict(
        slug="research-monitor", name="Research and Monitoring", icon="radar", family="Research",
        logos=["serpapi", "google-sheets", "google-chat"],
        card="Reads the sources you care about every day, keeps what matters, rewrites it clearly and publishes a ranked digest. No repeats.",
        h1='The news that matters, <em class="r">read for you every morning</em>.',
        lead="Research workers watch websites, feeds and search results, decide what is worth your time, rewrite it in plain language and publish it as a digest or a portal, every day, without repeating themselves.",
        facts=[("793", "AI news stories ranked by one worker"), ("Daily", "runs, with no repeats"), ("4", "research workers live")],
        problem="Keeping up with regulation, a market or an industry means reading the same sources every day and throwing most of it away. It is necessary work that nobody wants.",
        steps=[
            ("Reads the sources", "RSS feeds, official websites and search results, on a schedule.", "script"),
            ("Drops what it has seen", "Every item is remembered, so nothing is published twice.", "script"),
            ("Ranks by impact", "An AI judge scores each item for relevance and explains why it matters.", "ai"),
            ("Rewrites clearly", "Short, plain summaries with a link to the original.", "ai"),
            ("Publishes", "To a public or private portal, a chat space or a spreadsheet.", "script"),
        ],
        case_title="Case: four research workers we run every day",
        case="AI Impact ranks AI news by its impact on the industry and has scored 793 stories. A legislative digest reads the Ukrainian parliament's news feed daily and publishes only the most valuable items. A business-events worker finds conferences and extracts dates, venues and ticket prices. A places worker rates restaurants against a written rubric. All four publish to their own portals.",
        media=None, video=None, systems=["serpapi", "google-sheets", "google-chat"], next_note="",
        faq=[("Can it watch our competitors or regulators?", "Yes. Give it the sources and what counts as important; the rest is configuration."),
             ("Where does the digest go?", "A web portal, a chat space, email or a spreadsheet.")],
    ),
]

# ------------------------------------------------------------------ pages
def band():
    return f"""<section class="tight"><div class="wrap"><div class="band rv">
<div><h2>Tell us about one job.</h2><p>We set up the digital worker with you. A person approves what matters.</p></div>
<div class="acts"><a class="btn white" href="/contact.html">Contact us {ARROW}</a></div>
</div></div></section>"""


def flows_block(dark=True, heading=True):
    tabs = "".join(f'<button type="button" class="{"on" if i == 0 else ""}" data-src="/assets/video/{f}.mp4" data-poster="/assets/video/{f}.jpg" data-title="{t}" data-cap="{H.escape(c)}">{t}</button>' for i, (f, t, c) in enumerate(FLOWS))
    f0 = FLOWS[0]
    head = """<div class="sec-head"><div class="stack"><span class="eyebrow">Real flows, recorded</span>
<h2>Watch a worker run, step by step.</h2>
<p class="lead">These are the actual flows behind our workers, recorded in the flow editor. The highlighted step is the one running; the dashed line is where it goes next.</p></div></div>""" if heading else ""
    return f"""<section class="{'dark' if dark else 'bg-soft'}"><div class="wrap" data-flows>
{head}
<div class="flow-tabs" role="tablist">{tabs}</div>
<div class="frame rv"><div class="chrome"><i></i><i></i><i></i><span data-title>{f0[1]}</span></div>
<video src="/assets/video/{f0[0]}.mp4" poster="/assets/video/{f0[0]}.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Recording of a digital worker flow running"></video></div>
<p class="muted" style="margin-top:16px" data-cap>{H.escape(f0[2])}</p>
<div class="legend"><span><i style="background:#e9f7ef;border:1px solid #9bd8b5"></i>Connector step (HaloPSA, Hudu)</span><span><i style="background:#fbe9e5;border:1px solid #f0b5a6"></i>AI agent step</span><span><i style="background:#fdecec;border:1px solid #f3a9a9"></i>Worker hub step</span></div>
</div></section>"""


# ------------------------------------------------------------------ media
VIDEOS = {
    "ready-workers-overview": "Ready digital workers, set up for you",
}

SHOTS = [
    ("a-person-approves", "A person approves what matters. The worker cannot approve for itself."),
    ("every-run-on-the-record", "Every run is on the record: each step, its result and its cost."),
    ("example-ap-clerk", "AP Clerk takes supplier invoices from Outlook to Business Central."),
    ("ap-clerk-invoice-checks", "AP Clerk: fields extracted and checked before anything is entered."),
    ("ap-clerk-flow", "The AP Clerk flow. Outlook, AI check, hub, Business Central."),
    ("defender-triage-flow", "Microsoft Defender alerts triaged by AI, drafts in Outlook."),
]


def video(slug, hero=False):
    """1080p for desktop, 720p for phones. The videos have no sound."""
    mode = 'data-hero autoplay muted loop preload="metadata"' if hero else 'controls muted preload="none"'
    return (f'<video {mode} playsinline width="1920" height="1080" poster="/assets/video/{slug}.jpg" aria-label="{VIDEOS[slug]}">'
            f'<source src="/assets/video/{slug}-1080.mp4" type="video/mp4" media="(min-width:900px)">'
            f'<source src="/assets/video/{slug}-720.mp4" type="video/mp4"></video>')


def gallery():
    items = "".join(f"""<a class="shot rv d{i % 3}" href="/assets/img/shots/{f}.webp" data-cap="{H.escape(c)}"><img src="/assets/img/shots/{f}-s.webp" alt="{H.escape(c)}" loading="lazy" width="800" height="408"><span>{c}</span></a>""" for i, (f, c) in enumerate(SHOTS))
    return f'<div class="grid g3 shots" data-gallery>{items}</div>'


# ------------------------------------------------------------------ pricing
# 2026-12-21 (Andrew): the site agrees with the two Microsoft Marketplace listings. Plan and per-task prices are public;
# setup and extra work have NO public price (Microsoft policy 100.4) - they are priced in the Microsoft private offer.
SETUP = [
    ("setup", "Setup", "flow", "We connect your systems with you, your Microsoft 365 administrator approves the connection, and we run the first real work together."),
    ("new-connector", "A system we do not connect to yet", "plug", "An ERP, a PSA or a line-of-business API your worker needs."),
    ("changes", "Changes to your process", "hand", "New steps, rules or approval points when the way you work changes."),
    ("care", "Watching and fixing", "eye", "Included in every plan: we watch every run and fix what fails."),
]


def setup_cards():
    cards = "".join(f'<div class="card rv d{i % 3}"><div class="ico">{icon(ic)}</div><h3>{n}</h3><p>{d}</p></div>'
                    for i, (k, n, ic, d) in enumerate(SETUP))
    return cards + (f'<a class="card rv d1" href="/contact.html?topic=setup"><div class="ico">{icon("arrow")}</div><h3>Ask us</h3>'
                    f'<p>Tell us the job and the systems. We reply within one working day.</p><span class="more">Contact us {ARROW}</span></a>')


def bo_plan_cards():
    out = []
    for i, (name, price, workers, (s, m, c), year, worth) in enumerate(BO_PLANS):
        hot = " hot" if name == "Standard" else ""
        out.append(f"""<div class="card plan{hot} rv d{i}"><span class="tag">{name}</span><div class="price">{price}<small>a month, or {year} a year</small></div>
<ul class="checks"><li>{workers} digital worker{'s' if workers > 1 else ''}</li><li>{s} simple, {m} medium and {c} complex tasks a month included: {worth} of tasks at the task prices, shared by tasks of any size</li><li>AI, run watching and fixes, and <!-- HOSTING -->hosting on Temy's Azure<!-- /HOSTING --> included</li><li>{HOSTING_SHORT}</li></ul>
<a class="btn ghost" href="/contact.html?topic=price">Contact us to buy {ARROW}</a></div>""")
    return "".join(out)


def task_table():
    rows = "".join(f"<tr><td><b>{n}</b></td><td><b>{p}</b></td><td>{e}</td></tr>" for n, p, e in TASK_PRICES)
    return f'<div class="tscroll"><table class="ptable"><tr><th>Task size</th><th>Price per task</th><th>What it is</th></tr>{rows}</table></div>'


def dev_table():
    rows = "".join(f"<tr><td><b>{n} flow{'s' if n > 1 else ''}</b></td><td><b>{p}</b> a month</td><td>{x} a month</td></tr>" for n, p, x in DEV_PLANS)
    return (f'<div class="tscroll"><table class="ptable"><tr><th>Plan</th><th>Price</th><th>Each extra flow</th></tr>{rows}'
            f'<tr><td><b>More than 10 flows</b></td><td colspan="2"><a href="/contact.html?topic=software-development">Contact us</a></td></tr></table></div>')


BO_NOTES = f"""<ul class="checks">
<li>Included tasks are shared: Starter includes $150.95 of tasks a month (100 simple, 30 medium, 7 complex), Standard $657.50 (400/130/40), Pro $1,489.50 (900/300/90). Tasks of any size use them up at the prices above; you pay only above that, up to the monthly limit you choose (by default $100, $200 or $400). When the limit is reached, new tasks wait until you raise it or the next month starts.</li>
<li>Example: a Starter month with 60 simple and 10 large tasks uses $119.20 of it, so nothing extra is charged.</li>
<li>One plan can run several of our digital workers. Each further digital worker: $75 for each month in which it finished at least one task. All workers on a plan share its included tasks.</li>
<li>IT providers can use one plan for their own clients. The first client organisation is included; each further one is $30 for each month in which it had at least one finished task.</li>
<li>No charge for users, runs or failed attempts. If a worker needs paid outside data (for example contact-data credits), you use your own account with that provider.</li></ul>"""

DEV_NOTES = f"""<ul class="checks">
<li>All flows in the plan, unlimited users.</li>
<li>The term is agreed with you in a private offer before we start: at least 3 months, paid in advance; 6 months cost 5% less and 12 months 10% less. Most teams start with 3 flows for 6 months: $1,140 a month.</li>
<li>Extra flows are agreed with you first and charged after a month in which they ran. Add flows any time; fewer flows when the term ends.</li>
<li>{DEV_AI_LINE}</li>
<li>Basic support is in every plan: if something in our system breaks, we fix it.</li>
<li><!-- HOSTING -->The workers run on your own Microsoft Azure subscription (you pay Microsoft for the machine).<!-- /HOSTING --></li></ul>"""


def pricing():
    body = f"""<section class="hero" style="padding-bottom:40px"><div class="wrap"><span class="eyebrow">Pricing</span>
<h1 style="max-width:960px">Plans on <em class="r">Microsoft Marketplace</em>.</h1>
<p class="lead">Both offers are bought on Microsoft Marketplace: buy a plan, or accept a private offer from us. {HOSTING_BOTH}</p>
<div class="cta"><a class="btn red" href="/contact.html?topic=price">Contact us {ARROW}</a><a class="btn ghost" href="#dev">Software development prices</a></div></div></section>
<section style="padding-top:20px" id="back-office"><div class="wrap">
<div class="sec-head"><div class="stack"><span class="eyebrow">Back office</span><h2>{BO}</h2>
<p class="lead">A monthly fee that includes digital workers and a number of finished tasks, then a set price per task with a monthly limit you choose.</p></div></div>
<div class="grid g3">{bo_plan_cards()}</div>
<h3 style="margin:40px 0 8px">Task sizes</h3>
<p class="muted" style="margin-bottom:16px">Each kind of task a worker does has one size, agreed with you before we start and shown on every task. Price per task above the included ones:</p>{task_table()}
<div style="margin-top:28px">{BO_NOTES}</div>
<p class="muted" style="margin-top:18px">{BUY_LINE} Sign in with your work or personal Microsoft account.</p></div></section>
<section class="bg-soft" id="dev"><div class="wrap">
<div class="sec-head"><div class="stack"><span class="eyebrow">Software development</span><h2>{DEV}</h2>
<p class="lead">You pay for how many flows work in parallel. Each flow takes a ticket and finishes it as a tested pull request.</p></div>
<a class="btn ghost" href="/software-development.html">What the flows do {ARROW}</a></div>
{dev_table()}
<div style="margin-top:28px">{DEV_NOTES}</div>
<p class="muted" style="margin-top:18px">{DEV_BUY_LINE} Sign in with your work or personal Microsoft account.</p></div></section>
<section><div class="wrap"><div class="sec-head"><div class="stack"><span class="eyebrow">Setup and extra work</span><h2>Agreed before we start.</h2>
<p class="lead">{SETUP_LINE}</p></div></div>
<div class="grid g3">{setup_cards()}</div></div></section>
<section class="tight bg-soft"><div class="wrap split" style="align-items:start"><div class="stack"><span class="eyebrow">Questions</span><h2>About pricing.</h2></div><div class="faq">
<details open><summary>Where do I buy?</summary><p>On Microsoft Marketplace. Buy a public plan, or accept a private offer from us. Until our listing link is published here, <a href="/contact.html?topic=price">contact us</a> and we send you the link or a private offer.</p></details>
<details><summary>When am I charged?</summary><p>Only after we activate the subscription. Back office: after a call and your Microsoft 365 administrator's approval. Software development: after we agree the term with you. Nothing is charged before.</p></details>
<details><summary>Is AI included?</summary><p>In the back office plans, yes. In the software development plans, AI tokens are paid on your own Anthropic account (an API key), on top of the plan.</p></details>
<details><summary>Can I try it first?</summary><p>Contact us. We can show you a worker running on sample data and talk about a first small job.</p></details>
<details><summary>Can it run in our own Azure?</summary><p><!-- HOSTING -->Yes. Connect your Azure subscription in the app (Connect Azure); we get access to one resource group only. We set up and look after the virtual machine there, and you pay Microsoft for the machine directly. For back office the plan price does not change; software development always runs in your own Azure, or your IT provider's.<!-- /HOSTING --></p></details>
<details><summary>Can I buy through my IT partner?</summary><p>IT providers can use one back office plan for their own clients. <a href="/partners.html">Partners</a> and their clients buy through Microsoft Marketplace too.</p></details>
<details><summary>What about refunds?</summary><p>Refunds follow Microsoft Marketplace rules.</p></details>
</div></div></section>
{band()}"""
    write("/pricing.html", "Pricing | Temy Digital Workers", "Microsoft Marketplace plans for Temy Digital Workers for Back Office and for Software Development.", body, "/pricing.html")


def custom():
    body = f"""<section class="hero" style="padding-bottom:40px"><div class="wrap"><span class="eyebrow">Setup and extra work</span>
<h1 style="max-width:900px">We set up the worker <em class="r">with you</em>.</h1>
<p class="lead">{SETUP_LINE}</p>
<div class="cta"><a class="btn red" href="/contact.html?topic=setup">Contact us {ARROW}</a><a class="btn ghost" href="/pricing.html">Plans and prices</a></div></div></section>
<section style="padding-top:20px"><div class="wrap"><div class="grid g3">{setup_cards()}</div>
<p class="muted" style="margin-top:28px">For software development, the setup depends on your stack: private packages, browser tests, CI, deploy, mobile apps, on-premises systems, VPN or regulated data, or code for devices (we do not sell hardware).</p></div></section>
{band()}"""
    write("/custom.html", "Setup and extra work | Temy Digital Workers", "Setup and extra work are agreed with you before we start and priced in your Microsoft private offer.", body, "/pricing.html")


# ------------------------------------------------------------------ software development
DEV_STEPS = [
    ("Takes a ticket", "A free flow takes the next ticket from Jira or our task tracker.", "script"),
    ("Plans the change", "Reads the ticket and your code and writes a plan.", "ai"),
    ("Writes the code", "Makes the change on its own branch in your repository.", "ai"),
    ("Runs your tests", "Builds the code and runs your tests; a failure goes back to the code step.", "script"),
    ("Reviews its own work", "Review notes are fixed before anyone sees the pull request.", "ai"),
    ("Opens a pull request", "With a summary, the checks and the review notes.", "script"),
    ("Merge, if you want it", "A person decides what gets merged. If you want, it merges when everything is green.", "human"),
    ("Deploys to stage", "Optional: if it is part of your setup, it deploys the change to your stage server.", "script"),
]

DEV_SHOTS = [
    ("1-the-board", "The board: a flow on every ticket in progress."),
    ("2-a-run-step-by-step", "A run, step by step."),
    ("3-the-pull-request", "The pull request the flow opened: tests passed, review notes fixed."),
    ("4-review-notes-fixed", "Review notes found by the flow and fixed before the pull request."),
    ("5-every-run-on-the-record", "Every run is on the record."),
]


def software_development():
    steps = "".join(f"""<div class="row rv{' gate' if who == 'human' else ''}"><div class="n">{i + 1}</div><div><h3>{t}</h3><p>{d}</p>
<span class="who {who}">{ {'ai': 'AI agent', 'script': 'Automated step', 'human': 'Person decides'}[who] }</span></div></div>""" for i, (t, d, who) in enumerate(DEV_STEPS))
    shots = "".join(f"""<a class="shot rv d{i % 3}" href="/assets/img/dev/{f}.png" data-cap="{H.escape(c)}"><img src="/assets/img/dev/{f}.png" alt="{H.escape(c)}" loading="lazy" width="1280" height="720"><span>{c}</span></a>""" for i, (f, c) in enumerate(DEV_SHOTS))
    body = f"""<section class="hero w-hero"><div class="wrap hero-grid">
<div><span class="eyebrow">{DEV}</span>
<h1>Digital workers that <em class="r">take your tickets and finish them</em>.</h1>
<p class="lead" style="margin-top:20px">Put a ticket on the board. A Temy digital worker plans the change, writes the code, runs your tests, reviews its own work and opens a pull request in your repository. If you want, it merges when everything is green and, if your setup includes it, deploys to your stage server. A person decides what gets merged, and every step of every run is recorded.</p>
<div class="cta" style="margin-top:28px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn red" href="/contact.html?topic=software-development">Contact us {ARROW}</a><a class="btn ghost" href="/pricing.html#dev">Prices</a></div>
<div class="facts"><div class="fact"><b>1-10</b><span>flows working in parallel</span></div><div class="fact"><b>$600</b><span>a month for 1 flow</span></div><div class="fact"><b>Every</b><span>step of every run on the record</span></div></div></div>
<div class="rv"><a class="shot" href="/assets/img/dev/1-the-board.png" data-cap="The board: a flow on every ticket in progress. Sample data."><img src="/assets/img/dev/1-the-board.png" alt="The board: a flow on every ticket in progress (sample data)" width="1280" height="720" style="width:100%;height:auto;border-radius:16px;box-shadow:var(--shadow)"></a>
<p class="muted small" style="margin-top:10px">Sample data.</p></div>
</div></section>
<section id="how" class="bg-soft"><div class="wrap split" style="align-items:start">
<div class="stack" style="position:sticky;top:110px"><span class="eyebrow">Step by step</span><h2>From ticket to pull request.</h2>
<p class="lead">Each step is an automated action, an AI agent or a person's decision. You set the limits: reviews, tests and who may merge.</p></div>
<div class="timeline">{steps}</div></div></section>
<section><div class="wrap"><div class="grid g3">
<div class="card rv"><div class="ico">{icon('flow')}</div><h3>Flows in parallel</h3><p>Each flow works on one ticket at a time. With 3 flows, three tickets are in progress at once; the next ticket waits for a free flow.</p></div>
<div class="card rv d1"><div class="ico">{icon('hand')}</div><h3>A person decides the merge</h3><p>The flow opens the pull request with its tests and review notes. Merging stays with your team, or with your rules if you let it merge when everything is green.</p></div>
<div class="card rv d2"><div class="ico">{icon('eye')}</div><h3>Every run on the record</h3><p>Each step, its result and its log are kept with the run, so you see what was done and why.</p></div>
</div></div></section>
<section class="bg-soft"><div class="wrap"><div class="sec-head"><div class="stack"><span class="eyebrow">Screens</span><h2>See it work.</h2><p class="lead">Product screens with sample data. Click one to enlarge it.</p></div></div>
<div class="grid g3 shots" data-gallery>{shots}</div></div></section>
<section><div class="wrap split" style="align-items:start"><div class="stack"><span class="eyebrow">Pricing</span><h2>Priced by flows in parallel.</h2>
<p class="lead">All flows in the plan, unlimited users. Bought on Microsoft Marketplace.</p>
<a class="btn ghost" href="/pricing.html#dev">All pricing {ARROW}</a></div>
<div>{dev_table()}<div style="margin-top:24px">{DEV_NOTES}</div><p class="muted" style="margin-top:14px">{DEV_BUY_LINE}</p></div></div></section>
<section class="bg-soft"><div class="wrap"><div class="grid g3">
<div class="card rv"><div class="ico">{icon('brief')}</div><h3>What you need</h3><ul class="checks"><li>Your code in a Git repository (GitHub or Bitbucket)</li><li>Tasks in Jira or our task tracker</li><li>Your own Anthropic account (an API key) for the AI tokens</li></ul></div>
<div class="card rv d1"><div class="ico">{icon('coin')}</div><h3>AI</h3><p>{DEV_AI_LINE}</p></div>
<div class="card rv d2"><div class="ico">{icon('server')}</div><h3>Where it runs</h3><p>{HOSTING_DEV}</p></div>
</div></div></section>
<section><div class="wrap">
<div class="sec-head"><div class="stack"><span class="eyebrow">How you start</span><h2>Four steps to your first pull request.</h2></div></div>
<div class="grid g4 how">
<div class="card rv"><h3>Contact us</h3><p>We reply within one working day.</p></div>
<div class="card rv d1"><h3>Discovery call</h3><p>About an hour: your stack, your tools and how you ship. We agree the setup and how many flows to run at once.</p></div>
<div class="card rv d2"><h3>Onboarding session</h3><p>1-2 hours: we connect your repositories, your task tracker and your Anthropic API key. You get flow templates and a manual from day one.</p></div>
<div class="card rv d3"><h3>Tickets in, pull requests out</h3><p>You add tickets and the flows take them as they free up. For the first 2-4 weeks we give hands-on support.</p></div>
</div>
<p class="muted" style="margin-top:24px">{SETUP_LINE}</p></div></section>
<section class="tight bg-soft"><div class="wrap split" style="align-items:start"><div class="stack"><span class="eyebrow">Questions</span><h2>What teams ask.</h2></div><div class="faq">
<details open><summary>Will it merge code on its own?</summary><p>Only if you want it to, and only when everything is green. Otherwise it opens a pull request and a person decides.</p></details>
<details><summary>Which AI does it use?</summary><p>{DEV_AI_LINE} AI can be wrong, so you set the limits: reviews, tests and who may merge.</p></details>
<details><summary>Which tools does it work with?</summary><p>Your code in a Git repository (GitHub or Bitbucket) and tasks in Jira or our task tracker. Ask us about the rest of your stack on the discovery call.</p></details>
<details><summary>What does basic support cover?</summary><p>If something in our system breaks, we fix it. It does not cover bugs in your own code, outages of third-party services, or new flows.</p></details>
</div></div></section>
{band()}"""
    write("/software-development.html", f"{DEV}: tickets to tested pull requests", "AI digital workers that turn tickets into tested pull requests. Priced by flows in parallel, bought on Microsoft Marketplace.", body, "/software-development.html")


# ------------------------------------------------------------------ home
MS = ["microsoft-365", "outlook", "business-central", "dynamics-365", "entra", "defender", "sharepoint"]


def home():
    ms = chips(MS)
    others = chips([n for n in LOGO_NAMES if n not in MS and n != "teams"]) * 2
    jobs = "".join(f'<a class="card worker-card rv d{i % 3}" href="/workers/{w["slug"]}.html"><span class="tag">{w["family"]}</span><h3>{w["name"]}</h3><p>{w["card"]}</p><div class="logos">{logos(w["logos"])}</div></a>'
                   for i, w in enumerate(x for x in WORKERS if x["slug"] in ("ar-collections", "sales-assistant", "compliance-evidence")))
    body = f"""
<section class="hero home-hero"><div class="wrap wide hero-grid">
<div><span class="eyebrow">Ready digital workers, set up for you</span>
<h1>Ready digital workers.<br><em class="r">Set up for you, on&nbsp;your&nbsp;systems.</em></h1>
<p class="lead">Temy Digital Workers are AI agents that finish whole jobs: back-office work in Outlook and Business Central, and tickets in your Git repository. We set them up with you, a person approves what matters, and every step is on the record. {HOSTING_BOTH}</p>
<div class="cta"><a class="btn red big" href="/contact.html">Contact us {ARROW}</a><a class="btn ghost big" href="/workers.html">See the workers</a></div>
<div class="trust-line"><span>We set it up with you</span><span>Only a person can approve</span></div></div>
<div class="vid hero-vid">{video("ready-workers-overview", hero=True)}<button type="button" class="vid-btn" data-replay>Watch from the start <b>0:40</b></button></div>
</div></section>

<section class="tight ms"><div class="wrap center"><p class="muted" style="margin-bottom:18px">Works inside your Microsoft 365 tenant</p><div class="chips">{ms}</div></div></section>

<section class="bg-soft" id="offers"><div class="wrap">
<div class="sec-head"><div class="stack"><span class="eyebrow">Two offers on Microsoft Marketplace</span>
<h2>Temy Digital Workers <em class="r">for Back Office and for Software Development</em>.</h2>
<p class="lead">Ready workers that we set up for you. Buy a plan on Microsoft Marketplace, or accept a private offer from us.</p></div></div>
<div class="grid g2">
<a class="card rv" href="/workers.html"><div class="ico">{icon('invoice')}</div><span class="tag">From $345 a month</span><h3>{BO}</h3>
<p>Digital workers that finish back-office jobs inside your Microsoft 365 and Business Central: supplier invoices, payment reminders, security checks and more. A person approves anything that matters before it is posted or sent.</p>
<span class="more">See the workers {ARROW}</span></a>
<a class="card rv d1" href="/software-development.html"><div class="ico">{icon('flow')}</div><span class="tag">From $600 a month</span><h3>{DEV}</h3>
<p>Digital workers that take your tickets and finish them: plan, code, tests, review and a pull request in your repository. Priced by how many flows work in parallel.</p>
<span class="more">See how it works {ARROW}</span></a>
</div></div></section>

<section><div class="wrap">
<div class="sec-head"><div class="stack"><span class="eyebrow">What a digital worker is</span><h2>One job, done end to end. <em class="r">Not a chatbot.</em></h2></div></div>
<div class="grid g4">
<div class="card rv"><div class="ico">{icon('check')}</div><h3>Finishes the work</h3><p>It takes work from where it arrives (a mailbox, a system, a schedule) and leaves a finished result where your team works.</p></div>
<div class="card rv d1"><div class="ico">{icon('plug')}</div><h3>In your Microsoft 365</h3><p>It works through its own least-privilege Entra app that your admin approves, and reads your tenant through Microsoft Graph.</p></div>
<div class="card rv d2"><div class="ico">{icon('hand')}</div><h3>A person in control</h3><p>You decide where it stops and waits. Only a person can approve; the worker can never approve for itself.</p></div>
<div class="card rv d3"><div class="ico">{icon('eye')}</div><h3>On the record</h3><p>Inputs, each step, the results and who approved them. You always see what was done and why.</p></div>
</div></div></section>

<section class="bg-soft" id="examples"><div class="wrap">
<div class="sec-head"><div class="stack"><span class="eyebrow">Ready workers</span><h2>Two of our back-office workers.</h2>
<p class="lead">Ready workers that we set up on your systems with you. Other jobs are set up on the same platform after a call.</p></div></div>
<div class="split ex"><div class="vid rv"><img src="/assets/img/shots/example-ap-clerk.webp" alt="AP Clerk home: supplier invoices from Outlook, checked by AI, waiting for an approver or drafted in Business Central (sample data)" width="1280" height="653" loading="lazy" style="width:100%;height:auto"></div>
<div class="stack"><span class="tag">Finance</span><h3 class="h">AP Clerk for Business Central</h3>
<p class="muted">Reads supplier invoices from the AP mailbox, matches the vendor, codes each line, catches duplicates and VAT differences, and drafts the purchase invoice with the PDF attached.</p>
<ul class="checks"><li>Anything new, unsure or over your limit waits for an approver</li><li>Nothing is posted in Business Central without a person</li></ul>
<a class="btn ghost" href="/workers/ap-clerk.html">See the AP Clerk {ARROW}</a></div></div>
<div class="split rev ex"><div class="vid rv"><img src="/assets/img/shots/defender-triage-flow.webp" alt="The Defender alert worker: collect, triage, build, record, draft in Outlook" width="1920" height="979" loading="lazy" style="width:100%;height:auto"></div>
<div class="stack"><span class="tag">Security</span><h3 class="h">Microsoft Security Operations</h3>
<p class="muted">Security workers on one board. They grade Microsoft 365 and Entra ID controls, collect evidence for ISO 27001 and SOC 2, triage exploited vulnerabilities, write detection rules and send a plain-English briefing.</p>
<ul class="checks"><li>Every finding shows where it came from and how it was checked</li><li>Containment steps are proposals until an analyst approves</li></ul>
<a class="btn ghost" href="/workers/security-operations.html">See Security Operations {ARROW}</a></div></div>
</div></section>

<section><div class="wrap">
<div class="sec-head"><div class="stack"><span class="eyebrow">More workers</span><h2>More ready workers.</h2></div><a class="btn ghost" href="/workers.html">All workers {ARROW}</a></div>
<div class="grid g3">{jobs}</div></div></section>

<section class="bg-soft" id="screens"><div class="wrap">
<div class="sec-head"><div class="stack"><span class="eyebrow">Screens</span><h2>See the product.</h2><p class="lead">Real product screens. Click one to enlarge it.</p></div></div>
{gallery()}</div></section>

<section><div class="wrap">
<div class="sec-head"><div class="stack"><span class="eyebrow">How it works</span><h2>Four steps to a working worker.</h2></div><a class="btn ghost" href="/how-it-works.html">More detail {ARROW}</a></div>
<div class="grid g4 how">
<div class="card rv"><h3>Contact us</h3><p>We reply within one working day.</p></div>
<div class="card rv d1"><h3>A call, about an hour</h3><p>The job, your systems and what a finished task means for you.</p></div>
<div class="card rv d2"><h3>Approve and set up</h3><p>Your Microsoft 365 administrator approves the connection. We set the worker up and run it on your real data with you.</p></div>
<div class="card rv d3"><h3>It runs</h3><p>You see every task and approve what needs a person. We watch the runs and fix what fails.</p></div>
</div></div></section>

<section class="tight bg-soft"><div class="wrap center">
<h2 style="margin-bottom:12px">And the other systems you use</h2><p class="muted" style="margin-bottom:24px">Need a system that is not here? <a href="/contact.html?topic=setup">Ask us</a>.</p>
<div class="marquee"><div class="track">{others}</div></div></div></section>

<section><div class="wrap split" style="align-items:start"><div class="stack"><span class="eyebrow">Pricing</span><h2>Plans on Microsoft Marketplace.</h2>
<p class="lead">Back office from $345 a month, software development from $600 a month. Nothing is charged before we activate your plan.</p>
<p class="muted">Back office plans include tasks worth $150.95 to $1,489.50 a month, shared by tasks of any size. Each kind of task has one size, agreed before we start; above the included ones a task costs $0.20 (micro) to $15 (extra-large).</p>
<a class="btn ghost" href="/pricing.html">See the plans {ARROW}</a></div>
<div class="faq">
<details open><summary>What do I need to start?</summary><p>For back-office work, a Microsoft 365 tenant, Business Central for finance workers, and an administrator who can approve the connection. For software development, your code in a Git repository, tasks in Jira or our task tracker, and your own Anthropic API key.</p></details>
<details><summary>Can it act without approval?</summary><p>You decide where it stops and waits. At those points only a person can approve. The AP Clerk drafts purchase invoices in Business Central; a person posts them.</p></details>
<details><summary>Do I have to set it up myself?</summary><p>No. We set up the worker with you, connect your systems and check the first real work together. {SETUP_LINE}</p></details>
<details><summary>Which AI does it use?</summary><p>Workers use Anthropic Claude to read documents and propose decisions. Proposals can be wrong, which is why approval steps exist. In back office plans the AI is included; for software development, AI tokens are paid on your own Anthropic account.</p></details>
<details><summary>Can you take on a job that is not listed?</summary><p>Other jobs are set up on the same platform after a call. See <a href="/custom.html">setup and extra work</a>.</p></details>
<details><summary>Where can I read about security?</summary><p>On the <a href="/trust.html">Security</a> page. We also answer security questionnaires.</p></details>
</div></div></section>
{band()}"""
    write("/index.html", "Temy Digital Workers for Back Office and for Software Development",
          "Ready AI digital workers, set up for you: back-office jobs in Microsoft 365 and Business Central, and tickets turned into tested pull requests.", body)


def workers_index():
    rows = "".join(f"""<a class="card worker-card rv d{i % 3}" href="/workers/{w['slug']}.html"><div class="ico">{icon(w['icon'])}</div>
<span class="tag">{w['family']}</span><h3>{w['name']}</h3><p>{w['card']}</p>
<div class="facts" style="grid-template-columns:1fr;margin-top:18px"><div class="fact"><b>{w['facts'][0][0]}</b><span>{w['facts'][0][1]}</span></div></div>
<div class="logos">{logos(w['logos'])}</div><span class="more">Open {ARROW}</span></a>""" for i, w in enumerate(WORKERS))
    body = f"""<section class="hero" style="padding-bottom:40px"><div class="wrap"><span class="eyebrow">{BO}</span>
<h1 style="max-width:900px">Ready workers, <em class="r">set up for you</em>.</h1>
<p class="lead">Each of these digital workers runs today and has a case we can show you. We set it up on your systems with you. Other jobs are set up on the same platform after a call.</p>
<div class="cta"><a class="btn red" href="/contact.html">Contact us {ARROW}</a><a class="btn ghost" href="/pricing.html">Plans and prices</a></div></div></section>
<section style="padding-top:20px"><div class="wrap"><div class="grid g3">{rows}</div></div></section>
<section class="bg-soft tight"><div class="wrap split">
<div class="stack"><span class="eyebrow">Something else?</span><h2>Most back-office jobs fit the same shape.</h2>
<p class="lead">Read something, check it against a system, decide, ask a person when needed, write the result back. If your process looks like that, <a href="/contact.html">tell us about it</a>: other jobs are set up on the same platform after a call.</p></div>
<div class="grid g2">
<div class="card"><div class="ico">{icon('coin')}</div><h3>Finance</h3><p>Collections reminders, expense checks, bank reconciliation.</p></div>
<div class="card"><div class="ico">{icon('users')}</div><h3>Operations</h3><p>Onboarding checklists, licence reviews, contract renewals.</p></div>
</div></div></section>
<section class="tight"><div class="wrap center"><p class="lead" style="margin:0 auto">Looking for software development? See <a href="/software-development.html">{DEV}</a>.</p></div></section>
{band()}"""
    write("/workers.html", f"Workers | {BO}", "Ready digital workers we set up for you: AP Clerk, AR Collections, Client Briefs, Security Operations, Compliance Evidence, Sales Assistant and Research.", body, "/workers.html")


def worker_page(w):
    steps = "".join(f"""<div class="row rv{' gate' if who == 'human' else ''}"><div class="n">{i + 1}</div><div><h3>{t}</h3><p>{d}</p>
<span class="who {who}">{ {'ai': 'AI agent', 'script': 'Automated step', 'human': 'Person decides'}[who] }</span></div></div>""" for i, (t, d, who) in enumerate(w["steps"]))
    facts = "".join(f'<div class="fact"><b>{a}</b><span>{b}</span></div>' for a, b in w["facts"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in w["faq"])
    media = ""
    if w["media"]:
        _, src, cap = w["media"]
        media = f"""<div class="frame rv" style="margin-top:28px"><div class="chrome"><i></i><i></i><i></i><span>{w['name']} portal</span></div><img src="{src}" alt="{H.escape(cap)}" loading="lazy"></div><p class="muted small" style="margin-top:10px">{cap}</p>"""
    clip = ""
    if w["video"] in VIDEOS:
        clip = f"""<section class="bg-soft" style="border-top:1px solid var(--line)"><div class="wrap"><span class="eyebrow">Video</span><h2 style="margin:14px 0 28px">Watch the worker.</h2>
<div class="vid rv">{video(w["video"])}</div></div></section>"""
    elif w["video"]:
        f = next(x for x in FLOWS if x[0] == w["video"])
        clip = f"""<section class="dark"><div class="wrap"><span class="eyebrow">The real flow</span><h2 style="margin:14px 0 10px">Watch the {w['name']} run.</h2>
<p class="lead">{H.escape(f[2])}</p>
<div class="frame rv" style="margin-top:28px"><div class="chrome"><i></i><i></i><i></i><span>{w['name']} flow</span></div>
<video src="/assets/video/{f[0]}.mp4" poster="/assets/video/{f[0]}.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Recording of the {w['name']} flow running"></video></div></div></section>"""
    others = "".join(f'<a class="card rv" href="/workers/{o["slug"]}.html"><span class="tag">{o["family"]}</span><h3>{o["name"]}</h3><p>{o["card"]}</p></a>' for o in WORKERS if o is not w)
    note = f'<p class="muted small" style="margin-top:14px">{w["next_note"]}</p>' if w["next_note"] else ""
    body = f"""<section class="hero w-hero"><div class="wrap hero-grid">
<div><div class="crumbs"><a href="/workers.html">Back office workers</a> / {w['family']}</div>
<h1>{w['h1']}</h1><p class="lead" style="margin-top:20px">{w['lead']}</p>
<div class="cta" style="margin-top:28px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn red" href="/contact.html?worker={w['slug']}">Contact us {ARROW}</a></div>
<div class="facts">{facts}</div></div>
<div class="rv"><div class="card" style="padding:32px"><div class="ico">{icon(w['icon'])}</div><span class="tag">The problem it solves</span>
<p style="font-size:18px;color:var(--ink)">{w['problem']}</p>
<div class="sys">{chips(w['systems'])}</div>{note}</div></div>
</div></section>
<section id="how" class="bg-soft"><div class="wrap split" style="align-items:start">
<div class="stack" style="position:sticky;top:110px"><span class="eyebrow">Step by step</span><h2>What the {w['name']} does.</h2>
<p class="lead">Each step is either an automated action, an AI agent's judgement or a person's decision. You choose where the people are.</p>{media}</div>
<div class="timeline">{steps}</div></div></section>
{clip}
<section><div class="wrap"><div class="case-box rv"><span class="eyebrow">Real case</span><h2 style="margin:14px 0 16px">{w['case_title']}</h2><p class="lead" style="max-width:none;color:var(--ink)">{w['case']}</p></div></div></section>
<section class="tight"><div class="wrap split" style="align-items:start"><div class="stack"><span class="eyebrow">Questions</span><h2>What people ask.</h2></div><div class="faq">{faq}</div></div></section>
<section class="bg-soft"><div class="wrap"><div class="sec-head"><div class="stack"><span class="eyebrow">More workers</span><h2>Other ready workers.</h2></div></div><div class="grid g3">{others}</div></div></section>
{band()}"""
    write(f"/workers/{w['slug']}.html", f"{w['name']} | {BO}", w["card"], body, "/workers.html")


def how():
    body = f"""<section class="hero" style="padding-bottom:48px"><div class="wrap"><span class="eyebrow">How it works</span>
<h1 style="max-width:960px">A worker is a flow: <em class="r">steps you can see and test</em>.</h1>
<p class="lead">We set up each worker for you as a flow of steps and test it with you, first on sample data and then on your real work. Each step is a script, an AI agent or a person, and the platform makes sure every step finishes, is recorded and can be replayed.</p></div></section>
{flows_block(dark=True)}
<section><div class="wrap"><div class="grid g3">
<div class="card rv"><div class="ico">{icon('flow')}</div><h3>Flows, not black boxes</h3><p>Each worker is a graph of named steps. You can read it and see exactly which step a run is in.</p></div>
<div class="card rv d1"><div class="ico">{icon('clock')}</div><h3>Durable by design</h3><p>Runs survive restarts and outages. A failed step retries or parks for a person; it never silently disappears.</p></div>
<div class="card rv d2"><div class="ico">{icon('hand')}</div><h3>Approval gates</h3><p>Any step can wait for a person. Only a person can approve. The run pauses, keeps its place and continues on approval.</p></div>
<div class="card rv"><div class="ico">{icon('lock')}</div><h3>Its own identity</h3><p>Each worker uses its own credentials, injected for one run only and encrypted at rest.</p></div>
<div class="card rv d1"><div class="ico">{icon('eye')}</div><h3>Everything recorded</h3><p>Logs, reports, artefacts and cost for every run, kept with the run and visible in the worker's portal.</p></div>
<div class="card rv d2"><div class="ico">{icon('server')}</div><h3>Runs on Microsoft Azure</h3><p>{HOSTING_BOTH} We watch the runs and fix what fails.</p></div>
</div></div></section>
<section class="bg-soft"><div class="wrap"><div class="sec-head"><div class="stack"><span class="eyebrow">Architecture</span><h2>How data flows through a worker.</h2>
<p class="lead">A trigger starts a run. The control plane freezes the flow, its prompts and its identity into the run; <!-- HOSTING -->a worker server on Microsoft Azure (Temy's or your own Azure subscription for back office; always your own for software development)<!-- /HOSTING --> carries out every step and reports each result back.</p></div></div>
<div class="frame rv"><img src="/assets/img/architecture.jpg" alt="Architecture: triggers, control plane, execution sandbox, models, connectors and results" loading="lazy"></div></div></section>
<section><div class="wrap split"><div class="stack"><span class="eyebrow">Pricing</span><h2>Plans on Microsoft Marketplace.</h2>
<p class="lead">{BUY_LINE}</p>
<a class="btn red" href="/pricing.html" style="margin-top:8px">See the plans {ARROW}</a></div>
<div class="grid g2"><div class="card"><span class="tag">Setup</span><h3>Together with you</h3><p>We agree the limits, connect your systems and check the first real work with you.</p></div>
<div class="card"><span class="tag">Private offer</span><h3>Setup and extra work</h3><p>{SETUP_LINE}</p></div></div></div></section>
{band()}"""
    write("/how-it-works.html", "How it works | Temy Digital Workers", "Digital workers are durable flows of scripts, AI agents and human approvals, recorded step by step.", body, "/how-it-works.html")


def trust():
    body = f"""<section class="hero" style="padding-bottom:40px"><div class="wrap"><span class="eyebrow">Security and data</span>
<h1 style="max-width:900px">Built to be <em class="r">trusted with real systems</em>.</h1>
<p class="lead">A digital worker touches your books, your clients, your code and your infrastructure. These are the rules every one of them follows.</p></div></section>
<section style="padding-top:24px"><div class="wrap"><div class="grid g2">
<div class="card rv"><div class="ico">{icon('hand')}</div><h3>People decide what matters</h3><p>Posting, sending, merging and changing things can always require approval. Security response actions are proposals only, every time.</p></div>
<div class="card rv d1"><div class="ico">{icon('lock')}</div><h3>Least privilege</h3><p>Each worker has its own account in each system, with only the permissions its job needs. Read-only wherever the job allows it.</p></div>
<div class="card rv"><div class="ico">{icon('eye')}</div><h3>A full audit trail</h3><p>Every run records its inputs, the steps it took, the decisions it made, who approved them and what changed.</p></div>
<div class="card rv d1"><div class="ico">{icon('shield')}</div><h3>Your data is not training data</h3><p>Customer content is used only to do the job. It is never used to train AI models.</p></div>
<div class="card rv"><div class="ico">{icon('server')}</div><h3>Your workers and hub run on Microsoft Azure</h3><p>{HOSTING_BOTH} <!-- HOSTING -->Our control plane, sign-in and this website run on DigitalOcean in Frankfurt.<!-- /HOSTING --></p></div>
<div class="card rv d1"><div class="ico">{icon('check')}</div><h3>We use our own workers on ourselves</h3><p>Our Compliance Evidence and security workers run on Temy's own infrastructure, so we find our own gaps first.</p></div>
</div></div></section>
<section class="bg-soft tight"><div class="wrap center"><h2>Have a security questionnaire?</h2><p class="lead" style="margin:14px auto 24px">Send it over. We answer them for every pilot.</p><a class="btn red" href="mailto:{SUPPORT}?subject=Security%20questionnaire">{SUPPORT}</a></div></section>
{band()}"""
    write("/trust.html", "Security and data | Temy Digital Workers", "Approval gates, least privilege, full audit trail, and no training on customer data.", body, "/trust.html")


def partners():
    body = f"""<section class="hero"><div class="wrap hero-grid">
<div><span class="eyebrow">For IT partners</span><h1>Add digital workers <em class="r">to what you sell</em>.</h1>
<p class="lead" style="margin-top:20px">Managed service providers and Microsoft partners already own the client relationship and the systems. Ready digital workers turn that position into a new monthly line on the invoice, without hiring.</p>
<div class="cta"><a class="btn red" href="/contact.html?topic=partner">Become a partner {ARROW}</a></div></div>
<div class="rv"><div class="frame"><div class="chrome"><i></i><i></i><i></i><span>Client Briefs flow</span></div><video src="/assets/video/flow-client-briefs.mp4" poster="/assets/video/flow-client-briefs.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Client Briefs flow running"></video></div>
<p class="muted small" style="margin-top:10px">Client Briefs, a ready worker for IT providers on HaloPSA and Hudu.</p></div></div></section>
<section class="bg-soft"><div class="wrap"><div class="grid g3">
<div class="card rv"><div class="ico">{icon('coin')}</div><h3>Recurring revenue</h3><p>Monthly plans on Microsoft Marketplace. One back office plan can serve your own clients: the first client organisation is included, each further one is $30 for each month in which it had at least one finished task.</p></div>
<div class="card rv d1"><div class="ico">{icon('users')}</div><h3>You keep the client</h3><p>You sell and own the relationship. We set up, run and support ready digital workers behind you.</p></div>
<div class="card rv d2"><div class="ico">{icon('brief')}</div><h3>Useful to you first</h3><p>Client Briefs and the security workers help your own team before you sell a single seat.</p></div>
</div></div></section>
<section><div class="wrap split"><div class="stack"><span class="eyebrow">How a partnership starts</span><h2>A 90-day pilot with one client.</h2>
<ul class="checks"><li>Choose one worker and one client together</li><li>Two weeks in shadow mode on real cases</li><li>Go live with approval gates you agree</li><li>Review the numbers, then roll out to more clients</li></ul></div>
<div class="quote rv"><h3>"Which workers sell best through an IT provider?"</h3><p class="muted" style="margin-top:12px">The AP Clerk for clients on QuickBooks or Business Central, Compliance Evidence for clients preparing for ISO 27001 or SOC 2, and the security team for clients without a SOC.</p></div></div></section>
{band()}"""
    write("/partners.html", "For IT partners | Temy Digital Workers", "For MSPs and Microsoft partners: sell ready digital workers to your clients, bought on Microsoft Marketplace.", body, "/partners.html")


def about():
    body = f"""<section class="hero"><div class="wrap split">
<div><span class="eyebrow">About</span><h1>Made by engineers who <em class="r">automate their own work first</em>.</h1>
<p class="lead" style="margin-top:20px">Temy Digital Workers is built by Temy, a software engineering company that builds products for businesses in the UK, Europe and the US. We built a platform to run our own engineering with AI agents, then turned it on back-office work.</p></div>
<div class="card rv" style="padding:36px"><span class="tag">Company details</span>
<p style="color:var(--ink);margin-top:6px"><b>{LEGAL}</b><br>Trading as Temy Digital Workers<br>Registered in England and Wales, OC404423<br>D-U-N-S 221578021<br>{OFFICE}</p>
<p style="margin-top:16px"><a href="https://find-and-update.company-information.service.gov.uk/company/OC404423" rel="noopener">View on Companies House</a></p></div></div></section>
<section class="bg-soft"><div class="wrap"><div class="grid g3">
<div class="card rv"><h3>We run what we sell</h3><p>Our own invoices, evidence, security checks and leads go through our own workers first.</p></div>
<div class="card rv d1"><h3>Honest about limits</h3><p>Workers ask when they are unsure. So do we: if a job is not a good fit for automation, we say so.</p></div>
<div class="card rv d2"><h3>Small team, senior people</h3><p>You talk to the engineers who build the workers, not to a ticket queue.</p></div>
</div></div></section>
{band()}"""
    write("/about.html", "About | Temy Digital Workers", f"Temy Digital Workers is a trading name of {LEGAL}, registered in England and Wales (OC404423).", body, "/about.html")




def contact():
    topics = ([("price", "Pricing and Microsoft Marketplace"), ("software-development", "Software development"), ("setup", "Setup and extra work"),
               ("partner", "Partnership")] + [(w["slug"], w["name"]) for w in WORKERS] + [("other", "Something else")])
    opts = "".join(f'<option data-k="{k}">{n}</option>' for k, n in topics)
    body = f"""<section class="hero"><div class="wrap split" style="align-items:start">
<div class="stack"><span class="eyebrow">Contact us</span><h1>Tell us about <em class="r">the job</em>.</h1>
<p class="lead">Tell us the job you want done. We reply within one working day.</p>
<ul class="checks"><li>A ready worker for a back-office job</li><li>Software development flows for your team</li><li>A plan or a private offer on Microsoft Marketplace</li></ul>
<p class="muted" style="margin-top:20px">Prefer email? <a href="mailto:{HELLO}">{HELLO}</a>. Already a customer? <a href="mailto:{SUPPORT}">{SUPPORT}</a></p></div>
<form class="card form rv" data-mailto="{HELLO}" style="padding:32px">
<div><label for="n">Your name</label><input id="n" name="name" required autocomplete="name"></div>
<div><label for="c">Company</label><input id="c" name="company" autocomplete="organization"></div>
<div><label for="t">Interested in</label><select id="t" name="topic">{opts}</select></div>
<div><label for="m">The job you want done</label><textarea id="m" name="message" rows="5" placeholder="For example: we receive 300 supplier invoices a month by email and enter them into Business Central by hand."></textarea></div>
<button class="btn red" type="submit">Write the email {ARROW}</button>
<p class="muted small">This opens your own email app with the message filled in. Nothing is sent from this page.</p>
</form></div></section>"""
    write("/contact.html", "Contact us | Temy Digital Workers", "Tell us the job you want a digital worker for. We reply within one working day.", body)


def doc(path, title, inner, desc):
    write(path, f"{title} | Temy Digital Workers", desc, f'<div class="wrap"><article class="doc">{inner}</article></div>')


PRIVACY = f"""<h1>Privacy policy</h1><p class="muted">Last updated: 21 December 2026</p>
<h2>1. Who we are</h2><p>Temy Digital Workers is a trading name of {LEGAL} ("we", "us"), a limited liability partnership registered in England and Wales (OC404423), registered office {OFFICE}. We are the controller of the personal data described in this policy. Contact: <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</p>
<h2>2. Data we collect</h2><ul>
<li><b>Contact and account data:</b> name, business email, company, job title and phone number that you give us when you contact us, sign up or buy a subscription (including through Microsoft Marketplace or a reseller).</li>
<li><b>If you sign in before you have access (a lead):</b> your name, email, picture link, whether you used Google or Microsoft, and your Microsoft directory ID if there is one; the company and job you write in the form; the times and number of your visits, your browser language and time zone, the preview tabs you open and the videos you start; meetings you ask for; and notes our team writes about our conversation.</li>
<li><b>If you press Contact me on Microsoft Marketplace:</b> the details Microsoft sends us, such as name, email, phone, company, country, job title and your message.</li>
<li><b>Subscription and billing data:</b> plan, usage quantities, subscription identifiers and invoices. Payment card details are handled by the marketplace or payment provider, not by us.</li>
<li><b>Customer content:</b> documents, records and code a digital worker processes on your instructions. For customer content we act as a <b>processor</b> for the customer, under our terms and any data processing agreement.</li>
<li><b>Technical data:</b> logs of sign-ins and worker runs needed to operate, secure and support the service.</li></ul>
<h2>3. Why we use it and our legal basis</h2><ul><li>To provide the service and support (performance of a contract).</li><li>To bill and keep accounting records (legal obligation).</li><li>To keep the service secure and reliable (legitimate interests).</li><li>To answer people who sign in or contact us, arrange meetings and decide on access (legitimate interests, or steps before a contract).</li><li>To reply to enquiries and, where you agree, send product news (legitimate interests or consent; you can opt out at any time).</li></ul>
<p>We do not sell personal data and we do not use customer content to train AI models.</p>
<h2>4. Who we share it with</h2><p>These services process data for us (our sub-processors), each under a contract:</p><ul>
<!-- HOSTING --><li><b>Microsoft Azure:</b> hosting of every customer's digital workers and hubs, either in Temy's Azure subscription (Spain Central unless the contract names another region) or in an Azure subscription of the customer or its IT provider, as the customer chooses; for {DEV}, always in an Azure subscription of the customer or its IT provider.</li><!-- /HOSTING -->
<!-- HOSTING --><li><b>DigitalOcean (Frankfurt, fra1):</b> our control plane (flow definitions, scheduling, run history), sign-in and this website.</li><!-- /HOSTING -->
<li><b>Anthropic:</b> AI models that read and write text for the digital workers. For {DEV}, the AI runs on the customer's own Anthropic account (the customer's API key), under the customer's own agreement with Anthropic.</li>
<li><b>Cloudflare:</b> network and protection of our web traffic.</li>
<li><b>Microsoft and Google:</b> sign-in, when you choose to sign in with them.</li>
<li><b>Microsoft Marketplace or the reseller</b> you bought through: orders, subscriptions and billing.</li></ul>
<p>We also share data with professional advisers when needed. We disclose data to authorities only where the law requires it.</p>
<h2>5. Where data is stored</h2><p><!-- HOSTING -->Every customer's digital workers and hubs run on Microsoft Azure, either in Temy's Azure subscription (Spain Central unless the contract names another region) or in an Azure subscription of the customer or its IT provider, as the customer chooses; for {DEV}, always in an Azure subscription of the customer or its IT provider. Our control plane (flow definitions, scheduling, run history), sign-in and this website run on DigitalOcean in Frankfurt, Germany (region fra1).<!-- /HOSTING --></p>
<h2>6. Data processing agreement</h2><p>We offer a data processing agreement (DPA) on request. Email <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</p>
<h2>7. International transfers</h2><p>Where data is transferred outside the UK or EEA, we use adequacy decisions or standard contractual clauses, including the UK International Data Transfer Addendum.</p>
<h2>8. How long we keep it</h2><p>Account and billing data for as long as the subscription runs and then as long as tax and accounting law requires (normally six years). Customer content and run logs are deleted within 30 days after the subscription ends, unless the contract says otherwise. Details of leads for 24 months after our last contact, or until you ask us to delete them if that is sooner. A short record of who was given access is kept for security.</p>
<h2>9. Your rights</h2><p>You may ask for access, correction, deletion, restriction or portability of your personal data, and object to processing based on legitimate interests. Email <a href="mailto:{SUPPORT}">{SUPPORT}</a>. You can also complain to the UK Information Commissioner's Office (ico.org.uk).</p>
<h2>10. Cookies</h2><p>This website sets no cookies and uses no tracking or advertising scripts. Fonts are loaded from Google Fonts. The service itself uses only the cookies needed to keep you signed in. If you sign in before you have access, one cookie keeps the preview open for up to 7 days.</p>
<h2>11. Changes</h2><p>We will post any changes on this page and update the date above.</p>"""

TERMS = f"""<h1>Terms of service</h1><p class="muted">Last updated: 21 December 2026</p>
<h2>1. Who you contract with</h2><p>These terms are between you (the customer) and {LEGAL}, trading as Temy Digital Workers, registered in England and Wales (OC404423), {OFFICE} ("we"). If you buy through Microsoft Marketplace or a reseller, the commercial terms of that channel also apply; if they conflict with these terms on price, billing or payment, the channel's terms win.</p>
<h2>2. The service</h2><p>We provide ready software-based digital workers, which we set up for you, that perform tasks in systems you connect. We offer them as {BO} and {DEV}. You decide which systems a worker may access. Actions that change records, send messages or merge code are submitted for approval by your staff unless you configure otherwise.</p>
<h2>3. Your responsibilities</h2><ul><li>You have the right to connect the systems and data you give the workers access to.</li><li>You review and approve the worker's proposed actions; final business decisions remain yours.</li><li>You keep your sign-in details secure and do not use the service unlawfully.</li></ul>
<h2>4. Fees</h2><p>Fees are as shown in your plan or offer on Microsoft Marketplace. Usage-based charges are measured by the service and reported to the billing channel. Fees exclude taxes unless stated. {SETUP_LINE} Refunds follow Microsoft Marketplace rules.</p>
<h2>5. Back office</h2><ul>
<li>You pay a monthly fee that includes a number of digital workers and a number of tasks.</li>
<li>Tasks above that number are charged at a price per task, up to a monthly limit you choose (by default $100, $200 or $400). When the limit is reached, new tasks wait until you raise it or the next month starts.</li>
<li>Each further digital worker is charged $75 for each month in which it finished at least one task. Its first month is charged by days.</li>
<li>If you are an IT provider, you may use one plan for your own clients. The first client organisation is included. Each further one is charged $30 for each month in which it had at least one finished task. You are responsible for having your clients' consent and their administrators' approvals.</li>
<li>We activate a plan after a call and your Microsoft 365 administrator's approval; nothing is charged before.</li>
<li>AI usage is included in the price.</li></ul>
<h2>6. Software development</h2><ul>
<li>Plans are priced by the number of flows that run in parallel.</li>
<li><!-- HOSTING -->The workers run on your own Microsoft Azure subscription, or your IT provider's. We set up and look after the virtual machine there, and you pay Microsoft for it directly; it is never part of our fees.<!-- /HOSTING --></li>
<li>The term is agreed with you in a private offer before we activate the subscription: at least 3 months, paid in advance. A term of 6 months costs 5% less and a term of 12 months 10% less. {DEV_BUY_LINE}</li>
<li>You can add flows at any time. You can reduce flows only at the end of the term.</li>
<li>Extra flows above your plan are agreed with you first. After a month ends, we charge only the extra flows that really ran at the same time in that month, at the price in your plan or offer.</li>
<li>Basic support covers fixing what breaks in our system. It does not cover bugs in your own code, outages of third-party services, or new flows.</li>
<li>{DEV_AI_LINE}</li></ul>
<h2>7. Data</h2><p>You own your content. We process it only to provide the service, as described in our <a href="/privacy.html">privacy policy</a> and any data processing agreement between us. A data processing agreement (DPA) is available on request at <a href="mailto:{SUPPORT}">{SUPPORT}</a>. We do not use your content to train AI models.</p>
<h2>8. Availability and support</h2><p>We aim to keep the service available and to respond to support requests within one working day (see <a href="/support.html">Support</a>). Planned maintenance is announced in advance where practical.</p>
<h2>9. Warranties and liability</h2><p>The service is provided with reasonable skill and care. AI output can contain errors, which is why approval steps exist. To the extent permitted by law, our total liability in any 12 months is limited to the fees you paid in that period, and we are not liable for indirect or consequential loss. Nothing limits liability that cannot be limited by law.</p>
<h2>10. Term and termination</h2><p>Subscriptions renew for the billing term unless cancelled through the channel you bought from. Either party may terminate for material breach not fixed within 30 days of notice. Your content is deleted within 30 days after the subscription ends, unless the contract says otherwise; ask us before then if you want it returned.</p>
<h2>11. Law</h2><p>These terms are governed by the laws of England and Wales, and the courts of England and Wales have exclusive jurisdiction.</p>
<h2>12. Contact</h2><p><a href="mailto:{SUPPORT}">{SUPPORT}</a></p>"""

SUPPORT_DOC = f"""<h1>Support</h1><p>Email <a href="mailto:{SUPPORT}">{SUPPORT}</a> with your company name, the worker or flow concerned and, if you have it, the run ID shown in the worker's portal.</p>
<h2>Response times</h2><ul><li>First response within one working day (Monday to Friday, 09:00 to 18:00 UK time).</li><li>A worker that has stopped for all users is handled first.</li></ul>
<h2>Bought through Microsoft Marketplace or a reseller?</h2><p>For billing and cancellation, use the channel you bought from. Refunds follow Microsoft Marketplace rules. For anything about how a worker behaves, contact us directly.</p>
<h2>Security issues</h2><p>Report suspected vulnerabilities to <a href="mailto:{SUPPORT}">{SUPPORT}</a> with "Security" in the subject line.</p>
<p class="muted">{LEGAL}, {OFFICE}.</p>"""

if __name__ == "__main__":
    home(); workers_index(); pricing(); custom(); software_development()
    for w in WORKERS:
        worker_page(w)
    how(); trust(); partners(); about(); contact()
    doc("/privacy.html", "Privacy policy", PRIVACY, "Privacy policy of Temy Digital Workers.")
    doc("/terms.html", "Terms of service", TERMS, "Terms of service of Temy Digital Workers.")
    doc("/support.html", "Support", SUPPORT_DOC, "How to get support for Temy Digital Workers.")
    doc("/404.html", "Page not found", '<h1>Page not found</h1><p><a href="/">Back to the home page</a></p>', "Page not found.")
    print("built", len(list(ROOT.rglob("*.html"))), "pages")
