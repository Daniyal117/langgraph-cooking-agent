from state import CookingState

def confidence_scorer(state: CookingState) -> CookingState:
    score = 0.0

    # Diet check
    if state["constraints"].get("diet") == "vegetarian":
        if all(ingredient not in ["chicken", "beef", "pork"] for ingredient in state["optimized_ingredients"]):
            score += 0.3

    # Time check
    est_time = state["recipe_plan"].get("estimated_time", 100)
    if est_time <= 30:
        score += 0.3

    # Equipment check
    if state["constraints"].get("equipment") == "no oven":
        if "oven" not in state["optimized_ingredients"]:
            score += 0.2

    # Complexity
    if state["recipe_plan"].get("complexity") == "easy":
        score += 0.2

    return {
        **state,
        "confidence": round(score, 2)
    }
