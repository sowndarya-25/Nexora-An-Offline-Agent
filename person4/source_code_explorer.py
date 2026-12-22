import streamlit as st


def show_source_code_explorer():

    st.title("NEXORA - Source Code Explorer")

    st.write(
        "Explore Python source code and understand "
        "programming concepts easily."
    )

    code_examples = {
        "Hello World": """
print("Hello World")
""",

        "Variables": """
name = "Sandhya"
age = 21

print(name)
print(age)
""",

        "If Else": """
marks = 75

if marks >= 35:
    print("Pass")
else:
    print("Fail")
""",

        "For Loop": """
for i in range(1, 6):
    print(i)
""",

        "Function": """
def greet():
    print("Welcome to NEXORA")

greet()
"""
    }

    selected_code = st.selectbox(
        "Select a Python program:",
        list(code_examples.keys())
    )

    code = code_examples[selected_code]

    st.subheader("Source Code")

    st.code(code, language="python")

    st.subheader("Code Explanation")

    explanations = {
        "Hello World": "The print() function displays text on the screen.",

        "Variables": "Variables store information such as names and numbers.",

        "If Else": "If-else statements make decisions based on conditions.",

        "For Loop": "A for loop executes a block of code repeatedly.",

        "Function": "Functions are reusable blocks of Python code."
    }

    st.info(explanations[selected_code])

    if st.button("Show Program Output"):

        import io
        from contextlib import redirect_stdout

        output = io.StringIO()

        try:
            with redirect_stdout(output):
                exec(code, {"__builtins__": __builtins__})

            st.subheader("Program Output")
            st.code(output.getvalue())

        except Exception as error:
            st.error(f"Execution Error: {error}")

    st.success("Source Code Explorer is ready!")
