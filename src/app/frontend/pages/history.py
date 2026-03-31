import streamlit as st
import pandas as pd
from components.ui_elements import render_page_header, opik_link
from services.api_client import api_client

def render_history():
    render_page_header("Evaluation History", "Audit trail of AI evaluations", "📜")

    # Fetch history from API
    history_data = api_client.get("/history") or []

    if not history_data:
        st.info("No evaluations found yet.")
        return

    df = pd.DataFrame(history_data)
    
    # Search/Filter
    search = st.text_input("🔍 Search by Test Name")
    if search:
        df = df[df['test_name'].str.contains(search, case=False)]

    # Display Table
    selected_indices = st.dataframe(
        df[['timestamp', 'test_name', 'verdict', 'confidence']], 
        use_container_width=True,
        on_select="rerun",
        selection_mode="single-row"
    )

    # Detailed View if row selected
    if selected_indices and len(selected_indices.selection.rows) > 0:
        row_index = selected_indices.selection.rows[0]
        selected_row = df.iloc[row_index]
        
        with st.expander("📄 Detailed Analysis Report", expanded=True):
            st.write(f"**Reasoning:** {selected_row['reasoning']}")
            opik_link(selected_row.get('trace_id'))

render_history()