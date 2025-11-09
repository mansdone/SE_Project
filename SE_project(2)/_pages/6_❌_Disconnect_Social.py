import streamlit as st
from utils.api_mock import disconnect_social_account, get_connected_accounts

def show(go_to):
    st.markdown("<style>div[data-testid='stSidebar'] {display: none;}</style>", unsafe_allow_html=True)

    st.title("❌ Disconnect Social Account")

    connected_accounts = get_connected_accounts(st.session_state.user_email)
    if not connected_accounts:
        st.warning("No social accounts connected.")
        if st.button("⬅️ Back to Dashboard"):
            go_to("dashboard")
        return

    platform_to_disconnect = st.selectbox(
        "Select Account to Disconnect",
        [f"{acc['platform']} ({acc['username']})" for acc in connected_accounts]
    )

    if st.button("Disconnect Account"):
        platform = platform_to_disconnect.split(" (")[0]
        success, msg = disconnect_social_account(st.session_state.user_email, platform)
        if success:
            st.success(msg)
            st.rerun()
        else:
            st.error(msg)

    if st.button("⬅️ Back to Dashboard"):
        go_to("dashboard")