import streamlit as st

st.set_page_config(page_title="Trip Cost Planner",page_icon="🧳")

st.title("Trip Cost Planner")

st.markdown("***Planning a trip?***"
+ "\n*Find out how much you need for your adventure!*")


dest = st.text_input("Destination")
days = st.number_input("Trip length (in days)",min_value=0)
cost = st.number_input("Cost per day",min_value=0)

tCost = cost * days

st.header("Trip summary:")

if dest and days and cost:
    st.markdown(f"Destination: {dest}")
    st.markdown(f"Trip length: {dest}")
    st.markdown(f"Estimated trip cost: ${tCost}")
else:
    st.markdown("Enter all fields!")

