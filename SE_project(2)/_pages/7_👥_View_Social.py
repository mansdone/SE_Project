import streamlit as st
from utils.api_mock import get_connected_accounts

def show(go_to):
    st.markdown("<style>div[data-testid='stSidebar'] {display: none;}</style>", unsafe_allow_html=True)

    st.title("👥 Connected Social Accounts")

    connected_accounts = get_connected_accounts(st.session_state.user_email)
    
    if not connected_accounts:
        st.info("No social accounts connected yet.")
        if st.button("➕ Connect New Account"):
            go_to("connect")
    else:
        st.write("Your connected social accounts:")
        
        for account in connected_accounts:
            with st.expander(f"{account['platform']} - {account['username']}"):
                st.write(f"Connected on: {account['connected_date']}")
                st.write(f"Status: {'Active' if account['is_active'] else 'Inactive'}")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("➕ Connect New Account"):
                go_to("connect")
        with col2:
            if st.button("❌ Disconnect Account"):
                go_to("disconnect")

    if st.button("⬅️ Back to Dashboard"):
        go_to("dashboard")