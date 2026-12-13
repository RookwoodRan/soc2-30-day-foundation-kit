# Acceptable Use Policy

| | |
|---|---|
| **Policy ID** | P09 |
| **Owner** | Head of People and Operations |
| **Approver** | CEO |
| **Version** | 1.0 (draft for approval on Day 18) |
| **Review cycle** | Annual, and after major change |
| **Company** | Fernwright Labs, Inc. (fictional) |

## 1. Purpose
Sets clear rules for how staff use Fernwright devices, accounts and tools, including AI tools.

## 2. Scope
All employees and contractors, on any device used for Fernwright work.

## 3. Policy
3.1 **Devices.** Fernwright work happens on company laptops enrolled in Kandji. Disk encryption, screen lock, OS updates and endpoint protection must stay on. Non-compliant devices lose SSO access.

3.2 **Accounts.** Do not share accounts or MFA devices. Use 1Password for any credential you have to store.

3.3 **Data.** Keep Customer Confidential data in production systems. Do not download it, email it to personal accounts or put it in unapproved tools.

3.4 **AI tools.** You may put Confidential or Customer Confidential data only into the approved AI tools below, signed in with your company account. Free and personal AI accounts are for Public data only.

| Approved AI tool | Allowed data |
|---|---|
| Company enterprise AI assistant (SSO, no training on inputs) | Up to Confidential |
| Fernwright Resolve (production) | Customer Confidential, as the product is designed |
| GitHub Copilot Business (company org) | Source code |

The security lead reviews this list each quarter. To request a new tool, open a Linear ticket; it goes through vendor review.

3.5 **AI output.** You are responsible for anything you publish or ship that an AI tool helped produce. Check it before you use it.

3.6 **Reporting.** Report lost devices, phishing and suspected incidents in #security-incidents right away.

3.7 **Monitoring.** Company systems are logged and monitored for security purposes, as local law allows.

## Exceptions
Exceptions must be requested in Linear, approved by the security lead (and by the CEO for high-risk exceptions), time-limited and recorded in the risk register.

## Enforcement
Violations may lead to disciplinary action under the Human Resources Security Policy.

## Related controls
| Control | Name | SOC 2 criteria |
|---|---|---|
| AC-09 | Endpoint security | CC6.8; CC6.7 |
| AI-08 | Approved internal AI tools | C1.1; CC2.2 |

## Revision history
| Version | Date | Change | By |
|---|---|---|---|
| 1.0 | Day 18 of engagement | First issue | Rani (GRC Analyst), for CEO approval |
