import streamlit as st
import pandas as pd
import numpy as np

st.title("Discount Calculator")

price = st.number_input("Enter the original price:", min_value=0.0)
discount = st.slider("Enter the discount percentage:", 0, 100, 20)

if st.button("Calculate Final Price"):

    final_price = price - (price * discount / 100)

    st.success(f"The final price after a {discount}% discount is: ${final_price}")

    st.subheader("Price comparison")

    table_data = [
        ["Before discount", price],
        ["After discount", final_price]
    ]

    st.table(table_data)