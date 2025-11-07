import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(page_title="SMMS", page_icon="🌐", layout="centered")

# --- SESSION STATE SETUP ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_email" not in st.session_state:
    st.session_state.user_email = ""
if "current_page" not in st.session_state:
    st.session_state.current_page = "login"  # default

# --- PAGE ROUTING FUNCTION ---
def go_to(page):
    st.session_state.current_page = page
    st.rerun()

# --- ROUTING LOGIC ---
if st.session_state.logged_in:
    go_to("dashboard")

if st.session_state.current_page == "login":
    st.switch_page("pages/2_🔐_User_Login.py")
elif st.session_state.current_page == "register":
    st.switch_page("pages/1_📝_User_Registration.py")
elif st.session_state.current_page == "forgot":
    st.switch_page("pages/3_🔁_Forgot_Password.py")
elif st.session_state.current_page == "dashboard":
    st.switch_page("pages/4_📊_Dashboard.py")
