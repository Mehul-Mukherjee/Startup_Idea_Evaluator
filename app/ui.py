import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from core.evaluator import evaluate_startup
from core.decision import investment_decision
from utils.normalization import normalize

st.set_page_config(page_title="Startup Idea Evaluator", layout="centered")

st.title("🚀 Startup Idea Evaluator")
st.write("Score startup ideas like a VC")

st.header("📊 Define Startup Idea")

idea_name = st.text_input("Startup Name")

market = st.slider("Market Size", 0, 10, 5)
competition = st.slider("Competition (lower is better)", 0, 10, 5)
scalability = st.slider("Scalability", 0, 10, 5)
revenue = st.slider("Revenue Potential", 0, 10, 5)
execution = st.slider("Execution Complexity (lower is better)", 0, 10, 5)

st.header("⚖️ Set Weights")

w_market = st.slider("Market Weight", 0.0, 1.0, 0.3)
w_comp = st.slider("Competition Weight", 0.0, 1.0, 0.2)
w_scal = st.slider("Scalability Weight", 0.0, 1.0, 0.2)
w_rev = st.slider("Revenue Weight", 0.0, 1.0, 0.2)
w_exec = st.slider("Execution Weight", 0.0, 1.0, 0.1)

if st.button("Evaluate Startup"):

    idea_data = {
        idea_name: {
            "market": market,
            "competition": 10 - competition,   # invert
            "scalability": scalability,
            "revenue": revenue,
            "execution": 10 - execution        # invert
        }
    }

    weights = {
        "market": w_market,
        "competition": w_comp,
        "scalability": w_scal,
        "revenue": w_rev,
        "execution": w_exec
    }

    normalized_data = normalize(idea_data)
    results = evaluate_startup(normalized_data, weights)

    score = list(results.values())[0]
    decision = investment_decision(score)

    st.subheader("📈 Result")
    st.write(f"Score: **{score}**")
    st.write(f"Decision: {decision}")