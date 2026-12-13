# SOC 2 Foundation Kit: 30 Days to Audit-Ready for an AI SaaS Startup

A complete SOC 2 starter kit for **Fernwright Labs**, a fictional 40-person company that sells an AI support copilot. It includes a scoping memo, ten policies, a control matrix mapped to the Trust Services Criteria, a kickoff deck with speaker notes, and a 30-day milestone tracker. All of it is written as if I were the GRC analyst running the client's first month.

> Project 2 of the [GRC Engineering Club](https://www.patreon.com/GRCEngineeringClub) December challenge. Every company, person and number here is fictional.

## The job

**Workstreet, GRC Analyst I (Special Programs)**, posted November 24, 2026. The club brief was built from this posting, and the contents of this repo are based on the JD specifications

**What the role asks for:** stand up a compliance foundation for new clients fast, lead kickoff and milestone meetings, and write the policies a client needs to be ready for certification.

**What this kit proves:** I can take a client from no paperwork to a testable SOC 2 foundation in 30 days. That means scoping the audit and defending the calls, writing policy a 40-person company will actually follow, mapping controls to criteria with no gaps, and running the founder through it on day one. The same skills carry over to any early-career GRC analyst, compliance analyst or security assurance role that supports SOC 2.

## What I built

| # | Deliverable | File |
|---|---|---|
| 0 | Client profile: company, product, stack, people, starting maturity | [`00-client-profile.md`](00-client-profile.md) |
| 1 | Scoping memo: system boundary, criteria in scope, Type 1 vs Type 2 call, decisions for the founders | [`01-scoping-memo.md`](01-scoping-memo.md) |
| 2 | Ten core policies, each linked to the controls that put it into practice | [`02-policies/`](02-policies/) |
| 3 | Control matrix: 72 controls (63 core plus 9 AI overlay), each with an owner, frequency, evidence and criteria mapping | [`03-controls/control-matrix.csv`](03-controls/control-matrix.csv) |
| 3a | Coverage report generated from the matrix | [`03-controls/coverage-report.md`](03-controls/coverage-report.md) |
| 4 | 30-day milestone tracker: 28 tasks, owners, dependencies, exit criteria | [`04-tracker/30-day-milestone-tracker.csv`](04-tracker/30-day-milestone-tracker.csv) |
| 5 | Kickoff deck (10 slides, with speaker notes) | [`05-kickoff/kickoff-deck.pptx`](05-kickoff/kickoff-deck.pptx) |
| 6 | Client workbook: controls, coverage and tracker with live formulas | [`workbook/soc2-foundation-workbook.xlsx`](workbook/soc2-foundation-workbook.xlsx) |

### The calls I made, and why

- **Security + Confidentiality, nothing else.** The customers hand Fernwright their knowledge base and their tickets, and Confidentiality is what their security teams ask about. I left Processing Integrity out on purpose. 
My rationale: AI drafts are non-deterministic and a human approves every one, so PI would invite a criterion the product can't honestly meet.
- **Type 1 first, then a three-month Type 2 that starts the same day.** Two deals are waiting, and both buyers accepted a Type 1 plus a commitment letter. That gives a report in about two months and a Type 2 in about six months, with no gap between them.
- **AWS and the model provider are carved out**, and their SOC 2 reports are reviewed each year (VM-04). The model provider is treated like any other subservice organization, not as a special case.
- **An AI control overlay inside SOC 2, not next to it.** SOC 2 has no AI criteria, but buyers ask AI questions anyway. Each of the nine AI controls maps to a SOC 2 criterion so the auditor tests it in the normal audit, and is cross-referenced to the NIST AI RMF and ISO/IEC 42001 so the work carries forward.

## How to run this kit

Read it: start with the scoping memo, then the deck. Everything renders on GitHub.

Check coverage and rebuild the workbook (Python 3.9+, `openpyxl`):

```bash
pip install openpyxl
python3 scripts/coverage_check.py          # fails (exit 1) if any in-scope criterion has no control
python3 scripts/build_workbook.py          # rebuilds the .xlsx from the CSVs
python3 scripts/build_workbook.py 2027-03-01   # same, with a different engagement start date
```

The CSVs are the source of truth because they diff cleanly in Git. The workbook is the client's working view: change the start date in `Tracker!B2` and every date moves; set task and control statuses from the dropdowns, and the completion, overdue and coverage figures update by themselves.

`coverage_check.py` checks four things: every in-scope criterion has at least one control, no control maps to an out-of-scope criterion, every control has an owner, frequency and evidence, and every policy reference points to a real policy file. It is small enough to run as a CI check on every change to the matrix.

## What I'd do differently in production

- **Put the matrix in a compliance automation platform** (Vanta, Drata, Secureframe or a similar platform) as opposed to a spreadsheet, so that automated controls are tested continuously against the real AWS, GitHub and Google Workspace configs instead of with screenshots. That decision is task M-27 in the tracker.
- **Collect evidence through APIs, not by hand.** Roughly 60% of these controls are automated or hybrid. In production I'd pull their evidence on a schedule (IAM exports, branch protection settings, Kandji compliance) so the Type 2 window builds its own evidence trail.
- **Walk the matrix with the auditor before the Type 1.** Auditors differ on how many controls they want and how they word them. A 30-minute walkthrough in Week 3 is cheaper than reworking controls after fieldwork starts.
- **Write the system description early.** The narrative section of the report takes a bit longer than people expect. I'd start it in Week 2 from the scoping memo and the architecture diagram.
- **Verify the founder's assumptions.** The memo in this project assumes no production data in staging and a model provider with a current SOC 2 report. In a real engagement both get confirmed in Week 1, before anything depends on them.

## What I learned

- **Most of the work in a 30-day kit is scoping, not writing.** Once the boundary and criteria were settled, the policies and controls followed from them. When I changed a scoping call, a dozen controls changed along with it.
- **Saying what's out of scope shows as much judgment as what's in.** Ruling out Processing Integrity for an AI product took more thought than any single policy, and it's the call I'd most want to defend in an interview.
- **AI governance fits inside SOC 2 when you map it.** A separate "AI policy" off to the side would never get tested. Tying each AI control to an existing criterion means the auditor looks at it whether or not the framework mentions AI.
- **Traceability is what makes a kit trustworthy.** Every policy lists its controls, every control names its policy and criteria, and a script proves there are no gaps. That chain of traceability is what allows a reviewer to trust the kit without reading every page.
- **The kickoff is a decision meeting, not a presentation.** The deck ends with three decisions, not a summary, because the founder's time is the scarcest resource in the engagement.

## Repo layout

```
00-client-profile.md
01-scoping-memo.md
02-policies/            10 policies + index
03-controls/            control-matrix.csv, coverage-report.md
04-tracker/             30-day-milestone-tracker.csv
05-kickoff/             kickoff-deck.pptx
scripts/                criteria.py, coverage_check.py, build_workbook.py
workbook/               soc2-foundation-workbook.xlsx (generated)
```

## Notes

- Fictional company, people and data only. No real systems were scanned in the making of this repo.
- The criteria names in `scripts/criteria.py` and the workbook are my own short paraphrases of the 2017 Trust Services Criteria (with revised points of focus, 2022), not the official AICPA text.
- Draft-first approach per the brief:  Claude assisted with first drafts; scoping calls, edits and final wording are mine.

Built by Rani · [github.com/RookwoodRan](https://github.com/RookwoodRan) · Also see [Solidian Pay GRC](https://github.com/RookwoodRan/solidian-pay-grc) and [ai-itgc-assurance](https://github.com/RookwoodRan/ai-itgc-assurance)
