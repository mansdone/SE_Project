import streamlit as st
import importlib

# --- CONFIG ---
st.set_page_config(page_title="SMMS", page_icon="🌐", layout="centered")

# --- SESSION SETUP ---
if "page" not in st.session_state:
    st.session_state.page = "login"
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_email" not in st.session_state:
    st.session_state.user_email = None

# --- ROUTE FUNCTION ---
def go_to(page_name):
    st.session_state.page = page_name
    st.rerun()

# --- PAGE ROUTING LOGIC ---
def show_page():
    if st.session_state.page == "register":
        importlib.import_module("_pages.1_📝_User_Registration").show(go_to)
    elif st.session_state.page == "forgot":
        importlib.import_module("_pages.3_🔁_Forgot_Password").show(go_to)
    elif st.session_state.page == "dashboard":
        importlib.import_module("_pages.4_📊_Dashboard").show(go_to)
    elif st.session_state.page == "connect":
        importlib.import_module("_pages.5_🔗_Connect_Social").show(go_to)
    elif st.session_state.page == "disconnect":
        importlib.import_module("_pages.6_❌_Disconnect_Social").show(go_to)
    elif st.session_state.page == "view":
        importlib.import_module("_pages.7_👥_View_Social").show(go_to)
    else:
        importlib.import_module("_pages.2_🔐_User_Login").show(go_to)

# --- RENDER ---
show_page()
