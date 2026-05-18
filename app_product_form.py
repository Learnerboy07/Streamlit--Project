import streamlit as st
st.title("Product Form")
st.sidebar.header("Product Information")
product_name = st.sidebar.text_input("Product Name")
category = st.sidebar.selectbox("Category", ["Electronics", "Clothing", "Books", "Home"])
price = st.sidebar.number_input("Price", min_value=0.0)
add_product = st.sidebar.button("Add Product")
if add_product:
    st.success(f"Product '{product_name}' added successfully!")
    st.write(f"**Category:** {category}")
    st.write(f"**Price:** ${price:.2f}")