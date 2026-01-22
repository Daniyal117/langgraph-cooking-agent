# state.py
from typing import TypedDict, Dict, List, Optional, Any


class CookingState(TypedDict):
    user_query: str

    # extracted understanding
    intent: Optional[str]
    constraints: Dict

    # planning & execution
    recipe_plan: Optional[Dict]
    optimized_ingredients: Optional[List[str]]
    # steps: DRAFT ONLY (must never be shown to user)
    steps: Optional[List[str]]

    # validation (internal logs)
    validation: Optional[Dict]

    # final user-facing output
    final_recipe: Optional[Dict]

    # scoring
    confidence: Optional[float]

    # control
    safety_flags: List[str]
    retries: int
