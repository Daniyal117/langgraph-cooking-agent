from langgraph.graph import StateGraph, END
from state import CookingState
from agents.intent_agent import intent_extractor
from agents.planner_agent import recipe_planner
from agents.optimizer_agent import ingredient_optimizer
from agents.step_generator import step_generator
from agents.confidence_agent import confidence_scorer
from agents.recipe_validator import recipe_validator

def route_after_optimizer(state: CookingState):
    if state["optimized_ingredients"] is None:
        return "recipe_planner"
    return "step_generator"

def build_graph():
    graph = StateGraph(CookingState)

    graph.add_node("intent_extractor", intent_extractor)
    graph.add_node("recipe_planner", recipe_planner)
    graph.add_node("ingredient_optimizer", ingredient_optimizer)
    graph.add_node("step_generator", step_generator)
    graph.add_node("confidence_scorer", confidence_scorer)
    # add node
    graph.add_node("recipe_validator", recipe_validator)

    graph.set_entry_point("intent_extractor")

    # linear edges
    graph.add_edge("intent_extractor", "recipe_planner")
    graph.add_edge("recipe_planner", "ingredient_optimizer")
    graph.add_edge("ingredient_optimizer", "step_generator")
   
    graph.add_edge("confidence_scorer", END)
    # update edges
    graph.add_edge("step_generator", "recipe_validator")
    graph.add_edge("recipe_validator", "confidence_scorer")


    return graph.compile()
