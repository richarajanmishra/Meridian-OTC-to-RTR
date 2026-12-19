# Meridian Industries Ltd — OTC-to-RTR Finance Operations Lifecycle

## Company Overview
**Meridian Industries Ltd** is a fictional UK-based mid-market manufacturer (£85.2M revenue, 420 employees, HQ Bristol) used to simulate a complete finance operations lifecycle from **Order-to-Cash (OTC)** through **Procure-to-Pay (PTP)** to **Record-to-Report (RTR)**.

## Project Scope
This project models real-world finance operations challenges including:
- **OTC**: Invoicing, cash application, unapplied cash, aging analysis, DSO tracking, collections
- **PTP**: Purchase orders, 3-way matching, duplicate payment detection, DPO, early payment discounts
- **RTR**: Journal entries, trial balance, intercompany reconciliation, month-end close, financial statements, variance analysis

## Datasets (Day 1)

| File | Records | Description |
|------|---------|-------------|
| `chart_of_accounts.csv` | 55 | Full COA (1000–9300) |
| `customers.csv` | 28 | 15 UK, 10 EU, 3 RoW |
| `suppliers.csv` | 25 | 25 supplier categories |
| `opening_balances.csv` | 27 | Balanced at £17,372,700 |
| `sales_orders.csv` | 74 | £6.7M total net value |
| `invoices_ar.csv` | 40 | £2.08M outstanding |
| `payments_received.csv` | 21 | 14.3% unapplied cash |
| `purchase_orders.csv` | 68 | £9.8M total value |
| `goods_receipts.csv` | 56 | 5 quantity variances (8.9%) |
| `invoices_ap.csv` | 47 | 2 deliberate duplicate invoices |
| `payments_made.csv` | 23 | 4 early payment discounts captured |
| `journal_entries.csv` | 15 | £553,708 month-end accruals |

## Progress

- [x] **Day 1** — Company setup, COA, master data, full dataset generation, SQLite database
- [ ] **Day 2** — OTC: Order intake and invoicing analysis
- [ ] **Day 3** — OTC: Cash application and unapplied cash
- [ ] **Day 4** — OTC: AR aging, DSO, collections
- [ ] **Day 5** — PTP: Purchase orders and 3-way matching
- [ ] **Day 6** — PTP: Duplicate detection and payment controls
- [ ] **Day 7** — PTP: DPO, early payment discounts, AP aging
- [ ] **Day 8** — RTR: Journal entries and trial balance
- [ ] **Day 9** — RTR: Reconciliations
- [ ] **Day 10** — RTR: Month-end close
- [ ] **Day 11** — Financial statements
- [ ] **Day 12** — Variance analysis and management reporting
- [ ] **Day 13** — Executive dashboard (Power BI / Python)
- [ ] **Day 14** — Final documentation and presentation

## Technical Stack
- **Python** (pandas, numpy, sqlite3)
- **SQLite** — ERP-style database
- **Git/GitHub** — Version control

## Repository Structure
```
Meridian-OTC-to-RTR/
├── 01_data/            # All CSV datasets
├── 02_scripts/         # Python generation and analysis scripts
├── 03_workbook/        # SQLite database
└── README.md
```

## About
Built by **Richa Rajan Mishra** | MSc Finance & Investment, University of Bristol
[LinkedIn](https://www.linkedin.com/in/richarajanmishra/)
