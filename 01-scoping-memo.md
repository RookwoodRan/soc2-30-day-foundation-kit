# SOC 2 Scoping Memo

| | |
|---|---|
| **Client** | Fernwright Labs, Inc. (fictional) |
| **To** | Dana Whitlock, CEO; Ravi Menon, CTO |
| **From** | Rani, GRC Analyst |
| **Date** | Day 3 of the 30-day foundation engagement |
| **Status** | Draft for founder sign-off at the Week 1 milestone meeting |

## 1. Recommendation in one paragraph

Scope the audit to **Fernwright Resolve and the infrastructure, people and processes that run it**. Include the **Security** criteria (required) and **Confidentiality**. Leave Availability, Processing Integrity and Privacy out of this first report, for the reasons in section 4. Get a **Type 1 report first**, with an as-of date about two weeks after this 30-day engagement ends, and **start the Type 2 observation window the same day**, running for three months. That puts a Type 1 report in the hands of the two waiting enterprise prospects within roughly two months, and a Type 2 report in about six.

## 2. Business drivers

- Two enterprise prospects require a SOC 2 report before signing. Both accepted a Type 1 plus a dated Type 2 commitment letter as an interim position (sales confirmed this on the discovery call).
- Engineering spends about a day a week on security questionnaires. A report plus a short trust page should cut most of that.
- Resolve processes customers' confidential knowledge content and their end users' ticket data. Customers ask most about confidentiality and AI data handling, not about uptime.

## 3. System boundary

### In scope

| Component | What it is | Why it is in scope |
|---|---|---|
| Fernwright Resolve application | Web app, API, help desk connectors, retrieval and prompt layer | The service the report describes |
| AWS production account | EKS, RDS (PostgreSQL with pgvector), S3, ElastiCache, KMS, CloudTrail, GuardDuty | Hosts and stores all customer data |
| Foundation model API | Third-party model provider, enterprise tier | Processes customer data at inference; treated as a **subservice organization** (carve-out method) |
| GitHub and GitHub Actions | Source code, CI/CD, Terraform | Change management and infrastructure as code |
| Google Workspace | Identity provider, SSO, MFA | Controls access to everything else |
| Datadog, PagerDuty | Logging, monitoring, alerting, on-call | Detection and response |
| 1Password, Kandji | Secrets and endpoint management | Access and device controls |
| Rippling | HRIS; source of truth for hires and leavers | Drives onboarding and offboarding |
| People and processes | All 40 staff; engineering, support and G&A processes that touch the above | Controls are performed by people |

### Out of scope

| Component | Reason |
|---|---|
| Marketing website (Webflow) | Holds no customer data; separate from the product |
| HubSpot, Stripe | Business systems with no customer content; managed as vendors under the Vendor Management Policy |
| Staging and development AWS accounts | No production customer data (a control enforces this; see DH-03) |
| Customers' own help desks | Customer responsibility; covered by complementary user entity controls (CUECs) in the report |

### Subservice organizations (carved out)

AWS and the foundation model provider are carved out. Their controls are not tested in Fernwright's audit; instead, Fernwright reviews their SOC 2 reports each year and maps the complementary subservice organization controls (CSOCs) they expect Fernwright to run. Control VM-04 covers this.

## 4. Trust Services Criteria

| Category | Decision | Reasoning |
|---|---|---|
| **Security** (Common Criteria CC1 to CC9) | **In** | Required for every SOC 2 report |
| **Confidentiality** (C1.1, C1.2) | **In** | Customers' knowledge content is confidential business information, and it is what prospects ask about most. Adds only two criteria on top of Security, and most of the work (classification, retention, disposal) is needed anyway for the AI data story. |
| **Availability** (A1) | **Out, revisit at Type 2 renewal** | Only two customer contracts include an uptime SLA. The backup and recovery controls built here satisfy CC9.1 now and give a head start if Availability is added later. |
| **Processing Integrity** (PI1) | **Out** | PI asks whether processing is complete, valid, accurate and timely. Model output is non-deterministic and a human approves every draft, so PI would invite a criterion the product cannot meaningfully meet and the customers have not asked for. AI output quality is handled through the AI control overlay instead (section 6). |
| **Privacy** (P1 to P8) | **Out** | Fernwright is a processor in a B2B relationship. Privacy commitments live in the DPA, and personal data inside tickets is protected under Confidentiality and Security. Revisit if Fernwright sells to consumers or a customer requires it. |

## 5. Type 1 or Type 2

**Call: Type 1 first, then a three-month Type 2 window that starts on the Type 1 as-of date.**

| Option | Time to first report | Fit |
|---|---|---|
| Type 2 only, 3-month window | About 5 to 6 months | Loses both enterprise deals |
| Type 2 only, 6 to 12-month window | 8 to 14 months | Strongest report, far too slow |
| **Type 1, then 3-month Type 2** | **Type 1 in about 2 months; Type 2 in about 6** | **Unblocks deals now, earns the stronger report without a gap** |

Trade-offs the founders should know:

- A Type 1 says the controls are designed properly on one date. It says nothing about whether they ran over time. Some procurement teams will still ask for a Type 2; the commitment letter covers that.
- Running both means paying the auditor twice in year one. The Type 1 fee is usually modest, and both deals together are worth far more.
- Three months is the shortest Type 2 window most auditors accept for a first report. Year two moves to a 12-month window.

## 6. AI control overlay (beyond SOC 2)

SOC 2 has no AI-specific criteria. Resolve's buyers ask AI questions anyway: does our data train your model, can one customer's content leak into another's answers, who checks the model provider? This kit adds nine AI controls (AI-01 to AI-09 in the control matrix). Each is mapped to the SOC 2 criteria it supports, so the auditor tests them as part of the normal audit, and cross-referenced to the NIST AI RMF and ISO/IEC 42001 so Fernwright can grow into an AI management system later without redoing the work.

## 7. Decisions needed from the founders

| # | Decision | Recommended | Needed by |
|---|---|---|---|
| 1 | Approve the system boundary in section 3 | Approve as written | Week 1 milestone |
| 2 | Approve Security + Confidentiality as the criteria in scope | Approve | Week 1 milestone |
| 3 | Approve Type 1, then 3-month Type 2 | Approve | Week 1 milestone |
| 4 | Name Tomás Ferreira as security lead with about 30% of his time for 30 days | Approve | Kickoff |
| 5 | Pick an auditor (shortlist of three CPA firms supplied separately) | Engage by Day 21 | Week 3 milestone |
| 6 | Pick a compliance automation platform or stay on spreadsheets for year one | Decide by Day 30 | Readiness review |

## 8. Assumptions and risks

- Tomás can give about 30% of his time. If he cannot, Week 3 slips by a week.
- The foundation model provider has a current SOC 2 Type 2 report it will share under NDA. If not, VM-04 needs an alternative (a security questionnaire plus contract terms) and the carve-out becomes harder to defend.
- No production customer data exists in staging today. Discovery has not verified this yet; it is the first task in Week 2.
- The three stale contractor GitHub accounts found on discovery were removed on Day 2. They will appear as a known exception before the observation window, not inside it.
