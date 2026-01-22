from state import CookingState
from agents.llm import client
import json


SYSTEM_PROMPT = """
You are a recipe planning agent.

Based on the given intent and constraints, create a HIGH-LEVEL recipe plan.
Do NOT generate cooking steps.
One important thing , write the one acurate dish_name not the complete name , only the common to say  beacause i need this during validation, as i am going to validate it from the Meal db api

Return ONLY valid JSON in this format:
{
  "dish_name": "...",
  "cuisine": "...",
  "core_ingredients": ["...", "..."],
  "complexity": "...",
  "estimated_time": number
}
"""

import re
import json

def extract_json(text: str):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return json.loads(match.group())
    return None

def recipe_planner(state: CookingState) -> CookingState:
    print("\n[Planner Agent] Received state:")
    print(state)

    response = client.chat.completions.create(
        model="mistralai/devstral-2512:free",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"""
    Intent: {state['intent']}
    Constraints: {state['constraints']}
"""
            }
        ],
        temperature=0,
    )

    content = response.choices[0].message.content
    print("\n[Planner Agent] Raw LLM output:")
    print(content)

    plan = extract_json(content)

    if plan is None:
        print("[Planner Agent] Failed to extract JSON")

    return {
        **state,
        "recipe_plan": plan
    }
