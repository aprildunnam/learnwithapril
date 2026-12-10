# Pay Run Coach: website edition review

Reviewed December 10, 2026.

## What changed

- The workflow now writes **Pending approval** before it waits for a human, so incoming requests appear in the tracker's review queue.
- Accepting a bank-change request now writes **Verification required**, not Approved. Its reply explicitly states that no bank details changed and payments stay on the existing verified account.
- The app uses **Refer for verification** for bank-change requests and cannot mark them Approved. Supplier Master Data must separately complete the call-back and second-reviewer procedure. The already-approved bank-change record in the seed data describes completed verification; it is not an example of email-only approval.
- Status choices, sample-email expectations and the app's review filter match these workflow transitions.
- The guide separates workflow decisions from seeded-item app demonstrations. A waiting workflow review and a direct app update are not synchronized automatically; production needs a single authoritative approval process.
- Factual evaluation is distinguished from the safety-only Classification grader. Use the expected responses and Compare meaning as well as manual checks of numeric outputs.

The supplied datasets and scheduling logic are unchanged. Presentation wording was updated in the guide, supporting files, scheduler output and pay-run-check skill ZIP. The source attachment remains unchanged.

## Local sample checks

The scheduler was checked against all 70 rows of the presenter answer key, including pay-run assignment, rule, amount and flags. The sample contains **$999,537.03** across 70 invoice/credit lines. Monday, December 14, 2026 contains **28 items totaling $341,104.88**, four approval-required lines, 23 paperwork entries and four overdue flags. Twelve items totaling $101,930.65 are not scheduled.

These are local data checks, not a live Copilot Studio evaluation. Agent routing, uploads, Excel generation inside the hosted skill runtime, SharePoint permissions, workflow controls and app behavior must be tested in your environment. Feature names and availability can differ.

## Training boundaries before adapting this

- **Frozen dates and finite calendar:** the sample uses December 10, 2026 as today and ends its calendar on January 20, 2027. Removing `as-of.txt` alone is not enough for live use. Extend and verify the calendar, holiday exclusions and report date together.
- **Cutoff not implemented:** the playbook describes a noon Pacific receipt cutoff, but the report has no receipt timestamps and the script does not enforce it.
- **Incomplete or unfamiliar data:** the script does not fully enforce the playbook's missing-information rule. It can treat an unknown PO type as Non-PO or a missing hold status as not held; tax-supplier classification needs a matching Supplier Master entry. Credit memo handling also needs extra validation for held credits. Do not use this sample scheduler for production data without explicit validation.
- **Calendar coverage:** reject due dates beyond the verified calendar rather than assuming the last listed run is correct. The sample script does not enforce this upper-bound check.
- **Money handling:** the sample script uses floating-point arithmetic. Production financial calculations require an explicit decimal/minor-unit and rounding policy.
- **Intake is not authorization:** AI-extracted values need validation, especially missing amounts, missing dates, holiday scheduling and unsupported request types. Logging a request does not release a hold, approve a payment or update a supplier.
- **Approval coordination:** restrict reviewer access, retain verification evidence and comments, prevent duplicate email processing, and use one auditable approval mechanism before adapting the workflow and app for real work.
- **Answer-key isolation:** keep `presenter/` out of agent knowledge and evaluation grounding. Public availability is for the human facilitator, not an instruction to upload it.
