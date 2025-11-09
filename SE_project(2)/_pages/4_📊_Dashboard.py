import streamlit as st
from utils.api_mock import get_connected_accounts

def show(go_to):
    st.markdown("<style>div[data-testid='stSidebar'] {display: none;}</style>", unsafe_allow_html=True)

    st.title("📊 SMMS Dashboard")

    st.write(f"Welcome, **{st.session_state.user_email}** 👋")
    
    # Social Accounts Section
    st.subheader("Social Media Accounts")
    connected_accounts = get_connected_accounts(st.session_state.user_email)
    
    if not connected_accounts:
        st.info("No social accounts connected yet. Connect your first account!")
    else:
        st.success(f"{len(connected_accounts)} social account(s) connected")
    
    # Action buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔗 Connect Account"):
            go_to("connect")
    
    with col2:
        if st.button("❌ Disconnect Account"):
            go_to("disconnect")
    
    with col3:
        if st.button("👥 View Accounts"):
            go_to("view")
    
    st.divider()
    st.markdown("Your analytics and posts will appear here.")
    
    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.user_email = None
        go_to("login")
