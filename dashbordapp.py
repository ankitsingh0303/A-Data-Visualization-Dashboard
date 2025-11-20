
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Data Visualization Dashboard", layout="wide")
st.title("📊 Data Visualization Dashboard")
st.write("Upload a dataset and explore automatic visualizations.")

uploaded_file = st.file_uploader("Upload CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file is not None:
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except Exception as e:
        st.error(f"Error loading file: {e}")
        st.stop()

    st.subheader("Preview of Uploaded Data")
    st.dataframe(df.head())

    # Detect numeric columns
    numeric_cols = df.select_dtypes(include=["float", "int"]).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

    st.sidebar.header("Chart Controls")

    chart_type = st.sidebar.selectbox(
        "Select Chart Type",
        ["Scatter Plot", "Line Chart", "Bar Chart", "Histogram", "Box Plot"]
    )

    x_axis = st.sidebar.selectbox("X-axis", df.columns)
    y_axis = st.sidebar.selectbox("Y-axis", numeric_cols if numeric_cols else df.columns)

    
    st.subheader("Visualization")

    if chart_type == "Scatter Plot":
        fig = px.scatter(df, x=x_axis, y=y_axis, color=df[categorical_cols[0]] if categorical_cols else None)
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Line Chart":
        fig = px.line(df, x=x_axis, y=y_axis)
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Bar Chart":
        fig = px.bar(df, x=x_axis, y=y_axis)
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Histogram":
        fig = px.histogram(df, x=x_axis)
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Box Plot":
        fig = px.box(df, x=x_axis, y=y_axis)
        st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Please upload a CSV/XLSX file to continue.")
