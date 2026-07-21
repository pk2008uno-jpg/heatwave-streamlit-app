import streamlit as st
import requests

# 1. Your raw GitHub Gist URL holding the live Kaggle link
GIST_RAW_URL = "https://gist.githubusercontent.com/pk2008uno-jpg/168e25ac08dca9e0876eb551b92d35a8/raw/backend_url.txt"

@st.cache_data(ttl=60)
def get_kaggle_backend_url():
    """Fetches the live Kaggle Ngrok URL from your GitHub Gist"""
    try:
        response = requests.get(GIST_RAW_URL)
        return response.text.strip()
    except Exception as e:
        st.error(f"Failed to fetch backend URL: {e}")
        return None

# 2. Fetch the live URL
backend_url = get_kaggle_backend_url()

st.title("EMS Heatwave Command Engine")

# 3. Test Connection Button
if st.button("Check Backend Status"):
    if backend_url:
        try:
            res = requests.get(backend_url)
            st.success("Connected to Kaggle successfully!")
            st.json(res.json())
        except Exception as e:
            st.error(f"Could not reach Kaggle at {backend_url}: {e}")
    else:
        st.warning("No backend URL found in Gist.")