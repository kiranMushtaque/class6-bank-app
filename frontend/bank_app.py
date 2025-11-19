
import streamlit as st
import requests
import time

st.set_page_config(page_title="National Bank of Pakistan", page_icon="Pakistan", layout="centered")

st.markdown("""
<style>
    .main {background: linear-gradient(to bottom, #006400, #008000);}
    .stApp {background: rgba(0,100,0,0.95);}
    h1 {color: white; text-align: center; font-size: 3.5rem; font-weight: bold; text-shadow: 3px 3px 10px black;}
    .stTextInput > div > div > input {font-size: 1.5rem; text-align: center;}
    .balance {font-size: 3rem; color: gold; font-weight: bold; text-align: center; background: rgba(0,0,0,0.5); padding: 20px; border-radius: 20px;}
    .success {font-size: 2rem; color: #FFD700; text-align: center;}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>NATIONAL BANK OF PAKISTAN</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center;color:white;'>Secure Digital Banking</h3>", unsafe_allow_html=True)

if "user" not in st.session_state:
    st.session_state.user = None

BASE_URL = "http://127.0.0.1:8000"

if not st.session_state.user:
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.markdown("### Secure Login")
        with st.form("login_form"):
            name = st.text_input("Full Name", placeholder="e.g. Alice")
            pin = st.text_input("4-Digit PIN", type="password", placeholder="••••", max_chars=4)
            submit = st.form_submit_button("Login to Account")
            
            if submit:
                if name and pin:
                    response = requests.post(f"{BASE_URL}/login", json={"name": name, "pin": pin})
                    if response.status_code == 200:
                        st.session_state.user = response.json()
                        st.success(f"Welcome back, {name}!")
                        st.balloons()
                        time.sleep(1.5)
                        st.rerun()                                
                    else:
                        st.error("Invalid name or PIN")
                else:
                    st.warning("Please fill both fields")

else:
    user = st.session_state.user
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.markdown(f"<div class='balance'>Balance<br>PKR {user['balance']:,.2f}</div>", unsafe_allow_html=True)
    
    st.markdown(f"<h2 style='color:white;text-align:center;'>Account: {user['name']} • ID: {user['id']}</h2>", unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["Deposit", "Transfer", "History"])
    
    with tab1:
        with st.form("deposit"):
            amount = st.number_input("Deposit Amount (PKR)", min_value=100, step=500)
            if st.form_submit_button("Deposit Money"):
                r = requests.post(f"{BASE_URL}/deposit/{user['id']}", json={"amount": amount})
                if r.status_code == 200:
                    st.session_state.user = r.json()
                    st.success("Deposit Successful!")
                    st.balloons()
                    st.rerun()                                
    
    with tab2:
        with st.form("transfer"):
            recipient = st.selectbox("Send to", ["Bob", "Ahmed", "Sara", "Alice"])
            if recipient == user["name"]:
                st.warning("Cannot send money to yourself!")
            else:
                amount = st.number_input("Transfer Amount (PKR)", min_value=100, step=500)
                if st.form_submit_button("Transfer Money"):
                    if amount > user['balance']:
                        st.error("Insufficient balance!")
                    else:
                        r = requests.post(f"{BASE_URL}/transfer/{user['id']}", json={"recipient_name": recipient, "amount": amount})
                        if r.status_code == 200:
                            st.session_state.user = r.json()
                            st.success("Transfer Successful!")
                            st.balloons()
                            st.rerun()                        # ← YEH CHANGE KIYA
    
    with tab3:
        try:
            history = requests.get(f"{BASE_URL}/history/{user['id']}").json()
            for entry in history:
                st.write(f"→ {entry}")
        except:
            st.write("No transactions yet")
    
    if st.button("Logout"):
        st.session_state.user = None
        st.rerun()