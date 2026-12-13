# Information Security Policy

| | |
|---|---|
| **Policy ID** | P01 |
| **Owner** | Head of Platform (security lead) |
| **Approver** | CEO |
| **Version** | 1.0 (draft for approval on Day 18) |
| **Review cycle** | Annual, and after major change |
| **Company** | Fernwright Labs, Inc. (fictional) |

## 1. Purpose
Sets the rules Fernwright Labs uses to protect the security and confidentiality of its systems and its customers' data. It is the parent policy; the nine other policies in this set sit under it.

## 2. Scope
All employees, contractors and systems that store, process or support Fernwright Resolve and customer data, including the AI retrieval and generation layer and third parties that act for Fernwright.

## 3. Roles
| Role | Responsibility |
|---|---|
| CEO | Approves this policy set; accountable for the security program |
| Security lead (Head of Platform) | Runs the program day to day; maintains policies, the control matrix and the risk register; reports to the board quarterly |
| Control owners | Operate their controls and keep the evidence |
| Managers | Make sure their teams follow policy and complete training |
| All staff | Follow policy; report incidents and suspected weaknesses |

## 4. Policy
4.1 **Program.** Fernwright runs an information security program aligned to the AICPA Trust Services Criteria for Security and Confidentiality.

4.2 **Policy management.** The CEO approves policies at least annually and after major changes. Policies are published to all staff with version history.

4.3 **Security objectives.** Leadership sets yearly security objectives tied to customer commitments (see the Risk Management Policy).

4.4 **Oversight.** The security lead briefs the board each quarter on risks, incidents, control health and compliance.

4.5 **Monitoring.** Control status is reviewed monthly. Failed controls are logged with an owner and due date.

4.6 **System description.** The security lead keeps architecture and data flow diagrams current.

4.7 **Asset management.** Production infrastructure is defined in code; laptops are enrolled in MDM. Untracked assets may not hold customer data.

4.8 **Vulnerability management.** Fernwright scans for vulnerabilities continuously and fixes critical findings within 7 days and high findings within 30. An independent penetration test is run each year.

4.9 **Logging and monitoring.** Security-relevant logs are centralized, protected from tampering and kept for at least one year. Security alerts page the on-call engineer.

4.10 **Network security.** Production networks deny traffic by default; only approved endpoints face the internet.

4.11 **Physical security.** Fernwright has no offices. Data center physical security is provided by AWS and checked through vendor review.

4.12 **AI systems.** AI features follow the same controls as other software, plus the AI requirements in the Change Management, Data Classification and Handling, Vendor Management and Acceptable Use policies.

4.13 **Communication.** Internal security updates go to the #security channel and all-hands. External commitments are stated in customer terms, the DPA and the public trust page.

## Exceptions
Exceptions must be requested in Linear, approved by the security lead (and by the CEO for high-risk exceptions), time-limited and recorded in the risk register.

## Enforcement
Violations may lead to disciplinary action under the Human Resources Security Policy.

## Related controls
| Control | Name | SOC 2 criteria |
|---|---|---|
| GOV-01 | Policy set approved and published | CC5.3; CC2.2; CC1.1 |
| GOV-02 | Security roles and org chart | CC1.3; CC1.5 |
| GOV-03 | Board security update | CC1.2; CC2.2; CC4.2 |
| GOV-04 | Monthly control monitoring | CC4.1; CC4.2; CC5.1 |
| GOV-05 | Internal security communication | CC2.2 |
| GOV-06 | External commitments and trust page | CC2.3; C1.1 |
| GOV-07 | Annual readiness self-assessment | CC4.1 |
| GOV-08 | System description and data flow | CC2.1 |
| AC-10 | Physical security (inherited) | CC6.4 |
| OPS-01 | Vulnerability management | CC7.1 |
| OPS-02 | Annual penetration test | CC7.1; CC4.1 |
| OPS-03 | Centralized logging | CC7.2 |
| OPS-05 | Network boundary protection | CC6.6 |
| OPS-08 | Configuration monitoring | CC7.1; CC6.6; CC5.2 |
| AI-09 | AI data use transparency | CC2.3 |

## Revision history
| Version | Date | Change | By |
|---|---|---|---|
| 1.0 | Day 18 of engagement | First issue | Rani (GRC Analyst), for CEO approval |
