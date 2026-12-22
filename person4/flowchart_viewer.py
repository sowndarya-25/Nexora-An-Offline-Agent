import streamlit as st


def render_flowchart(dot_source, title="Program Flowchart"):
    """
    Display a Graphviz flowchart in Streamlit.

    Args:
        dot_source: Graphviz DOT representation.
        title: Flowchart heading.
    """

    st.subheader(title)

    if not dot_source or not dot_source.strip():
        st.warning("No flowchart available.")
        return

    try:
        st.graphviz_chart(
            dot_source,
            use_container_width=True
        )
    except Exception as error:
        st.error(f"Unable to display flowchart: {error}")


def show_flowchart_viewer():

    st.title("Interactive Flowchart Viewer")

    st.write(
        "Understand program logic through visual flowcharts."
    )

    sample_flowchart = """
    digraph G {
        rankdir=TB;

        node [shape=box, style=rounded];

        Start [shape=oval, label="Start"];
        Input [label="Enter Marks"];
        Condition [shape=diamond, label="Marks >= 35?"];
        Pass [label="Pass"];
        Fail [label="Fail"];
        End [shape=oval, label="End"];

        Start -> Input;
        Input -> Condition;
        Condition -> Pass [label="Yes"];
        Condition -> Fail [label="No"];
        Pass -> End;
        Fail -> End;
    }
    """

    render_flowchart(sample_flowchart)

    st.success("Flowchart generated successfully!")