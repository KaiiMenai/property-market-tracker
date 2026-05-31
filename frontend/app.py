import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Property Market Tracker", page_icon="📈", layout="wide")
st.title("📈 Real Estate Property Market Tracker")
st.markdown("---")

BACKEND_URL = "http://127.0.0.1:8000"

st.sidebar.header("🎯 Filter Options")
city_input = st.sidebar.text_input("Filter by City (e.g., Dublin)", value="")

def fetch_properties(city=None):
    try:
        url = f"{BACKEND_URL}/properties"
        params = {"city": city} if city else {}
        response = requests.get(url, params=params)
        if response.status_code == 200: return response.json()
    except requests.exceptions.ConnectionError:
        st.error("❌ Could not connect to backend server. Make sure FastAPI is running!")
    return []

def fetch_analytics():
    try:
        response = requests.get(f"{BACKEND_URL}/analytics/summary")
        if response.status_code == 200: return response.json()
    except requests.exceptions.ConnectionError: return []
    return []

analytics_data = fetch_analytics()
if analytics_data:
    st.subheader("📊 Market Insights by Region")
    cols = st.columns(len(analytics_data))
    for idx, market in enumerate(analytics_data):
        with cols[idx]:
            st.metric(
                label=f"Avg Price in {market['city']}", 
                value=f"€{market['average_price']:,.2f}",
                delta=f"{market['total_listings']} listings"
            )

st.markdown("---")
st.subheader("🏠 Current Real Estate Listings")
properties = fetch_properties(city=city_input if city_input else None)

if properties:
    df = pd.DataFrame(properties)
    df_display = df[['id', 'title', 'city', 'bedrooms', 'bathrooms']].copy()
    st.dataframe(df_display, use_container_width=True)
else:
    st.warning("No listings found matching the criteria.")