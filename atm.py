import streamlit as st
from datetime import datetime

# ---------- Initial Data ----------
if "balance" not in st.session_state:
    st.session_state.balance = 10000

if "transactions" not in st.session_state:
    st.session_state.transactions = []

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

CORRECT_PIN = "6969"

# ---------- Functions ----------
def add_transaction(txn_type, amount):
    st.session_state.transactions.append({
        "Type": txn_type,
        "Amount": amount,
        "Time": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "Balance": st.session_state.balance
    })

# ---------- UI ----------
st.title("🏧 Simple ATM Machine")

# ---------- Login ----------
if not st.session_state.authenticated:
    st.subheader("🔐 ATM Login")
    pin = st.text_input("Enter 4-digit PIN", type="password")

    if st.button("Login"):
        if pin == CORRECT_PIN:
            st.session_state.authenticated = True
            st.success("Login Successful")
        else:
            st.error("Incorrect PIN")

# ---------- ATM Menu ----------
if st.session_state.authenticated:

    st.sidebar.header("ATM Menu")
    option = st.sidebar.radio(
        "Choose an operation",
        ("Check Balance", "Withdraw Money", "Deposit Money", "Transaction History", "Logout")
    )

    # ---------- Check Balance ----------
    if option == "Check Balance":
        st.subheader("💰 Account Balance")
        st.success(f"Current Balance: ₹{st.session_state.balance}")

    # ---------- Withdraw Money ----------
    elif option == "Withdraw Money":
        st.subheader("🏧 Withdraw Money")
        withdraw_amount = st.number_input("Enter amount", min_value=1, step=100)

        if st.button("Withdraw"):
            if withdraw_amount <= st.session_state.balance:
                st.session_state.balance -= withdraw_amount
                add_transaction("Withdraw", withdraw_amount)
                st.success(f"₹{withdraw_amount} withdrawn successfully")
            else:
                st.error("Insufficient balance")

    # ---------- Deposit Money ----------
    elif option == "Deposit Money":
        st.subheader("💵 Deposit Money")
        deposit_amount = st.number_input("Enter amount", min_value=1, step=100)

        if st.button("Deposit"):
            st.session_state.balance += deposit_amount
            add_transaction("Deposit", deposit_amount)
            st.success(f"₹{deposit_amount} deposited successfully")

    # ---------- Transaction History ----------
    elif option == "Transaction History":
        st.subheader("📄 Transaction Details")

        if st.session_state.transactions:
            st.table(st.session_state.transactions)
        else:
            st.info("No transactions available")

    # ---------- Logout ----------
    elif option == "Logout":
        st.session_state.authenticated = False
        st.success("Logged out successfully")
