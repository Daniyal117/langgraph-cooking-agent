from state import CookingState
from agents.llm import client
import re
import json

SYSTEM_PROMPT = """
You are a cooking step generator.

Input:
- Recipe plan
- Optimized ingredients
- User constraints (diet, time, equipment)

Output:
- A JSON object with key "steps" containing a list of instructions
- Each step should be clear and easy to follow
- Do NOT include anything outside the "steps" list
"""

def extract_json(text: str):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return json.loads(match.group())
    return None

def step_generator(state: CookingState) -> CookingState:
    print("\n[Step Generator] Received recipe plan and ingredients:")
    print(state["recipe_plan"], state["optimized_ingredients"])

    response = client.chat.completions.create(
        model="mistralai/devstral-2512:free",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"""
Recipe plan: {state['recipe_plan']}
Optimized ingredients: {state['optimized_ingredients']}
Constraints: {state['constraints']}
"""}
        ],
        temperature=0,
    )

    content = response.choices[0].message.content
    print("\n[Step Generator] Raw LLM output:")
    print(content)

    data = extract_json(content)
    steps = data.get("steps") if data else None

    return {
        **state,
        "steps": steps
    }
