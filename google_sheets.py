"""
Google Sheets Integration
Handles reading and writing nutrition data to Google Sheets.
Uses gspread library for Sheets API access.
"""

import os
from datetime import datetime
from typing import Optional

try:
    import gspread
    from google.oauth2.service_account import Credentials
    GSPREAD_AVAILABLE = True
except ImportError:
    GSPREAD_AVAILABLE = False

# Google Sheet ID for Dhrupesh's Fuel Log
SHEET_ID = "1QP2Gr0cdDREBUUxllXZWMJ-bXZEZhUUwwUMHO4Iy8_0"
SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit"

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

HEADERS = ["Date", "Meal", "Food Item", "Calories", "Protein (g)", "Day Type", "Notes"]


def get_client(credentials_path: str = "credentials.json"):
    """
    Initialize and return a gspread client.
    Requires a Google Service Account credentials JSON file.
    """
    if not GSPREAD_AVAILABLE:
        raise ImportError("gspread not installed. Run: pip install gspread google-auth")

    creds = Credentials.from_service_account_file(credentials_path, scopes=SCOPES)
    return gspread.authorize(creds)


def get_sheet(client, sheet_id: str = SHEET_ID):
    """Open and return the main worksheet."""
    spreadsheet = client.open_by_key(sheet_id)
    try:
        worksheet = spreadsheet.worksheet("FuelLog")
    except gspread.WorksheetNotFound:
        worksheet = spreadsheet.add_worksheet(title="FuelLog", rows=1000, cols=10)
        worksheet.append_row(HEADERS)
    return worksheet


def add_entries(entries: list, day_type: str = "rest", credentials_path: str = "credentials.json"):
    """
    Add a list of food entries to the Google Sheet.

    Args:
        entries: List of dicts with keys: meal, name, calories, protein, date (optional)
        day_type: "rest" or "run"
        credentials_path: Path to Google Service Account credentials JSON
    """
    client = get_client(credentials_path)
    sheet = get_sheet(client)
    today = datetime.now().strftime("%Y-%m-%d")

    rows = []
    for entry in entries:
        rows.append([
            entry.get("date", today),
            entry.get("meal", ""),
            entry.get("name", ""),
            entry.get("calories", 0),
            entry.get("protein", 0),
            day_type.capitalize(),
            entry.get("notes", ""),
        ])

    sheet.append_rows(rows)
    print(f"✅ Added {len(rows)} entries to Google Sheet")
    return rows


def get_today_entries(credentials_path: str = "credentials.json") -> list:
    """Get all entries for today from the Google Sheet."""
    client = get_client(credentials_path)
    sheet = get_sheet(client)
    today = datetime.now().strftime("%Y-%m-%d")

    all_rows = sheet.get_all_records()
    return [r for r in all_rows if r.get("Date") == today]


def get_entries_by_date(date: str, credentials_path: str = "credentials.json") -> list:
    """Get all entries for a specific date (YYYY-MM-DD format)."""
    client = get_client(credentials_path)
    sheet = get_sheet(client)
    all_rows = sheet.get_all_records()
    return [r for r in all_rows if r.get("Date") == date]


def get_daily_summary(date: Optional[str] = None, credentials_path: str = "credentials.json") -> dict:
    """
    Get calorie and protein totals for a given date.
    Defaults to today if no date provided.
    """
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")

    entries = get_entries_by_date(date, credentials_path)
    total_calories = sum(int(e.get("Calories", 0)) for e in entries)
    total_protein = sum(int(e.get("Protein (g)", 0)) for e in entries)

    return {
        "date": date,
        "total_calories": total_calories,
        "total_protein": total_protein,
        "entries": len(entries),
        "meals": list(set(e.get("Meal") for e in entries)),
    }


def get_weekly_summary(credentials_path: str = "credentials.json") -> list:
    """Get daily summaries for the last 7 days."""
    from datetime import timedelta
    today = datetime.now()
    summaries = []
    for i in range(7):
        date = (today - timedelta(days=i)).strftime("%Y-%m-%d")
        summary = get_daily_summary(date, credentials_path)
        summaries.append(summary)
    return summaries


if __name__ == "__main__":
    print(f"Google Sheet URL: {SHEET_URL}")
    print("To use this module, set up Google Service Account credentials.")
    print("See README.md for setup instructions.")
