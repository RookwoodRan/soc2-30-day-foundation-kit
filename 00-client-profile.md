# Client Profile: Fernwright Labs, Inc.

> **Fictional company.** Fernwright Labs, its people, customers and figures are invented for a portfolio exercise. Any resemblance to a real company is unintended. Vendor names (AWS, GitHub, Google Workspace and so on) are real public products used only to make the system description realistic.

## At a glance

| Item | Detail |
|---|---|
| Legal entity | Fernwright Labs, Inc. (Delaware C-corp) |
| Founded | 2023 |
| Stage | Series A |
| Headcount | 40 (remote-first; staff in the US and Canada) |
| Product | **Fernwright Resolve**, an AI support copilot for B2B SaaS support teams |
| Customers | About 60 mid-market B2B SaaS companies |
| Why SOC 2, why now | Two enterprise prospects have made a SOC 2 report a condition of signing; security questionnaires are consuming roughly a day of engineering time each week |

## What the product does

Fernwright Resolve connects to a customer's help desk and knowledge base. It indexes help-center articles, macros and resolved tickets, then drafts replies to new tickets using retrieval-augmented generation (RAG). A human support agent at the customer reviews, edits and sends every draft; Resolve does not send replies on its own.

That design matters for the audit. Resolve holds three kinds of customer data:

1. **Knowledge content**: help-center articles and internal macros (often confidential product information).
2. **Ticket content**: end-user messages, which can contain names, emails and account details.
3. **Derived data**: vector embeddings of the above, plus prompt and response logs.

Generation runs through a third-party foundation model API under enterprise terms: zero data retention, and no training on customer data. Fernwright does not train or fine-tune models on customer data.

## Headcount by function

| Function | People |
|---|---|
| Engineering (platform, application, ML) | 18 |
| Product and design | 4 |
| Sales and marketing | 9 |
| Customer success and support | 5 |
| G&A (finance, people, operations) | 4 |
| **Total** | **40** |

## Key people (all fictional)

| Role | Name | Kit role |
|---|---|---|
| CEO and co-founder | Dana Whitlock | Executive sponsor; signs policies |
| CTO and co-founder | Ravi Menon | Owns engineering controls |
| Head of Platform | Tomás Ferreira | Designated security lead; owns most technical controls |
| Head of People and Operations | Leah Brandt | Owns HR, onboarding and offboarding controls |
| Head of Customer Success | Amara Osei | Owns customer communication and the support side of incident response |
| GRC Analyst (advisor) | Rani (this kit) | Runs the 30-day foundation engagement |

## Technology stack

| Layer | Tools |
|---|---|
| Cloud | AWS (us-east-1 primary; us-west-2 for backup copies) |
| Compute and data | Amazon EKS, RDS for PostgreSQL with pgvector, S3, ElastiCache, KMS |
| AI | Foundation model API (enterprise tier, zero data retention); in-house retrieval and prompt layer |
| Code and delivery | GitHub, GitHub Actions, Terraform |
| Identity | Google Workspace as identity provider; SSO to all in-scope tools; MFA enforced |
| Security tooling | AWS CloudTrail, GuardDuty, Security Hub; Datadog (logs and monitoring); PagerDuty; 1Password; Kandji (MDM) |
| Collaboration | Slack, Linear, Google Drive |
| Business systems | Rippling (HRIS), HubSpot (CRM), Stripe (billing) |

## Starting maturity (what the discovery call found)

Good foundations, little on paper:

- SSO and MFA are on for most tools, but there is no access review and three former contractors still had GitHub access.
- Branch protection exists on the main repo but not on the Terraform repo.
- Backups run nightly; nobody has tested a restore.
- No written policies beyond an employee handbook.
- No risk register, no vendor inventory, no incident response plan.
- Security awareness training has never been run.
- An informal rule says "don't paste customer data into ChatGPT," with nothing written down.
