from state import CookingState
from agents.llm import client
import json


SYSTEM_PROMPT = """
You are an intent and constraint extraction agent for a cooking assistant.

Extract:
- intent (cook_new_recipe, modify_recipe, substitute_ingredient)
- constraints (dish_name, diet, time, equipment)

Return ONLY valid JSON:
{
  "intent": "...",
  "constraints": { ... }
}
"""


def intent_extractor(state: CookingState) -> CookingState:
    response = client.chat.completions.create(
        model="mistralai/devstral-2512:free",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": state["user_query"]},
        ],
        temperature=0,
    )

    content = response.choices[0].message.content

    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        # fallback (very important in production)
        data = {
            "intent": "unknown",
            "constraints": {}
        }

    return {
        **state,
        "intent": data.get("intent"),
        "constraints": data.get("constraints", {}),
    }
