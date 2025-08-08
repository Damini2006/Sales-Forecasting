import streamlit as st
import pandas as pd
import requests
import plotly.express as pl

st.set_page_config(page_title="Sales Forecasting and Inventory Management", layout="wide")
st.title("Sales forecasting")

tab1, tab2, tab3 = st.tabs(["Forecasting", "Inventory Management", "Sentiment Analysis"])
with tab1:

    st.header("📈 Future Sales Forecasting")

    product_id = st.text_input("Enter Product ID for Forecasting:")

    if st.button("Get Forecast"):
        res = requests.get(f"http://127.0.0.1:8000/forecast/{product_id}")
        if res.status_code == 200:
            df = pd.DataFrame(res.json())  
            st.success("Forecast Data Loaded Successfully!")
            fig = pl.line(df, x="ds", y="yhat", title="📊 Next 30 Days Forecast")
            st.plotly_chart(fig)
        else:
            st.error("Failed to fetch forecast. Please check Product ID.")
with tab2:
    st.header("Inventoty Details")
    prdid=st.text_input("Enter the product_id")
    if (st.button("Give inventory Details")):
        res=requests.get(f"http://127.0.0.1:8000/forecast/{prdid}")
        response=res.json()
        st.write(f"Product_Id: {prdid}")
        st.write(f"Current Quantity : {response[0]['Current Quantity']}")
        st.write(f"Daily Average: {response[0]['Daily Avg']}")
        st.write(f"Reorder Quantity: {response[0]['Reorder Quantity']}")


