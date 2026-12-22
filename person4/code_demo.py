import streamlit as st

from code_interaction import show_code_interaction

st.set_page_config(
    page_title="NEXORA Code Interaction",
    layout="wide"
)

show_code_interaction()