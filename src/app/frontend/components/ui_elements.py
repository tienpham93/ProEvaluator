import streamlit as st

def render_page_header(title: str, subtitle: str, icon: str):
    st.markdown(f"# {icon} {title}")
    st.caption(subtitle)
    st.divider()

def metric_card(label: str, value: str, delta: str = None):
    with st.container(border=True):
        st.metric(label=label, value=value, delta=delta)

def verdict_badge(verdict: str):
    colors = {"PASS": "green", "FAIL": "red", "FLAKY": "orange"}
    color = colors.get(verdict.upper(), "gray")
    st.markdown(f"**Verdict:** :{color}[{verdict.upper()}]")

def opik_link(trace_id: str):
    if trace_id:
        url = f"http://localhost:5173/traces/{trace_id}" # Change if using cloud
        st.link_button("🛠️ Debug in Opik", url, use_container_width=True)