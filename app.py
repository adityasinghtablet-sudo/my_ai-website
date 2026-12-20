import streamlit as st

st.title("My First AI Website")

st.write("Welcome to my AI website!")

question = st.text_input("Ask me anything")

if question:
    st.write("You asked:", question)
