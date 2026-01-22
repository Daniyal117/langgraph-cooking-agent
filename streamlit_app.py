import streamlit as st
from graph import build_graph

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Cooking Assistant",
    page_icon="🍳",
    layout="centered"
)

# ---------------- UI STYLES ----------------
st.markdown("""
<style>
body { background-color: #0e1117; }

.main-title {
    font-size: 34px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 4px;
}

.subtitle {
    text-align: center;
    color: #9aa0a6;
    font-size: 15px;
    margin-bottom: 28px;
}

.recipe-card {
    background: linear-gradient(145deg, #1e222a, #161a20);
    padding: 34px;
    border-radius: 22px;
    margin-top: 32px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.45);
}

.recipe-title {
    font-size: 28px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 6px;
}

.recipe-subtitle {
    text-align: center;
    color: #b0b3b8;
    font-size: 14px;
    margin-bottom: 26px;
}

.section-title {
    font-size: 18px;
    font-weight: 700;
    margin-top: 22px;
    margin-bottom: 10px;
}

.ingredients li,
.steps li {
    margin-bottom: 8px;
    line-height: 1.6;
}

.footer {
    text-align: center;
    font-size: 13px;
    color: #777;
    margin-top: 60px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<div class='main-title'>🍳 AI Cooking Assistant</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>From natural language to structured recipes</div>",
    unsafe_allow_html=True
)

# ---------------- BUILD GRAPH (CACHED) ----------------
@st.cache_resource
def load_graph():
    """
    Load LangGraph only once.
    Prevents Streamlit reruns from recreating agents.
    """
    return build_graph()

app = load_graph()

# ---------------- INPUT FORM ----------------
with st.form("recipe_form"):
    user_query = st.text_input(
        "Recipe request",  # NON-EMPTY label (hidden)
        placeholder="I want to cook a popular French dish in 20 minutes",
        label_visibility="collapsed"
    )
    submit = st.form_submit_button("Generate Recipe")

# ---------------- RUN AGENTS ONLY ON SUBMIT ----------------
if submit and user_query.strip():
    with st.spinner("Generating recipe with AI agents..."):

        initial_state = {
            "user_query": user_query.strip(),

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
        recipe = result.get("final_recipe")

        if recipe:
            st.markdown("<div class='recipe-card'>", unsafe_allow_html=True)

            # -------- TITLE --------
            st.markdown(
                f"<div class='recipe-title'>🍽️ {recipe.get('title', 'Recipe')}</div>",
                unsafe_allow_html=True
            )

            # -------- DESCRIPTION --------
            if recipe.get("description"):
                st.markdown(
                    f"<div class='recipe-subtitle'>{recipe.get('description')}</div>",
                    unsafe_allow_html=True
                )

            # -------- INGREDIENTS --------
            st.markdown(
                "<div class='section-title'>🧾 Ingredients</div>",
                unsafe_allow_html=True
            )
            st.markdown(
                "<ul class='ingredients'>" +
                "".join(f"<li>{i}</li>" for i in recipe.get("ingredients", [])) +
                "</ul>",
                unsafe_allow_html=True
            )

            # -------- STEPS --------
            st.markdown(
                "<div class='section-title'>👨‍🍳 Cooking Steps</div>",
                unsafe_allow_html=True
            )
            st.markdown(
                "<ol class='steps'>" +
                "".join(f"<li>{s}</li>" for s in recipe.get("steps", [])) +
                "</ol>",
                unsafe_allow_html=True
            )

            st.markdown("</div>", unsafe_allow_html=True)

            # -------- CONFIDENCE --------
            if result.get("confidence") is not None:
                st.caption(f"Confidence score: {result['confidence']}")

        else:
            st.error("❌ Recipe generation failed. Please try again.")

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
Built with LangGraph · LLM Agents · Streamlit<br>
Designed as a product, not a demo
</div>
""", unsafe_allow_html=True)
