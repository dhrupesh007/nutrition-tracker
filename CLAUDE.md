# CLAUDE.md — Dhrupesh's Nutrition Tracker
> Read this file first. It contains full context about this project, the user, and all decisions made.

---

## 👤 About Dhrupesh

- **Name:** Dhrupesh Nayak
- **Location:** Edison, NJ, USA
- **Age Group:** M51 (Male, 51 years old)
- **Team:** New Jersey Maniacs
- **Email:** dhrupesh@gmail.com

---

## 🏃 Running Background & Goals

### Recent Race Results
- **Brooklyn Half Marathon (May 17, 2026):** 2:11:02 — NEW PR! 🏅
  - Previous PR: 2:16
  - Pace: 10:00/mile
  - Bib: 38467, Wave 4A
  - Place: 18,108 of 30,367 overall
  - Age group: 706 of 1,076 (50-54)
  - Age-graded time: 1:55:05 (50.74%)

### NYC Marathon Goal — November 2, 2026
- **Goal:** Sub 5:00 (11:27/mile)
- **Previous NYC times:** 5:37 and 5:19
- **Philosophy:** "Enjoy, don't die, and dance at the finish line!" 🕺
- **Training plan:** Garmin Connect adaptive plan starting June 2026

### Garmin Setup
- **Watch:** Garmin 255 Music
- **Features used:** PacePro, Body Battery, HRV, Auto Pause (OFF)
- **Body Battery baseline:** 85-92 (normal), was 79 day after Brooklyn Half
- **Strava:** Connected via Garmin Connect auto-sync

### Race Nutrition Protocol
- **Gels:** Morton Gel every 4-5 miles
- **Electrolytes:** LMNT powder at last 2 water stations
- **Water stops:** Every 2-3 miles, ~30-35 seconds each

---

## 🍽️ Nutrition Tracker — Project Overview

### Purpose
Track daily calories and protein to support NYC Marathon training and weight loss goal.

### Daily Goals
| Day Type | Calories | Protein |
|----------|----------|---------|
| Rest Day | 2,300 kcal | 158g |
| Run Day  | 2,700 kcal | 158g |

### Weight Goal
- **Current:** 183 lbs
- **Goal:** 170-175 lbs
- **Height:** 5'10.5"
- **BMI:** ~26 (slightly over normal, reasonable for active athlete)
- **Note:** Every 5 lbs lost saves ~10-15 seconds per mile in racing

---

## 🏗️ Architecture & Tech Stack

### Current Stack
- **Backend:** Python + Flask (`app.py`)
- **Food Database:** Local Python dict (`nutrition_db.py`)
- **Google Sheets:** `google_sheets.py` using gspread
- **Storage:** Google Sheets as the single source of truth
- **Frontend:** Currently none (API only)

### Google Sheets
- **Sheet ID:** `1QP2Gr0cdDREBUUxllXZWMJ-bXZEZhUUwwUMHO4Iy8_0`
- **Sheet URL:** https://docs.google.com/spreadsheets/d/1QP2Gr0cdDREBUUxllXZWMJ-bXZEZhUUwwUMHO4Iy8_0/edit
- **Columns:** Date, Meal, Food Item, Calories, Protein (g), Day Type, Notes
- **Purpose:** Cross-device sync — iPhone, Windows laptop, MacBook all see same data

### GitHub Repo
- **URL:** https://github.com/dhrupesh007/nutrition-tracker
- **Branch:** main

---

## 📱 Daily Workflow

### Meal Logging (Photo-based)
1. Dhrupesh takes a photo of his meal on iPhone
2. Uploads photo to **Claude chat** (claude.ai)
3. Claude analyzes and returns a `MEAL:` string:
   ```
   MEAL:Egg Whites|60|13,Spinach|20|2,OJ|165|2
   ```
4. Dhrupesh opens Google Sheets app on iPhone
5. Pastes rows directly into the sheet
6. Data visible on all devices instantly ✅

### MEAL: String Format
```
MEAL:FoodName|Calories|Protein,FoodName2|Calories2|Protein2
```
- Separator: `|` between fields
- Separator: `,` between items
- Always starts with `MEAL:`

### When Claude Analyzes a Meal Photo
Always respond with:
1. A table showing each food item, calories, and protein
2. Total calories and total protein
3. The `MEAL:` import string ready to copy
4. Any nutrition observations relevant to marathon training

---

## 🗂️ Project File Structure

```
nutrition-tracker/
├── app.py              # Flask REST API — main application
├── nutrition_db.py     # Food database + estimation logic
├── google_sheets.py    # Google Sheets read/write integration
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
├── .gitignore          # Ignores credentials.json, .env, etc.
├── CLAUDE.md           # This file — project context for Claude Code
└── README.md           # Full documentation
```

---

## 🔌 API Endpoints (app.py)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/today` | Today's entries + summary |
| POST | `/api/entries` | Add food entries |
| DELETE | `/api/entries/<id>` | Delete an entry |
| POST | `/api/import` | Import from MEAL: string |
| POST | `/api/estimate` | Estimate nutrition for a query |
| GET | `/api/history` | All logged days |
| GET | `/api/weekly` | 7-day averages |
| GET | `/api/weight` | Weight log |
| POST | `/api/weight` | Add weight entry |
| POST | `/api/daytype` | Set rest/run day |
| GET | `/api/common-foods` | Quick add food list |
| GET | `/health` | Health check |

---

## 🥗 Food Database (nutrition_db.py)

### Categories covered
- ☕ Drinks (coffee, tea, OJ, protein shakes)
- 🥚 Eggs & Dairy (egg whites, Greek yogurt, cottage cheese, chia pudding)
- 🍗 Proteins (chicken, salmon, tuna, turkey, beef, shrimp, tofu)
- 🍛 Indian Foods (dal, paneer, idli, dosa, roti, biryani, khichdi)
- 🍚 Grains (brown rice, oats, pasta, quinoa, sweet potato)
- 🍌 Fruits (banana, apple, grapes, mango, berries)
- 🥜 Nuts & Snacks (almonds, peanut butter, walnuts)
- 🥦 Vegetables (broccoli, spinach, salad, guacamole)
- 🏃 Race Nutrition (Morton Gel, LMNT Electrolyte)

### Key functions
- `estimate_nutrition(query)` — returns calories/protein for a text query
- `parse_meal_string(meal_str)` — parses MEAL: import string
- `DAILY_GOALS` — rest vs run day calorie/protein targets

---

## 💡 Planned Enhancements (prioritized)

### High Priority
- [ ] **SQLite database** — replace in-memory store in app.py for persistent data
- [ ] **Simple web frontend** — React or plain HTML that reads/writes Google Sheets directly
- [ ] **Google Sheets write API** — properly implement gspread write so data auto-syncs

### Medium Priority
- [ ] **Garmin Connect integration** — auto-detect run vs rest days from Garmin activity
- [ ] **Weekly email summary** — send weekly nutrition report to dhrupesh@gmail.com
- [ ] **Barcode scanner** — scan packaged food barcodes for instant nutrition lookup
- [ ] **Water intake tracking** — add daily water/hydration logging

### Future Ideas
- [ ] **Meal planning** — suggest meals based on remaining macros for the day
- [ ] **MyFitnessPal API** — sync with existing food database
- [ ] **Race day nutrition planner** — calculate gel/water timing based on race distance
- [ ] **Body weight trend chart** — visualize 183 → 170 lbs progress

---

## 🔑 Environment Variables

```env
FLASK_ENV=development
DEBUG=true
PORT=5000
GOOGLE_SHEET_ID=1QP2Gr0cdDREBUUxllXZWMJ-bXZEZhUUwwUMHO4Iy8_0
GOOGLE_CREDENTIALS_PATH=credentials.json
ANTHROPIC_API_KEY=your_key_here
```

⚠️ Never commit `credentials.json` or `.env` — they are in `.gitignore`

---

## 🧠 Key Decisions & Context

### Why Google Sheets?
- Dhrupesh uses iPhone, Windows laptop, and MacBook
- localStorage only works per device — not cross-device
- window.storage in Claude artifacts was unreliable
- Google Sheets is the only reliable cross-device sync that works everywhere

### Why MEAL: String Format?
- Claude artifact couldn't call Anthropic API directly (sandboxed)
- Photo analysis works great in Claude chat
- MEAL: string is a simple, copyable bridge between Claude chat and the tracker
- Format: `MEAL:FoodName|Calories|Protein,Item2|Cal|Prot`

### Why Flask?
- Simple, lightweight, easy to run locally
- Dhrupesh can enhance in Cursor with Claude Code
- Easy to deploy to Heroku/Railway later

### Storage Evolution (for context)
1. Started with artifact localStorage → device-specific, broke on cross-device
2. Tried window.storage → unreliable in Claude artifacts
3. Tried Anthropic API from artifact → blocked/sandboxed
4. Final solution: Google Sheets as single source of truth ✅

---

## 📊 Nutrition Context

### Dhrupesh's Diet
- Primary focus: **high protein**
- Typical breakfast: egg whites, chia pudding, fruits, OJ
- Challenge: protein intake often falls short of 158g daily goal
- Note: OJ and coconut milk chia pudding are calorie-dense but low protein

### Protein Tips for Training
- Breakfast should aim for 50g+ protein
- Easy boosts: Greek yogurt (+22g), protein shake (+30g), cottage cheese (+28g)
- Post-run meal is critical for muscle recovery

---

## 🏋️ Fitness Context

### Weekly Training Structure (during NYC Marathon training)
- Monday-Friday: Easy runs per Garmin plan
- Saturday: Long run
- Friday before long run: Light yoga (not weights)
- Daughter (10 years old): Joins for YMCA treadmill runs occasionally

### Taper Week Protocol (proven — used for Brooklyn Half)
- Monday: 5 miles easy
- Tuesday: 5 miles + strides
- Wednesday: Easy 5K
- Thursday: 4 miles + 6 strides
- Friday: Yoga only, no running
- Saturday: Race day

---

## 🛠️ Development Notes

### Running Locally
```bash
git clone https://github.com/dhrupesh007/nutrition-tracker.git
cd nutrition-tracker
pip install -r requirements.txt
python app.py
# Visit http://localhost:5000
```

### Testing the API
```bash
# Get today's summary
curl http://localhost:5000/api/today

# Estimate nutrition
curl -X POST http://localhost:5000/api/estimate \
  -H "Content-Type: application/json" \
  -d '{"query": "chicken breast 6oz"}'

# Import a meal
curl -X POST http://localhost:5000/api/import \
  -H "Content-Type: application/json" \
  -d '{"meal": "Breakfast", "mealString": "MEAL:Egg Whites|60|13,Spinach|20|2"}'
```

### Cursor + Claude Code Tips
- Always run `git pull` before starting a session
- Use `/plan` command for complex features before implementing
- Keep `CLAUDE.md` updated as the project evolves
- Test API endpoints with curl after changes

---

*Last updated: May 26, 2026 — after Brooklyn Half Marathon PR of 2:11:02*
*Next milestone: NYC Marathon Sub 5:00 — November 2, 2026* 🏃🕺
