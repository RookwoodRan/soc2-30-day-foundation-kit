# Business Continuity and Disaster Recovery Policy

| | |
|---|---|
| **Policy ID** | P07 |
| **Owner** | CTO |
| **Approver** | CEO |
| **Version** | 1.0 (draft for approval on Day 18) |
| **Review cycle** | Annual, and after major change |
| **Company** | Fernwright Labs, Inc. (fictional) |

## 1. Purpose
Ensures Fernwright can keep serving customers through a disruption and recover customer data and systems within agreed targets.

## 2. Scope
The Resolve production environment, its data stores and the people and vendors it depends on, including the model provider.

## 3. Recovery targets
| System | RTO | RPO |
|---|---|---|
| Resolve application | 8 hours | 24 hours |
| Customer data (RDS, S3) | 8 hours | 24 hours |
| Model provider outage | Degraded mode (drafting paused; help desk unaffected) | Not applicable |

## 4. Policy
4.1 **Backups.** RDS snapshots run nightly and S3 versioning is on. Backups are encrypted, copied to a second region and kept for 35 days.

4.2 **Restore testing.** The platform team restores a production backup into an isolated account each quarter and records the result against the RTO and RPO.

4.3 **Resilience.** Production runs across multiple availability zones and can be rebuilt from Terraform.

4.4 **Plan.** A BC/DR plan covers roles, communication, recovery steps and provider-outage playbooks. It is reviewed and tested each year.

4.5 **AI provider dependency.** If the model provider is unavailable, Resolve pauses drafting and tells users. Customers' help desks keep working without it.

## Exceptions
Exceptions must be requested in Linear, approved by the security lead (and by the CEO for high-risk exceptions), time-limited and recorded in the risk register.

## Enforcement
Violations may lead to disciplinary action under the Human Resources Security Policy.

## Related controls
| Control | Name | SOC 2 criteria |
|---|---|---|
| BC-01 | Automated backups | CC7.5; CC9.1 |
| BC-02 | Quarterly restore test | CC7.5; CC9.1 |
| BC-03 | BC/DR plan | CC9.1; CC7.5 |
| BC-04 | Resilient deployment | CC9.1 |

## Revision history
| Version | Date | Change | By |
|---|---|---|---|
| 1.0 | Day 18 of engagement | First issue | Rani (GRC Analyst), for CEO approval |
