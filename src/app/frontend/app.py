import streamlit as st
from components.opik_manager import render_opik_manager

# 1. Page Config always first
st.set_page_config(page_title="ProEvaluator AI", layout="wide")

# 2. Define your pages
pages = {
    "Analytics": [
        st.Page("pages/dashboard.py", title="Dashboard", icon="📊")
    ],
    "Operations": [
        st.Page("pages/evaluator.py", title="Single Evaluator", icon="🧪"),
        st.Page("pages/comparison.py", title="A/B Comparison", icon="⚖️")
    ],
    "Admin": [
        st.Page("pages/history.py", title="History", icon="📜"),
        st.Page("pages/settings.py", title="Settings", icon="⚙️")
    ]
}

# 3. Run Navigation (This renders your dashboard/charts)
pg = st.navigation(pages)
pg.run()

# 4. Render Opik Manager (This floats ON TOP at the end)
render_opik_manager()