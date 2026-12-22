import streamlit as st


def show_learning_summary():

    st.title("NEXORA - Learning Summary")

    st.write(
        "Understand and revise important programming concepts easily."
    )

    topics = {
        "Python Basics": [
            "Variables store data.",
            "Data types define the type of values.",
            "Operators perform calculations."
        ],

        "Conditional Statements": [
            "if checks a condition.",
            "elif checks another condition.",
            "else executes when conditions are false."
        ],

        "Loops": [
            "for loop repeats over a sequence.",
            "while loop repeats while a condition is true.",
            "break stops a loop."
        ],

        "Functions": [
            "Functions organize reusable code.",
            "def keyword defines a function.",
            "return sends a result."
        ],

        "Object Oriented Programming": [
            "Class is a blueprint.",
            "Object is an instance of a class.",
            "Inheritance allows code reuse."
        ]
    }

    selected_topic = st.selectbox(
        "Select a topic",
        list(topics.keys())
    )

    st.subheader(selected_topic)

    for point in topics[selected_topic]:
        st.write("✅", point)

    st.success("Learning summary displayed successfully!")
