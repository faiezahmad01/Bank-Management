import streamlit as st
from main import Bank

# -----------------------------------
# Page Configuration
# -----------------------------------

st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="wide"
)

bank = Bank()

# -----------------------------------
# Session State
# -----------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "account_no" not in st.session_state:
    st.session_state.account_no = ""

if "pin" not in st.session_state:
    st.session_state.pin = ""

# -----------------------------------
# Custom CSS
# -----------------------------------

st.markdown("""
<style>

.main{
    background:#f5f7fb;
}

.block-container{
    padding-top:2rem;
}

.bank-title{
    text-align:center;
    color:#003366;
    font-size:42px;
    font-weight:bold;
}

.card{
    background:white;
    padding:20px;
    border-radius:12px;
    box-shadow:0px 0px 12px rgba(0,0,0,.12);
}

.success-card{
    background:#dff6dd;
    padding:18px;
    border-radius:10px;
}

.info-card{
    background:#eef5ff;
    padding:18px;
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h1 class='bank-title'>🏦 Bank Management System</h1>",
    unsafe_allow_html=True
)

# -----------------------------------
# Sidebar
# -----------------------------------

st.sidebar.title("🏦 Banking Menu")

# -----------------------------------
# Not Logged In
# -----------------------------------

if not st.session_state.logged_in:

    option = st.sidebar.radio(
        "Choose Option",
        [
            "Login",
            "Create Account"
        ]
    )

    # ===========================================
    # LOGIN
    # ===========================================

    if option == "Login":

        st.subheader("🔐 Login")

        acc = st.text_input("Account Number")

        pin = st.text_input(
            "PIN",
            type="password"
        )

        if st.button("Login", use_container_width=True):

            user = bank.authenticate(acc, pin)

            if user:

                st.session_state.logged_in = True
                st.session_state.account_no = acc
                st.session_state.pin = pin

                st.success("Login Successful")

                st.rerun()

            else:

                st.error("Invalid Account Number or PIN")

    # ===========================================
    # CREATE ACCOUNT
    # ===========================================

    elif option == "Create Account":

        st.subheader("🆕 Create Account")

        name = st.text_input("Full Name")

        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            step=1
        )

        email = st.text_input("Email")

        pin = st.text_input(
            "4 Digit PIN",
            type="password"
        )

        if st.button(
            "Create Account",
            use_container_width=True
        ):

            success, message = bank.create_account(
                name,
                age,
                email,
                pin
            )

            if success:

                st.success("Account Created Successfully")

                st.info(
                    f"Your Account Number:\n\n{message}"
                )

            else:

                st.error(message)

# -----------------------------------
# Logged In Area
# -----------------------------------

else:

    details = bank.get_details(
        st.session_state.account_no,
        st.session_state.pin
    )

    st.sidebar.success(
        f"Welcome\n{details['name']}"
    )

    menu = st.sidebar.radio(

        "Services",

        [
            "Dashboard",
            "Deposit",
            "Withdraw",
            "Transfer",
            "Balance Enquiry",
            "Account Details",
            "Update Details",
            "Change PIN",
            "Transaction History",
            "Delete Account",
            "Logout"
        ]

    )

    # ===========================================
    # DASHBOARD
    # ===========================================

    if menu == "Dashboard":

        st.subheader("📊 Dashboard")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Account Number",
                details["account_no"]
            )

            st.metric(
                "Account Holder",
                details["name"]
            )

        with col2:

            st.metric(
                "Balance",
                f"₹ {details['balance']:.2f}"
            )

            st.metric(
                "Email",
                details["email"]
            )
    # ===========================================
    # DEPOSIT
    # ===========================================

    elif menu == "Deposit":

        st.subheader("💰 Deposit Money")

        amount = st.number_input(
            "Enter Amount",
            min_value=1.0,
            step=1.0,
            format="%.2f"
        )

        if st.button("Deposit", use_container_width=True):

            success, message = bank.deposit(
                st.session_state.account_no,
                st.session_state.pin,
                amount
            )

            if success:
                st.success(message)
                st.balloons()
            else:
                st.error(message)

    # ===========================================
    # WITHDRAW
    # ===========================================

    elif menu == "Withdraw":

        st.subheader("💸 Withdraw Money")

        amount = st.number_input(
            "Enter Amount",
            min_value=1.0,
            step=1.0,
            format="%.2f",
            key="withdraw_amount"
        )

        if st.button("Withdraw", use_container_width=True):

            success, message = bank.withdraw(
                st.session_state.account_no,
                st.session_state.pin,
                amount
            )

            if success:
                st.success(message)
            else:
                st.error(message)

    # ===========================================
    # TRANSFER MONEY
    # ===========================================

    elif menu == "Transfer":

        st.subheader("🔄 Transfer Money")

        receiver = st.text_input(
            "Receiver Account Number"
        )

        amount = st.number_input(
            "Transfer Amount",
            min_value=1.0,
            step=1.0,
            format="%.2f",
            key="transfer_amount"
        )

        if st.button("Transfer", use_container_width=True):

            success, message = bank.transfer(

                st.session_state.account_no,

                st.session_state.pin,

                receiver,

                amount

            )

            if success:
                st.success(message)
            else:
                st.error(message)

    # ===========================================
    # BALANCE ENQUIRY
    # ===========================================

    elif menu == "Balance Enquiry":

        st.subheader("💳 Balance Enquiry")

        success, balance = bank.get_balance(

            st.session_state.account_no,

            st.session_state.pin

        )

        if success:

            st.metric(
                "Available Balance",
                f"₹ {balance:.2f}"
            )

        else:

            st.error(balance)

    # ===========================================
    # ACCOUNT DETAILS
    # ===========================================

    elif menu == "Account Details":

        st.subheader("👤 Account Details")

        info = bank.get_details(

            st.session_state.account_no,

            st.session_state.pin

        )

        if info:

            col1, col2 = st.columns(2)

            with col1:

                st.text_input(
                    "Name",
                    value=info["name"],
                    disabled=True
                )

                st.text_input(
                    "Email",
                    value=info["email"],
                    disabled=True
                )

            with col2:

                st.text_input(
                    "Account Number",
                    value=info["account_no"],
                    disabled=True
                )

                st.text_input(
                    "Age",
                    value=str(info["age"]),
                    disabled=True
                )

            st.metric(
                "Current Balance",
                f"₹ {info['balance']:.2f}"
            )

    # ===========================================
    # UPDATE DETAILS
    # ===========================================

    elif menu == "Update Details":

        st.subheader("✏️ Update Details")

        info = bank.get_details(

            st.session_state.account_no,

            st.session_state.pin

        )

        new_name = st.text_input(
            "New Name",
            value=info["name"]
        )

        new_email = st.text_input(
            "New Email",
            value=info["email"]
        )

        if st.button(
            "Update Details",
            use_container_width=True
        ):

            success, message = bank.update_details(

                st.session_state.account_no,

                st.session_state.pin,

                new_name,

                new_email

            )

            if success:

                st.success(message)

            else:

                st.error(message)
    # ===========================================
    # CHANGE PIN
    # ===========================================

    elif menu == "Change PIN":

        st.subheader("🔐 Change PIN")

        old_pin = st.text_input(
            "Current PIN",
            type="password"
        )

        new_pin = st.text_input(
            "New 4-Digit PIN",
            type="password"
        )

        confirm_pin = st.text_input(
            "Confirm New PIN",
            type="password"
        )

        if st.button(
            "Change PIN",
            use_container_width=True
        ):

            if new_pin != confirm_pin:

                st.error("New PIN and Confirm PIN do not match.")

            else:

                success, message = bank.change_pin(

                    st.session_state.account_no,

                    old_pin,

                    new_pin

                )

                if success:

                    # Update session PIN
                    st.session_state.pin = new_pin

                    st.success(message)

                else:

                    st.error(message)

    # ===========================================
    # TRANSACTION HISTORY
    # ===========================================

    elif menu == "Transaction History":

        st.subheader("📜 Transaction History")

        transactions = bank.get_transactions(

            st.session_state.account_no,

            st.session_state.pin

        )

        if not transactions:

            st.info("No transactions found.")

        else:

            # Show latest transaction first
            for txn in reversed(transactions):

                with st.container():

                    st.markdown("---")

                    col1, col2 = st.columns([3, 1])

                    with col1:

                        st.markdown(f"### {txn['type']}")

                        if "to" in txn:
                            st.write(f"**To:** {txn['to']}")

                        if "from" in txn:
                            st.write(f"**From:** {txn['from']}")

                        st.write(f"**Time:** {txn['time']}")

                    with col2:

                        st.metric(
                            "Amount",
                            f"₹ {txn['amount']:.2f}"
                        )

                        st.caption(
                            f"Balance: ₹ {txn['balance']:.2f}"
                        )

    # ===========================================
    # DELETE ACCOUNT
    # ===========================================

    elif menu == "Delete Account":

        st.subheader("❌ Delete Account")

        st.warning(
            "This action is permanent and cannot be undone."
        )

        confirm = st.checkbox(
            "I understand that my account will be permanently deleted."
        )

        pin = st.text_input(
            "Enter PIN",
            type="password"
        )

        if st.button(
            "Delete My Account",
            use_container_width=True
        ):

            if not confirm:

                st.error("Please confirm before deleting your account.")

            else:

                success, message = bank.delete_account(

                    st.session_state.account_no,

                    pin

                )

                if success:

                    st.success(message)

                    st.session_state.logged_in = False
                    st.session_state.account_no = ""
                    st.session_state.pin = ""

                    st.rerun()

                else:

                    st.error(message)

    # ===========================================
    # LOGOUT
    # ===========================================

    elif menu == "Logout":

        st.session_state.logged_in = False
        st.session_state.account_no = ""
        st.session_state.pin = ""

        st.success("Logged out successfully.")

        st.rerun()