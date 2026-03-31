import httpx
import streamlit as st

class ApiClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url

    def get(self, endpoint: str, params: dict = None):
        try:
            response = httpx.get(f"{self.base_url}{endpoint}", params=params, timeout=10.0)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            st.error(f"Fetch Error: {e}")
            return None

    def post(self, endpoint: str, data: dict):
        try:
            response = httpx.post(f"{self.base_url}{endpoint}", json=data, timeout=60.0)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            st.error(f"Execution Error: {e}")
            return None

api_client = ApiClient()