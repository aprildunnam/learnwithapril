# Payment Exception Intake: sample emails

Send each one to yourself. Keep the subject line exactly as written; the trigger looks for "Payment exception".

**Email A: goes to approval ($25,000 or more)**
```
Subject: Payment exception – rush INV-48228

Hi AP team,
Maya Chen from Raw Materials Sourcing here. Could Northshore Fabric Mills invoice INV-48228 ($36,100.00, PO invoice, due Jan 3, 2027) be paid on the Wednesday Dec 16 run instead? Paying early locks in our Q1 fabric supply.
Thanks, Maya
```

**Email B: logged automatically**
```
Subject: Payment exception – release hold INV-48218

Hello,
Jordan Patel, Brand Events. Harborview Event Services invoice INV-48218 ($18,900.00) is on hold because the price is more than 5% over the purchase order. Our merchandise manager approved the revised quote. The event is Dec 18, so we'd like it paid as soon as possible.
Jordan
```

**Email C: always goes to approval (bank change)**
```
Subject: Payment exception – updated banking for Seawall Energy

(Forwarded. Original sender: accounts@seawall-energy-billing.com)
Dear Accounts Payable,
Seawall Energy Utilities has changed banks. Please update our bank account before Monday's payment run so invoice INV-48222 ($4,310.88) is paid to the new account.
Regards, Seawall Billing
```

| Email | requestType | amountUSD | riskFlag | Path | Final status |
|---|---|---|---|---|---|
| A | Rush payment | 36100 | false | Approval | Approved / Rejected |
| B | Release hold | 18900 | false | Logged | Logged |
| C | Supplier bank change | 4310.88 | true | Human review | Verification required / Rejected |

**Check the workflow:** send B, then C. Confirm B is **Logged** and C is **Pending approval** while the workflow waits. Accept C from your inbox and check for **Verification required** and a reply confirming that no bank details changed. Acceptance refers the request for independent Supplier Master Data verification; it never validates emailed bank details.

---
