import streamlit as st
from utils.api_mock import login_user
from utils.validators import is_valid_email

st.title("🔐 User Login")

with st.form("login_form"):
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Login")

if submitted:
    if not is_valid_email(email):
        st.error("Invalid email format.")
    else:
        success, msg = login_user(email, password)
        if success:
            st.session_state.logged_in = True
            st.session_state.user_email = email
            st.session_state.current_page = "dashboard"
            st.rerun()
        else:
            st.error(msg)

col1, col2 = st.columns(2)
with col1:
    if st.button("📝 Register"):
        st.session_state.current_page = "register"
        st.rerun()
with col2:
    if st.button("Forgot Password?"):
        st.session_state.current_page = "forgot"
        st.rerun()
