import streamlit as st
from utils.api_mock import connect_social_account

def show(go_to):
    st.markdown("<style>div[data-testid='stSidebar'] {display: none;}</style>", unsafe_allow_html=True)

    st.title("🔗 Connect Social Account")

    platforms = ["Twitter", "Facebook", "Instagram", "LinkedIn"]
    selected_platform = st.selectbox("Select Platform", platforms)

    with st.form("connect_form"):
        username = st.text_input(f"{selected_platform} Username/Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Connect Account")

    if submitted:
        success, msg = connect_social_account(st.session_state.user_email, selected_platform, username, password)
        if success:
            st.success(msg)
        else:
            st.error(msg)

    if st.button("⬅️ Back to Dashboard"):
        go_to("dashboard")