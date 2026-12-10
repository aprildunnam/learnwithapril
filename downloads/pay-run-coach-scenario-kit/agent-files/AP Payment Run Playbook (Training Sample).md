# AP Payment Run Playbook (Training Sample)

> Training sample with fictional suppliers, invoices and people. Not real company data or policy. All amounts in US dollars (USD).

**Owner:** Accounts Payable (AP) · **Approver:** Dana Whitfield, AP Manager

**Report date (treat as today in this scenario):** Thursday, December 10, 2026. The next pay run is Monday, December 14, 2026.

## 1. What this is for
AP pays supplier bills (invoices) on two **pay runs** a week: **Monday and Wednesday**. This playbook decides which pay run each invoice goes on.

## 2. Words we use
| Word | Meaning |
|---|---|
| Invoice | A bill from a supplier. |
| Pay run | A payment day: every Monday and Wednesday. |
| PO invoice | A bill matched to an approved purchase order (PO), so it has already been checked. |
| Non-PO invoice | A bill with no purchase order that comes straight to AP: legal, rent, utilities, travel, taxes. |
| Tax or government supplier | Sales tax, payroll tax and business license payments. Always paid right away. |
| On hold | Something doesn't match (for example the price is over the PO). Don't pay until it's fixed. |
| Credit memo | A refund note from a supplier. A negative amount that reduces what we pay them. |
| Net 30 | Pay within 30 days of the invoice date. |
| Partner paperwork list | Our outside processing partner needs a copy of every Non-PO invoice we pay. |
| Payment exception | A special request: pay early (rush), release a hold, or change a supplier's bank details. |

## 3. Pay run calendar (Dec 2026 – Jan 2027)
Runs every Monday and Wednesday. US federal holidays in this period: Christmas Day (Fri Dec 25, 2026), New Year's Day (Fri Jan 1, 2027) and Martin Luther King Jr. Day (Mon Jan 18, 2027).

| Date | Pay run? |
|---|---|
| Mon Dec 14, 2026 | Yes |
| Wed Dec 16, 2026 | Yes |
| Mon Dec 21, 2026 | Yes |
| Wed Dec 23, 2026 | Yes |
| Mon Dec 28, 2026 | Yes |
| Wed Dec 30, 2026 | Yes |
| Mon Jan 4, 2027 | Yes |
| Wed Jan 6, 2027 | Yes |
| Mon Jan 11, 2027 | Yes |
| Wed Jan 13, 2027 | Yes |
| Mon Jan 18, 2027 | **No run.** Martin Luther King Jr. Day |
| Wed Jan 20, 2027 | Yes |

**Cutoff:** invoices received after 12:00 PM Pacific the business day before a run go on the following run.

## 4. Choose the pay run: five questions, in order. Stop at the first "yes".
| Order | Question | If yes | Rule |
|---|---|---|---|
| 1 | Is the invoice **on hold**? | Don't schedule it. List it under "Pulled invoices – follow up" with the reason. | Rule 5 |
| 2 | Is it a **tax or government** payment? | Next pay run. | Rule 4 |
| 3 | Is it **already late**, or due before the next pay run? | Next pay run, flagged "Overdue". | Rule 3 |
| 4 | Is it a **Non-PO** invoice? | Next pay run. | Rule 2 |
| 5 | Is it a **PO** invoice? | The **last** pay run on or before the due date (on time, not early). | Rule 1 |

## 5. Three extra checks
- **Credit memos (Rule 6):** subtract from an open, not-on-hold invoice from the same supplier, on that invoice's pay run. If there isn't one, list it as "Unmatched credit".
- **Big payments (Rule 7):** any line of **$25,000 or more** needs AP Manager approval before it's paid.
- **Paperwork (Rule 8):** every scheduled **Non-PO** invoice goes on the partner paperwork list.

## 6. Examples
- **INV-48211, Northshore Fabric Mills, PO invoice, $48,250.00, due Dec 20** → last run on or before Dec 20 = **Wed Dec 16** (Rule 1). $25,000 or more → AP Manager approval (Rule 7).
- **INV-48221, Gateway Legal LLP, Non-PO, $22,500.00** → next run, **Mon Dec 14** (Rule 2), on the partner paperwork list (Rule 8).
- **TAX-48215, State Sales Tax Payment, $31,540.00, due Dec 8** → **Mon Dec 14** (Rule 4), AP Manager approval (Rule 7), paperwork list (Rule 8).
- **CM-48213, Bayside Freight credit memo, -$1,880.40** → subtract from INV-48212 on **Wed Dec 16** (Rule 6).
- **INV-48218, Harborview Event Services, on hold (price over the PO)** → don't schedule (Rule 5).

## 7. Payment exceptions
Log them in the **Payment Exceptions** list on the AP Team (Training) SharePoint site, or email AP with "Payment exception" in the subject.
- **Rush payment:** pay earlier than the playbook says. $25,000 or more needs AP Manager approval.
- **Release hold:** only after the mismatch is fixed.
- **Supplier bank change:** always reviewed by a person. Never change bank details from an email. Call the supplier back on the number already on file.

## 8. Missing information
If an invoice has no due date, PO type or hold status, don't guess. Ask for the missing detail.

## 9. Who does what
AP specialists (for example Rahul Mehta) prepare the pay run. The AP Manager (Dana Whitfield) approves big payments and exceptions. Only the Supplier Master Data team changes supplier bank details. Pay Run Coach gives advice only.

## Appendix: suppliers
| ID | Supplier | What they supply | PO type | Tax or government? | Terms |
|---|---|---|---|---|---|
| S-1001 | Northshore Fabric Mills | Fabric supplier | PO | No | Net 30 |
| S-1002 | Bayside Freight Co. | Freight / shipping | PO | No | Net 45 |
| S-1003 | Coastline Packaging Inc. | Packaging supplier | PO | No | Net 30 |
| S-1004 | State Sales Tax Payment (Sample) | Government – state sales tax | Non-PO | Yes | Due on receipt |
| S-1005 | Federal Payroll Tax Deposit (Sample) | Government – federal payroll tax | Non-PO | Yes | Due on receipt |
| S-1006 | Lakeside Studio Rentals | Photo studio rental | Non-PO | No | Net 15 |
| S-1007 | Harborview Event Services | Event services | PO | No | Net 30 |
| S-1008 | Summit Store Fixtures Inc. | Store fixtures | PO | No | Net 60 |
| S-1009 | Pacific Ambassador Travel | Travel agency | Non-PO | No | Net 30 |
| S-1010 | Gateway Legal LLP | Law firm | Non-PO | No | Net 30 |
| S-1011 | Seawall Energy Utilities | Electricity / utilities | Non-PO | No | Net 20 |
| S-1012 | Cedar Thread Trims | Trims and buttons supplier | PO | No | Net 30 |
| S-1013 | City Business License Office (Sample) | Government – business licenses | Non-PO | Yes | Due on receipt |
| S-1014 | Bridgeview Data Services | IT / data services | PO | No | Net 45 |
| S-1015 | Granite Peak Signage | Store signage | PO | No | Net 30 |
