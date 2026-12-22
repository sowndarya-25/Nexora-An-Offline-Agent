import streamlit as st


def show_professor_mode():

    st.title("NEXORA - Professor Mode")

    st.write(
        "Learn programming concepts with simple explanations, "
        "examples and important points."
    )

    topics = {
        "Python": {
            "explanation": "Python is a high-level programming language. "
                           "It is easy to learn and understand.",

            "example": "print('Hello World')",

            "points": [
                "Python is easy to read.",
                "Python supports object-oriented programming.",
                "Python is used in AI, ML and Data Science."
            ]
        },

        "Variables": {
            "explanation": "A variable is a name used to store data.",

            "example": "name = 'Sandhya'\nage = 21",

            "points": [
                "Variables store values.",
                "Python does not require variable type declaration.",
                "Variable names should be meaningful."
            ]
        },

        "Loops": {
            "explanation": "Loops are used to execute a block of code "
                           "repeatedly.",

            "example": "for i in range(5):\n    print(i)",

            "points": [
                "Python has for and while loops.",
                "Loops reduce repeated code.",
                "Break can stop a loop."
            ]
        },

        "Functions": {
            "explanation": "A function is a reusable block of code "
                           "that performs a specific task.",

            "example": "def greet():\n    print('Hello')\n\ngreet()",

            "points": [
                "Functions are created using def.",
                "Functions improve code reusability.",
                "Return statements send values."
            ]
        }
    }

    selected_topic = st.selectbox(
        "Choose a topic to learn:",
        list(topics.keys())
    )

    topic = topics[selected_topic]

    st.subheader("Simple Explanation")
    st.info(topic["explanation"])

    st.subheader("Python Example")
    st.code(topic["example"], language="python")

    st.subheader("Important Points")

    for point in topic["points"]:
        st.write("✅", point)

    st.success("Professor Mode lesson completed!")
