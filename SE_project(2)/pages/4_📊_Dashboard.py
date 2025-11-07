import streamlit as st

st.title("📊 SMMS Dashboard")

if "user_email" in st.session_state and st.session_state.user_email:
    st.write(f"Welcome, **{st.session_state.user_email}** 👋")
else:
    st.warning("You are not logged in.")
    st.session_state.current_page = "login"
    st.rerun()

st.write("Here’s where your social media analytics and post scheduler will appear.")

if st.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.session_state.user_email = ""
    st.session_state.current_page = "login"
    st.rerun()
