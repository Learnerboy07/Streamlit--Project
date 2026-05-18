import streamlit as st

st.write("Hello, Streamlit!")
st.title("My First Streamlit App")  
st.header("This is a header")
st.subheader("This is a subheader")
st.text("Ujjwal is a Boss.")
if st.button("Click me"):
    st.write("Button clicked!")
name = st.text_input("ujjjwal:")
if name:
    st.write(f"Hello, {name}!")
option = st.selectbox("Choose a number", [1, 2, 3, 4, 5])
st.write(f"You selected: {option}")
if st.checkbox("I agree!"):
    st.write("Thank you for agreeing!")
