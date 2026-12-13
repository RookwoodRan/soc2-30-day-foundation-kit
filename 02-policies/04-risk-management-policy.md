# Risk Management Policy

| | |
|---|---|
| **Policy ID** | P04 |
| **Owner** | Head of Platform (security lead) |
| **Approver** | CEO |
| **Version** | 1.0 (draft for approval on Day 18) |
| **Review cycle** | Annual, and after major change |
| **Company** | Fernwright Labs, Inc. (fictional) |

## 1. Purpose
Defines how Fernwright identifies, assesses, treats and monitors risks to its security and confidentiality commitments.

## 2. Scope
Risks to the Resolve system, customer data, people, vendors and the AI layer, including fraud risk.

## 3. Policy
3.1 **Objectives.** Leadership sets security and confidentiality objectives each year. Risks are judged against them.

3.2 **Assessment.** The security lead runs a risk assessment at least annually and records each risk in the risk register with likelihood (1 to 5), impact (1 to 5), owner and treatment.

3.3 **Fraud.** The assessment considers fraud risk: misuse of access, false records and bypassing controls.

3.4 **AI risks.** The register includes AI risks at minimum: prompt injection, cross-tenant leakage through retrieval, harmful or wrong drafts, and model provider outage or contract change.

3.5 **Treatment.** Risks scoring 15 or higher need a treatment plan with an owner and date. Risks may be mitigated, transferred, avoided or accepted. Only the CEO may accept a high risk, and the acceptance is recorded.

3.6 **Review.** Leadership reviews open high risks each quarter.

3.7 **Change triggers.** New vendors, new data types, major features and organizational changes trigger a register update before go-live.

3.8 **Insurance.** Fernwright keeps cyber insurance, reviewed at renewal against the register.

## Exceptions
Exceptions must be requested in Linear, approved by the security lead (and by the CEO for high-risk exceptions), time-limited and recorded in the risk register.

## Enforcement
Violations may lead to disciplinary action under the Human Resources Security Policy.

## Related controls
| Control | Name | SOC 2 criteria |
|---|---|---|
| RM-01 | Annual risk assessment | CC3.1; CC3.2; CC3.3 |
| RM-02 | Risk treatment tracking | CC3.2; CC5.1; CC9.1 |
| RM-03 | Change-triggered risk review | CC3.4 |
| RM-04 | Security objectives | CC3.1 |
| RM-05 | Cyber insurance | CC9.1 |
| AI-05 | AI risk register entries | CC3.2; CC3.4 |

## Revision history
| Version | Date | Change | By |
|---|---|---|---|
| 1.0 | Day 18 of engagement | First issue | Rani (GRC Analyst), for CEO approval |
