import streamlit as st

from flowchart_viewer import show_flowchart_viewer

st.set_page_config(
    page_title="NEXORA Flowchart Viewer",
    page_icon="🔷",
    layout="wide"
)

show_flowchart_viewer()