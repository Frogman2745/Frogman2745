<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Frogman2745/Frogman2745/main/dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Frogman2745/Frogman2745/main/light.svg">
  <img alt="Nicholas Marnocha — former CAL FIRE air base manager building security, data, and automation tools" src="https://raw.githubusercontent.com/Frogman2745/Frogman2745/main/dark.svg">
</picture>

# Nicholas Marnocha

**Former CAL FIRE air base manager building security, data, and automation tools.**

Four years running helicopter and air tanker base operations at CAL FIRE, now building security-compliance tooling, data analysis, and AI-assisted automation. Each project below states its source data, how to check its result, and what it does not prove.

[Résumé (PDF)](https://froghausstudios.com/Nicholas-Marnocha-Resume.pdf) · [Portfolio](https://froghausstudios.com) · [LinkedIn](https://www.linkedin.com/in/nicholas-m-a36726260/) · nick@froghausstudios.com

## Selected work

### 1. Security Evidence Workbench · GRC / security analyst
**Problem:** a public list of exploited vulnerabilities doesn't tell a team which of its own assets to review first, or leave a record of why.
**Built:** a Python + SQLite review queue that matches the [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) catalog against a synthetic asset inventory, holds every match for human version/configuration review, records decisions in a hash-linked log, and maps the evidence to NIST CSF 2.0.
**Check it:** `python validate_feed.py` verifies all 1,769 KEV entries against the pinned SHA-256; `python test_review_app.py` edits a recorded decision and shows the log catching it.
[Repo](https://github.com/Frogman2745/Security-Evidence-Workbench) · [Screenshot of the running app](https://github.com/Frogman2745/Security-Evidence-Workbench/blob/main/docs/overview.png) · [Case study](https://froghausstudios.com/work/security-evidence-workbench)

### 2. Cyber Disclosure Evidence Monitor · GRC
**Problem:** public companies now disclose cybersecurity governance in Form 10-K Item 1C, and summaries of those disclosures drift from what the filing actually says.
**Built:** a standard-library Python tool that checks each paraphrased observation for Microsoft, Alphabet, and Amazon against a text anchor in the hashed SEC filing, exports a review register, and keeps an append-only, hash-chained review log.
**Check it:** `python fetch_sources.py` downloads the three filings (set `SEC_USER_AGENT` first, as the SEC requires); then `python demo_workflow.py` verifies 6 of 6 anchors, records a labeled example decision, changes the wording, tampers with the log, and shows both being caught. It does not rate or rank the companies.
[Repo](https://github.com/Frogman2745/Cyber-Disclosure-Evidence-Monitor)

### 3. Airline Reliability Analytics · data / reporting analyst
**Problem:** carrier on-time rates are easy to misstate when months and carriers are averaged instead of weighted.
**Built:** a Python pipeline from raw BTS on-time archives (pinned by SHA-256) to SQLite with row-balance constraints, a standalone HTML dashboard, and an editable Power BI report with weighted measures and a 17,291-row route explorer.
**Check it:** `python load_sqlite.py` loads 20 carrier-month rows and verifies they reconcile to 1,158,590 flights for January–February 2025.
[Repo](https://github.com/Frogman2745/Airline-Reliability-Analytics) · [Live dashboard](https://froghausstudios.com/downloads/airline-reliability-dashboard.html) · [Case study](https://froghausstudios.com/work/airline-reliability-analytics)

### 4. Three-Way Match & Inventory Reconciliation · data / operations analyst
**Problem:** invoice, purchase-order, and receiving records disagree, and an audit has to show which exceptions are real.
**Built:** 12 SQL/Python audit rules over a frozen SQLite dataset for a fictional fire-retardant supply operation, an Excel cross-check, and a five-page Power BI report.
**Result:** 43,020 rule-level tests, 200 findings on 191 records. Scored against seeded ground truth: 96% precision / 84.4% recall under lenient matching, 66% / 70% on exact records. Synthetic data; 10 of the 12 rules were AI-generated and are labeled that way.
[Case study](https://froghausstudios.com/work/three-way-match-reconciliation)

### 5. Tankerline · operations / AI operations
**Problem:** in the first minutes of a wildfire, an air base decides which airtankers go to which fire, under supervision and daylight rules.
**Built:** a decision-support system where an OR-Tools CP-SAT solver proposes a plan, an independent validator re-checks it against hard constraints, and a human approves it. A language model only parses dispatcher text and retrieves SOP passages with page citations; it cannot assign an aircraft.
**Check it:** the [live demo](https://tankerline.fly.dev) puts the solver's plan beside the closest-resource plan, and shows where the solver disagrees with my own blind calls as a former air base manager. Synthetic scenarios; not for operational use. Repository is private for now.

### 6. Froghaus Studios · client work
**Problem:** small businesses need a site they can run after the developer leaves.
**Built:** sites from discovery through deployment and ownership handoff. Currently building the website and service-request system for SoCal Marine Services LLC (in progress). [froghausstudios.com](https://froghausstudios.com) is my own build, running on Vercel.

## Other work

- [x870e-product-analysis](https://github.com/Frogman2745/x870e-product-analysis): product case study comparing three premium AMD X870E motherboards with sourced specs and weighted scoring.
- [osiris-tactical-radar](https://github.com/Frogman2745/osiris-tactical-radar): React + TypeScript wildfire-operations simulation on synthetic data.
- [Slabscope](https://froghausstudios.com/work/slabscope): trading-card price guide that prices only from cited comparable sales, with Ed25519-signed in-person trades (in development).
- [Accord](https://github.com/Frogman2745/Accord-Court-App): co-parenting communication platform designed around court-ready records (in development; design notes only so far).

## Operations background

- **CAL FIRE, Air Base Manager / Firefighter / EMT (May 2020 – Feb 2024):** ran a helicopter and air tanker base (Black Hawk, Super Huey, S-2, OV-10, C-130), sequencing aircraft, crews, and retardant loads under time pressure.
- Reconciled retardant load tickets and manifests against delivered quantities and escalated discrepancies before dispatch.
- Kept aircraft and crew status current in dispatch resource-tracking systems and reported to incident command.
- **Gold's Gym SoCal, Maintenance & Logistics Manager (Aug 2024 – Jun 2025):** facility maintenance, procurement, and replacement planning.

## Certifications

- AWS Generative AI and AI Agents with Amazon Bedrock — Professional Certificate (Amazon Web Services via Coursera, Sep 2026)
- Google AI — Professional Certificate (Google via Coursera, Aug 2026)
- Google AI Essentials — Specialization (Google via Coursera, Aug 2026)
- Anthropic — AI Fluency: Framework & Foundations; Claude 101
- CompTIA Security+ — in progress, target 2027

## Education

- **Western Governors University** — B.S., Cybersecurity & Information Assurance (begins Jan 2027), AI security specialization
- **Santa Ana College** — A.S., Fire Science
- **University of Alaska Fairbanks** — Coursework toward B.S., Homeland Security & Emergency Management

## Open to

Security analyst / GRC · data & reporting analyst · operations & logistics · AI operations — remote or Southern California.

<sub>Facts on this page come from [profile-facts.md](profile-facts.md).</sub>
