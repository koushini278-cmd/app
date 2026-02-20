import streamlit as st

st.set_page_config(page_title="My First App", layout="centered")

st.title("🎉 Welcome to My Streamlit App")

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello {koushini}! 👋")

num1 = st.number_input("Enter first number", value=0)
num2 = st.number_input("Enter second number", value=0)

if st.button("Add"):
    st.write("Result =", num1 + num2)