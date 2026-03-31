import streamlit as st
from components.ui_elements import render_page_header, verdict_badge
from services.api_client import api_client

def render_comparison():
    render_page_header("A/B Comparison", "Detect regressions between two test runs", "⚖️")

    col_a, col_b = st.columns(2)
    
    with col_a:
        st.subheader("Run A (Reference)")
        logs_a = st.text_area("Reference Logs", height=200, key="ca")
    
    with col_b:
        st.subheader("Run B (Target)")
        logs_b = st.text_area("Target Logs", height=200, key="cb")

    if st.button("🔍 Analyze Differences", type="primary", use_container_width=True):
        with st.spinner("Comparing execution paths..."):
            payload = {
                "run_a": {"test_name": "Ref", "logs": logs_a, "json_results": {}},
                "run_b": {"test_name": "Target", "logs": logs_b, "json_results": {}}
            }
            result = api_client.post("/compare", payload)
            if result:
                display_comparison_results(result)

def display_comparison_results(result):
    st.divider()
    res_col, text_col = st.columns([1, 2])
    with res_col:
        st.markdown("### AI Verdict")
        status = "REGRESSION" if result['is_regression'] else "CONSISTENT"
        st.error(status) if result['is_regression'] else st.success(status)
    with text_col:
        st.write(f"**Summary:** {result['delta_summary']}")
        st.write(f"**Explanation:** {result['ai_explanation']}")

render_comparison()