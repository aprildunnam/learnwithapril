# Scheduling rules (short form)

TRAINING SAMPLE, taken from the "AP Manual Payment Run Playbook (Training Sample)".

Runs are every Monday and Wednesday. See `run-calendar.csv` (no run Mon Jan 18, 2027: Martin Luther King Jr. Day).
Invoices received after 12:00 PM Pacific the business day before a run roll to the following run.

Check the rules in this order and name the rule you used:

| Order | Rule | If… | Then… |
|---|---|---|---|
| 1st | Rule 5 | The invoice is on hold | Don't schedule. List under "Pulled invoices – follow up" with the hold reason. |
| 2nd | Rule 4 | The supplier is an ASAP tax or government supplier | Next run, whatever the due date. |
| 3rd | Rule 3 | The invoice is overdue or due before the next run | Next run, flag "Overdue". |
| 4th | Rule 2 | The invoice is Non-PO | Next run. |
| 5th | Rule 1 | The invoice is PO | The last run on or before the payment due date. |

Then:

- **Rule 6, credit memos:** apply against an open, un-held invoice from the same supplier, on that invoice's run. If there isn't one, list it as "Unmatched credit".
- **Rule 7, approvals:** any scheduled line of $25,000 or more needs AP Manager approval before release.
- **Rule 8, paperwork:** every scheduled Non-PO invoice goes on the partner paperwork list (invoice copy + coding cover sheet).

Guardrail: people review, approve and release payments. Supplier bank-detail changes are verified by call-back to the phone number on file, never from the email asking for the change.
