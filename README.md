# FinTrack — Personal Finance Tracker

## Project description
FinTrack is a command-line personal finance application written in Python. It reads transaction records from a plain-text file, stores them as `Transaction` objects, summarizes category totals, tracks budgets, builds a 12-month matrix, finds likely purchase/refund pairs, searches by date, and exports or saves information.

The transaction file is parsed manually with `strip()` and `split(",")`. The `csv` module is not used.

## Project organization
- `fintrack.py` — **complete final application; run this file for the final demo/submission.**
- `transactions.txt` — supplied starting data.
- `milestones/Milestone_1/` — first checkpoint: classes, parsing, menu, add/view.
- `milestones/Milestone_2/` — second checkpoint: category summary, monthly matrix, budgets, recursive date search.
- `milestones/Milestone_3/` — final checkpoint: all features, including refund matching, report export, and session save/load.
- `MILESTONE_OVERVIEW.md` — summary of the three stages.
- `JOURNAL.md` — dated development journal.
- `demo/DEMO_STEPS.md` — suggested steps for recording your own terminal/VS Code screenshots.

## Setup and run the final version
1. Install Python 3.
2. Keep `fintrack.py` and `transactions.txt` in the same folder.
3. Open the folder in VS Code.
4. Open **Terminal → New Terminal**.
5. Run `python fintrack.py` (or `py fintrack.py` on Windows).
6. Choose option 1 and press Enter at the filename prompt to load `transactions.txt`.

No third-party packages are required.

## Final menu command list
1. **Load transactions from file** — reads `MM/DD/YYYY,description,category,amount`; records are appended.
2. **View all transactions** — displays loaded transactions.
3. **Add a new transaction** — validates the date and repeatedly asks for an amount until a number is entered.
4. **Category summary** — totals signed amounts by category and flags net spending above the set budget.
5. **Monthly spending matrix** — categories are rows and January–December are columns.
6. **Set a budget limit** — adds or updates a monthly category limit.
7. **Find refund/purchase matches** — sorts a copy by amount and uses two pointers to find opposite amounts within one cent.
8. **Search by date** — sorts a copy chronologically and uses recursive binary search; displays all matches on the date.
9. **Export report** — writes category totals and the monthly matrix to a text file.
10. **Save session** — saves transactions and budgets.
11. **Load session** — restores transactions and budgets from a save file.
12. **Quit** — exits.

## Data and save formats
Starting data: `MM/DD/YYYY,description,category,amount`. Expenses are negative; income and refunds are positive. Because parsing is intentionally manual, descriptions and categories should not contain commas.

Session save format:
- Transaction: `T|date|description|category|amount`
- Budget: `B|category|monthly_limit`

Do not use `|` inside descriptions or categories. Loading a session replaces the current in-memory state.

## Implementation notes
- `category_totals()` returns signed net totals.
- The budget flag compares negative net spending, converted to a positive value, with the category limit.
- Each monthly matrix row has 12 values.
- Refund matching uses a two-pointer scan over a sorted copy, not a nested all-pairs loop.
- Date search uses recursive binary search on `(year, month, day)` tuples so sorting is chronological.

## Known limitations
- This is a local, single-user text-file application; it has no bank integration, database, or encryption.
- The simple input/save formats do not support delimiter characters inside fields.
- A refund match is a likely equal-and-opposite pair, not proof of a real-world relationship.
- The monthly matrix shows signed transaction totals, not a forecast or account balance.
- Loading the starting data file more than once appends duplicate records.

## Demo evidence
Follow `demo/DEMO_STEPS.md` to run each feature and capture readable screenshots from VS Code. Do not describe generated text or sample output as screenshots taken from VS Code; capture your own screenshots of the program running in your editor/terminal.

## Developer journal
See `JOURNAL.md`. The current file contains one truthful entry dated December 14, 2026. The assignment requires at least six dated entries spread across 2–3 weeks, so the current journal does not meet that timeline requirement.