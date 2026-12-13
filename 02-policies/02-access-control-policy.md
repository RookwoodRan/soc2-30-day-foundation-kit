# Access Control Policy

| | |
|---|---|
| **Policy ID** | P02 |
| **Owner** | Head of Platform (security lead) |
| **Approver** | CEO |
| **Version** | 1.0 (draft for approval on Day 18) |
| **Review cycle** | Annual, and after major change |
| **Company** | Fernwright Labs, Inc. (fictional) |

## 1. Purpose
Ensures that only authorized people and services can reach Fernwright systems and customer data, and only to the extent their role needs.

## 2. Scope
All in-scope systems listed in the scoping memo: AWS, GitHub, Google Workspace, Datadog, PagerDuty, 1Password, Kandji, Rippling and the Resolve application's administrative functions.

## 3. Policy
3.1 **Least privilege.** Access is granted by role. Anything beyond the role baseline needs approval from the person's manager and the system owner.

3.2 **Identity.** Every person has a unique named account. Shared accounts are not allowed. Service accounts must be documented and have a named owner.

3.3 **Authentication.** All in-scope systems use Google Workspace SSO with MFA. Administrators must use phishing-resistant hardware keys.

3.4 **Provisioning.** Access requests are recorded in Linear with approvals before access is granted.

3.5 **Deprovisioning.** Access is removed within one business day of termination, starting from the Rippling termination record. The security lead confirms removal from GitHub and AWS.

3.6 **Role changes.** Access the new role does not need is removed within five business days.

3.7 **Access reviews.** System owners review user and privileged access each quarter for AWS, GitHub, Google Workspace, Datadog and the production database. Inappropriate access is removed and the review is recorded.

3.8 **Privileged access.** Production AWS access uses SSO roles with short-lived credentials. The AWS root account is locked with hardware MFA and alerts on use.

3.9 **Production data.** Engineers have no standing access to production customer data. Break-glass access needs an approved request, is time-limited and is logged.

3.10 **Secrets.** Secrets are kept in AWS Secrets Manager or 1Password, never in code or chat. Secret scanning runs on all repositories.

## Exceptions
Exceptions must be requested in Linear, approved by the security lead (and by the CEO for high-risk exceptions), time-limited and recorded in the risk register.

## Enforcement
Violations may lead to disciplinary action under the Human Resources Security Policy.

## Related controls
| Control | Name | SOC 2 criteria |
|---|---|---|
| AC-01 | SSO and MFA enforced | CC6.1; CC5.2 |
| AC-02 | Access provisioning | CC6.2; CC6.3 |
| AC-03 | Timely deprovisioning | CC6.2; CC6.3 |
| AC-04 | Quarterly access review | CC6.1; CC6.2; CC6.3 |
| AC-05 | Privileged access to production | CC6.1; CC6.3 |
| AC-06 | Secrets management | CC6.1 |
| AC-07 | Unique accounts | CC6.1; CC6.2 |
| AC-08 | Break-glass production data access | CC6.1; CC6.3; C1.1 |

## Revision history
| Version | Date | Change | By |
|---|---|---|---|
| 1.0 | Day 18 of engagement | First issue | Rani (GRC Analyst), for CEO approval |
