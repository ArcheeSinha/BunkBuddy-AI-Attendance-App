import os
import streamlit as st
from supabase import create_client, Client

try:
    supabase_url = st.secrets.get("SUPABASE_URL") or os.environ.get("SUPABASE_URL")
    supabase_key = st.secrets.get("SUPABASE_KEY") or os.environ.get("SUPABASE_KEY")
except Exception:
    supabase_url = os.environ.get("SUPABASE_URL")
    supabase_key = os.environ.get("SUPABASE_KEY")

if not supabase_url or not supabase_key:
    st.error("Supabase credentials are missing. Please configure SUPABASE_URL and SUPABASE_KEY in Streamlit secrets.")
    st.stop()

supabase: Client = create_client(supabase_url, supabase_key)
