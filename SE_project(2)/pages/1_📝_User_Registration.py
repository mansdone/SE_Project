import streamlit as st
from utils.api_mock import register_user
from utils.validators import is_valid_email, is_strong_password

st.title("📝 Create an Account")

with st.form("register_form"):
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    confirm = st.text_input("Confirm Password", type="password")
    submitted = st.form_submit_button("Register")

if submitted:
    if not is_valid_email(email):
        st.error("Invalid email format.")
    elif not is_strong_password(password):
        st.error("Password must be at least 6 characters.")
    elif password != confirm:
        st.error("Passwords do not match.")
    else:
        success, msg = register_user(email, password)
        if success:
            st.success(msg)
            st.info("Redirecting to login...")
            st.session_state.current_page = "login"
            st.rerun()
        else:
            st.error(msg)

if st.button("⬅️ Back to Login"):
    st.session_state.current_page = "login"
    st.rerun()
