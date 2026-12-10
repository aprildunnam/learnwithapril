---
name: exception-request
description: Drafts a complete payment exception request (rush payment, release a hold, or supplier bank change) in the AP team's standard format, checks that nothing required is missing, and adds a recommendation from the AP Payment Run Playbook. Use when someone asks to write up, prepare or draft an exception request. It only drafts; it never logs, sends or approves anything.
---

# Exception request

Use this skill when someone wants to **write up** a payment exception (rush payment, release a hold, or supplier bank change).

## Steps
1. Work out the request type: Rush payment, Release hold, Supplier bank change or Other.
2. Check `references/required-fields.md` for what that type needs. If anything is missing, ask for it in one short list. Don't guess an invoice number, amount or date.
3. Look up the invoice in the Unpaid Invoice Report and the playbook. Find its normal pay run and any rule that applies (on hold, $25,000 or more needs AP Manager approval).
4. Fill in `assets/request-template.md` and show the draft.
5. End with: "Want me to log this in the Payment Exceptions list?" Only log it if the user says yes, using the SharePoint plugin.

## Safety
- Draft only. Never send, approve or pay.
- For a supplier bank change: always set Risk Flag = Yes, and say the change must be verified by calling the supplier back on the phone number already on file, never a number from the request.
- Amounts in US dollars with two decimals.
