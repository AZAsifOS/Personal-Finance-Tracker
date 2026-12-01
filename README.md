# Personal Finance Tracker — Phase 3

A free, offline-first personal expense and income tracker.

## Included in Phase 1, Phase 2 + Phase 3
- Dashboard with income, expense, balance and savings cards
- Add, edit and delete income/expense transactions
- Built-in and custom categories
- Monthly summary and category breakdown
- Search and category/type filters
- Monthly category budgets with 80% warning and over-budget status
- Calendar view with daily income/expense details
- Current-vs-previous-month income and expense comparison
- Smart Insights based on monthly income, expenses, savings rate and category patterns
- Savings goals with target amounts, progress tracking and optional target dates
- Six-month income-vs-expense trend chart
- Versioned full backup including transactions, categories, budgets and savings goals
- Backup structure validation before restore; Phase 2 backup format remains supported
- Local data stored in the browser with IndexedDB
- JSON backup/restore and CSV export
- Responsive PWA interface and offline app shell

## Run on Windows
1. Install Python 3.10+.
2. Extract this ZIP.
3. Double-click `run_windows.bat`.
4. Open `http://127.0.0.1:5000`.

Or run manually:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Important data note
This build stores transactions in the browser's IndexedDB on the device/browser where they were entered. Clearing browser data can remove local records, so use **Settings → Export Backup** regularly.
Cross-device cloud sync is not included. This is a free, offline-first personal app.
