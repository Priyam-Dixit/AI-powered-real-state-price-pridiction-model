import streamlit as st

st.title("Payment Page")
st.write("Pay $50 to access the ML Model")

if st.button("Pay Now"):
    st.session_state["paid"] = True
    st.success("Payment Successful ✅")
    st.write("You can now access the ML Model page.")

