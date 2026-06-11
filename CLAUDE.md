# Dhrupesh's Fuel Log — NYC Marathon 2026

Personal nutrition tracker Flask app for marathon training. Tracks calories, protein, weight — synced to Google Sheets.

**Goal:** NYC Marathon Sub 5:00 — November 2, 2026
**Current PR:** Half Marathon 2:11:02 (Brooklyn Half, May 2026)
**Weight goal:** 183 lbs → 170-175 lbs

---

## Project Structure

```
app.py            # Flask web API — all routes live here
nutrition_db.py   # Food database, estimation logic, MEAL: string parser
google_sheets.py  # Google Sheets read/write integration
requirements.txt
.env.example      # Copy to .env and fill in credentials
credentials.json  # Google service account key — never commit, in .gitignore
```

---

## Running the App

```bash
pip install -r requirements.txt
cp .env.example .env   # fill in GOOGLE_SHEET_ID, etc.
python app.py          # starts on http://localhost:5000
```

---

## Daily Nutrition Goals

| Day Type | Calories | Protein |
|----------|----------|---------|
| Rest Day | 2,300 kcal | 158g |
| Run Day  | 2,700 kcal | 158g |

---

## Key Concepts

### In-memory store (`app.py`)
`_store["logs"]` is a dict keyed by date string (`"2026-05-26"`), each holding `{ dayType, entries[] }`.
`_store["weights"]` is a list of `{ date, weight }` objects.
This resets on server restart — production should use SQLite or Google Sheets as persistence.

### MEAL: import string format
Claude chat photo workflow outputs a string like:
```
MEAL:Grilled Chicken|280|53,Brown Rice|215|5,Broccoli|55|4
```
Format: `MEAL:Name|calories|protein,Name2|calories2|protein2`
Parsed by `parse_meal_string()` in `nutrition_db.py`.
POST to `/api/import` with `{ mealString, meal }` to log it.

### Food estimation (`nutrition_db.py`)
`estimate_nutrition(query)` fuzzy-matches keywords from `NUTRITION_DB`.
Handles multipliers: "half", "2x", oz adjustments for meats (base 6oz), g adjustments for paneer (base 100g).

### Google Sheet
Sheet ID: `1QP2Gr0cdDREBUUxllXZWMJ-bXZEZhUUwwUMHO4Iy8_0`
Requires `credentials.json` (Google service account). See README for setup steps.

---

## API Reference

| Method | Route | Purpose |
|--------|-------|---------|
| GET | `/api/today` | Today's entries, totals, remaining goals |
| POST | `/api/entries` | Add food entries |
| POST | `/api/import` | Import from MEAL: string |
| POST | `/api/estimate` | Estimate nutrition for a food query |
| GET | `/api/history` | All logged days |
| GET | `/api/weekly` | 7-day averages |
| GET | `/api/weight` | Weight log |
| POST | `/api/weight` | Log a weight entry |
| POST | `/api/daytype` | Set rest vs run day |
| GET | `/api/common-foods` | Quick-add food list |
| GET | `/health` | Health check |

---

## Photo Meal Scanning Workflow

1. Take a photo of your meal
2. Upload in Claude chat (claude.ai)
3. Ask: "Give me a MEAL: string for this"
4. Claude replies: `MEAL:Item1|cal|prot,Item2|cal|prot,...`
5. POST to `/api/import` or paste into tracker UI

---

## Extending the Project

Planned / wishlist features (from README):
- SQLite/PostgreSQL to replace in-memory store
- React/Next.js frontend
- Garmin Connect integration for auto run-day detection
- Weekly email summary
- Barcode scanner
- MyFitnessPal API integration
