# 🍽️ Dhrupesh's Fuel Log — NYC Marathon 2026

Personal nutrition tracker built for marathon training. Track calories, protein, and weight — all synced to Google Sheets for cross-device access.

**Goal: NYC Marathon Sub 5:00 — November 2, 2026** 🏃🕺

---

## Features

- 📝 **Log meals** with AI-powered calorie & protein estimation
- 📸 **Photo meal scanning** — upload a photo to Claude chat, get a MEAL: string, paste to import all items at once
- ☁️ **Google Sheets sync** — one golden document accessible from iPhone, laptop, MacBook
- 📊 **Daily & weekly summaries** — track progress toward 2,300 cal / 158g protein goals
- ⚖️ **Weight tracking** — monitor progress toward 170-175 lbs goal
- 🏃 **Run vs Rest day** — different calorie goals for run days (2,700) vs rest days (2,300)

---

## Project Structure

```
nutrition-tracker/
├── app.py              # Flask web API
├── nutrition_db.py     # Food database + estimation logic
├── google_sheets.py    # Google Sheets read/write integration
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
├── .gitignore
└── README.md
```

---

## Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/dhrupesh007/nutrition-tracker.git
cd nutrition-tracker
pip install -r requirements.txt
```

### 2. Set Up Environment
```bash
cp .env.example .env
# Edit .env with your values
```

### 3. Run the App
```bash
python app.py
```

Visit `http://localhost:5000` to see API status.

---

## API Endpoints

### Get Today's Summary
```bash
GET /api/today
```
Returns today's entries, totals, and remaining goals.

### Add Food Entries
```bash
POST /api/entries
{
  "meal": "Breakfast",
  "dayType": "rest",
  "items": [
    {"name": "Chicken Breast", "calories": 280, "protein": 53}
  ]
}
```

### Import from MEAL: String
```bash
POST /api/import
{
  "meal": "Breakfast",
  "mealString": "MEAL:Egg Whites|60|13,Spinach|20|2,OJ|165|2"
}
```

### Estimate Nutrition
```bash
POST /api/estimate
{
  "query": "chicken breast 6oz"
}
```

### Get History
```bash
GET /api/history
```

### Get Weekly Summary
```bash
GET /api/weekly
```

### Log Weight
```bash
POST /api/weight
{
  "weight": 182.5
}
```

---

## Photo Meal Scanning Workflow

Since direct photo scanning requires the Anthropic API, the workflow is:

1. 📸 Take a photo of your meal
2. Upload it in **Claude chat** (claude.ai)
3. Claude identifies every food item and replies with a MEAL: string:
   ```
   MEAL:Grilled Chicken|280|53,Brown Rice|215|5,Broccoli|55|4
   ```
4. Use the import endpoint or paste into the tracker UI

---

## Google Sheets Setup

The tracker syncs to this Google Sheet:
👉 [Dhrupesh Fuel Log — NYC Marathon 2026](https://docs.google.com/spreadsheets/d/1QP2Gr0cdDREBUUxllXZWMJ-bXZEZhUUwwUMHO4Iy8_0/edit)

### To enable Google Sheets write access:
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project
3. Enable Google Sheets API and Google Drive API
4. Create a Service Account
5. Download credentials JSON → save as `credentials.json` (never commit this!)
6. Share your Google Sheet with the service account email

---

## Daily Goals

| Day Type | Calories | Protein |
|----------|----------|---------|
| Rest Day | 2,300 kcal | 158g |
| Run Day  | 2,700 kcal | 158g |

**Weight Goal:** 183 lbs → 170-175 lbs

---

## Expanding This Project

Ideas for future enhancements:
- [ ] Add a proper database (SQLite or PostgreSQL) to replace in-memory store
- [ ] Build a React/Next.js frontend
- [ ] Add Garmin Connect integration for automatic run day detection
- [ ] Weekly email summary report
- [ ] Barcode scanner for packaged foods
- [ ] Meal planning and suggestions based on remaining macros
- [ ] Integration with MyFitnessPal API

---

## Training Context

- **Current PR:** Half Marathon 2:11:02 (Brooklyn Half, May 2026)
- **NYC Marathon Goal:** Sub 5:00 (11:27/mile)
- **Training Start:** June 2026
- **Race Day:** November 2, 2026

*Fuel smart, run fast, dance at the finish line!* 🕺

---

## License

MIT
