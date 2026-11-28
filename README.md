<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Frogman2745/Frogman2745/main/dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Frogman2745/Frogman2745/main/light.svg">
  <img alt="Nicholas Marnocha — former CAL FIRE air base manager building security, data, and automation tools" src="https://raw.githubusercontent.com/Frogman2745/Frogman2745/main/dark.svg">
</picture>

# Nicholas Marnocha

<img src="assets/headline.svg" width="100%" alt="Former CAL FIRE air base manager building security, data, and automation tools. Open to security / GRC, data and reporting, operations and logistics, AI operations.">

Four years at CAL FIRE (2020–2024) as a firefighter and EMT, including 2021–2022 as an air base manager running helicopter and air tanker operations. Now I build security-compliance tools, data analysis, and automation. Each project below says where its data comes from, how to check the result, and what it does not prove.

[Résumé (PDF)](https://froghausstudios.com/Nicholas-Marnocha-Resume.pdf) · [Portfolio](https://froghausstudios.com) · [LinkedIn](https://www.linkedin.com/in/nicholas-m-a36726260/) · nick@froghausstudios.com

## Selected work

<a href="https://frogman2745.github.io/Security-Evidence-Workbench/"><img src="assets/card-security-evidence-workbench.svg" width="49%" alt="Security Evidence Workbench: 1,769 CISA KEV entries, every review decision logged"></a> <a href="https://github.com/Frogman2745/Cyber-Disclosure-Evidence-Monitor"><img src="assets/card-cyber-disclosure-monitor.svg" width="49%" alt="Cyber Disclosure Evidence Monitor: 6 of 6 disclosure passages matched in three 10-K filings"></a>
<a href="https://github.com/Frogman2745/Airline-Reliability-Analytics"><img src="assets/card-airline-reliability.svg" width="49%" alt="Airline Reliability Analytics: 1,158,590 flights reconciled"></a> <a href="https://github.com/Frogman2745/Three-Way-Match-Reconciliation"><img src="assets/card-three-way-match.svg" width="49%" alt="Three-Way Match: 96% precision, 84.4% recall against seeded ground truth"></a>
<a href="https://tankerline.fly.dev"><img src="assets/card-tankerline.svg" width="49%" alt="Tankerline: 0 hard-constraint violations across 120 seeded scenarios"></a> <a href="https://osiris-tactical-radar.fly.dev"><img src="assets/card-osiris.svg" width="49%" alt="OSIRIS tactical map: wildfire-operations simulation, 54 tests in CI, synthetic data"></a>

### 1. Security Evidence Workbench · GRC / security analyst
**Problem:** a public list of exploited vulnerabilities doesn't tell a team which of its own assets to review first, or leave a record of why.\
**Built:** a review queue that matches the [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) catalog against a sample asset inventory, holds every match for a person to confirm, keeps a log of each decision that shows if it was edited later, and maps the evidence to NIST CSF 2.0.\
**Check it:** `python validate_feed.py` confirms all 1,769 entries match the exact CISA snapshot; `python test_review_app.py` edits a saved decision and shows the edit being caught.\
[Live demo](https://frogman2745.github.io/Security-Evidence-Workbench/) · [Repo](https://github.com/Frogman2745/Security-Evidence-Workbench) · [Screenshot of the running app](https://github.com/Frogman2745/Security-Evidence-Workbench/blob/main/docs/overview.png) · [Case study](https://froghausstudios.com/work/security-evidence-workbench)

### 2. Cyber Disclosure Evidence Monitor · GRC
**Problem:** public companies must now describe their cybersecurity governance in their annual 10-K, and summaries of those disclosures drift from what the filing actually says.\
**Built:** a tool that ties each summary point for Microsoft, Alphabet, and Amazon to the exact passage in the SEC filing, exports a review register, and flags a reviewer's decision as stale if the filing or the summary changes.\
**Check it:** `python fetch_sources.py` downloads the three filings (set `SEC_USER_AGENT` first, as the SEC requires); then `python demo_workflow.py` matches 6 of 6 passages and shows a changed summary and an edited log both being caught. It does not rate or rank the companies.\
[Repo](https://github.com/Frogman2745/Cyber-Disclosure-Evidence-Monitor)

### 3. Airline Reliability Analytics · data / reporting analyst
**Problem:** airline on-time rates are easy to misstate when percentages are averaged instead of weighted by flights.\
**Built:** a Python pipeline from raw federal (BTS) on-time data to SQLite, a standalone HTML dashboard, and an editable Power BI report with a route explorer.\
**Result:** 80.13% of 1.16 million January–February 2025 flights arrived on time. Hawaiian ranked first (84.65%), and every flight is accounted for as on time, late, cancelled, or diverted. `python load_sqlite.py` reproduces the 1,158,590 total.\
[Repo](https://github.com/Frogman2745/Airline-Reliability-Analytics) · [Live dashboard](https://froghausstudios.com/downloads/airline-reliability-dashboard.html) · [Case study](https://froghausstudios.com/work/airline-reliability-analytics)

### 4. Three-Way Match & Inventory Reconciliation · data / operations analyst
**Problem:** purchase orders, receiving records, and invoices disagree, and an audit has to show which exceptions are real.\
**Built:** 12 SQL/Python audit rules over a frozen SQLite dataset for a fictional fire-retardant supplier, an Excel cross-check, and a five-page Power BI report.\
**Check it:** `python scoring/score_audit.py` rescores the frozen audit against the published answer key: 43,020 rule checks, 200 findings on 191 records, 96% precision and 84.4% recall under lenient matching, 66% and 70% on exact records. Synthetic data; 10 of the 12 rules were AI-generated and are labeled that way, and the scoring is how I checked them.\
[Repo](https://github.com/Frogman2745/Three-Way-Match-Reconciliation) · [Report (PDF)](https://froghausstudios.com/downloads/three-way-match-report.pdf) · [Case study](https://froghausstudios.com/work/three-way-match-reconciliation)

### 5. Tankerline · operations / AI operations
**Problem:** in the first minutes of a wildfire, an air base decides which airtankers go to which fire, under supervision and daylight rules.\
**Built:** an OR-Tools CP-SAT solver proposes a plan, a separate validator re-checks it against hard rules, and a human approves it. A language model only reads dispatcher notes and finds SOP passages with page citations; it cannot assign an aircraft.\
**Result:** 0 hard-constraint violations across 120 seeded scenarios. On my own blind calls as a former air base manager, the solver agreed on 1 of 3, and the [live demo](https://tankerline.fly.dev) shows the two it got wrong. CI runs 711 unit tests and 17 browser tests against the production Docker image ([latest run](https://github.com/Frogman2745/tankerline/actions/runs/42547645314)). Synthetic scenarios; not for operational use.\
[Repo](https://github.com/Frogman2745/tankerline) · [Live demo](https://tankerline.fly.dev) · [Case study](https://froghausstudios.com/work/tankerline-wildfire-allocation)

### 6. OSIRIS Tactical Map · operations
**Problem:** during a large wildfire, aircraft status, base loading, and data-pipeline health sit in separate tools, so an operator builds the picture by hand.\
**Built:** a React 19 + TypeScript simulation that puts them on one screen: a Canvas 2D statewide map of aircraft, bases, and incidents with click-through aircraft dossiers, base allocation, and a pipeline view, plus a WebSocket server for shared sessions.\
**Check it:** `npm ci && npm test` runs 54 Vitest tests, which CI also runs with a type check and a production build. All data is synthetic; there is no connection to any agency system.

<a href="https://osiris-tactical-radar.fly.dev"><img src="assets/osiris-tactical-map.jpg" width="100%" alt="OSIRIS tactical map: statewide California map with simulated airtankers, bases and incidents, and a selected aircraft's dossier (synthetic data)"></a>

[Live demo](https://osiris-tactical-radar.fly.dev) · [Repo](https://github.com/Frogman2745/osiris-tactical-radar) · [Case study](https://froghausstudios.com/work/osiris-wildfire-operations)

### 7. Froghaus Studios · client work
Websites for small businesses, from discovery through deployment and handoff, so the owner can run the site afterward. Currently building the website and service-request system for SoCal Marine Services LLC (in progress). [froghausstudios.com](https://froghausstudios.com) is my own build.

## Other work

- [x870e-product-analysis](https://github.com/Frogman2745/x870e-product-analysis): pricing case study on three premium AMD motherboards, with sourced specs and buyer-type scoring.
- [Slabscope](https://froghausstudios.com/work/slabscope): trading-card price guide that prices only from cited comparable sales (in development).

## Operations background

<img src="assets/timeline.svg" width="100%" alt="Career timeline: Seal Beach Lifeguard Association 2014–2020; CAL FIRE air base manager, firefighter and EMT 2020–2024; Gold's Gym SoCal 2024–2025; Froghaus Studios 2025–now; WGU B.S. Cybersecurity & Information Assurance begins January 2027.">

- **CAL FIRE, Air Base Manager / Firefighter / EMT (May 2020 – Feb 2024):** as air base manager (2021–2022), ran a helicopter and air tanker base (Black Hawk, Super Huey, S-2, OV-10, C-130), sequencing aircraft, crews, and retardant loads under time pressure.
- Reconciled retardant load tickets and manifests against delivered quantities and escalated discrepancies before dispatch.
- Kept aircraft and crew status current in dispatch resource-tracking systems and reported to incident command.
- **Gold's Gym SoCal, Maintenance & Logistics Manager (Aug 2024 – Jun 2025):** facility maintenance, procurement, and replacement planning.

## Certifications

- AWS Generative AI and AI Agents with Amazon Bedrock — Professional Certificate, Amazon Web Services via Coursera, Sep 2026 ([verify](https://coursera.org/verify/professional-cert/97SHUD3WHI5Y))
- Google AI — Professional Certificate, Google via Coursera, Aug 2026 ([verify](https://coursera.org/verify/professional-cert/RUERYK9G5M3N))
- Google AI Essentials — Specialization, Google via Coursera, Aug 2026 ([verify](https://coursera.org/verify/specialization/XF9HXJGP5L0S))
- Anthropic — AI Fluency: Framework & Foundations; Claude 101 (2026)
- CompTIA Security+ — in progress, target 2027

## Education

- **Western Governors University** — B.S., Cybersecurity & Information Assurance (begins Jan 2027), AI security specialization
- **Santa Ana College** — A.S., Fire Science
- **University of Alaska Fairbanks** — Coursework toward B.S., Homeland Security & Emergency Management

## Open to

Security analyst / GRC · data & reporting analyst · operations & logistics · AI operations — remote or Southern California.
