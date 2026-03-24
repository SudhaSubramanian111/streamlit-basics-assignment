import streamlit as st
import pandas as pd

#Task 1 — Build the App

st.title("Sales Application")
st.subheader("This is a Sales application created for the non technical manager")
data = {
    'Product': ['iPhone 15', 'MacBook Pro', 'AirPods Pro', 'iPad Air', 'Apple Watch',
                'iPhone 15', 'MacBook Pro', 'AirPods Pro', 'iPad Air', 'Apple Watch'],
    'Category': ['Electronics', 'Electronics', 'Electronics', 'Electronics', 'Wearables',
                 'Electronics', 'Electronics', 'Electronics', 'Electronics', 'Wearables'],
    'Sales': [1200, 850, 3200, 650, 1800,
              1400, 950, 3500, 750, 2000]
}

df=pd.DataFrame(data)
selectedcat = st.sidebar.selectbox(
   "Filter by category:",
   options=df["Category"].unique()
)

filtered = df[df["Category"] == selectedcat]

st.dataframe(filtered, use_container_width=True)

#Task 2 — Add a Sidebar

st.line_chart(filtered.set_index('Product')['Sales'])
