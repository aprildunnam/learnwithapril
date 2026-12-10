# Supplier Bank Change Verification Procedure (Training Sample)
Owner: Supplier Master Data team · Version 1.0 · Effective Dec 1, 2026
TRAINING SAMPLE: fictional procedure, suppliers, people and phone numbers for a Copilot Studio demo. Not real company data or policy. All amounts in US dollars (USD).

## 1. Purpose
Payment fraud often starts with an email asking us to "update banking details before the next run". This procedure makes sure no supplier's bank or remittance details change without independent verification.

## 2. The golden rules
1. Never change, confirm or "test" banking details based on an email, phone call or document received from the requester.
2. Always verify by calling back the supplier using the phone number in the Verified supplier contacts table (section 6), never a number in the request.
3. AP does not edit supplier banking. Only the Supplier Master Data team updates the supplier record, after verification and a second approver.
4. Until a change is verified and approved, payments continue to the existing verified account. Don't hold or redirect payments because of the request.

## 3. Red flags (any one = treat as high risk)
- The sender's email domain doesn't match the verified domain on file (for example "seawall-energy-billing.com" instead of "seawallenergy.com").
- Urgency or pressure ("before Monday's run", "account closing today").
- A change requested by email only, with no letter on the supplier's letterhead.
- New account in a different country or in an individual's name.
- Request arrives just before a large payment is due.
- Contact details in the request differ from the contacts on file.

## 4. Steps
1. Don't reply with any banking information and don't click links or open unexpected attachments.
2. Log a "Supplier bank change" payment exception in the Payment Exceptions list with Risk Flag = Yes (AP or Pay Run Coach can do this).
3. Call the supplier back on the number in section 6. Ask them to confirm, in their own words, whether they requested a change and the last 4 digits of the new account.
4. Record the call: date, time, person spoken to, outcome.
5. A second person from the Supplier Master Data team reviews the evidence and approves or rejects.
6. If approved, the Supplier Master Data team updates the supplier record and emails the supplier's verified contact (not the requester) to confirm.
7. If the call-back says the supplier did not request a change: mark the exception Rejected, forward the email to the security team as suspected fraud, and tell the AP Manager.

## 5. Service levels
- Call-back within 1 business day of the request.
- Changes are never rushed to make a specific payment run.

## 6. Verified supplier contacts (fictional)
| Supplier ID | Supplier | Verified email domain | Call-back number | Contact |
|---|---|---|---|---|
| S-1001 | Northshore Fabric Mills | northshorefabric.com | (206) 555-0101 | Accounts Receivable |
| S-1002 | Bayside Freight Co. | baysidefreight.com | (206) 555-0112 | Billing |
| S-1003 | Coastline Packaging Inc. | coastlinepackaging.com | (206) 555-0123 | AR Desk |
| S-1006 | Lakeside Studio Rentals | lakesidestudios.com | (206) 555-0136 | Office Manager |
| S-1007 | Harborview Event Services | harborviewevents.com | (206) 555-0137 | Finance |
| S-1008 | Summit Store Fixtures Inc. | summitfixtures.com | (206) 555-0138 | Receivables |
| S-1009 | Pacific Ambassador Travel | pacificambassador.com | (206) 555-0139 | Corporate Billing |
| S-1010 | Gateway Legal LLP | gatewaylegal.com | (206) 555-0140 | Accounts |
| S-1011 | Seawall Energy Utilities | seawallenergy.com | (206) 555-0142 | Billing Desk |
| S-1012 | Cedar Thread Trims | cedarthread.com | (206) 555-0143 | AR |
| S-1014 | Bridgeview Data Services | bridgeviewdata.com | (206) 555-0144 | Billing |
| S-1015 | Granite Peak Signage | granitepeaksignage.com | (206) 555-0145 | Accounts |
Government and tax payments (S-1004, S-1005, S-1013) are paid to government accounts set up by Treasury; bank details never change by supplier request.

## 7. Example
Seawall Energy Utilities (S-1011) "requests" new banking from accounts@seawall-energy-billing.com for INV-48222 ($4,310.88), asking for it before the Mon Dec 14 run. Verdict: high risk (domain mismatch + urgency). Log the exception with Risk Flag Yes, call (206) 555-0142 (Billing Desk), and keep paying INV-48222 to the existing verified account on Dec 14 unless the Supplier Master Data team says otherwise.
