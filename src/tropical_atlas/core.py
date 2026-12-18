"""Tropical fruit atlas core: ripeness windows, edible yield, prep notes."""

# fruit_g, edible_pct, ripen_days_per_step, keep_days_ripe, chill_sensitive
FRUITS = {
    "mango":         (300, 65, 2, 3, True),
    "pineapple":     (1200, 55, 3, 4, True),
    "papaya":        (500, 70, 2, 3, True),
    "banana":        (120, 65, 1, 2, True),
    "passion_fruit": (45, 35, 2, 7, False),
    "dragon_fruit":  (350, 60, 2, 4, False),
    "lychee":        (20, 65, 1, 3, False),
    "coconut":       (800, 45, 5, 14, False),
    "guava":         (120, 85, 1, 3, True),
    "starfruit":     (110, 90, 2, 5, False),
    "jackfruit":     (5000, 40, 3, 4, False),
    "durian":        (2000, 30, 2, 2, False),
}

STATUS = {1: "hard_unripe", 2: "firm", 3: "almost_ready", 4: "ready", 5: "very_ripe"}

DEMO = {"fruit": "mango", "ripeness": 3, "count": 4, "storage": "counter"}


def plan(data):
    fruit = data.get("fruit")
    if fruit not in FRUITS:
        raise ValueError(f"unknown fruit: {fruit}")
    ripeness = data.get("ripeness")
    if ripeness not in (1, 2, 3, 4, 5):
        raise ValueError("ripeness must be an integer 1-5")
    count = data.get("count")
    if not isinstance(count, (int, float)) or not 1 <= count <= 500:
        raise ValueError("count must be between 1 and 500")
    storage = data.get("storage")
    if storage not in ("counter", "fridge"):
        raise ValueError(f"invalid storage: {storage}")
    fruit_g, edible_pct, step_days, keep_days, chill = FRUITS[fruit]

    days_to_ready = max(0, (4 - ripeness)) * step_days
    warnings = []
    if storage == "fridge" and ripeness < 4:
        if chill:
            warnings.append("chill_injury")
            days_to_ready *= 2
        else:
            days_to_ready = round(days_to_ready * 1.5)
    if storage == "fridge" and ripeness >= 4:
        keep_days *= 2
    if ripeness == 5:
        keep_days = 0
        warnings.append("overripe")
    if fruit == "starfruit":
        warnings.append("starfruit_kidney")
    if fruit == "pineapple":
        warnings.append("pineapple_mouth")
    if fruit == "mango":
        warnings.append("mango_sap")
    if fruit == "durian":
        warnings.append("durian_smell")
    if fruit == "banana":
        warnings.append("ethylene")
    if fruit == "coconut":
        warnings.append("coconut_tools")
    return {
        "fruit": fruit,
        "ripeness_status": STATUS[ripeness],
        "days_to_ready": days_to_ready,
        "keep_days": keep_days,
        "edible_g": round(count * fruit_g * edible_pct / 100),
        "prep": "prep_" + fruit,
        "warnings": warnings,
    }
