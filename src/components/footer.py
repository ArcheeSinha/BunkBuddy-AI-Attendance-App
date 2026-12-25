import streamlit as st

def footer_home():
    
    logo_url = "https://res.cloudinary.com/nrutwagu/image/upload/f_auto,q_auto/BunkBuddy_Shh_Mascot_Logo"

    st.markdown(f"""
        <div style ="margin-top:2rem; display:flex; gap:6px; justify-content: center; items-align: center;">
        <p style="font-weight:bold; color:white"> Created with ❤️ by Bunk Buddy Team</p>
        
        </div>
    """, unsafe_allow_html=True)
def footer_dashboard():
    logo_url = "https://res.cloudinary.com/nrutwagu/image/upload/f_auto,q_auto/BunkBuddy_Shh_Mascot_Logo"
    
    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; items-align:center">
        <p style="font-weight:bold; color:black;"> Created with ❤️ by Bunk Buddy Team</p>  
        <img src='{logo_url}' style='max-height:25px' />
        </div>
                
                """, unsafe_allow_html=True)