import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


from src.analysis import (
    total_sales,
    average_sales,
    highest_sales,
    lowest_sales,
    top_employees,
    bottom_employees,
    dept_performance,
    monthly_growth,
    generate_insight,
    department_month_heatmap,
)

df = pd.read_csv("data/processed/cleaned_sales.csv")

# filter
dept = st.selectbox("Select Departments", ["All"] + list(df["Dept"].unique()))

if dept == "All":
    filtered = df
else:
    filtered = df[df["Dept"] == dept]

st.subheader("Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", int(total_sales(filtered)))

col2.metric("Average Sales", round(average_sales(filtered)))

col3.metric("Highest Sales", int(highest_sales(filtered)))

col4.metric("Lowest Sales", int(lowest_sales(filtered)))


# employee performance

st.subheader("Employee performance")

fig, ax = plt.subplots(figsize=(8, 4))

sns.barplot(x="Name", y="Sales", data=filtered, ax=ax)
st.pyplot(fig)

# monthly trend

st.subheader("Monthly trend")

fig2, ax2 = plt.subplots(figsize=(8, 4))
sns.lineplot(x="Name", y="Sales", data=filtered, marker="o", ax=ax2)
st.pyplot(fig)

# top employee

st.subheader("Top Employee")
st.dataframe(top_employees(filtered))


# Bottom employee

st.subheader("Top Employee")
st.dataframe(bottom_employees(filtered))


# montly growth
st.subheader("Monthly growth (%) ")
st.dataframe(monthly_growth(df))

# heatmap
st.subheader("Department vs Month Heatmap ")
st.dataframe(department_month_heatmap(df))

pivot = department_month_heatmap(df)
fig3, ax3 = plt.subplots(figsize=(8, 5))
sns.heatmap(pivot, annot=True, cmap="YlGnBu")

st.pyplot(fig3)


st.subheader("Business Insight")
insight = generate_insight(df)

st.success(f"""
Top Employee: {insight['Top Employee']}
Top Department: {insight['Top Departments']}
Best Month: {insight["Best Month"]}
""")


st.subheader("Dataset")
st.dataframe(filtered)