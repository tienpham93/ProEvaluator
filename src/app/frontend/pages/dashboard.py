import streamlit as st
import pandas as pd
from components.ui_elements import render_page_header, metric_card
from services.api_client import api_client

def render_dashboard():
    render_page_header("QA Dashboard", "AI Evaluation performance and trends", "📊")

    # 1. Fetch Data
    stats = api_client.get("/stats") or {"total": 0, "accuracy": "0%", "bugs": 0}

    # 2. Top Metrics
    c1, c2, c3 = st.columns(3)
    with c1: metric_card("Total Analyzed", str(stats['total']), "+5 today")
    with c2: metric_card("AI Accuracy", stats['accuracy'], "Stable")
    with c3: metric_card("Bugs Identified", str(stats['bugs']), "-2% vs last week")

    # 3. Charts
    st.subheader("Analysis Volume")
    dummy_data = pd.DataFrame({"Date": ["Mon", "Tue", "Wed", "Thu", "Fri"], "Runs": [10, 23, 15, 45, 32]})
    st.area_chart(dummy_data.set_index("Date"))

render_dashboard()