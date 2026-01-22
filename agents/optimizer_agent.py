from state import CookingState
from agents.llm import client
import json
import re


SYSTEM_PROMPT = """
You are an ingredient optimization agent.

Your job:
- Adapt ingredients based on constraints (diet, time, equipment)
- Suggest substitutions if needed
- Keep ingredients realistic and simple

DO NOT generate cooking steps.

Return ONLY valid JSON:
{
  "optimized_ingredients": ["...", "..."]
}
"""


def extract_json(text: str):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return json.loads(match.group())
    return None


def ingredient_optimizer(state: CookingState) -> CookingState:
    print("\n[Optimizer Agent] Received recipe plan:")
    print(state["recipe_plan"])

    response = client.chat.completions.create(
        model="mistralai/devstral-2512:free",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"""
Recipe plan: {state['recipe_plan']}
Constraints: {state['constraints']}
"""
            }
        ],
        temperature=0,
    )

    content = response.choices[0].message.content
    print("\n[Optimizer Agent] Raw LLM output:")
    print(content)

    data = extract_json(content)

    if not data:
        optimized = None
    else:
        optimized = data.get("optimized_ingredients")

    return {
        **state,
        "optimized_ingredients": optimized
    }
