# Incident Response Policy

| | |
|---|---|
| **Policy ID** | P05 |
| **Owner** | Head of Platform (security lead) |
| **Approver** | CEO |
| **Version** | 1.0 (draft for approval on Day 18) |
| **Review cycle** | Annual, and after major change |
| **Company** | Fernwright Labs, Inc. (fictional) |

## 1. Purpose
Ensures Fernwright detects, responds to, recovers from and learns from security incidents, and tells affected customers on time.

## 2. Scope
Any event that threatens the security or confidentiality of Fernwright systems or customer data, including AI incidents such as cross-tenant exposure through retrieval or a successful prompt injection.

## 3. Severity levels
| Severity | Definition | Response start |
|---|---|---|
| Sev 1 | Confirmed exposure of customer data, or production compromise | 15 minutes |
| Sev 2 | Likely exposure, or active attack contained | 1 hour |
| Sev 3 | Policy violation or suspicious activity with no known exposure | 1 business day |

## 4. Policy
4.1 **Plan.** A written incident response plan sets out roles (incident lead, communications lead, scribe), escalation and playbooks. It is approved each year.

4.2 **Detection.** Security alerts page the on-call engineer through PagerDuty. Staff report suspected incidents in #security-incidents or to security@fernwright.example.

4.3 **Tracking.** Every incident is logged in Linear with a timeline, actions and root cause.

4.4 **Customer notification.** Affected customers are told about a confirmed incident within their contractual deadline, 72 hours by default. The Head of Customer Success owns the message; the CEO approves it.

4.5 **Post-incident review.** Sev 1 and Sev 2 incidents get a blameless written review within 10 business days. Follow-up actions are tracked to closure.

4.6 **Exercises.** The response team runs a tabletop exercise each year. The first scenario is cross-tenant data exposure through the AI layer.

4.7 **External reports.** Security reports from customers and researchers are triaged within two business days.

## Exceptions
Exceptions must be requested in Linear, approved by the security lead (and by the CEO for high-risk exceptions), time-limited and recorded in the risk register.

## Enforcement
Violations may lead to disciplinary action under the Human Resources Security Policy.

## Related controls
| Control | Name | SOC 2 criteria |
|---|---|---|
| OPS-04 | Security alerting and on-call | CC7.2; CC7.3 |
| IR-01 | Incident response plan | CC7.3; CC7.4 |
| IR-02 | Incident tracking and post-incident review | CC7.4; CC7.5; CC4.2 |
| IR-03 | Annual tabletop exercise | CC7.4; CC7.5 |
| IR-04 | Customer notification | CC2.3; CC7.4 |
| IR-05 | External reporting channel | CC2.3; CC7.3 |

## Revision history
| Version | Date | Change | By |
|---|---|---|---|
| 1.0 | Day 18 of engagement | First issue | Rani (GRC Analyst), for CEO approval |
