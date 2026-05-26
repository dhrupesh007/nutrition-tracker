"""
Nutrition Database
Contains food items with calorie and protein estimates.
Each entry has keywords for matching and nutritional values per standard serving.
"""

NUTRITION_DB = [
    # Drinks
    {"keywords": ["black coffee", "coffee black", "espresso"], "name": "Black Coffee", "calories": 5, "protein": 0},
    {"keywords": ["coffee milk", "coffee with milk", "cafe latte", "latte", "coffee with cream"], "name": "Coffee with Milk", "calories": 50, "protein": 2},
    {"keywords": ["cappuccino"], "name": "Cappuccino", "calories": 80, "protein": 4},
    {"keywords": ["whole milk", "full fat milk"], "name": "Whole Milk (1 cup)", "calories": 150, "protein": 8},
    {"keywords": ["skim milk", "low fat milk", "2% milk"], "name": "Low Fat Milk (1 cup)", "calories": 100, "protein": 8},
    {"keywords": ["orange juice", "oj"], "name": "Orange Juice (1 cup)", "calories": 110, "protein": 2},
    {"keywords": ["green tea", "black tea", "tea"], "name": "Tea (plain)", "calories": 2, "protein": 0},
    {"keywords": ["protein shake", "whey protein", "protein powder"], "name": "Protein Shake", "calories": 150, "protein": 30},

    # Eggs & Dairy
    {"keywords": ["egg white", "egg whites"], "name": "Egg Whites (4oz)", "calories": 60, "protein": 13},
    {"keywords": ["egg", "eggs", "boiled egg", "scrambled egg", "fried egg"], "name": "Eggs (2 large)", "calories": 140, "protein": 12},
    {"keywords": ["greek yogurt", "greek yoghurt"], "name": "Greek Yogurt (1 cup)", "calories": 130, "protein": 22},
    {"keywords": ["yogurt", "yoghurt"], "name": "Yogurt (1 cup)", "calories": 150, "protein": 9},
    {"keywords": ["cottage cheese"], "name": "Cottage Cheese (1 cup)", "calories": 200, "protein": 28},
    {"keywords": ["chia pudding", "chia seeds", "chia"], "name": "Chia Pudding (1 cup)", "calories": 350, "protein": 6},
    {"keywords": ["cheese"], "name": "Cheese (1 slice)", "calories": 110, "protein": 7},

    # Proteins
    {"keywords": ["chicken breast", "grilled chicken", "baked chicken"], "name": "Chicken Breast (6oz)", "calories": 280, "protein": 53},
    {"keywords": ["chicken thigh"], "name": "Chicken Thigh (6oz)", "calories": 320, "protein": 42},
    {"keywords": ["salmon", "grilled salmon"], "name": "Salmon (6oz)", "calories": 350, "protein": 40},
    {"keywords": ["tuna can", "canned tuna", "tuna"], "name": "Tuna (1 can)", "calories": 120, "protein": 26},
    {"keywords": ["turkey breast", "turkey"], "name": "Turkey Breast (4oz)", "calories": 180, "protein": 34},
    {"keywords": ["beef", "steak", "ground beef"], "name": "Beef (6oz)", "calories": 420, "protein": 42},
    {"keywords": ["shrimp", "prawns"], "name": "Shrimp (6oz)", "calories": 170, "protein": 33},
    {"keywords": ["tofu"], "name": "Tofu (1 cup)", "calories": 180, "protein": 20},

    # Indian Foods
    {"keywords": ["dal", "lentil soup", "lentils"], "name": "Dal (1 cup)", "calories": 180, "protein": 12},
    {"keywords": ["dal rice", "dal chawal"], "name": "Dal Rice (1 plate)", "calories": 400, "protein": 14},
    {"keywords": ["paneer", "paneer tikka", "paneer curry"], "name": "Paneer (100g)", "calories": 265, "protein": 18},
    {"keywords": ["idli"], "name": "Idli (3 pieces)", "calories": 150, "protein": 5},
    {"keywords": ["dosa"], "name": "Dosa (1 plain)", "calories": 170, "protein": 4},
    {"keywords": ["roti", "chapati", "phulka"], "name": "Roti (2 pieces)", "calories": 180, "protein": 5},
    {"keywords": ["biryani", "chicken biryani"], "name": "Chicken Biryani (1 plate)", "calories": 550, "protein": 28},
    {"keywords": ["samosa"], "name": "Samosa (2 pieces)", "calories": 260, "protein": 5},
    {"keywords": ["khichdi"], "name": "Khichdi (1 cup)", "calories": 220, "protein": 8},

    # Grains & Carbs
    {"keywords": ["brown rice"], "name": "Brown Rice (1 cup)", "calories": 215, "protein": 5},
    {"keywords": ["white rice", "rice"], "name": "White Rice (1 cup)", "calories": 200, "protein": 4},
    {"keywords": ["oatmeal", "oats", "porridge"], "name": "Oatmeal (1 cup)", "calories": 150, "protein": 5},
    {"keywords": ["bread", "toast"], "name": "Bread (2 slices)", "calories": 160, "protein": 5},
    {"keywords": ["pasta", "spaghetti"], "name": "Pasta (1 cup cooked)", "calories": 220, "protein": 8},
    {"keywords": ["quinoa"], "name": "Quinoa (1 cup)", "calories": 220, "protein": 8},
    {"keywords": ["sweet potato", "yam"], "name": "Sweet Potato", "calories": 130, "protein": 3},

    # Fruits
    {"keywords": ["banana"], "name": "Banana", "calories": 105, "protein": 1},
    {"keywords": ["apple"], "name": "Apple", "calories": 95, "protein": 0},
    {"keywords": ["orange"], "name": "Orange", "calories": 62, "protein": 1},
    {"keywords": ["grapes", "grape"], "name": "Grapes (1 cup)", "calories": 100, "protein": 1},
    {"keywords": ["mango"], "name": "Mango (1 cup)", "calories": 100, "protein": 1},
    {"keywords": ["berries", "strawberry", "blueberry"], "name": "Mixed Berries (1 cup)", "calories": 70, "protein": 1},

    # Nuts & Snacks
    {"keywords": ["almonds", "almond"], "name": "Almonds (1oz)", "calories": 160, "protein": 6},
    {"keywords": ["peanut butter", "peanut"], "name": "Peanut Butter (2tbsp)", "calories": 190, "protein": 8},
    {"keywords": ["walnuts", "walnut"], "name": "Walnuts (1oz)", "calories": 185, "protein": 4},

    # Vegetables
    {"keywords": ["broccoli"], "name": "Broccoli (1 cup)", "calories": 55, "protein": 4},
    {"keywords": ["spinach", "palak"], "name": "Spinach (1 cup)", "calories": 20, "protein": 2},
    {"keywords": ["salad", "green salad"], "name": "Mixed Salad (large)", "calories": 80, "protein": 3},
    {"keywords": ["guacamole", "avocado"], "name": "Guacamole (2 tbsp)", "calories": 50, "protein": 1},

    # Race Nutrition
    {"keywords": ["morton gel", "energy gel", "gel"], "name": "Energy Gel", "calories": 100, "protein": 0},
    {"keywords": ["lmnt", "electrolyte"], "name": "LMNT Electrolyte", "calories": 10, "protein": 0},
]

COMMON_FOODS = [
    {"name": "Chicken Breast (6oz)", "calories": 280, "protein": 53},
    {"name": "Greek Yogurt (1 cup)", "calories": 130, "protein": 22},
    {"name": "Egg Whites (4oz)", "calories": 60, "protein": 13},
    {"name": "Eggs (2 large)", "calories": 140, "protein": 12},
    {"name": "Protein Shake", "calories": 150, "protein": 30},
    {"name": "Salmon (6oz)", "calories": 350, "protein": 40},
    {"name": "Cottage Cheese (1 cup)", "calories": 200, "protein": 28},
    {"name": "Tuna (1 can)", "calories": 120, "protein": 26},
    {"name": "Brown Rice (1 cup)", "calories": 215, "protein": 5},
    {"name": "Oatmeal (1 cup)", "calories": 150, "protein": 5},
    {"name": "Banana", "calories": 105, "protein": 1},
    {"name": "Almonds (1oz)", "calories": 160, "protein": 6},
    {"name": "Chia Pudding (1 cup)", "calories": 350, "protein": 6},
    {"name": "Energy Gel", "calories": 100, "protein": 0},
    {"name": "LMNT Electrolyte", "calories": 10, "protein": 0},
]

MEALS = ["Breakfast", "Lunch", "Dinner", "Snack", "Pre-Run", "Post-Run"]

DAILY_GOALS = {
    "rest": {"calories": 2300, "protein": 158},
    "run":  {"calories": 2700, "protein": 158},
}


def estimate_nutrition(query: str) -> dict:
    """
    Estimate calories and protein for a food query.
    Returns dict with name, calories, protein.
    """
    q = query.lower()
    for food in NUTRITION_DB:
        if any(k in q for k in food["keywords"]):
            multiplier = 1.0
            if "half" in q or "0.5" in q:
                multiplier = 0.5
            elif " 4 " in q or q.startswith("4 "):
                multiplier = 4
            elif " 3 " in q or q.startswith("3 "):
                multiplier = 3
            elif " 2 " in q or q.startswith("2 "):
                multiplier = 2

            # Handle oz adjustments
            import re
            oz_match = re.search(r'(\d+)\s*oz', q)
            g_match = re.search(r'(\d+)\s*g\b', q)
            if oz_match and "6oz" in food["name"]:
                multiplier = int(oz_match.group(1)) / 6
            elif g_match and "100g" in food["name"]:
                multiplier = int(g_match.group(1)) / 100

            return {
                "name": food["name"],
                "calories": round(food["calories"] * multiplier),
                "protein": round(food["protein"] * multiplier),
            }

    # Fallback generic estimate
    return {
        "name": query.capitalize(),
        "calories": 200,
        "protein": 10,
        "estimated": True,
    }


def parse_meal_string(meal_str: str) -> list:
    """
    Parse a MEAL: import string into a list of food items.
    Format: MEAL:FoodName|calories|protein,FoodName2|calories2|protein2
    """
    if not meal_str.strip().startswith("MEAL:"):
        raise ValueError("String must start with MEAL:")

    items = []
    parts = meal_str.strip()[5:].split(",")
    for part in parts:
        part = part.strip()
        if "|" in part:
            segments = part.split("|")
        elif ":" in part:
            segments = part.split(":")
        else:
            continue
        if len(segments) < 3:
            continue
        try:
            items.append({
                "name": segments[0].strip(),
                "calories": int(segments[1].strip()),
                "protein": int(segments[2].strip()),
            })
        except ValueError:
            continue
    return items
