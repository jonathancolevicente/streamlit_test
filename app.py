import streamlit as st

st.title("Test App)")
st.write("This is a test app for Streamlit.")

name = st.text_input("Enter your name:")
if name:
    st.success(f"Hello, {name}!")
