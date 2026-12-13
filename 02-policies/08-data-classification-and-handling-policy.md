# Data Classification and Handling Policy

| | |
|---|---|
| **Policy ID** | P08 |
| **Owner** | Head of Platform (security lead) |
| **Approver** | CEO |
| **Version** | 1.0 (draft for approval on Day 18) |
| **Review cycle** | Annual, and after major change |
| **Company** | Fernwright Labs, Inc. (fictional) |

## 1. Purpose
Defines how Fernwright classifies, protects, retains and disposes of information, with a focus on customer confidential data and the data the AI layer creates.

## 2. Classification levels
| Level | Examples | Core handling rules |
|---|---|---|
| Public | Marketing site, published docs | None |
| Internal | Internal wiki, roadmaps | Company accounts only |
| Confidential | Source code, financials, security reports | Need-to-know; approved tools only |
| **Customer Confidential** | Customer knowledge content, tickets, embeddings, prompt and response logs | Encrypted; tenant-isolated; production only; approved AI tools only; logged access |

## 3. Policy
3.1 **Inventory.** The security lead keeps a data inventory that shows where each class of data lives.

3.2 **Encryption.** Customer Confidential data is encrypted in transit (TLS 1.2 or higher) and at rest (AWS KMS).

3.3 **Tenant isolation.** Every customer record carries a tenant ID enforced at the data access layer, including vector search. Isolation tests run on every build.

3.4 **Derived data.** Embeddings and prompt and response logs are Customer Confidential, the same as the source data.

3.5 **Non-production.** Customer Confidential data must not be copied to staging, development, laptops or personal tools. Non-production stores are scanned each quarter.

3.6 **Retention.**

| Data | Retention |
|---|---|
| Customer content and embeddings | Life of contract, then deleted within 30 days |
| Prompt and response logs | 30 days |
| Security and audit logs | 1 year |
| Backups | 35 days |

3.7 **Disposal.** Disposal is automated through lifecycle rules where possible. At contract end, customer data is deleted within 30 days and confirmed on request. Devices are wiped before reuse or disposal.

3.8 **Model training.** Fernwright does not train or fine-tune models on customer data. Changing this would need a contract change with each customer and CEO approval.

## Exceptions
Exceptions must be requested in Linear, approved by the security lead (and by the CEO for high-risk exceptions), time-limited and recorded in the risk register.

## Enforcement
Violations may lead to disciplinary action under the Human Resources Security Policy.

## Related controls
| Control | Name | SOC 2 criteria |
|---|---|---|
| AC-11 | Device disposal | CC6.5; C1.2 |
| OPS-06 | Encryption in transit | CC6.7; C1.1 |
| OPS-07 | Encryption at rest | CC6.1; C1.1 |
| DH-01 | Data classification and inventory | C1.1; CC2.1 |
| DH-02 | Customer data deletion at exit | C1.2 |
| DH-03 | No customer data in non-production | C1.1; CC8.1 |
| DH-04 | Tenant isolation | C1.1; CC6.1 |
| DH-05 | Retention and disposal schedule | C1.2 |
| AI-02 | Tenant-scoped retrieval | C1.1; CC6.1; CC8.1 |
| AI-03 | Prompt and response log handling | C1.1; C1.2; CC6.1 |

## Revision history
| Version | Date | Change | By |
|---|---|---|---|
| 1.0 | Day 18 of engagement | First issue | Rani (GRC Analyst), for CEO approval |
