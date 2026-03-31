import streamlit as st
from components.ui_elements import render_page_header, verdict_badge
from services.api_client import api_client

def render_evaluator_page():
    # 1. Header
    render_page_header(
        title="Single Run Evaluator", 
        subtitle="Analyze test logs with LangGraph & Opik", 
        icon="🧪"
    )

    # 2. Layout (Input section)
    col_input, col_output = st.columns([1, 1], gap="large")

    with col_input:
        st.subheader("Input Test Data")
        test_name = st.text_input("Test Scenario Name")
        test_logs = st.text_area("Execution Logs", height=300)
        
        # Action Button
        btn_run = st.button("🚀 Start AI Analysis", use_container_width=True, type="primary")

    # 3. Logic & Action
    if btn_run:
        if not test_logs:
            st.warning("Please provide logs.")
            return

        with col_output:
            with st.spinner("Agent is thinking..."):
                payload = {"test_name": test_name, "logs": test_logs, "json_results": {}}
                result = api_client.post("/evaluate", payload)
                
                if result:
                    render_results(result)

def render_results(result: dict):
    """Sub-component for results to keep render_evaluator_page clean"""
    st.subheader("AI Verdict")
    verdict_badge(result['verdict'])
    
    with st.expander("View AI Reasoning", expanded=True):
        st.write(result['reasoning'])
    
    st.metric("Confidence Score", f"{result['confidence']*100}%")
    
    if result.get("trace_id"):
        st.link_button("🔍 View in Opik", f"http://localhost:5173/traces/{result['trace_id']}")

# Execution
render_evaluator_page()