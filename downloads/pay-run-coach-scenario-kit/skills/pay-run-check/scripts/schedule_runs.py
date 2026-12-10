#!/usr/bin/env python3
"""
pay-run-check / schedule_runs.py
TRAINING SAMPLE - fictional data for a Copilot Studio demo. Not real company data.

Schedules open AP invoices onto the Monday/Wednesday manual payment runs using
the AP Manual Payment Run Playbook rules, then writes:
  - a Markdown summary to stdout (for the chat answer)
  - an Excel workbook with the schedule (Pay Run Schedule.xlsx by default)

Usage:
  python schedule_runs.py --invoices "<Unpaid Invoice Report.xlsx>" \
      [--suppliers "<Supplier Master.xlsx>"] [--today YYYY-MM-DD] \
      [--run 2026-12-14] [--out "Pay Run Schedule.xlsx"] [--json]

Rule order (playbook): 5 -> 4 -> 3 -> 2 -> 1, then 6 (credit memos), 7 (approval), 8 (paperwork).
"""
import argparse, csv, json, os, sys
from collections import OrderedDict
from datetime import date, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CAL = os.path.join(HERE, "..", "references", "run-calendar.csv")
APPROVAL_LIMIT = 25000.00

def load_calendar(path=CAL):
    runs, skipped = [], {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d = date.fromisoformat(r["date"])
            if r["status"].strip().lower() == "run":
                runs.append(d)
            else:
                skipped[d] = r.get("note", "")
    return sorted(runs), skipped

def to_date(v):
    if v is None or v == "":
        return None
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    s = str(v).strip()[:10]
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y", "%b %d %Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    raise ValueError(f"Unrecognised date: {v!r}")

def scenario_date():
    """Training scenario: use references/as-of.txt (the sample data's report date) if present, else today."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "as-of.txt")
    if os.path.exists(p):
        txt = open(p).read().strip()
        if txt:
            return date.fromisoformat(txt[:10])
    return date.today()


def norm(h):
    return "".join(ch for ch in str(h or "").lower() if ch.isalnum())

def read_table(path, wanted):
    """Read the first sheet whose header row contains the wanted columns (xlsx or csv)."""
    rows = []
    if path.lower().endswith((".csv", ".tsv")):
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.reader(f, delimiter="\t" if path.lower().endswith(".tsv") else ","))
        sheets = [rows]
    else:
        import openpyxl
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        sheets = [[list(r) for r in ws.iter_rows(values_only=True)] for ws in wb.worksheets]
    for rows in sheets:
        for i, r in enumerate(rows[:10]):
            heads = [norm(c) for c in r]
            if all(norm(w) in heads for w in wanted):
                idx = {h: j for j, h in enumerate(heads) if h}
                out = []
                for rr in rows[i + 1:]:
                    if rr is None or all(c in (None, "") for c in rr):
                        continue
                    out.append({h: (rr[j] if j < len(rr) else None) for h, j in idx.items()})
                return out
    raise SystemExit(f"Could not find a sheet with columns {wanted} in {os.path.basename(path)}")

def fmt_run(d):
    return d.strftime("%a %b ") + str(d.day) + d.strftime(", %Y") if d else "Not scheduled"

def money(x):
    return f"${x:,.2f}" if x >= 0 else f"-${-x:,.2f}"

def schedule(invoices, suppliers, today, runs):
    upcoming = [r for r in runs if r > today]
    if not upcoming:
        raise SystemExit(f"No pay runs after {today} in references/run-calendar.csv (it ends {max(runs)}). Ask AP to add the next run dates.")
    next_run = upcoming[0]
    out = []
    for inv in invoices:
        sid = str(inv.get("supplierid") or "").strip()
        sup = suppliers.get(sid, {})
        source = (inv.get("potype") or inv.get("sourcesystem") or sup.get("potype") or sup.get("sourcesystem") or "").strip()
        asap = str(sup.get("asaptaxsupplier") or "").strip().lower() in ("yes", "y", "true")
        due = to_date(inv.get("duedate"))
        amt = float(inv.get("amountusd") or inv.get("amount") or 0)
        doc = str(inv.get("documenttype") or ("Credit memo" if amt < 0 else "Invoice")).strip()
        hold = str(inv.get("onhold") or "").strip().lower() in ("yes", "y", "true")
        rec = OrderedDict(
            invoice=str(inv.get("invoicenumber")), supplier_id=sid,
            supplier=inv.get("suppliername") or sup.get("suppliername") or sid,
            source=source, doc_type=doc, amount=round(amt, 2),
            due=due.isoformat() if due else "", run=None, rule="", reason="", flags=[])
        if doc.lower().startswith("credit"):
            out.append(rec); continue          # placed after invoices (Rule 6)
        if hold:
            rec.update(rule="Rule 5", reason=f"On hold ({inv.get('holdreason') or 'no reason given'}) - pulled, follow up")
        elif asap:
            rec.update(run=next_run, rule="Rule 4", reason="ASAP tax/government supplier - next run")
        elif due is None:
            rec.update(rule="Missing data", reason="No due date - ask the requester")
        elif due < next_run:
            rec.update(run=next_run, rule="Rule 3", reason="Overdue or due before the next run - next run")
            rec["flags"].append("Overdue")
        elif source.lower() != "po":
            rec.update(run=next_run, rule="Rule 2", reason="Non-PO (no purchase order) - next run")
        else:
            eligible = [r for r in runs if next_run <= r <= due]
            rec.update(run=eligible[-1], rule="Rule 1", reason=f"PO invoice - last run on or before due date {due:%b %d}")
        out.append(rec)
    # Rule 6: credit memos ride with an open, un-held invoice from the same supplier
    for rec in out:
        if not rec["doc_type"].lower().startswith("credit"):
            continue
        match = next((o for o in out if o["supplier_id"] == rec["supplier_id"]
                      and not o["doc_type"].lower().startswith("credit") and o["run"]), None)
        if match:
            rec.update(run=match["run"], rule="Rule 6", reason=f"Credit memo - apply against {match['invoice']}")
        else:
            rec.update(rule="Rule 6", reason="Credit memo - no open, un-held invoice: Unmatched credit")
    for rec in out:
        if rec["run"] and rec["amount"] >= APPROVAL_LIMIT:
            rec["flags"].append("AP Manager approval (Rule 7)")
        if rec["run"] and rec["source"].lower() != "po":
            rec["flags"].append("Partner paperwork (Rule 8)")
    return next_run, out

def summarise(next_run, recs, only_run=None):
    runs = sorted({r["run"] for r in recs if r["run"]})
    if only_run:
        runs = [r for r in runs if r == only_run]
    lines = [f"**Pay run schedule** (next run: {fmt_run(next_run)}) - training sample data", ""]
    grand = 0.0
    for r in runs:
        items = [x for x in recs if x["run"] == r]
        tot = sum(x["amount"] for x in items); grand += tot
        lines += [f"### {fmt_run(r)} - {len(items)} items - {money(tot)}", "",
                  "| Invoice | Supplier | Amount (USD) | Rule | Flags |", "|---|---|---:|---|---|"]
        for x in items:
            lines.append(f"| {x['invoice']} | {x['supplier']} | {money(x['amount'])} | {x['rule']} | {'; '.join(x['flags']) or '-'} |")
        lines.append("")
    if not only_run:
        pulled = [x for x in recs if not x["run"]]
        if pulled:
            lines += [f"### Not scheduled - {len(pulled)} items - {money(sum(x['amount'] for x in pulled))}", "",
                      "| Invoice | Supplier | Amount (USD) | Why |", "|---|---|---:|---|"]
            for x in pulled:
                lines.append(f"| {x['invoice']} | {x['supplier']} | {money(x['amount'])} | {x['reason']} ({x['rule']}) |")
            lines.append("")
    appr = [x for x in recs if x["run"] in runs and any("Rule 7" in f for f in x["flags"])]
    if appr:
        lines.append("**Needs AP Manager approval before release:** " +
                     ", ".join(f"{x['invoice']} ({money(x['amount'])}, {fmt_run(x['run'])})" for x in appr))
    lines.append("")
    lines.append("_Advice only: a person reviews, approves and releases every payment._")
    return "\n".join(lines)

def write_xlsx(path, next_run, recs):
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Schedule"
    head = ["Run", "Invoice", "Supplier", "PO Type", "Type", "Amount USD", "Due", "Rule", "Reason", "Flags"]
    ws.append(head)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1A1A1A")
    order = sorted(recs, key=lambda x: (x["run"] or date.max, x["invoice"]))
    for x in order:
        ws.append([fmt_run(x["run"]), x["invoice"], x["supplier"], x["source"], x["doc_type"], x["amount"],
                   x["due"], x["rule"], x["reason"], "; ".join(x["flags"])])
    for row in ws.iter_rows(min_row=2, min_col=6, max_col=6):
        for c in row: c.number_format = '#,##0.00;-#,##0.00'
    for col, w in zip("ABCDEFGHIJ", [18, 12, 34, 11, 12, 14, 12, 9, 58, 46]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"
    t = wb.create_sheet("Run totals"); t.append(["Run", "Items", "Total USD"])
    for c in t[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="D22030")
    for r in sorted({x["run"] for x in recs if x["run"]}):
        items = [x for x in recs if x["run"] == r]
        t.append([fmt_run(r), len(items), round(sum(x["amount"] for x in items), 2)])
    pulled = [x for x in recs if not x["run"]]
    t.append(["Not scheduled", len(pulled), round(sum(x["amount"] for x in pulled), 2)])
    for row in t.iter_rows(min_row=2, min_col=3, max_col=3):
        for c in row: c.number_format = '#,##0.00;-#,##0.00'
    t.column_dimensions["A"].width = 20; t.column_dimensions["C"].width = 16
    a = wb.create_sheet("About")
    a["A1"] = "TRAINING SAMPLE - fictional data for a Copilot Studio demo. Not real company data."
    a["A2"] = "Generated by the pay-run-check skill. Advice only: people approve and release payments."
    wb.save(path)

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--invoices", required=True)
    p.add_argument("--suppliers")
    p.add_argument("--today", default=None, help="Defaults to references/as-of.txt, else today's date")
    p.add_argument("--run", help="Only show this run date (YYYY-MM-DD)")
    p.add_argument("--out", default="Pay Run Schedule.xlsx")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    runs, _ = load_calendar()
    inv = read_table(a.invoices, ["Invoice Number", "Supplier ID", "Due Date", "Amount USD"])
    # skip total / blank rows: a real line has both an invoice number and a supplier ID
    inv = [r for r in inv if str(r.get("invoicenumber") or "").strip() and str(r.get("supplierid") or "").strip()]
    sup = {}
    if a.suppliers:
        for s in read_table(a.suppliers, ["Supplier ID", "ASAP Tax Supplier"]):
            sup[str(s.get("supplierid")).strip()] = s
    next_run, recs = schedule(inv, sup, (date.fromisoformat(a.today) if a.today else scenario_date()), runs)
    only = date.fromisoformat(a.run) if a.run else None
    if a.out:
        write_xlsx(a.out, next_run, recs)
    if a.json:
        print(json.dumps([{**r, "run": fmt_run(r["run"])} for r in recs], indent=1, default=str))
    else:
        print(summarise(next_run, recs, only))
        if a.out:
            print(f"\nExcel schedule saved: {a.out}")

if __name__ == "__main__":
    main()
