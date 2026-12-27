import streamlit as st
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="ATM Simulator",
    page_icon="🏧",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    .stApp {
        background-color: #0e1726;
        color: white;
    }

    .main-title {
        text-align: center;
        color: #38bdf8;
        font-size: 45px;
        font-weight: bold;
    }

    .subtitle {
        text-align: center;
        color: #cbd5e1;
        font-size: 18px;
    }

    .balance-card {
        background: linear-gradient(135deg, #1e40af, #0891b2);
        padding: 25px;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 20px;
    }

    .stButton > button {
        width: 100%;
        border-radius: 12px;
        height: 48px;
        background-color: #2563eb;
        color: white;
        font-size: 17px;
        font-weight: bold;
    }

    .stButton > button:hover {
        background-color: #1d4ed8;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session variables
if "pin" not in st.session_state:
    st.session_state.pin = "1234"

if "balance" not in st.session_state:
    st.session_state.balance = 10000

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "history" not in st.session_state:
    st.session_state.history = []

if "page" not in st.session_state:
    st.session_state.page = "Home"


# Heading
st.markdown(
    '<div class="main-title">🏧 ATM Simulator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Secure Banking System</div>',
    unsafe_allow_html=True
)

st.divider()


# Transaction function
def add_transaction(operation, amount):
    st.session_state.history.append({
        "Date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "Transaction": operation,
        "Amount": amount,
        "Balance": st.session_state.balance
    })


# Login screen
if not st.session_state.logged_in:

    st.subheader("🔐 Customer Login")

    entered_pin = st.text_input(
        "Enter your 4-digit PIN",
        type="password",
        max_chars=4
    )

    if st.button("Login"):
        if entered_pin == st.session_state.pin:
            st.session_state.logged_in = True
            st.session_state.page = "Home"
            st.rerun()
        else:
            st.error("Incorrect PIN!")

    st.info("Default PIN: 1234")


# Main ATM interface
else:

    st.success("Login Successful!")

    # Balance card
    st.markdown(
        f"""
        <div class="balance-card">
            <h3>Available Balance</h3>
            <h1>₹{st.session_state.balance:,.2f}</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Main menu
    menu = st.radio(
        "Select an operation",
        [
            "Home",
            "Check Balance",
            "Withdraw Money",
            "Deposit Money",
            "Transaction History",
            "Change PIN",
            "Logout"
        ]
    )

    # Home
    if menu == "Home":
        st.subheader("Welcome to the ATM")
        st.write("Select an operation to continue.")

    # Check balance
    elif menu == "Check Balance":
        st.subheader("💰 Account Balance")
        st.success(
            f"Available Balance: ₹{st.session_state.balance:,.2f}"
        )

    # Withdraw money
    elif menu == "Withdraw Money":
        st.subheader("💵 Withdraw Money")

        amount = st.number_input(
            "Enter withdrawal amount",
            min_value=1,
            step=100
        )

        if st.button("Withdraw"):
            if amount > st.session_state.balance:
                st.error("Insufficient Balance!")
            else:
                st.session_state.balance -= amount

                add_transaction("Withdrawal", -amount)

                st.success(
                    f"Successfully withdrawn ₹{amount}"
                )

                st.rerun()

    # Deposit money
    elif menu == "Deposit Money":
        st.subheader("🏦 Deposit Money")

        amount = st.number_input(
            "Enter deposit amount",
            min_value=1,
            step=100
        )

        if st.button("Deposit"):
            st.session_state.balance += amount

            add_transaction("Deposit", amount)

            st.success(
                f"Successfully deposited ₹{amount}"
            )

            st.rerun()

    # Transaction history
    elif menu == "Transaction History":
        st.subheader("📜 Transaction History")

        if st.session_state.history:
            st.dataframe(
                st.session_state.history[::-1],
                use_container_width=True
            )
        else:
            st.info("No transactions available.")

    # Change PIN
    elif menu == "Change PIN":
        st.subheader("🔑 Change PIN")

        old_pin = st.text_input(
            "Enter old PIN",
            type="password",
            max_chars=4
        )

        new_pin = st.text_input(
            "Enter new PIN",
            type="password",
            max_chars=4
        )

        confirm_pin = st.text_input(
            "Confirm new PIN",
            type="password",
            max_chars=4
        )

        if st.button("Update PIN"):

            if old_pin != st.session_state.pin:
                st.error("Incorrect old PIN!")

            elif len(new_pin) != 4 or not new_pin.isdigit():
                st.error("PIN must contain 4 digits!")

            elif new_pin != confirm_pin:
                st.error("PINs do not match!")

            else:
                st.session_state.pin = new_pin
                st.success("PIN changed successfully!")

    # Logout
    elif menu == "Logout":

        if st.button("Confirm Logout"):
            st.session_state.logged_in = False
            st.rerun()


# Footer
st.divider()

st.markdown(
    "<p style='text-align:center; color:gray;'>"
    "Python ATM Simulator | Streamlit Project"
    "</p>",
    unsafe_allow_html=True
)
