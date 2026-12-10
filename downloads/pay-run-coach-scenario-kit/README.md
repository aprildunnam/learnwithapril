# Pay Run Coach scenario kit

**Turn a personal Cowork skill into a shared Copilot Studio solution.**

This kit gives you everything you need to recreate an end-to-end Copilot Studio scenario: sample data, ready-to-upload skills, copy-paste instructions, test prompts with expected answers, and an evaluation set. All suppliers, invoices and people are fictional. All amounts are in US dollars.

## The scenario in one paragraph
An Accounts Payable (AP) team pays supplier invoices on two pay runs a week, Monday and Wednesday. For every invoice, someone decides which pay run it goes on, using a few simple rules: on hold, tax payment, overdue, purchase order or not, and whether $25,000 or more needs the AP Manager's approval. One person's Cowork skill handles this well for her. Now the whole team needs the same answers, the same safety checks, and a way to handle special requests that arrive by email. That's the move from Cowork to Copilot Studio.

## What you'll build

| Piece | Type | What it shows |
|---|---|---|
| **Pay Run Coach** | Agent (Microsoft Copilot harness) | Instructions, Files, Web IQ limited to one site, Work IQ removed on purpose, a SharePoint plugin that reads and writes, two skills and a connected agent |
| **pay-run-check** | Skill with a Python script | Schedules 70 invoices the same way every time and returns an Excel file |
| **exception-request** | Skill with a template and checklist | Drafts a payment exception request in a standard format |
| **Supplier Desk** | Connected agent | Checks supplier bank-change requests (the "don't trust the email" rule) |
| **Payment Exception Intake** | Workflow | Email trigger → agent node with structured output → SharePoint → human review → reply |
| **Payment Exceptions Tracker** | App | A review-and-approve screen built from a prompt |
| **Evaluation** | 20-question test set + Classification grader | Proves the agent answers correctly and refuses what it should |

## What you need
- Copilot Studio with the Microsoft Copilot harness, Workflows and Apps available in your environment
- A SharePoint site you own (for the Payment Exceptions list)
- An Outlook mailbox (for the workflow trigger and the human review)
- About 90 minutes to build everything, or 30 minutes for the agent alone

## How to use this kit
1. Open **scenario-guide.md**. It runs in order: the problem, how we'll solve it, setup, then each piece with a talk track, the exact settings and copy-paste text, and test prompts with expected answers.
2. Upload the files in **agent-files** and **supplier-desk-files**, and the two zips in **skills**, as the guide describes.
3. Use **presenter/Pay Run Answer Key (Training Sample).csv** to check answers. Don't upload it to the agent.
4. Read **review-notes.md** for the website edition's workflow corrections and training boundaries. Copilot Studio execution must still be validated in your environment.

## Folder map
```
pay-run-coach-scenario-kit/
├── README.md
├── scenario-guide.md                 ← start here
├── review-notes.md                   ← website edition changes and limitations
├── agent-files/                      ← upload to Pay Run Coach (and create the SharePoint list)
├── supplier-desk-files/              ← upload to Supplier Desk
├── skills/
│   ├── pay-run-check.zip             ← upload as is (SKILL.md at the zip root)
│   ├── exception-request.zip
│   ├── pay-run-check/                ← unzipped source, to read or change
│   └── exception-request/
├── workflow/                         ← output schema, trigger condition, sample emails
├── evaluation/                       ← 20-question test set + Classification grader text
└── presenter/                        ← answer key (don't upload)
```

## Good to know
- **Dates:** the sample data is a snapshot from Thursday, December 10, 2026. The agent and the skill treat that report date as "today", so the expected answers always hold. To use live data, change the report date in the playbook and delete `skills/pay-run-check/references/as-of.txt`.
- **Copilot Credits:** testing, running skills, workflows and evaluations can consume Copilot Credits.
- **Product changes:** Copilot Studio changes quickly. If a label on screen differs from the guide, look for the closest match. The intent of each step is described alongside it.
- **Sample data only:** all companies, people, phone numbers and invoices are fictional.

Created by April Dunnam · learnwithapril.com
