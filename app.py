import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(page_title="Student Performance Dashboard")
st.sidebar.title("🎓 Student Dashboard")
st.sidebar.write("Student Performance Analysis")
st.sidebar.info("Explore student marks, results and visualizations.")
# Load dataset
df = pd.read_csv("students.csv")

# Calculate average
df['Average'] = df[['math', 'Python', 'Science']].mean(axis=1)

# Dashboard title
st.title("🎓 Student Performance Dashboard")
st.write("Analyze student academic performance.")

# Display dataset
st.subheader("Student Records")
st.dataframe(df)

# Performance metrics
total_students = len(df)
class_average = df['Average'].mean()
highest_average = df['Average'].max()

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", total_students)
col2.metric("Class Average", round(class_average, 2))
col3.metric("Highest Average", round(highest_average, 2))

# Student selection
st.subheader("Individual Student Analysis")

selected_student = st.selectbox(
    "Select a Student",
    df['Name']
)

student_data = df[df['Name'] == selected_student]

st.dataframe(student_data)

# Student performance chart
st.subheader("Student-wise Performance")

st.bar_chart(df, x="Name", y="Average")

# Subject-wise performance
st.subheader("Subject-wise Performance")

subject_average = df[['math', 'Python', 'Science']].mean()

st.bar_chart(subject_average)
df['Average']=df[['math','Python','Science']].mean(axis=1)
def check_result(average):
    if average >= 50:
        return "Pass"
    else:
        return "Fail"

df['Result'] = df['Average'].apply(check_result)
st.subheader("Average Marks Distribution")

fig, ax = plt.subplots(figsize=(8, 5))

sns.histplot(data=df, x="Average", bins=5, ax=ax)

ax.set_title("Distribution of Student Average Marks")
ax.set_xlabel("Average Marks")
ax.set_ylabel("Number of Students")

st.pyplot(fig)
plt.close(fig)
st.subheader("Subject Correlation Heatmap")

fig, ax = plt.subplots(figsize=(8, 5))

correlation = df[
    ['math', 'Python', 'Science', 'Attendance']
].corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm", ax=ax)

st.pyplot(fig)
plt.close(fig)
st.subheader("Subject Marks Distribution")

fig, ax = plt.subplots(figsize=(8, 5))

sns.boxplot(
    data=df[['math', 'Python', 'Science']],
    ax=ax
)

ax.set_title("Distribution of Marks by Subject")
ax.set_ylabel("Marks")

st.pyplot(fig)
plt.close(fig)
st.subheader("Maths vs Python Performance")

fig, ax = plt.subplots(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="math",
    y="Python",
    hue="Name",
    s=100,
    ax=ax
)

ax.set_title("Maths Marks vs Python Marks")
ax.set_xlabel("Maths Marks")
ax.set_ylabel("Python Marks")

st.pyplot(fig)
plt.close(fig)
st.subheader("Filter Students")

result_filter = st.selectbox(
    "Select Result",
    ["All", "Pass", "Fail"]
)

if result_filter == "All":
    filtered_df = df
else:
    filtered_df = df[df["Result"] == result_filter]

st.dataframe(filtered_df)
st.subheader("Download Student Report")

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Report",
    data=csv,
    file_name="student_report.csv",
    mime="text/csv"
)
st.subheader("Pass vs Fail Analysis")

result_count = df["Result"].value_counts()

fig, ax = plt.subplots(figsize=(6, 4))

sns.countplot(data=df, x="Result", ax=ax)

ax.set_title("Number of Pass and Fail Students")
ax.set_xlabel("Result")
ax.set_ylabel("Number of Students")

st.pyplot(fig)
plt.close(fig)
st.subheader("🏆 Class Topper")

topper = df.loc[df["Average"].idxmax()]

st.success(f"Topper: {topper['Name']}")
st.metric("Topper's Average", round(topper["Average"], 2))
st.subheader("Attendance Analysis")

fig, ax = plt.subplots(figsize=(8, 5))

sns.barplot(
    data=df,
    x="Name",
    y="Attendance",
    ax=ax
)

ax.set_title("Student Attendance Percentage")
ax.set_ylabel("Attendance (%)")
ax.set_ylim(0, 100)

st.pyplot(fig)
plt.close(fig)
st.divider()

st.subheader("About This Project")

st.write("""
Student Performance Analysis is a data analytics project
developed using Python, Pandas, Matplotlib, Seaborn and Streamlit.

It analyzes student marks, attendance, subject performance,
pass/fail results and identifies the class topper.
""")

st.caption("Developed as a Student Data Analytics Project")