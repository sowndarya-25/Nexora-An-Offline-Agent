import streamlit as st


def render_mindmap(dot_source, title="Concept Mind Map"):
    """
    Display a visual mind map using Graphviz.
    """

    st.subheader(title)

    if not dot_source or not dot_source.strip():
        st.warning("No mind map available.")
        return

    try:
        st.graphviz_chart(
            dot_source,
            use_container_width=True
        )

        st.success("Mind map generated successfully!")

    except Exception as e:
        st.error(f"Unable to generate mind map: {e}")


def show_mindmap_viewer():

    st.title("Interactive Mind Map Viewer")

    st.write(
        "Understand complex topics through visual mind maps."
    )

    sample_mindmap = """
    graph MindMap {
        graph [
            layout=twopi,
            root="Artificial Intelligence",
            bgcolor="white"
        ];

        node [
            shape=box,
            style="rounded,filled",
            fillcolor="lightblue",
            fontsize=12
        ];

        "Artificial Intelligence" [
            fillcolor="lightgreen",
            fontsize=18
        ];

        "Artificial Intelligence" -- Machine_Learning;
        "Artificial Intelligence" -- Deep_Learning;
        "Artificial Intelligence" -- NLP;
        "Artificial Intelligence" -- Computer_Vision;

        Machine_Learning -- Supervised_Learning;
        Machine_Learning -- Unsupervised_Learning;

        Deep_Learning -- Neural_Networks;
        Deep_Learning -- CNN;
        
        NLP -- Text_Processing;
        NLP -- Chatbots;

        Computer_Vision -- Image_Recognition;
        Computer_Vision -- Object_Detection;
    }
    """

    render_mindmap(
        sample_mindmap,
        "Artificial Intelligence Mind Map"
    )