# Change Management Policy

| | |
|---|---|
| **Policy ID** | P03 |
| **Owner** | CTO |
| **Approver** | CEO |
| **Version** | 1.0 (draft for approval on Day 18) |
| **Review cycle** | Annual, and after major change |
| **Company** | Fernwright Labs, Inc. (fictional) |

## 1. Purpose
Ensures that changes to Fernwright Resolve, its infrastructure and its AI behaviour are authorized, tested, reviewed and traceable.

## 2. Scope
Application code, infrastructure (Terraform), configuration, database schema, and AI components: prompt templates, model versions, retrieval settings and guardrails.

## 3. Policy
3.1 **Version control.** All production code and infrastructure live in GitHub.

3.2 **Review.** Each change merges through a pull request approved by at least one person other than the author. Branch protection enforces this on every production repository, including Terraform.

3.3 **Testing.** Automated tests, static analysis and dependency scans must pass before merge.

3.4 **Infrastructure.** Production infrastructure changes are made through Terraform. Manual console changes are detected daily and either reverted or codified.

3.5 **Environments.** Production, staging and development are separate AWS accounts. Non-production environments use synthetic data only.

3.6 **Security design review.** Features that add a new data type, integration or AI capability get a short security design review before build, and the risk register is updated.

3.7 **Emergency changes.** Emergency fixes may deploy before review if the on-call lead approves. They must be reviewed and approved within two business days.

3.8 **AI changes.** Changes to prompts, model versions, retrieval settings or guardrails must also pass the evaluation suite: quality, safety and cross-tenant leakage regression. Results are linked to the pull request.

3.9 **Human approval.** The requirement that a customer's agent approves every AI draft before sending is a protected setting. Turning it off needs CTO approval through this process.

3.10 **AI guardrails.** Retrieved customer content is treated as untrusted input. System instructions are isolated from it, and outputs are filtered before display.

## Exceptions
Exceptions must be requested in Linear, approved by the security lead (and by the CEO for high-risk exceptions), time-limited and recorded in the risk register.

## Enforcement
Violations may lead to disciplinary action under the Human Resources Security Policy.

## Related controls
| Control | Name | SOC 2 criteria |
|---|---|---|
| CM-01 | Peer-reviewed changes | CC8.1; CC5.2 |
| CM-02 | CI tests and security scans | CC8.1; CC7.1 |
| CM-03 | Infrastructure as code with drift detection | CC8.1; CC7.1 |
| CM-04 | Environment separation | CC6.1; CC8.1 |
| CM-05 | Emergency changes | CC8.1 |
| CM-06 | Security design review | CC8.1; CC3.4 |
| AI-04 | AI change evaluation | CC8.1 |
| AI-06 | Prompt injection and output guardrails | CC6.8; CC7.2 |
| AI-07 | Human approval of AI drafts | CC8.1; CC2.3 |

## Revision history
| Version | Date | Change | By |
|---|---|---|---|
| 1.0 | Day 18 of engagement | First issue | Rani (GRC Analyst), for CEO approval |
