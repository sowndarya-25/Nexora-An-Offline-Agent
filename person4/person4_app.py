import streamlit as st

from code_interaction import show_code_interaction
from flowchart_viewer import show_flowchart_viewer
from mindmap_viewer import show_mindmap_viewer
from learning_summary import show_learning_summary
from professor_mode import show_professor_mode
from quiz_interface import show_quiz_interface
from source_code_explorer import show_source_code_explorer


st.set_page_config(
    page_title="NEXORA - Person 4",
    page_icon="🚀",
    layout="wide"
)

st.sidebar.title("NEXORA")
st.sidebar.write("Code Interaction and Visualization")

menu = st.sidebar.radio(
    "Select Module",
    [
        "Home",
        "Code Interaction",
        "Flowchart Viewer",
        "Mind Map Viewer",
        "Learning Summary",
        "Professor Mode",
        "Quiz Interface",
        "Source Code Explorer"
    ]
)

if menu == "Home":

    st.title("Welcome to NEXORA")

    st.subheader("Code Interaction and Visualization")

    st.write(
        "Learn programming through interactive code, "
        "flowcharts, mind maps and quizzes."
    )

    st.info("Select a module from the left sidebar.")

elif menu == "Code Interaction":
    show_code_interaction()

elif menu == "Flowchart Viewer":
    show_flowchart_viewer()

elif menu == "Mind Map Viewer":
    show_mindmap_viewer()

elif menu == "Learning Summary":
    show_learning_summary()

elif menu == "Professor Mode":
    show_professor_mode()

elif menu == "Quiz Interface":
    show_quiz_interface()

elif menu == "Source Code Explorer":
    show_source_code_explorer()