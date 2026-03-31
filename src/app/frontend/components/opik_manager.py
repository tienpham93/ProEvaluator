import streamlit as st
from streamlit_float import float_init, float_parent

def render_opik_manager():
    # 1. Initialize the floating system (only needs to happen once)
    float_init()

    # 2. Create the "Blob" Container
    with st.container():        
        # Status Indicator
        col1 = st.columns(1)[0]
        col1.markdown("🟢 OPIK MANAGER")  # Change to red if disconnected 
        # Quick Actions
        st.button("🔄 Resync", help="Refresh connection to Opik", use_container_width=True)
        st.link_button("🌐 Open Instance", "http://localhost:5173", use_container_width=True)
        
        # Applying the Floating Style
        float_parent(css="""
            position: fixed;
            bottom: 15px;
            right: 15px;
            width: 175px; /* Reduced width */
            height: 175px;  /* Height adjusts to content */
            min-height: 150px;
            background-color: #1E1E1E;
            padding: 12px;
            border-radius: 10px;
            border: 1px solid #444;
            box-shadow: 0 4px 15px rgba(0,0,0,0.5);
            z-index: 10000;
            font-size: 0.75rem;
        """)