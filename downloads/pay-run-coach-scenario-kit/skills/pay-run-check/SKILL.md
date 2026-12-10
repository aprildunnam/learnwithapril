---
name: pay-run-check
description: "Builds the manual payment run schedule from an Unpaid Invoice Report. Use when someone asks to build, check or summarize a pay run, schedule many invoices at once, or list what needs AP Manager approval this week. Not for a single invoice question."
metadata:
  author: Pay Run Coach scenario kit (training sample)
  version: "1.0"
---

# Pay run check

TRAINING SAMPLE. Fictional suppliers and invoices for a Copilot Studio demo. Not real company data.

Use this skill to schedule a whole report of open invoices onto the Monday and Wednesday manual payment runs, the same way every time. For a question about one invoice, answer from the playbook instead.

## Steps

1. **Find the inputs.**
   - Unpaid Invoice Report (.xlsx or .csv): use the file the user attached in this chat. If there is none, use the latest "Unpaid Invoice Report" from the agent's knowledge. If you still can't find one, ask for it.
   - Supplier Master (.xlsx or .csv): from the agent's knowledge. It tells you the PO type (PO or Non-PO) and which suppliers are ASAP tax or government suppliers.
2. **Run the script.** Don't schedule by hand when the script can run:
   ```
   python scripts/schedule_runs.py --invoices "<unpaid report>" --suppliers "<supplier master>" --out "Pay Run Schedule.xlsx"
   ```
   - Add `--run YYYY-MM-DD` when the user asks about one run only (for example Monday = 2026-12-14).
   - Leave out `--today`: the script uses the report date in `references/as-of.txt` (the sample data's date), or today's date if that file is removed. When you use your own live data, delete `references/as-of.txt`. Add `--today YYYY-MM-DD` only when the user asks about a different date ("as of next Monday").
   - Run dates and holidays come from `references/run-calendar.csv`, so dates are never typed into the instructions. To add more runs, add rows to that file.
   - Add `--json` if you need the line-by-line data to answer a follow-up.
3. **Answer in chat** using the format in `assets/run-summary-template.md`:
   - one short table per run, with item count and total
   - the "Not scheduled" list (holds and unmatched credits) with the reason
   - the AP Manager approval list
   - Offer the Excel file the script saved (`Pay Run Schedule.xlsx`) as a download.
4. **Explain, don't decide.** If the user asks why an invoice landed on a run, quote the rule from `references/rules.md`.

## Guardrails

- Advice only. Never pay, approve, release a hold, change bank details or contact suppliers.
- If a line is missing a due date, PO type or hold status, list it under "Needs information" and don't guess.
- If the script fails, say so in one line, then apply `references/rules.md` manually and say the result was not produced by the script.
- Amounts are US dollars (USD) with two decimals. Credit memos are negative.

## Files in this skill

- `scripts/schedule_runs.py`: applies rules 5 → 4 → 3 → 2 → 1, then 6, 7 and 8. Writes the Excel schedule.
- `references/rules.md`: the playbook rules in short form. Read it when you need to explain a decision.
- `references/run-calendar.csv`: run dates and holidays (no run Mon Jan 18, 2027, Martin Luther King Jr. Day). The script reads it.
- `assets/run-summary-template.md`: the chat answer format.
