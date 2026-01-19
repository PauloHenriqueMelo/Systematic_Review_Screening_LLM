import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Systematic Review Screening",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Main title
st.title("📚 Systematic Review Screening with LLM")

# Sidebar
with st.sidebar:
    st.header("Settings")
    st.write("Configure your screening parameters here")

    # Example sidebar inputs
    model_choice = st.selectbox(
        "Select Model",
        ["GPT-4", "Claude", "Other"]
    )

    confidence_threshold = st.slider(
        "Confidence Threshold",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.05
    )

# Main content area
st.header("Welcome")
st.write("This is a basic Streamlit template for your systematic review screening application.")

# Tabs example
tab1, tab2, tab3 = st.tabs(["Upload", "Screen", "Results"])

with tab1:
    st.subheader("Upload Documents")
    uploaded_file = st.file_uploader("Choose a file", type=['csv', 'xlsx', 'pdf'])
    if uploaded_file is not None:
        st.success(f"File uploaded: {uploaded_file.name}")

with tab2:
    st.subheader("Screening")
    st.write("Screen your documents here")

    if st.button("Start Screening"):
        with st.spinner("Screening in progress..."):
            st.info("Screening functionality to be implemented")

with tab3:
    st.subheader("Results")
    st.write("View your screening results here")

    # Example metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Documents", "0")
    with col2:
        st.metric("Included", "0")
    with col3:
        st.metric("Excluded", "0")

# Footer
st.divider()
st.caption("Systematic Review Screening Application")
