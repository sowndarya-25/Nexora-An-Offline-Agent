import streamlit as st

from mindmap_viewer import show_mindmap_viewer

st.set_page_config(
    page_title="NEXORA Mind Map",
    layout="wide"
)

show_mindmap_viewer()