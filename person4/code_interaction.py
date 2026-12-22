
import streamlit as st


def show_code_interaction():

    st.title("NEXORA - Code to Diagram")
    st.write("Understand program logic by connecting diagrams with source code.")

    code_examples = {
        "Start": "def main():\n    print('Program Started')",

        "Input": "num = int(input('Enter a number: '))",

        "Condition": "if num >= 50:\n    print('Pass')\nelse:\n    print('Fail')",

        "Pass": "print('Congratulations! You passed.')",

        "Fail": "print('Sorry! You failed.')",

        "End": "print('Program Ended')"
    }

    flowchart = """
    digraph G {
        rankdir=TB;

        Start [shape=oval];
        Input [shape=parallelogram];
        Condition [shape=diamond];
        Pass [shape=box];
        Fail [shape=box];
        End [shape=oval];

        Start -> Input;
        Input -> Condition;
        Condition -> Pass [label="Yes"];
        Condition -> Fail [label="No"];
        Pass -> End;
        Fail -> End;
    }
    """

    st.subheader("Program Flowchart")

    st.graphviz_chart(flowchart, use_container_width=True)

    st.divider()

    st.subheader("Explore Source Code")

    selected_node = st.selectbox(
        "Select a flowchart node:",
        list(code_examples.keys())
    )

    st.subheader(f"Source Code: {selected_node}")

    st.code(
        code_examples[selected_node],
        language="python"
    )

    st.success("Select different nodes to explore their source code!")
