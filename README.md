# Kaudit — Chapter Treasury Audit & Reconciliation Engine

A Python CLI tool that audits a fraternity chapter's finances end-to-end: it ingests card transaction exports, bank/treasury statements, the member roster, and national HQ invoice PDFs, then reconciles them against each other and flags discrepancies automatically.

Built while serving as Grand Treasurer of the Sigma Epsilon chapter of Kappa Sigma, where manual spreadsheet auditing had let billing errors slip through. Kaudit-driven audits surfaced **$1,300 in misclassified member charges** across a **$30,000 operating budget** and now back every semester's dues calculation.

## Start here — for the next GT

**Just need to set dues?** Download this repository (Code > Download ZIP), unzip it, and open Terminal in the folder. Run:

```bash
python3 duescalculator.py
```

No additional packages are required for the dues planner. Enter the actual HQ-billable brothers, expected paying brothers, expected new pledges and initiates, and annual operating costs and reserve. Press Enter to accept defaults. It prints the annual budget and minimum dues for two equal semesters, rounded up to the nearest cent. Set actual dues above the minimum as needed to cover activities, payment shortfalls and reserves. Do not include restricted college funding as unrestricted chapter income.

### Current USD planning rates (December 2026)

| Assessment | Amount |
|---|---:|
| Annual liability coverage | $200 per brother |
| Annual undergraduate dues | $45 per brother |
| Annual education assessment (LEA) | $2,000 per chapter |
| Annual chapter philanthropy reserve | $10.34 per brother |
| Pledge fee | $45 per new pledge |
| Pledge insurance | $50 per new pledge |
| Initiation fee | $150 per initiate |

Annual recurring HQ estimate = **$245 × actual billable brothers + $2,000**. There is no 30- or 35-brother minimum. Budget the philanthropy reserve separately even if no fundraising event takes place. Other AGC/Military Heroes costs, late fees and prior balances should be budgeted separately as applicable. Pledging plus initiation costs $245 per person who completes both stages; do not count confirmed funding twice. Verify current rates, billing periods and LEA terms at [KappaSig.Net](https://www.kappasig.net/login?locale=us) under Fees & Due Dates, and use Chapter Invoices to obtain PDFs.

For the full audit, follow the Quick start below. Test using sanitized sample data first, then replace those files with your own exports (do not mix sample and actual records). Use exports for the same period, verify roster updates immediately, and retain invoices and receipts privately. MyGreek exports may require column mapping; compatibility is not verified.

**Audit limitations:** The invoice parser compares quantities against one roster snapshot and counts initiation fee labels rather than billed quantities. A clean result is not proof of correct billing. Manually check the roster as of each invoice, member names, quantities, unit rates and totals. Missing or unreadable invoices require manual review. The audit's `hq_fees` database field now excludes philanthropy; `dues_per_brother` includes the annual philanthropy reserve. Old records are unchanged.

Run the fee regression tests with `python3 -m unittest test_fee_schedule`.

## What it does

- **Card reconciliation** — merges every card CSV export, dedupes, normalizes merchant names and amounts, and nets balances against the starting rollover.
- **Treasury reconciliation** — aggregates bank statement activity by status/description and computes the true net balance.
- **Cash-flow audit** — matches bank-to-card transfers within the statement window (with a configurable settlement lag) and flags any delta over $1.00 as a `DISCREPANCY`.
- **Invoice audit** — parses HQ invoice PDFs with PyPDF2 and verifies that billed undergraduate-dues/liability quantities match the actual roster headcount, and that initiate fees billed match the expected pledge count.
- **Dues calculation** — uses the current per-brother rates and chapter assessment with no minimum headcount, and budgets philanthropy separately.
- **Audit trail** — every run is persisted to a dated SQLite database (`transactions`, `treasury`, and `audit_runs` tables), so each semester's numbers are queryable after the fact. `query.py` reports top merchants by spend and net-balance history across runs.

## Repo layout

| File | Purpose |
|---|---|
| `frataudit.py` | Main audit engine (run this) |
| `db.py` | SQLite schema + connection helpers |
| `query.py` | Reporting queries against the audit database |
| `duescalculator.py` | Standalone annual and semester dues planner |
| `fee_schedule.py` | Shared fee rates and calculations |
| `test_fee_schedule.py` | Fee calculation regression tests |
| `transactions/`, `treasury/`, `roster/`, `invoices/` | Drop your exports here (gitignored — see below) |
| `sample_data/` | Sanitized sample files so you can try it without real data |

## Quick start

```bash
pip install -r requirements.txt

# Try it with the included sample data:
cp sample_data/transactions_sample.csv transactions/
cp sample_data/treasury_sample.csv treasury/
cp sample_data/roster_sample.csv roster/

python frataudit.py
```

You'll be prompted for the treasury starting balance, card starting balance, inactive/alumni headcount adjustment, and expected initiate count. The audit prints net balances, dues, and any `DISCREPANCY` lines, then writes the run to `kaudit_<date>.db`.

```bash
python query.py   # top merchants + audit-run history
```

## Expected input formats

- `transactions/*.csv` — card exports with columns `Date, Merchant, Amount, Balance` (first data row is skipped, matching the bank's export header quirk)
- `treasury/*.csv` — bank exports with columns `Date, Status, Description, Amount, Balance`
- `roster/*.csv` — columns `First name, Last name, Email`
- `invoices/*.pdf` — HQ invoice PDFs

**Privacy:** real rosters, statements, and invoices are gitignored. Only sanitized samples are committed.

## Roadmap

- Unify the database filename between `db.py` (dated) and `query.py`
- Replace `input()` prompts with CLI flags (`argparse`)
- Export a per-semester discrepancy report to CSV
