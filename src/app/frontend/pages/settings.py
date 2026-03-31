import streamlit as st
from components.ui_elements import render_page_header

def render_settings():
    render_page_header("System Settings", "Configure LLMs and Observability", "⚙️")

    tab1, tab2 = st.tabs(["🤖 LLM Config", "🔌 Opik & Infrastructure"])

    with tab1:
        st.selectbox("Default Model", ["gpt-4o", "gpt-4-turbo", "claude-3-5-sonnet"])
        st.slider("Creativity (Temperature)", 0.0, 1.0, 0.1)
        st.text_area("Base System Prompt", value="You are a QA Engineer judging test logs...")

    with tab2:
        st.text_input("Opik URL", value="http://localhost:8888/api")
        st.text_input("FastAPI Endpoint", value="http://localhost:8000")
        st.toggle("Detailed Debug Logs", value=False)

    if st.button("💾 Save Configuration", type="primary"):
        st.success("Settings saved to environment!")

render_settings()