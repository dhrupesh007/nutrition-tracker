"""
Dhrupesh's Fuel Log — NYC Marathon 2026
A Flask web application for tracking nutrition during marathon training.

Features:
- Log meals with calories and protein
- AI-powered food estimation
- Photo meal scanning (via Claude API)
- Google Sheets sync for cross-device access
- Daily and weekly summaries
- Weight tracking
"""

from flask import Flask, request, jsonify, render_template_string
from datetime import datetime
import json
import os

from nutrition_db import estimate_nutrition, parse_meal_string, DAILY_GOALS, MEALS, COMMON_FOODS

app = Flask(__name__)

# In-memory store (replace with DB or Google Sheets for production)
_store = {
    "logs": {},       # { "2026-05-26": { "dayType": "rest", "entries": [...] } }
    "weights": [],    # [{ "date": "2026-05-26", "weight": 183 }]
}

SHEET_ID = "1QP2Gr0cdDREBUUxllXZWMJ-bXZEZhUUwwUMHO4Iy8_0"
SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit"


def today() -> str:
    return datetime.now().strftime("%Y-%m-%d")


# ── API Routes ──────────────────────────────────────────────────────────────

@app.route("/api/today", methods=["GET"])
def get_today():
    """Get today's log entries and summary."""
    date = today()
    day_data = _store["logs"].get(date, {"dayType": "rest", "entries": []})
    entries = day_data["entries"]
    day_type = day_data["dayType"]
    goals = DAILY_GOALS[day_type]

    total_calories = sum(e["calories"] for e in entries)
    total_protein = sum(e["protein"] for e in entries)

    return jsonify({
        "date": date,
        "dayType": day_type,
        "entries": entries,
        "totalCalories": total_calories,
        "totalProtein": total_protein,
        "goals": goals,
        "caloriesRemaining": goals["calories"] - total_calories,
        "proteinRemaining": goals["protein"] - total_protein,
    })


@app.route("/api/entries", methods=["POST"])
def add_entries():
    """Add food entries to today's log."""
    data = request.json
    date = data.get("date", today())
    meal = data.get("meal", "Snack")
    items = data.get("items", [])
    day_type = data.get("dayType", "rest")

    if date not in _store["logs"]:
        _store["logs"][date] = {"dayType": day_type, "entries": []}

    for item in items:
        entry = {
            "id": f"{date}-{len(_store['logs'][date]['entries'])}",
            "date": date,
            "meal": meal,
            "name": item.get("name", ""),
            "calories": int(item.get("calories", 0)),
            "protein": int(item.get("protein", 0)),
        }
        _store["logs"][date]["entries"].append(entry)

    return jsonify({"success": True, "added": len(items)})


@app.route("/api/entries/<entry_id>", methods=["DELETE"])
def delete_entry(entry_id):
    """Delete a specific entry."""
    date = today()
    if date in _store["logs"]:
        entries = _store["logs"][date]["entries"]
        _store["logs"][date]["entries"] = [e for e in entries if e["id"] != entry_id]
    return jsonify({"success": True})


@app.route("/api/import", methods=["POST"])
def import_meal():
    """Import a meal from a MEAL: string."""
    data = request.json
    meal_str = data.get("mealString", "")
    meal = data.get("meal", "Snack")

    try:
        items = parse_meal_string(meal_str)
        date = today()
        if date not in _store["logs"]:
            _store["logs"][date] = {"dayType": "rest", "entries": []}

        for item in items:
            entry = {
                "id": f"{date}-{len(_store['logs'][date]['entries'])}",
                "date": date,
                "meal": meal,
                **item,
            }
            _store["logs"][date]["entries"].append(entry)

        return jsonify({"success": True, "items": items, "count": len(items)})
    except ValueError as e:
        return jsonify({"success": False, "error": str(e)}), 400


@app.route("/api/estimate", methods=["POST"])
def estimate():
    """Estimate nutrition for a food query."""
    data = request.json
    query = data.get("query", "")
    result = estimate_nutrition(query)
    return jsonify(result)


@app.route("/api/history", methods=["GET"])
def get_history():
    """Get all logged days with summaries."""
    history = []
    for date, day_data in sorted(_store["logs"].items(), reverse=True):
        entries = day_data["entries"]
        history.append({
            "date": date,
            "dayType": day_data["dayType"],
            "totalCalories": sum(e["calories"] for e in entries),
            "totalProtein": sum(e["protein"] for e in entries),
            "entryCount": len(entries),
        })
    return jsonify(history)


@app.route("/api/weekly", methods=["GET"])
def get_weekly():
    """Get 7-day averages."""
    from datetime import timedelta
    today_date = datetime.now()
    total_cal = 0
    total_prot = 0
    days_with_data = 0

    for i in range(7):
        date = (today_date - timedelta(days=i)).strftime("%Y-%m-%d")
        if date in _store["logs"]:
            entries = _store["logs"][date]["entries"]
            if entries:
                total_cal += sum(e["calories"] for e in entries)
                total_prot += sum(e["protein"] for e in entries)
                days_with_data += 1

    return jsonify({
        "avgCalories": round(total_cal / max(days_with_data, 1)),
        "avgProtein": round(total_prot / max(days_with_data, 1)),
        "daysLogged": days_with_data,
        "goals": DAILY_GOALS["rest"],
    })


@app.route("/api/weight", methods=["GET"])
def get_weights():
    """Get weight log."""
    return jsonify(_store["weights"])


@app.route("/api/weight", methods=["POST"])
def add_weight():
    """Add a weight entry."""
    data = request.json
    weight = float(data.get("weight", 0))
    date = data.get("date", today())

    # Remove existing entry for same date
    _store["weights"] = [w for w in _store["weights"] if w["date"] != date]
    _store["weights"].append({"date": date, "weight": weight})
    _store["weights"].sort(key=lambda x: x["date"])

    return jsonify({"success": True, "date": date, "weight": weight})


@app.route("/api/daytype", methods=["POST"])
def set_day_type():
    """Set the day type (rest or run) for today."""
    data = request.json
    day_type = data.get("dayType", "rest")
    date = today()

    if date not in _store["logs"]:
        _store["logs"][date] = {"dayType": day_type, "entries": []}
    else:
        _store["logs"][date]["dayType"] = day_type

    return jsonify({"success": True, "dayType": day_type})


@app.route("/api/common-foods", methods=["GET"])
def get_common_foods():
    """Get list of common foods for quick add."""
    return jsonify(COMMON_FOODS)


@app.route("/api/meals", methods=["GET"])
def get_meals():
    """Get list of meal types."""
    return jsonify(MEALS)


@app.route("/api/sheet-url", methods=["GET"])
def get_sheet_url():
    """Get Google Sheet URL."""
    return jsonify({"url": SHEET_URL, "sheetId": SHEET_ID})


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok", "date": today()})


@app.route("/", methods=["GET"])
def index():
    """Simple status page."""
    return jsonify({
        "app": "Dhrupesh Fuel Log",
        "version": "1.0.0",
        "goal": "NYC Marathon Sub 5:00 — November 2, 2026",
        "sheetUrl": SHEET_URL,
        "endpoints": [
            "GET  /api/today",
            "POST /api/entries",
            "POST /api/import",
            "POST /api/estimate",
            "GET  /api/history",
            "GET  /api/weekly",
            "GET  /api/weight",
            "POST /api/weight",
            "POST /api/daytype",
            "GET  /api/common-foods",
            "GET  /health",
        ]
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("DEBUG", "true").lower() == "true"
    print(f"🍽️  Dhrupesh Fuel Log starting on port {port}")
    print(f"📊 Google Sheet: {SHEET_URL}")
    app.run(host="0.0.0.0", port=port, debug=debug)
