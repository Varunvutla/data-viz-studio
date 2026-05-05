import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="DataViz Studio", layout="wide")

st.title("📊 DataViz Studio")
st.write("Upload your dataset and visualize multiple graphs")

# Upload file
file = st.file_uploader("Upload CSV file", type=["csv"])

if file:
    df = pd.read_csv(file)
    st.write("### Dataset Preview")
    st.dataframe(df)

    columns = df.columns.tolist()

    # Sidebar controls
    st.sidebar.header("Graph Settings")
    graph_type = st.sidebar.selectbox(
        "Select Graph Type",
        ["Bar", "Line", "Scatter", "Histogram"]
    )

    x_axis = st.sidebar.selectbox("X-axis", columns)
    y_axis = st.sidebar.selectbox("Y-axis", columns)

    # Plot graph
    st.subheader("📈 Generated Graph")

    fig, ax = plt.subplots()

    if graph_type == "Bar":
        sns.barplot(x=x_axis, y=y_axis, data=df, ax=ax)

    elif graph_type == "Line":
        ax.plot(df[x_axis], df[y_axis])

    elif graph_type == "Scatter":
        sns.scatterplot(x=x_axis, y=y_axis, data=df, ax=ax)

    elif graph_type == "Histogram":
        sns.histplot(df[x_axis], kde=True, ax=ax)

    st.pyplot(fig)

    # Multiple Graphs
    st.subheader("📊 Multiple Visualizations")

    col1, col2 = st.columns(2)

    with col1:
        fig1, ax1 = plt.subplots()
        sns.boxplot(x=x_axis, y=y_axis, data=df, ax=ax1)
        st.pyplot(fig1)

    with col2:
        fig2, ax2 = plt.subplots()
        sns.heatmap(df.corr(numeric_only=True), annot=True, ax=ax2)
        st.pyplot(fig2)

else:
    st.info("Please upload a CSV file to begin.")