# Vendor Management Policy

| | |
|---|---|
| **Policy ID** | P06 |
| **Owner** | Head of Platform (security lead) |
| **Approver** | CEO |
| **Version** | 1.0 (draft for approval on Day 18) |
| **Review cycle** | Annual, and after major change |
| **Company** | Fernwright Labs, Inc. (fictional) |

## 1. Purpose
Ensures vendors that touch Fernwright systems or customer data are chosen, contracted and monitored in line with Fernwright's own commitments.

## 2. Scope
All third parties, with particular attention to subservice organizations (AWS and the foundation model provider) and any vendor that stores or processes customer data.

## 3. Risk tiers
| Tier | Definition | Review before onboarding |
|---|---|---|
| High | Stores or processes customer data, or has production access | SOC 2 Type 2 report (or equal) plus contract review |
| Medium | Holds internal or confidential company data | SOC 2 report or security questionnaire |
| Low | No access to non-public data | None beyond inventory |

## 4. Policy
4.1 **Inventory.** The security lead keeps a vendor inventory with each vendor's data access and tier, reviewed quarterly.

4.2 **Onboarding review.** Medium and high-tier vendors are reviewed and approved by the security lead before they get data or access.

4.3 **Contracts.** Vendors that handle customer data sign terms covering confidentiality, security, breach notification and subprocessors, or a DPA.

4.4 **Subservice organizations.** Each year the security lead reads the SOC 2 reports for AWS and the model provider, maps the complementary subservice organization controls (CSOCs) to Fernwright controls, and records any exceptions and their impact.

4.5 **AI providers.** AI model providers must contractually guarantee no training on Fernwright customer data and state their data retention. Fernwright uses zero data retention where offered. Terms are checked at onboarding and each year.

4.6 **Offboarding.** When a vendor relationship ends, access is removed and data return or deletion is confirmed.

## Exceptions
Exceptions must be requested in Linear, approved by the security lead (and by the CEO for high-risk exceptions), time-limited and recorded in the risk register.

## Enforcement
Violations may lead to disciplinary action under the Human Resources Security Policy.

## Related controls
| Control | Name | SOC 2 criteria |
|---|---|---|
| VM-01 | Vendor inventory | CC9.2 |
| VM-02 | Vendor security review | CC9.2 |
| VM-03 | Vendor contract terms | CC9.2; C1.1 |
| VM-04 | Subservice organization monitoring | CC9.2; CC4.1 |
| AI-01 | Model provider data terms | CC9.2; C1.1 |

## Revision history
| Version | Date | Change | By |
|---|---|---|---|
| 1.0 | Day 18 of engagement | First issue | Rani (GRC Analyst), for CEO approval |
