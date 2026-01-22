# main.py
from graph import build_graph

if __name__ == "__main__":
    app = build_graph()

    initial_state = {
        "user_query": "i wanted to cook french dish in 20 minutes",

        "intent": None,
        "constraints": {},

        "recipe_plan": None,
        "optimized_ingredients": None,  
        "steps": None,

        "validation": None,
        "final_recipe": None,

        "confidence": None,

        "safety_flags": [],
        "retries": 0,
    }

    result = app.invoke(initial_state)

    print("\nFINAL RECIPE (USER OUTPUT):\n")
    print(result.get("final_recipe"))

    print("\nVALIDATION LOGS (INTERNAL):\n")
    print(result.get("validation"))

    print("\nCONFIDENCE SCORE:\n")
    print(result.get("confidence"))
