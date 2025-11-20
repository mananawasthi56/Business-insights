
import streamlit as st
import pandas as pd
from src.etl_pipeline import load_clean
st.set_page_config(page_title='Business Insights', layout='wide')
st.title('Data-Driven Business Insights Dashboard (Demo)')
df = load_clean('../data/sales_sample.csv')
st.metric('Total Sales', f"₹{df['sales'].sum():.2f}")
st.metric('Total Profit', f"₹{df['profit'].sum():.2f}")
st.subheader('Sales by Region')
st.write(df.groupby('region')['sales'].sum().reset_index())
monthly = df.groupby('month')['sales'].sum().reset_index()
st.line_chart(monthly.rename(columns={'month':'index'}).set_index('index'))
