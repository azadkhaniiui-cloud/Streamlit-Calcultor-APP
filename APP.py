import streamlit as st
import math

st.set_page_config(page_title="Calculator App", layout="centered")

st.title("🧮 Streamlit Calculator")

# Input
expression = st.text_input("Enter Expression (e.g., 2+3*5, sqrt(16), sin(30))")

# Safe eval functions
allowed_names = {
    "sqrt": math.sqrt,
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
    "log": math.log10,
    "ln": math.log,
    "pi": math.pi,
    "e": math.e,
    "pow": pow,
}

def calculate(expr):
    try:
        result = eval(expr, {"__builtins__": None}, allowed_names)
        return result
    except Exception as e:
        return f"Error: {e}"

# Button
if st.button("Calculate"):
    if expression:
        result = calculate(expression)
        st.success(f"Result: {result}")
    else:
        st.warning("Please enter an expression")

# Quick buttons
st.subheader("Quick Operations")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("π"):
        st.write(math.pi)

with col2:
    if st.button("e"):
        st.write(math.e)

with col3:
    if st.button("Clear"):
        st.experimental_rerun()
