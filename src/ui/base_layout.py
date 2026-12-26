import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
# asdasd
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height: 1.15 !important;
                margin-bottom: 0.5rem !important;
                color: #1E293B;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }

            /* Input field labels */
            div[data-testid="stWidgetLabel"] label,
            div[data-testid="stWidgetLabel"] p,
            .stTextInput label,
            .stTextInput label p {
                color: #000000 !important;
                font-weight: 500 !important;
            }

            /* Input box styling (normal, focus, disabled, autofill) */
            div[data-testid="stTextInput"] div[data-baseweb="input"],
            div[data-testid="stTextArea"] div[data-baseweb="textarea"],
            div[data-testid="stNumberInput"] div[data-baseweb="input"] {
                background-color: #FFFFFF !important;
                border: 1px solid #D1D5DB !important;
                border-radius: 0.75rem !important;
                min-height: 2.75rem !important;
                padding: 0.15rem 0.5rem !important;
                transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
            }

            div[data-testid="stTextInput"] div[data-baseweb="input"] > div,
            div[data-testid="stTextArea"] div[data-baseweb="textarea"] > div,
            div[data-testid="stNumberInput"] div[data-baseweb="input"] > div {
                background-color: #FFFFFF !important;
            }

            div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within,
            div[data-testid="stTextArea"] div[data-baseweb="textarea"]:focus-within,
            div[data-testid="stNumberInput"] div[data-baseweb="input"]:focus-within {
                border-color: #5865F2 !important;
                box-shadow: 0 0 0 3px rgba(235, 69, 158, 0.22) !important;
            }

            div[data-testid="stTextInput"] input,
            div[data-testid="stTextArea"] textarea,
            div[data-testid="stNumberInput"] input {
                background-color: #FFFFFF !important;
                color: #000000 !important;
                caret-color: #000000 !important;
                -webkit-text-fill-color: #000000 !important;
                font-family: 'Outfit', sans-serif !important;
            }

            div[data-testid="stTextInput"] input::placeholder,
            div[data-testid="stTextArea"] textarea::placeholder,
            div[data-testid="stNumberInput"] input::placeholder {
                color: #808080 !important;
                -webkit-text-fill-color: #808080 !important;
                opacity: 1 !important;
            }

            div[data-testid="stTextInput"] input:-webkit-autofill,
            div[data-testid="stTextInput"] input:-webkit-autofill:hover,
            div[data-testid="stTextInput"] input:-webkit-autofill:focus {
                -webkit-box-shadow: 0 0 0 1000px #FFFFFF inset !important;
                -webkit-text-fill-color: #000000 !important;
                transition: background-color 5000s ease-in-out 0s;
            }

            div[data-testid="stTextInput"] input:disabled,
            div[data-testid="stTextInput"] div[data-baseweb="input"]:has(input:disabled) {
                background-color: #F3F4F6 !important;
                color: #6B7280 !important;
                -webkit-text-fill-color: #6B7280 !important;
                border-color: #E5E7EB !important;
                cursor: not-allowed !important;
            }

            /* Password visibility toggle icon */
            div[data-baseweb="input"] button {
                background-color: transparent !important;
                color: #4B5563 !important;
                padding: 0 0.4rem !important;
                border-radius: 0.5rem !important;
                transform: none !important;
            }

            div[data-baseweb="input"] button:hover {
                transform: none !important;
                color: #1F2937 !important;
            }

            div[data-baseweb="input"] button svg {
                fill: #4B5563 !important;
                color: #4B5563 !important;
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}
        </style>  

                """
            ,unsafe_allow_html=True)